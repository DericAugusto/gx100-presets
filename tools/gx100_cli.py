"""Command line tool: describe memories and build presets into a .tsl file.

Usage:
  python tools/gx100_cli.py describe BACKUP.tsl [MEMORY_NUMBER ...]
  python tools/gx100_cli.py build BACKUP.tsl PRESETS.json OUT.tsl [--mode full|only_new]
  python tools/gx100_cli.py pretty IN.tsl [OUT.tsl] [--open]  (default OUT: out/<name>.pretty.tsl)
  python tools/gx100_cli.py pretty-all  (readable copies of every .tsl in backups/, tests/hardware/, out/)

``PRESETS.json`` format (see docs/building.md)::

  {
    "template_memory": 200,
    "protected_slots": [200],
    "clear_assigns": true,
    "presets": [
      {"slot": 31, "name": "CNUMB VERSE",
       "effects": [{"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
                   {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}}]}
    ]
  }
"""
import json
import pathlib
import subprocess
import sys

import gx100
import validate_tsl

ASSIGN_COUNT = 20
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "out"
PRETTY_SUFFIX = ".pretty.tsl"
PRETTY_SOURCES = ("backups", "tests/hardware", "out")


def cmd_describe(path, numbers):
  """Print readable descriptions of the requested memories (default: all names)."""
  memories = gx100.load_tsl(path)["data"][0]
  if not numbers:
    for number, raw in enumerate(memories, 1):
      print(f"{number:3d}  {gx100.Memory(raw).name}")
    return 0
  for number in numbers:
    print(json.dumps(gx100.Memory(memories[number - 1]).describe(), indent=2))
  return 0


def cmd_build(backup_path, presets_path, out_path, mode):
  """Build presets from a JSON description and write a validated liveset."""
  backup = gx100.load_tsl(backup_path)
  memories = backup["data"][0]
  spec = json.loads(open(presets_path, encoding="utf-8").read())
  library = gx100.TypeLibrary(memories)
  template = memories[spec["template_memory"] - 1]
  protected = set(spec.get("protected_slots", []))
  built = {}
  for preset in spec["presets"]:
    slot = preset["slot"]
    if slot in protected:
      raise SystemExit(f"slot {slot} is protected")
    if not 1 <= slot <= gx100.MAX_MEMORIES or slot in built:
      raise SystemExit(f"invalid or duplicate slot {slot}")
    for effect in preset["effects"]:
      spec_entry = gx100.EFFECTS.get(effect["type"], {})
      if not spec_entry.get("slot_order_verified", False):
        print(f"WARNING slot {slot}: {effect['type']} slot order is not verified")
    memory = gx100.build_memory(
      template, library, preset["name"], preset["effects"],
      memory_level=preset.get("memory_level"), bpm=preset.get("bpm"))
    if spec.get("clear_assigns", True):
      for i in range(1, ASSIGN_COUNT + 1):
        block = memory.block(f"assign({i})")
        block[0] = 0
        memory.set_block(f"assign({i})", block)
    built[slot] = memory.raw
  if mode == "full":
    out = [built.get(i, raw) for i, raw in enumerate(memories, 1)]
    name = f"{backup['name']}_with_new_presets"[:60]
  else:
    out = [built[slot] for slot in sorted(built)]
    name = "new_presets"
  liveset = gx100.new_liveset(name, out, backup)
  errors, warnings = validate_tsl.validate_liveset(liveset)
  for line in warnings[:10]:
    print("WARNING", line)
  if errors:
    for line in errors[:30]:
      print("ERROR", line)
    return 1
  gx100.save_tsl(liveset, out_path)
  print(f"wrote {out_path}: {len(out)} memories, slots {sorted(built)}")
  return 0


def cmd_pretty(in_path, out_path=None, open_editor=False):
  """Write an indented copy of a liveset for reading in an editor.

  :param in_path: liveset to read; it is never modified.
  :param out_path: copy to write, default ``out/<name>.pretty.tsl``.
  :param open_editor: open the copy in VS Code with the ``code`` command.
  """
  source = pathlib.Path(in_path)
  target = pathlib.Path(out_path) if out_path else pretty_path(source)
  if target.resolve() == source.resolve():
    if not source.name.endswith(PRETTY_SUFFIX):
      raise SystemExit("refusing to overwrite the input file")
    print(f"{source} is already a readable copy")
  else:
    _write_pretty(source, target)
  if open_editor:
    subprocess.run(["code", "-r", str(target)], check=False)
  return 0


def _write_pretty(source, target):
  """Format ``source`` into ``target`` after checking the data is unchanged."""
  liveset = gx100.load_tsl(source)
  text = gx100.format_tsl(liveset)
  if json.loads(text) != liveset:
    raise SystemExit("formatted text does not match the input data")
  target.parent.mkdir(exist_ok=True)
  target.write_text(text, encoding="utf-8")
  print(f"wrote {target}")


def pretty_path(source):
  """Return the default readable copy path in ``out/`` for a liveset."""
  stem = source.name[:-len(PRETTY_SUFFIX)] if source.name.endswith(PRETTY_SUFFIX) else source.stem
  return OUT_DIR / f"{stem}{PRETTY_SUFFIX}"


def cmd_pretty_all():
  """Refresh readable copies of every liveset whose copy is missing or older."""
  for folder in PRETTY_SOURCES:
    for source in sorted((ROOT / folder).glob("*.tsl")):
      if source.name.endswith(PRETTY_SUFFIX):
        continue
      target = pretty_path(source)
      if target.exists() and target.stat().st_mtime >= source.stat().st_mtime:
        continue
      _write_pretty(source, target)
  return 0


def main(argv):
  if len(argv) >= 3 and argv[1] == "describe":
    return cmd_describe(argv[2], [int(n) for n in argv[3:]])
  if len(argv) >= 5 and argv[1] == "build":
    mode = argv[argv.index("--mode") + 1] if "--mode" in argv else "full"
    return cmd_build(argv[2], argv[3], argv[4], mode)
  if len(argv) == 2 and argv[1] == "pretty-all":
    return cmd_pretty_all()
  if len(argv) >= 3 and argv[1] == "pretty":
    paths = [a for a in argv[2:] if a != "--open"]
    if len(paths) in (1, 2):
      return cmd_pretty(*paths, open_editor="--open" in argv)
  print(__doc__)
  return 2


if __name__ == "__main__":
  sys.exit(main(sys.argv))
