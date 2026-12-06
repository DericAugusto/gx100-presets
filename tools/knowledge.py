"""Read the project knowledge a preset build needs.

- Library: a folder ``presets/<date>-<name>/`` (by default the newest). Its
  ``bank-map.md`` holds the slot names (table) and the library settings
  (``- Rig:`` and ``- Tone research:`` links, ``- Without tone research:`` and
  ``- Protected memories:`` slot labels); its ``corrections.md`` holds the
  listening corrections by bank.
- Tone sections: the ``## ...`` sections of the library's tone research files
  whose heading cites a slot (``U22-2``) or starts with a bank
  (``## U42 Clean``), plus the file-level ``## Rig by era`` and
  ``## For our rig...`` sections of the same file.
- Rig: a folder ``rigs/<date>-<owner>/`` named by the library: ``rig.json``
  (parameter values every preset must use with the equipment, rig lines of
  the preset sheet) and ``calibration.md`` (global listening rules).

Slots are memory numbers 1-200; labels are ``Unn-k`` (bank ``nn``, position
``k``), so memory = 4 * (nn - 1) + k.
"""
import json
import pathlib
import re

import gx100

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRESETS = ROOT / "presets"
BANK_MAP_NAME = "bank-map.md"
RIGS = ROOT / "rigs"
RIG_NAME = "rig.json"
CALIBRATION_NAME = "calibration.md"
CORRECTIONS_NAME = "corrections.md"
SLOTS_PER_BANK = 4

_LINK_TARGET = re.compile(r"\]\(([^)#\s]+)")
_BANK_ROW = re.compile(r"\| U(\d\d) \|(.*)\|\s*$")
_SLOT_LABEL = re.compile(r"\bU(\d\d)-([1-4])\b")
_SLOT_LABEL_TEXT = re.compile(r"\bU\d\d-[1-4]\b")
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


def libraries():
  """Return the library folders of ``presets/`` (those with a ``bank-map.md``), oldest first."""
  return sorted(p for p in PRESETS.iterdir() if (p / BANK_MAP_NAME).is_file())


def library(path=None):
  """Return a library folder: the one holding ``path`` (a library folder or a file in it), by
  default the newest of ``presets/`` (folders sort by their date).

  :raises ValueError: if the folder has no ``bank-map.md`` or no library exists.
  """
  if path is None:
    if not libraries():
      raise ValueError(f"no library with a {BANK_MAP_NAME} in {PRESETS}")
    return libraries()[-1]
  path = pathlib.Path(path).resolve()
  folder = path if path.is_dir() else path.parent
  if not (folder / BANK_MAP_NAME).is_file():
    raise ValueError(f"{folder} is not a library folder (no {BANK_MAP_NAME})")
  return folder


def load_bank_map(path=None):
  """Return ``{slot: name}`` from a bank map table (names keep their spaces).

  :param path: a ``bank-map.md``, default the one of :func:`library`.
  :raises ValueError: if a bank row does not have 4 cells.
  """
  path = path or library() / BANK_MAP_NAME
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


def _setting(folder, key):
  """Return the text after ``- <key>:`` in a library's bank map, or an empty string."""
  text = (folder / BANK_MAP_NAME).read_text(encoding="utf-8")
  match = re.search(rf"^- {re.escape(key)}:(.*)$", text, re.MULTILINE)
  return match[1] if match else ""


def rigs():
  """Return the rig folders of ``rigs/`` (those with a ``rig.json``), oldest first."""
  return sorted(p for p in RIGS.iterdir() if (p / RIG_NAME).is_file())


def rig_folder(folder=None):
  """Return the rig folder a library is made for (its ``- Rig:`` link).

  :param folder: a library folder, default :func:`library`.
  :raises ValueError: if the setting is missing or the folder has no ``rig.json``.
  """
  folder = folder or library()
  targets = _LINK_TARGET.findall(_setting(folder, "Rig"))
  rig = (folder / targets[0]).resolve() if targets else None
  if rig is None or not (rig / RIG_NAME).is_file():
    raise ValueError(f"{folder.name}: the bank map line '- Rig:' must link a folder with a {RIG_NAME}")
  return rig


def research_files(folder=None):
  """Return the tone research files a library uses (its ``- Tone research:`` links).

  :param folder: a library folder, default :func:`library`.
  :raises ValueError: if a listed file does not exist.
  """
  folder = folder or library()
  paths = [(folder / target).resolve() for target in _LINK_TARGET.findall(_setting(folder, "Tone research"))]
  missing = [str(path) for path in paths if not path.is_file()]
  if missing:
    raise ValueError(f"missing tone research files: {missing}")
  return paths


def unresearched_slots(folder=None):
  """Return the slots a library allows without tone research (``- Without tone research:``)."""
  labels = _SLOT_LABEL_TEXT.findall(_setting(folder or library(), "Without tone research"))
  return {parse_slot(label) for label in labels}


def protected_slots(folder=None):
  """Return the memories the build never writes for a library (``- Protected memories:``)."""
  labels = _SLOT_LABEL_TEXT.findall(_setting(folder or library(), "Protected memories"))
  return {parse_slot(label) for label in labels}


def _sections(text):
  """Yield ``(heading, body)`` for each ``## `` section of a markdown text."""
  for chunk in re.split(r"\n(?=## )", text):
    if chunk.startswith("## "):
      heading, _, body = chunk.partition("\n")
      yield heading, body


def tone_sections(paths):
  """Return ``{slot: [(path, heading, body), ...]}`` for the given tone files."""
  index = {}
  for path in paths:
    for heading, body in _sections(path.read_text(encoding="utf-8")):
      slots = {(int(b) - 1) * SLOTS_PER_BANK + int(k) for b, k in _SLOT_LABEL.findall(heading)}
      bank = _BANK_HEADING.match(heading)
      if bank:
        first = (int(bank[1]) - 1) * SLOTS_PER_BANK
        slots.update(range(first + 1, first + SLOTS_PER_BANK + 1))
      for slot in slots:
        index.setdefault(slot, []).append((path, heading, body))
  return index


def file_sections(path):
  """Return ``[(heading, body), ...]`` of the sections of a tone file that
  apply to all its slots (``## Rig by era``, ``## For our rig...``)."""
  text = path.read_text(encoding="utf-8")
  return [(heading, body) for heading, body in _sections(text)
          if heading.startswith(_FILE_SECTIONS)]


def load_rig(rig=None):
  """Return the settings of a rig's ``rig.json`` (rules and sheet lines).

  :param rig: a rig folder, default the rig of :func:`library`.
  """
  rig = rig or rig_folder()
  return json.loads((rig / RIG_NAME).read_text(encoding="utf-8"))


def load_rig_rules(rig=None):
  """Return ``{effect: {parameter: value}}`` every preset must use with a rig (default as :func:`load_rig`)."""
  return load_rig(rig)["required_params"]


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


def calibration_notes(slot, folder=None):
  """Return the listening notes that apply to a slot.

  :param folder: a library folder, default :func:`library`.
  :returns: the ``## Global`` section of the calibration of the library's rig, then the lines of
    the library corrections naming the slot's bank (``U22``) or label.
  """
  folder = folder or library()
  lines = []
  calibration = rig_folder(folder) / CALIBRATION_NAME
  if calibration.is_file():
    for heading, body in _sections(calibration.read_text(encoding="utf-8")):
      if heading.startswith("## Global"):
        lines += [heading, *[line for line in body.splitlines() if line.strip()]]
  corrections = folder / CORRECTIONS_NAME
  if corrections.is_file():
    bank = slot_label(slot)[:3]
    lines += [line for line in corrections.read_text(encoding="utf-8").splitlines()
              if line.startswith("- ") and re.search(rf"\b{bank}\b", line)]
  return lines


def _effect_summary(name):
  """Return one block of text: status and parameters of an effect type."""
  spec = gx100.EFFECTS[name]
  values = [", ".join(gx100.ENUMS.get(f"{name}.{slot}", [value])) if value.startswith("@") else value
            for slot, value in zip(spec["slots"], spec["values"])]  # "@..." = an option list
  params = "; ".join(f"{slot} {value}" for slot, value in zip(spec["slots"], values))
  return f"- {name} [{spec['status']}]: {params}"


def _relative(path):
  """Return a path relative to the repository root when it is inside it."""
  try:
    return str(pathlib.Path(path).resolve().relative_to(ROOT))
  except ValueError:
    return str(path)


def context(slot, library_path=None):
  """Return everything a preset build of one slot needs, as markdown text.

  :param slot: memory number 1-200.
  :param library_path: library folder whose bank map names the slot, default :func:`library`.
  """
  folder = library(library_path)
  name = load_bank_map(folder / BANK_MAP_NAME).get(slot, "")
  sections = tone_sections(research_files(folder)).get(slot, [])
  out = [f"# Context for {slot_label(slot)} (memory {slot}): {name!r}", ""]
  if not sections:
    out += ["No tone research of this library cites this slot: research it (`docs/adapting.md`).", ""]
  rig_text = ""
  for path, heading, body in sections:
    out += [f"## From {_relative(path)}", heading, body.strip(), ""]
    rig_text += body.partition(_RIG_SUBSECTION)[2]
  for path in dict.fromkeys(path for path, _, _ in sections):
    for heading, body in file_sections(path):
      if (path, heading, body) not in sections:
        out += [f"## From {_relative(path)} (whole file)", heading, body.strip(), ""]
        rig_text += body
  rig = rig_folder(folder)
  out += [f"## Rig rules ({_relative(rig / RIG_NAME)}, applied by the build)"]
  for effect, params in load_rig_rules(rig).items():
    out += [f"- {effect}: " + ", ".join(f"{k} {v}" for k, v in params.items())]
  out += ["", f"## Calibration ({_relative(rig / CALIBRATION_NAME)}, {_relative(folder / CORRECTIONS_NAME)})",
          *calibration_notes(slot, folder), ""]
  named = effects_named(rig_text)
  out += ["## Effects named in the rig hints (status, parameters)"]
  out += [_effect_summary(effect) for effect in named] or ["- none"]
  return "\n".join(out) + "\n"
