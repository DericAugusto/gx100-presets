"""Describe memories, build presets and write readable copies of .tsl files.

Usage (from the repository root)::

  python tools/gx100_cli.py describe BACKUP.tsl [MEMORY_NUMBER ...]
  python tools/gx100_cli.py build BACKUP.tsl PRESETS OUT.tsl [--mode full|only_new]
  python tools/gx100_cli.py release BACKUP.tsl presets/DATE-NAME
  python tools/gx100_cli.py context SLOT
  python tools/gx100_cli.py sheet PRESETS OUT.md
  python tools/gx100_cli.py readable IN.tsl [OUT.tsl] [--open]
  python tools/gx100_cli.py readable-all

``describe`` lists memory names, or prints the given memories (1-200) as JSON.
``build`` writes the presets of a presets file or folder (PRESETS, format in ``docs/building.md``)
into a validated liveset; the library's protected memories are never written, names must match the
bank map, effects must be verified (or listed in ``allow_unverified``) and the
rig rules of the library's rig (``rigs/<date>-<owner>/rig.json``) are applied; the liveset is named after
OUT.tsl. ``release`` builds a dated library folder of ``presets/``
(``<date>-<name>``) in full mode into ``out/<date>-<name>/<date>-<name>.tsl``
with its sheet next to it.
``context`` prints the tone
research, rig rules, calibration and effect parameters for one slot. ``sheet``
writes the preset sheet (matrix, explanations, rig and live use) of a
presets file or folder. ``readable`` writes an indented copy (default
``out/readable/<name>.readable.tsl``); ``readable-all`` refreshes the copies of every
.tsl in ``backups/``, ``tests/hardware/`` and ``out/``. Input files are never
modified.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

import gx100
import knowledge
import preset_sheet
import validate_tsl

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "out"
READABLE_DIR = OUT_DIR / "readable"
READABLE_SUFFIX = ".readable.tsl"
READABLE_SOURCES = ("backups", "tests/hardware", "out")
MAX_PRINTED_WARNINGS = 10
LIVESET_NAME_LENGTH = 60
LIBRARY_NAME = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+")  # presets/<date>-<name>
MAX_PRINTED_ERRORS = 30


def _memory(memories, number):
  """Return the raw memory ``number`` (1-based), or exit if it does not exist."""
  if not 1 <= number <= len(memories):
    raise SystemExit(f"memory {number} does not exist (1 to {len(memories)})")
  return memories[number - 1]


# ------------------------------------------------------------------ describe
def cmd_describe(path, numbers):
  """Print all memory names, or the given memories as JSON."""
  memories = gx100.load_tsl(path)["data"][0]
  if not numbers:
    for number, raw in enumerate(memories, 1):
      print(f"{number:3d}  {gx100.Memory(raw).name}")
  for number in numbers:
    print(json.dumps(gx100.Memory(_memory(memories, number)).describe(), indent=2))
  return 0


# --------------------------------------------------------------------- build
def _check_effects(slot, effects, allowed, rig_rules):
  """Return the effects with the rig rules applied.

  :param allowed: effect types the request allows although not verified.
  :raises SystemExit: on an unverified effect not allowed, or a parameter
    that contradicts a rig rule.
  """
  checked = []
  for effect in effects:
    kind = effect["type"]
    status = gx100.EFFECTS.get(kind, {}).get("status", "unknown")
    if status != "verified" and kind not in allowed:
      raise SystemExit(f"slot {slot}: {kind} is {status}, not verified "
                       "(list it in allow_unverified to use it anyway)")
    params = dict(effect.get("params", {}))
    for name, value in rig_rules.get(kind, {}).items():
      if params.setdefault(name, value) != value:
        raise SystemExit(f"slot {slot}: {kind} {name} must be {value} (rig.json of the library's rig)")
    checked.append({**effect, "params": params})
  return checked


def _apply_controls(memory, controls, effects):
  """Set the controller functions and footswitch assigns of a built memory.

  Switches fill assign(1), assign(2)... A controller used as a switch source
  is set to OFF unless the preset sets it.

  :param controls: the preset's ``controls`` (format in ``docs/building.md``).
  :param effects: the preset's chain; a switch toggles the first effect of its type.
  :raises ValueError: on an unknown key, label or effect, a switch source whose
    function is set and not OFF, more than 20 switches, or a foot volume
    function set without FOOT VOLUME in the chain.
  """
  functions = {key.upper().replace("_", " "): value
               for key, value in controls.items() if key != "switches"}
  memory.set_controls(functions)
  set_functions = memory.controls()
  switches = controls.get("switches", [])
  if len(switches) > gx100.ASSIGN_COUNT:
    raise ValueError(f"at most {gx100.ASSIGN_COUNT} switches")
  kinds = [effect["type"] for effect in effects]
  for number, switch in enumerate(switches, 1):
    if switch["toggle"] not in kinds:
      raise ValueError(f"switch {switch['source']}: no {switch['toggle']} in the chain")
    code = gx100.option_index(gx100.ASSIGN_SOURCES, switch["source"], "switch source")
    source = gx100.ASSIGN_SOURCES[code]
    if source in functions and set_functions[source] != "OFF":
      raise ValueError(f"{source} is a switch source, its function must be OFF")
    memory.set_toggle_assign(number, kinds.index(switch["toggle"]), source,
                             switch.get("mode", "TOGGLE"))
  for pedal in ("EXP1", "EXP2"):
    foot_volume = pedal in functions and set_functions[pedal].startswith(("FV", "FOOT VOL"))
    if foot_volume and "FOOT VOLUME" not in kinds:
      raise ValueError(f"{pedal} {set_functions[pedal]} needs a FOOT VOLUME in the chain")


def build_presets(request, memories, bank_map=None, rig_rules=None, protected=None, base=None):
  """Build the memories described by a presets file.

  :param request: parsed presets file (format in ``docs/building.md``).
  :param memories: raw memories of the backup (template and defaults).
  :param bank_map: ``{slot: name}``, default the bank map of the newest library (``knowledge.library``).
  :param rig_rules: required parameters, default those of the newest library's rig.
  :param protected: memories never written, default the newest library's ``Protected memories``.
  :param base: folder the ``source`` paths are relative to, default the newest library.
  :returns: ``{slot: raw memory}``.
  :raises SystemExit: on a protected, invalid or duplicate slot, a name that
    differs from the bank map, a missing source file, an unverified effect
    not allowed, a rig rule broken, or an invalid preset or controls.
  """
  bank_map = knowledge.load_bank_map() if bank_map is None else bank_map
  protected = knowledge.protected_slots() if protected is None else protected
  rig_rules = knowledge.load_rig_rules() if rig_rules is None else rig_rules
  base = base or knowledge.library()
  template = _memory(memories, request["template_memory"])
  library = gx100.TypeLibrary(memories)
  protected = {*protected, *request.get("protected_slots", [])}
  allowed = set(request.get("allow_unverified", []))
  built = {}
  for preset in request["presets"]:
    slot = preset["slot"]
    if slot in protected:
      raise SystemExit(f"slot {slot} is protected")
    if not 1 <= slot <= gx100.MAX_MEMORIES or slot in built:
      raise SystemExit(f"invalid or duplicate slot {slot}")
    expected = bank_map.get(slot)
    if preset["name"] != expected:
      raise SystemExit(f"slot {slot}: name {preset['name']!r} differs from the bank map "
                       f"({knowledge.slot_label(slot)} {expected!r})")
    source = preset.get("source")
    if source is None:
      print(f"WARNING slot {slot}: no source (tone file section the preset follows)")
    elif not (base / source.partition("#")[0]).is_file():
      raise SystemExit(f"slot {slot}: source {source} does not exist")
    effects = _check_effects(slot, preset["effects"], allowed, rig_rules)
    try:
      memory = gx100.build_memory(
        template, library, preset["name"], effects,
        memory_level=preset.get("memory_level"), bpm=preset.get("bpm"))
      if request.get("clear_assigns", True):
        memory.disable_assigns()
      if "controls" in preset:
        _apply_controls(memory, preset["controls"], effects)
    except ValueError as error:
      raise SystemExit(f"slot {slot}: {error}")
    built[slot] = memory.raw
  return built


def _library(path):
  """Return the library folder holding a presets file or folder.

  :raises SystemExit: if it is not in a library folder.
  """
  try:
    folder = knowledge.library(path)
    knowledge.rig_folder(folder)
  except ValueError as error:
    raise SystemExit(str(error))
  return folder


def load_requests(path):
  """Return the requests of a presets file, or of every ``*.json`` of a folder, sorted.

  :raises SystemExit: if the folder has no JSON file.
  """
  path = pathlib.Path(path)
  files = sorted(path.glob("*.json")) if path.is_dir() else [path]
  if not files:
    raise SystemExit(f"no presets file in {path}")
  return [json.loads(f.read_text(encoding="utf-8")) for f in files]


def cmd_build(backup_path, presets_path, out_path, mode):
  """Build presets into a liveset and write it if it validates.

  :param presets_path: a presets file, or a folder whose JSON files are built together.
  :param mode: ``full`` writes the backup with the built slots replaced,
    ``only_new`` writes the built memories only, in slot order.
  :returns: 1 if validation fails (nothing is written), else 0.
  :raises SystemExit: if two requests build the same slot, or the presets are not in a library
    folder (its ``bank-map.md`` names the slots and the rig).
  """
  folder = _library(presets_path)
  bank_map = knowledge.load_bank_map(folder / knowledge.BANK_MAP_NAME)
  protected = knowledge.protected_slots(folder)
  rig_rules = knowledge.load_rig_rules(knowledge.rig_folder(folder))
  backup = gx100.load_tsl(backup_path)
  memories = backup["data"][0]
  built = {}
  for request in load_requests(presets_path):
    for slot, raw in build_presets(request, memories, bank_map, rig_rules, protected, folder).items():
      if slot in built:
        raise SystemExit(f"slot {slot} is built by two presets files")
      built[slot] = raw
  if mode == "full":
    out = [built.get(number, raw) for number, raw in enumerate(memories, 1)]
  else:
    out = [built[slot] for slot in sorted(built)]
  liveset = gx100.new_liveset(pathlib.Path(out_path).stem[:LIVESET_NAME_LENGTH], out, backup)
  errors, warnings = validate_tsl.validate_liveset(liveset)
  for line in warnings[:MAX_PRINTED_WARNINGS]:
    print("WARNING", line)
  if errors:
    for line in errors[:MAX_PRINTED_ERRORS]:
      print("ERROR", line)
    return 1
  gx100.save_tsl(liveset, out_path)
  print(f"wrote {out_path}: {len(out)} memories, {len(built)} built")
  return 0


# ------------------------------------------------------------------- release
def release_paths(library, out_root=OUT_DIR):
  """Return the folder, liveset and sheet of a library release, all named after the library folder.

  :param library: a library folder of ``presets/`` named ``<date>-<name>``.
  :raises SystemExit: if the folder name does not start with an ISO date.
  """
  stem = pathlib.Path(library).resolve().name
  if not LIBRARY_NAME.fullmatch(stem):
    raise SystemExit(f"library folder {stem!r} must be named <YYYY-MM-DD>-<name>")
  folder = pathlib.Path(out_root) / stem
  return folder, folder / f"{stem}.tsl", folder / f"{stem}.md"


def _commit(library):
  """Return the short commit of HEAD, marked when the library has uncommitted changes."""
  def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
  commit = git("rev-parse", "--short", "HEAD") or "unknown"
  return commit + (" + uncommitted changes" if git("status", "--porcelain", "--", str(library)) else "")


def cmd_release(backup_path, library):
  """Build a whole library folder into a liveset and write its sheet next to it.

  :param library: a folder of presets files in ``presets/``, named ``<date>-<name>``.
  :returns: the exit status of the build.
  """
  folder, tsl_path, md_path = release_paths(library)
  folder.mkdir(parents=True, exist_ok=True)
  status = cmd_build(backup_path, library, tsl_path, "full")
  if status == 0:
    built = (f"Built {datetime.date.today().isoformat()} from `presets/{folder.name}/` at commit "
             f"{_commit(library)}.")
    requests = load_requests(library)
    md_path.write_text(preset_sheet.render(requests, folder.resolve(), folder.name, built,
                                           knowledge.library(library)),
                       encoding="utf-8")
    print(f"wrote {md_path}")
  return status


# ------------------------------------------------------------------- context
def cmd_context(slot_text, library_path=None):
  """Print what a preset build of one slot needs (``knowledge.context``).

  :param library_path: library folder whose bank map names the slot, default the newest.
  """
  try:
    slot = knowledge.parse_slot(slot_text)
  except ValueError as error:
    raise SystemExit(str(error))
  try:
    if slot in knowledge.protected_slots(knowledge.library(library_path)):
      print(f"slot {slot} is a protected memory of this library: never build it")
    print(knowledge.context(slot, library_path), end="")
  except ValueError as error:
    raise SystemExit(str(error))
  return 0


# --------------------------------------------------------------------- sheet
def cmd_sheet(presets_path, out_path, title=None):
  """Write the preset sheet (matrix, explanations, rig and live use) of a presets file or folder.

  :param title: sheet title, default the request's own (single file) or a library title.
  """
  requests = load_requests(presets_path)
  target = pathlib.Path(out_path)
  target.write_text(preset_sheet.render(requests, target.resolve().parent, title,
                                        library=_library(presets_path)), encoding="utf-8")
  print(f"wrote {target}")
  return 0


# -------------------------------------------------------------------- readable
def readable_path(source):
  """Return the default readable copy of a liveset: ``out/readable/<name>.readable.tsl``."""
  name = source.name
  stem = name[:-len(READABLE_SUFFIX)] if name.endswith(READABLE_SUFFIX) else source.stem
  return READABLE_DIR / f"{stem}{READABLE_SUFFIX}"


def write_readable(source, target):
  """Write the indented copy of ``source`` to ``target``.

  :raises SystemExit: if the copy would not parse back to the same data.
  """
  liveset = gx100.load_tsl(source)
  text = gx100.format_tsl(liveset)
  if json.loads(text) != liveset:
    raise SystemExit(f"formatted text of {source} does not match its data")
  target.parent.mkdir(parents=True, exist_ok=True)
  target.write_text(text, encoding="utf-8")
  print(f"wrote {target}")


def cmd_readable(in_path, out_path=None, open_editor=False):
  """Write a readable copy of a liveset and optionally open it in VS Code.

  :param out_path: default :func:`readable_path`.
  :param open_editor: open the copy with the ``code`` command.
  """
  source = pathlib.Path(in_path)
  target = pathlib.Path(out_path) if out_path else readable_path(source)
  if target.resolve() != source.resolve():
    write_readable(source, target)
  elif source.name.endswith(READABLE_SUFFIX):
    print(f"{source} is already a readable copy")
  else:
    raise SystemExit("refusing to overwrite the input file")
  if open_editor:
    subprocess.run(["code", "-r", str(target)], check=False)
  return 0


def cmd_readable_all():
  """Refresh the readable copies that are missing or older than their liveset."""
  for folder in READABLE_SOURCES:
    for source in sorted((ROOT / folder).rglob("*.tsl")):
      if source.name.endswith(READABLE_SUFFIX) or READABLE_DIR in source.parents:
        continue
      target = readable_path(source)
      if not target.exists() or target.stat().st_mtime < source.stat().st_mtime:
        write_readable(source, target)
  return 0


# ---------------------------------------------------------------------- main
def parse_args(argv):
  """Parse the command line (without the program name)."""
  parser = argparse.ArgumentParser(
    prog="gx100_cli.py", description=__doc__,
    formatter_class=argparse.RawDescriptionHelpFormatter)
  commands = parser.add_subparsers(dest="command", required=True)
  describe = commands.add_parser("describe", help="list or show memories")
  describe.add_argument("backup", metavar="BACKUP.tsl")
  describe.add_argument("numbers", nargs="*", type=int, metavar="MEMORY_NUMBER")
  build = commands.add_parser("build", help="build presets into a liveset")
  build.add_argument("backup", metavar="BACKUP.tsl")
  build.add_argument("presets", metavar="PRESETS", help="a file, or a folder of them")
  build.add_argument("out", metavar="OUT.tsl")
  build.add_argument("--mode", choices=("full", "only_new"), default="full")
  release = commands.add_parser("release", help="build a library folder into a dated liveset")
  release.add_argument("backup", metavar="BACKUP.tsl")
  release.add_argument("library", metavar="DATE-NAME",
                       help="a library folder of presets/")
  context = commands.add_parser("context", help="print the knowledge for one slot")
  context.add_argument("slot", metavar="SLOT", help="memory number or label, e.g. 86 or U22-2")
  context.add_argument("--library", help="library folder of presets/, default the newest")
  sheet = commands.add_parser("sheet", help="write the preset sheet of a presets file")
  sheet.add_argument("presets", metavar="PRESETS", help="a file, or a folder of them")
  sheet.add_argument("out", metavar="OUT.md")
  sheet.add_argument("--title", help="sheet title")
  readable = commands.add_parser("readable", help="write a readable copy")
  readable.add_argument("input", metavar="IN.tsl")
  readable.add_argument("output", nargs="?", metavar="OUT.tsl")
  readable.add_argument("--open", action="store_true", help="open the copy in VS Code")
  commands.add_parser("readable-all", help="refresh readable copies")
  return parser.parse_args(argv)


def main(argv):
  """Run one command and return its exit status."""
  args = parse_args(argv)
  if args.command == "describe":
    return cmd_describe(args.backup, args.numbers)
  if args.command == "build":
    return cmd_build(args.backup, args.presets, args.out, args.mode)
  if args.command == "release":
    return cmd_release(args.backup, args.library)
  if args.command == "context":
    return cmd_context(args.slot, args.library)
  if args.command == "sheet":
    return cmd_sheet(args.presets, args.out, args.title)
  if args.command == "readable":
    return cmd_readable(args.input, args.output, args.open)
  return cmd_readable_all()


if __name__ == "__main__":
  sys.exit(main(sys.argv[1:]))
