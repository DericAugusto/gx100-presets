"""Read the project knowledge a preset build needs.

- Bank map: slot names from the table in ``docs/presets.md``.
- Tone sections: the ``## ...`` sections of ``knowledge/tones/*.md`` whose
  heading cites a slot (``U22-2``) or starts with a bank (``## U42 Clean``),
  plus the file-level ``## Rig by era`` and ``## For our rig...`` sections of
  the same file.
- Rig rules: ``knowledge/rig.json``, parameter values every preset must use
  with the current equipment.
- Calibration: ``knowledge/rig-calibration.md``, the user's listening
  corrections.

Slots are memory numbers 1-200; labels are ``Unn-k`` (bank ``nn``, position
``k``), so memory = 4 * (nn - 1) + k.
"""
import json
import pathlib
import re

import gx100

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANK_MAP = ROOT / "docs" / "presets.md"
TONES = ROOT / "knowledge" / "tones"
RIG_RULES = ROOT / "knowledge" / "rig.json"
CALIBRATION = ROOT / "knowledge" / "rig-calibration.md"
SLOTS_PER_BANK = 4

_BANK_ROW = re.compile(r"\| U(\d\d) \|(.*)\|\s*$")
_SLOT_LABEL = re.compile(r"\bU(\d\d)-([1-4])\b")
_BANK_HEADING = re.compile(r"^## U(\d\d)\b")
_RIG_SUBSECTION = "### For our rig"
_FILE_SECTIONS = ("## Rig by era", "## For our rig")


def slot_label(slot):
  """Return the bank label of a memory number, e.g. 31 -> ``U08-3``."""
  bank, position = divmod(slot - 1, SLOTS_PER_BANK)
  return f"U{bank + 1:02d}-{position + 1}"


def parse_slot(text):
  """Return the memory number of ``"31"`` or ``"U08-3"``.

  :raises ValueError: if the text is neither, or outside 1-200.
  """
  match = re.fullmatch(r"U(\d\d)-([1-4])", text.strip().upper())
  slot = (int(match[1]) - 1) * SLOTS_PER_BANK + int(match[2]) if match else int(text)
  if not 1 <= slot <= gx100.MAX_MEMORIES:
    raise ValueError(f"slot {text} is outside 1-{gx100.MAX_MEMORIES}")
  return slot


def load_bank_map(path=BANK_MAP):
  """Return ``{slot: name}`` from the bank map table (names keep their spaces).

  :raises ValueError: if a bank row does not have 4 cells.
  """
  names = {}
  for line in path.read_text(encoding="utf-8").splitlines():
    match = _BANK_ROW.match(line)
    if not match:
      continue
    cells = match[2].split("|")
    if len(cells) != SLOTS_PER_BANK:
      raise ValueError(f"bank U{match[1]} has {len(cells)} cells")
    first = (int(match[1]) - 1) * SLOTS_PER_BANK
    for position, cell in enumerate(cells, 1):
      names[first + position] = cell[1:-1]  # drop the table padding spaces
  return names


def _sections(text):
  """Yield ``(heading, body)`` for each ``## `` section of a markdown text."""
  for chunk in re.split(r"\n(?=## )", text):
    if chunk.startswith("## "):
      heading, _, body = chunk.partition("\n")
      yield heading, body


def tone_sections(folder=TONES):
  """Return ``{slot: [(file name, heading, body), ...]}`` for every tone file."""
  index = {}
  for path in sorted(folder.glob("*.md")):
    if path.name == "README.md":
      continue
    for heading, body in _sections(path.read_text(encoding="utf-8")):
      slots = {(int(b) - 1) * SLOTS_PER_BANK + int(k) for b, k in _SLOT_LABEL.findall(heading)}
      bank = _BANK_HEADING.match(heading)
      if bank:
        first = (int(bank[1]) - 1) * SLOTS_PER_BANK
        slots.update(range(first + 1, first + SLOTS_PER_BANK + 1))
      for slot in slots:
        index.setdefault(slot, []).append((path.name, heading, body))
  return index


def file_sections(file_name, folder=TONES):
  """Return ``[(heading, body), ...]`` of the sections of a tone file that
  apply to all its slots (``## Rig by era``, ``## For our rig...``)."""
  text = (folder / file_name).read_text(encoding="utf-8")
  return [(heading, body) for heading, body in _sections(text)
          if heading.startswith(_FILE_SECTIONS)]


def load_rig_rules(path=RIG_RULES):
  """Return ``{effect: {parameter: value}}`` every preset must use."""
  return json.loads(path.read_text(encoding="utf-8"))["required_params"]


def effects_named(text):
  """Return the effect types of the spec named in a text, in spec order.

  Longer names are matched first, so ``X DISTORTION`` does not also count as
  ``DISTORTION``.
  """
  found = set()
  for name in sorted(gx100.EFFECTS, key=len, reverse=True):
    pattern = rf"(?<![\w-]){re.escape(name)}(?![\w-])"
    if re.search(pattern, text):
      found.add(name)
      text = re.sub(pattern, " ", text)
  return [name for name in gx100.EFFECTS if name in found]


def calibration_notes(slot, path=CALIBRATION):
  """Return the calibration lines that apply to a slot.

  :returns: the ``## Global`` section followed by the lines of the
    ``## Corrections`` section naming the slot's bank (``U22``) or label.
  """
  text = path.read_text(encoding="utf-8")
  bank = slot_label(slot)[:3]
  lines = []
  for heading, body in _sections(text):
    if heading.startswith("## Global"):
      lines += [heading, *[line for line in body.splitlines() if line.strip()]]
    elif heading.startswith("## Corrections"):
      lines += [line for line in body.splitlines() if re.search(rf"\b{bank}\b", line)]
  return lines


def _effect_summary(name):
  """Return one block of text: status and parameters of an effect type."""
  spec = gx100.EFFECTS[name]
  types = gx100.ENUMS.get(f"{name}.TYPE")
  values = [", ".join(types) if slot == "TYPE" and types else value
            for slot, value in zip(spec["slots"], spec["values"])]
  params = "; ".join(f"{slot} {value}" for slot, value in zip(spec["slots"], values))
  return f"- {name} [{spec['status']}]: {params}"


def context(slot):
  """Return everything a preset build of one slot needs, as markdown text.

  :param slot: memory number 1-200.
  """
  name = load_bank_map().get(slot, "")
  sections = tone_sections().get(slot, [])
  out = [f"# Context for {slot_label(slot)} (memory {slot}): {name!r}", ""]
  if not sections:
    out += ["No tone section cites this slot: see `knowledge/tones/styles.md` or research it",
            "(`knowledge/method.md`).", ""]
  rig_text = ""
  for file_name, heading, body in sections:
    out += [f"## From knowledge/tones/{file_name}", heading, body.strip(), ""]
    rig_text += body.partition(_RIG_SUBSECTION)[2]
  for file_name in dict.fromkeys(file_name for file_name, _, _ in sections):
    for heading, body in file_sections(file_name):
      if (file_name, heading, body) not in sections:
        out += [f"## From knowledge/tones/{file_name} (whole file)", heading, body.strip(), ""]
        rig_text += body
  out += ["## Rig rules (knowledge/rig.json, applied by the build)"]
  for effect, params in load_rig_rules().items():
    out += [f"- {effect}: " + ", ".join(f"{k} {v}" for k, v in params.items())]
  out += ["", "## Calibration (knowledge/rig-calibration.md)", *calibration_notes(slot), ""]
  named = effects_named(rig_text)
  out += ["## Effects named in the rig hints (status, parameters)"]
  out += [_effect_summary(effect) for effect in named] or ["- none"]
  return "\n".join(out) + "\n"
