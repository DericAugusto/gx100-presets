"""Describe memories, build presets and write readable copies of .tsl files.

Usage (from the repository root)::

  python tools/gx100_cli.py describe BACKUP.tsl [MEMORY_NUMBER ...]
  python tools/gx100_cli.py build BACKUP.tsl PRESETS.json OUT.tsl [--mode full|only_new]
  python tools/gx100_cli.py context SLOT
  python tools/gx100_cli.py sheet PRESETS.json OUT.md
  python tools/gx100_cli.py pretty IN.tsl [OUT.tsl] [--open]
  python tools/gx100_cli.py pretty-all

``describe`` lists memory names, or prints the given memories (1-200) as JSON.
``build`` writes the presets of PRESETS.json (format in ``docs/building.md``)
into a validated liveset; slot 200 is always protected, names must match the
bank map, effects must be verified (or listed in ``allow_unverified``) and the
rig rules of ``knowledge/rig.json`` are applied. ``context`` prints the tone
research, rig rules, calibration and effect parameters for one slot. ``sheet``
writes the preset sheet (matrix, explanations, rig and live use) of a
PRESETS.json. ``pretty`` writes an
indented copy (default ``out/<name>.pretty.tsl``); ``pretty-all`` refreshes the
copies of every .tsl in ``backups/``, ``tests/hardware/`` and ``out/``. Input
files are never modified.
"""
import argparse
import json
import pathlib
import subprocess
import sys

import gx100
import knowledge
import preset_sheet
import validate_tsl

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "out"
PRETTY_SUFFIX = ".pretty.tsl"
PRETTY_SOURCES = ("backups", "tests/hardware", "out")
PROTECTED_SLOT = 200  # the user's own memory (" RUmine?")
MAX_PRINTED_WARNINGS = 10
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
        raise SystemExit(f"slot {slot}: {kind} {name} must be {value} (knowledge/rig.json)")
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


def build_presets(request, memories, bank_map=None, rig_rules=None):
  """Build the memories described by a PRESETS.json request.

  :param request: parsed PRESETS.json (format in ``docs/building.md``).
  :param memories: raw memories of the backup (template and defaults).
  :param bank_map: ``{slot: name}``, default the bank map of ``docs/presets.md``.
  :param rig_rules: required parameters, default ``knowledge/rig.json``.
  :returns: ``{slot: raw memory}``.
  :raises SystemExit: on a protected, invalid or duplicate slot, a name that
    differs from the bank map, a missing source file, an unverified effect
    not allowed, a rig rule broken, or an invalid preset or controls.
  """
  bank_map = knowledge.load_bank_map() if bank_map is None else bank_map
  rig_rules = knowledge.load_rig_rules() if rig_rules is None else rig_rules
  template = _memory(memories, request["template_memory"])
  library = gx100.TypeLibrary(memories)
  protected = {PROTECTED_SLOT, *request.get("protected_slots", [])}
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
    elif not (ROOT / source.partition("#")[0]).is_file():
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


def load_requests(path):
  """Return the PRESETS.json requests of a file, or of every ``*.json`` of a folder, sorted.

  :raises SystemExit: if the folder has no JSON file.
  """
  path = pathlib.Path(path)
  files = sorted(path.glob("*.json")) if path.is_dir() else [path]
  if not files:
    raise SystemExit(f"no PRESETS.json in {path}")
  return [json.loads(f.read_text(encoding="utf-8")) for f in files]


def cmd_build(backup_path, presets_path, out_path, mode):
  """Build presets into a liveset and write it if it validates.

  :param presets_path: a PRESETS.json, or a folder whose JSON files are built together.
  :param mode: ``full`` writes the backup with the built slots replaced,
    ``only_new`` writes the built memories only, in slot order.
  :returns: 1 if validation fails (nothing is written), else 0.
  :raises SystemExit: if two requests build the same slot.
  """
  backup = gx100.load_tsl(backup_path)
  memories = backup["data"][0]
  built = {}
  for request in load_requests(presets_path):
    for slot, raw in build_presets(request, memories).items():
      if slot in built:
        raise SystemExit(f"slot {slot} is built by two PRESETS files")
      built[slot] = raw
  if mode == "full":
    out = [built.get(number, raw) for number, raw in enumerate(memories, 1)]
    name = f"{backup['name']}_with_new_presets"[:60]
  else:
    out = [built[slot] for slot in sorted(built)]
    name = "new_presets"
  liveset = gx100.new_liveset(name, out, backup)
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


# ------------------------------------------------------------------- context
def cmd_context(slot_text):
  """Print what a preset build of one slot needs (``knowledge.context``)."""
  try:
    slot = knowledge.parse_slot(slot_text)
  except ValueError as error:
    raise SystemExit(str(error))
  if slot == PROTECTED_SLOT:
    print(f"slot {slot} is the user's protected memory: never build it")
  print(knowledge.context(slot), end="")
  return 0


# --------------------------------------------------------------------- sheet
def cmd_sheet(presets_path, out_path, title=None):
  """Write the preset sheet (matrix, explanations, rig and live use) of a PRESETS.json or folder.

  :param title: sheet title, default the request's own (single file) or a library title.
  """
  requests = load_requests(presets_path)
  target = pathlib.Path(out_path)
  target.write_text(preset_sheet.render(requests, target.resolve().parent, title), encoding="utf-8")
  print(f"wrote {target}")
  return 0


# -------------------------------------------------------------------- pretty
def pretty_path(source):
  """Return the default readable copy of a liveset: ``out/<name>.pretty.tsl``."""
  name = source.name
  stem = name[:-len(PRETTY_SUFFIX)] if name.endswith(PRETTY_SUFFIX) else source.stem
  return OUT_DIR / f"{stem}{PRETTY_SUFFIX}"


def write_pretty(source, target):
  """Write the indented copy of ``source`` to ``target``.

  :raises SystemExit: if the copy would not parse back to the same data.
  """
  liveset = gx100.load_tsl(source)
  text = gx100.format_tsl(liveset)
  if json.loads(text) != liveset:
    raise SystemExit(f"formatted text of {source} does not match its data")
  target.parent.mkdir(exist_ok=True)
  target.write_text(text, encoding="utf-8")
  print(f"wrote {target}")


def cmd_pretty(in_path, out_path=None, open_editor=False):
  """Write a readable copy of a liveset and optionally open it in VS Code.

  :param out_path: default :func:`pretty_path`.
  :param open_editor: open the copy with the ``code`` command.
  """
  source = pathlib.Path(in_path)
  target = pathlib.Path(out_path) if out_path else pretty_path(source)
  if target.resolve() != source.resolve():
    write_pretty(source, target)
  elif source.name.endswith(PRETTY_SUFFIX):
    print(f"{source} is already a readable copy")
  else:
    raise SystemExit("refusing to overwrite the input file")
  if open_editor:
    subprocess.run(["code", "-r", str(target)], check=False)
  return 0


def cmd_pretty_all():
  """Refresh the readable copies that are missing or older than their liveset."""
  for folder in PRETTY_SOURCES:
    for source in sorted((ROOT / folder).glob("*.tsl")):
      if source.name.endswith(PRETTY_SUFFIX):
        continue
      target = pretty_path(source)
      if not target.exists() or target.stat().st_mtime < source.stat().st_mtime:
        write_pretty(source, target)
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
  build.add_argument("presets", metavar="PRESETS.json", help="a file, or a folder of them")
  build.add_argument("out", metavar="OUT.tsl")
  build.add_argument("--mode", choices=("full", "only_new"), default="full")
  context = commands.add_parser("context", help="print the knowledge for one slot")
  context.add_argument("slot", metavar="SLOT", help="memory number or label, e.g. 86 or U22-2")
  sheet = commands.add_parser("sheet", help="write the preset sheet of a PRESETS.json")
  sheet.add_argument("presets", metavar="PRESETS.json", help="a file, or a folder of them")
  sheet.add_argument("out", metavar="OUT.md")
  sheet.add_argument("--title", help="sheet title")
  pretty = commands.add_parser("pretty", help="write a readable copy")
  pretty.add_argument("input", metavar="IN.tsl")
  pretty.add_argument("output", nargs="?", metavar="OUT.tsl")
  pretty.add_argument("--open", action="store_true", help="open the copy in VS Code")
  commands.add_parser("pretty-all", help="refresh readable copies")
  return parser.parse_args(argv)


def main(argv):
  """Run one command and return its exit status."""
  args = parse_args(argv)
  if args.command == "describe":
    return cmd_describe(args.backup, args.numbers)
  if args.command == "build":
    return cmd_build(args.backup, args.presets, args.out, args.mode)
  if args.command == "context":
    return cmd_context(args.slot)
  if args.command == "sheet":
    return cmd_sheet(args.presets, args.out, args.title)
  if args.command == "pretty":
    return cmd_pretty(args.input, args.output, args.open)
  return cmd_pretty_all()


if __name__ == "__main__":
  sys.exit(main(sys.argv[1:]))
