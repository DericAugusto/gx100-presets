"""Read, decode, edit and write BOSS GX-100 liveset files (.tsl).

A .tsl file is JSON. Each memory holds 43 blocks of raw 7-bit bytes written as
two-digit hex strings. This module knows the block layout and the effect slot
tables stored in ``spec/``. See ``docs/tsl-format.md`` for the format.

The module never talks to the pedal. It only reads and writes files.
"""
import copy
import json
import pathlib

SPEC_DIR = pathlib.Path(__file__).resolve().parent.parent / "spec"
BLOCK_PREFIX = "User_patch%"
FX_ITEM_COUNT = 20
FX_SLOT_COUNT = 44
FX_BLOCK_SIZE = 3 + 4 * FX_SLOT_COUNT  # type, on, duplication, 44 x 4 nibbles
EFCT_SIZE = 62
NAME_LENGTH = 16
VALUE_OFFSET = 32768
MAX_MEMORIES = 200


def _load_json(name):
  return json.loads((SPEC_DIR / name).read_text(encoding="utf-8"))


EFFECTS = _load_json("effects.json")
FX_TYPES = {int(k): v for k, v in _load_json("fx_types.json").items()}
_ENUM_FILE = _load_json("enums.json")
ENUMS = _ENUM_FILE["enums"]
FX_TYPE_IDS = {name: type_id for type_id, name in FX_TYPES.items()}


# ----------------------------------------------------------------- encoding
def encode_nibbles(value, size=4):
  """Encode an integer as ``size`` bytes holding one nibble each (MSB first)."""
  return [(value >> (4 * (size - 1 - i))) & 0xF for i in range(size)]


def decode_nibbles(raw):
  """Decode bytes holding one nibble each (MSB first) into an integer."""
  value = 0
  for byte in raw:
    value = (value << 4) | (byte & 0xF)
  return value


def encode_param(value):
  """Encode a signed parameter value as 4 bytes (stored value = value + 32768)."""
  stored = value + VALUE_OFFSET
  if not 0 <= stored <= 0xFFFF:
    raise ValueError(f"parameter value out of range: {value}")
  return encode_nibbles(stored)


def decode_param(raw):
  """Decode 4 bytes into a signed parameter value."""
  return decode_nibbles(raw) - VALUE_OFFSET


def _to_hex(values):
  return [f"{v:02X}" for v in values]


def _from_hex(values):
  return [int(v, 16) for v in values]


# --------------------------------------------------------------------- files
def load_tsl(path):
  """Load a .tsl file and return the parsed JSON dictionary."""
  return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def save_tsl(liveset, path):
  """Write a liveset dictionary as compact JSON, the way TONE STUDIO does."""
  text = json.dumps(liveset, separators=(",", ":"), ensure_ascii=False)
  pathlib.Path(path).write_text(text, encoding="utf-8")


def format_tsl(liveset):
  """Return the liveset as indented JSON text for reading, one block per line.

  The result parses to the same data as the input. It is meant for viewing in
  an editor; :func:`save_tsl` keeps the compact form TONE STUDIO writes.

  :param liveset: parsed liveset dictionary.
  :returns: JSON text.
  """
  def dump(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)

  header = ",\n".join(f"  {dump(key)}: {dump(value)}"
                      for key, value in liveset.items() if key != "data")
  memories = []
  for raw in liveset["data"][0]:
    blocks = ",\n".join(f"        {dump(name)}: {dump(values)}"
                        for name, values in raw["paramSet"].items())
    extra = "".join(f"      {dump(key)}: {dump(value)},\n"
                    for key, value in raw.items() if key != "paramSet")
    memories.append(f"    {{\n{extra}      \"paramSet\": {{\n{blocks}\n      }}\n    }}")
  data = ",\n".join(memories)
  return f"{{\n{header},\n  \"data\": [\n   [\n{data}\n   ]\n  ]\n}}\n"


def new_liveset(name, memories, template):
  """Return a liveset dictionary with ``memories`` and the header of ``template``."""
  return {"name": name, "formatRev": template["formatRev"],
          "device": template["device"], "data": [list(memories)]}


# ------------------------------------------------------------------- memory
class Memory:
  """Editable view of one memory (one entry of ``liveset["data"][0]``)."""

  def __init__(self, raw):
    self.raw = raw

  # blocks --------------------------------------------------------------
  def block(self, name):
    """Return block ``name`` (without prefix) as a list of ints."""
    return _from_hex(self.raw["paramSet"][BLOCK_PREFIX + name])

  def set_block(self, name, values):
    """Replace block ``name``; the length must not change."""
    key = BLOCK_PREFIX + name
    if len(values) != len(self.raw["paramSet"][key]):
      raise ValueError(f"block {name} must keep its length")
    if any(not 0 <= v <= 0x7F for v in values):
      raise ValueError(f"block {name} holds a non 7-bit byte")
    self.raw["paramSet"][key] = _to_hex(values)

  # name ----------------------------------------------------------------
  @property
  def name(self):
    """Memory name (16 ASCII characters, right padded in the file)."""
    return bytes(self.block("common")[:NAME_LENGTH]).decode("ascii", "replace").rstrip()

  @name.setter
  def name(self, text):
    if len(text) > NAME_LENGTH or not text.isascii():
      raise ValueError("name must be at most 16 ASCII characters")
    common = self.block("common")
    common[:NAME_LENGTH] = [ord(c) for c in text.ljust(NAME_LENGTH)]
    self.set_block("common", common)

  # master settings (efct block) ----------------------------------------
  @property
  def memory_level(self):
    efct = self.block("efct")
    return (efct[0] << 4) | efct[1]

  @memory_level.setter
  def memory_level(self, level):
    efct = self.block("efct")
    efct[0], efct[1] = (level >> 4) & 0xF, level & 0xF
    self.set_block("efct", efct)

  @property
  def bpm(self):
    return decode_nibbles(self.block("efct")[2:6]) / 10

  @bpm.setter
  def bpm(self, bpm):
    efct = self.block("efct")
    efct[2:6] = encode_nibbles(round(bpm * 10))
    self.set_block("efct", efct)

  # chain ---------------------------------------------------------------
  def chain(self):
    """Return the ordered list of fxItem indexes (0-based) in the effect chain."""
    efct = self.block("efct")
    order, seen, current = [], set(), efct[12] - 1
    while current >= 0 and current not in seen:
      order.append(current)
      seen.add(current)
      current = efct[13 + current] - 1
    return order

  def set_serial_chain(self, count):
    """Make the chain run through fxItem(1) .. fxItem(count) in order."""
    if not 1 <= count <= 15:
      raise ValueError("a chain holds 1 to 15 effects")
    efct = self.block("efct")
    efct[12] = 1
    for i in range(49):
      if i < count - 1:
        efct[13 + i] = i + 2  # next item is i + 1 (stored +1)
      elif i == count - 1:
        efct[13 + i] = 0  # end of chain (-1 stored +1)
      else:
        efct[13 + i] = i + 1  # unused items point to themselves, as TONE STUDIO does
    self.set_block("efct", efct)

  # effect items --------------------------------------------------------
  def fx_item(self, index):
    """Decode fxItem ``index`` (0-based) into a dictionary."""
    raw = self.block(f"fxItem({index + 1})")
    slots = [decode_param(raw[3 + 4 * i:7 + 4 * i]) for i in range(FX_SLOT_COUNT)]
    return {"type_id": raw[0], "type": FX_TYPES.get(raw[0], "?"), "on": raw[1],
            "dup": raw[2], "slots": slots}

  def set_fx_item(self, index, type_id, on, slots, dup=0):
    """Write fxItem ``index`` (0-based) from a type id and a full slot list."""
    if len(slots) != FX_SLOT_COUNT:
      raise ValueError("an effect item needs 44 slots")
    raw = [type_id, 1 if on else 0, dup]
    for value in slots:
      raw += encode_param(value)
    self.set_block(f"fxItem({index + 1})", raw)

  def describe(self):
    """Return a readable dictionary of the memory (name, chain, named params)."""
    out = {"name": self.name, "memory_level": self.memory_level, "bpm": self.bpm,
           "effects": []}
    for index in self.chain():
      item = self.fx_item(index)
      spec = EFFECTS.get(item["type"])
      params = {}
      if spec:
        for slot_name, value in zip(spec["slots"], item["slots"]):
          params[slot_name] = label_for(item["type"], slot_name, value)
      out["effects"].append({"item": index + 1, "type": item["type"],
                             "on": bool(item["on"]), "params": params})
    return out


def label_for(effect, slot_name, value):
  """Return the enum label for ``value`` when known, else the raw value."""
  labels = ENUMS.get(f"{effect}.{slot_name}")
  if labels is not None and 0 <= value < len(labels):
    return labels[value]
  return value


def raw_for(effect, slot_name, value):
  """Convert an enum label to its stored integer; integers pass through."""
  if isinstance(value, int):
    return value
  labels = ENUMS.get(f"{effect}.{slot_name}")
  if labels is None or value not in labels:
    raise ValueError(f"unknown value {value!r} for {effect}.{slot_name}")
  return labels.index(value)


# ------------------------------------------------------------------ builder
class TypeLibrary:
  """Default slot values per effect type, learned from a real backup.

  The first enabled occurrence of each effect type in the backup provides the
  defaults for parameters a preset does not set explicitly. The library is
  built at run time from the user's own backup and is never stored in the repo.
  """

  def __init__(self, memories):
    self.defaults = {}
    for raw in memories:
      memory = Memory(raw)
      for index in memory.chain():
        item = memory.fx_item(index)
        if item["on"] and item["type_id"] not in self.defaults:
          self.defaults[item["type_id"]] = item["slots"]

  def slots_for(self, effect):
    """Return a mutable list of 44 default slot values for ``effect``."""
    type_id = FX_TYPE_IDS[effect]
    return list(self.defaults.get(type_id, [0] * FX_SLOT_COUNT))


def build_memory(template_raw, library, name, effects, memory_level=None, bpm=None):
  """Return a new memory built from a template memory.

  :param template_raw: raw memory (dict) copied for the non-effect blocks.
  :param library: :class:`TypeLibrary` giving defaults per effect type.
  :param name: memory name, 16 ASCII characters at most.
  :param effects: ordered list of ``{"type": "AIRD PREAMP", "params": {...}, "on": True}``.
  :param memory_level: optional memory level (0-200).
  :param bpm: optional tempo.
  :returns: the new :class:`Memory`.
  """
  memory = Memory(copy.deepcopy(template_raw))
  memory.name = name
  if len(effects) > 15:
    raise ValueError("at most 15 effects per chain")
  for index, effect in enumerate(effects):
    kind = effect["type"]
    spec = EFFECTS[kind]
    slots = library.slots_for(kind)
    for slot_name, value in effect.get("params", {}).items():
      if slot_name not in spec["slots"]:
        raise ValueError(f"{kind} has no parameter {slot_name!r}")
      slots[spec["slots"].index(slot_name)] = raw_for(kind, slot_name, value)
    memory.set_fx_item(index, FX_TYPE_IDS[kind], effect.get("on", True), slots)
  blank = [0] * FX_SLOT_COUNT
  for index in range(len(effects), FX_ITEM_COUNT):
    memory.set_fx_item(index, 0, False, blank)
  memory.set_serial_chain(len(effects))
  if memory_level is not None:
    memory.memory_level = memory_level
  if bpm is not None:
    memory.bpm = bpm
  return memory
