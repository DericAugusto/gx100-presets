"""Validate a GX-100 .tsl file before importing it into BOSS TONE STUDIO.

Checks the header, the blocks and bytes of every memory, the effect chain,
parameter ranges from ``spec/effects.json``, the pedal's effect count limits,
controller functions and the assigns that are on.
The build runs the same checks before writing.

Usage: ``python tools/validate_tsl.py FILE.tsl``

Exit status is 0 when no error is found. Warnings do not fail the check.
"""
import collections
import sys

import gx100

MAX_SAME_TYPE = 9
MAX_AIRD_PREAMPS = 2
MAX_PRINTED_WARNINGS = 20
MAX_PRINTED_ERRORS = 50


def _block_errors(param_set, label):
  """Return errors on missing, extra or malformed blocks."""
  expected = {gx100.BLOCK_PREFIX + name for name in gx100.BLOCK_SIZES}
  if set(param_set) != expected:
    missing = sorted(expected - set(param_set))
    extra = sorted(set(param_set) - expected)
    return [f"{label}: block mismatch, missing={missing[:3]} extra={extra[:3]}"]
  errors = []
  for name, size in gx100.BLOCK_SIZES.items():
    values = param_set[gx100.BLOCK_PREFIX + name]
    if len(values) != size:
      errors.append(f"{label}: block {name} has {len(values)} bytes, expected {size}")
    try:
      ints = [int(v, 16) for v in values]
    except ValueError:
      errors.append(f"{label}: block {name} holds a non hex value")
      continue
    if any(not 0 <= v <= 0x7F for v in ints):
      errors.append(f"{label}: block {name} holds a byte above 0x7F")
  return errors


def _range_errors(item, index, label):
  """Return errors on an unknown type id or slot values outside the spec ranges."""
  if item["type_id"] not in gx100.FX_TYPES:
    return [f"{label}: item {index + 1} has unknown type id {item['type_id']}"]
  ranges = gx100.EFFECTS[item["type"]]["ranges"]
  errors = []
  for slot_name, value in zip(gx100.EFFECTS[item["type"]]["slots"], item["slots"]):
    bounds = ranges.get(slot_name)
    if bounds and not bounds[0] <= value <= bounds[1]:
      errors.append(
        f"{label}: {item['type']}.{slot_name}={value} outside {bounds[0]}..{bounds[1]}")
  return errors


def _control_messages(memory, chain, label):
  """Return errors and warnings on controller functions and assigns that are on.

  Only ON/OFF targets have their MIN and MAX checked; other targets get a warning.
  """
  errors, warnings = [], []
  common = memory.block("common")
  for name, (byte, labels) in gx100.CONTROLLERS.items():
    if common[byte] >= len(labels):
      errors.append(f"{label}: {name} function {common[byte]} outside 0..{len(labels) - 1}")
  for assign in memory.assigns():
    where = f"{label}: assign {assign['assign']}"
    if assign["target"] < gx100.MASTER_TARGETS and assign["item"] not in chain:
      errors.append(f"{where} targets item {assign['item'] + 1}, not in the chain")
    if assign["target"] != gx100.TOGGLE_TARGET:
      warnings.append(f"{where}: target {assign['target']} not checked")
    elif not 0 <= assign["min"] <= 1 or not 0 <= assign["max"] <= 1:
      errors.append(f"{where}: ON/OFF MIN {assign['min']} MAX {assign['max']} outside 0..1")
    if assign["source"] > gx100.MAX_SOURCE:
      errors.append(f"{where}: source {assign['source']} outside 0..{gx100.MAX_SOURCE}")
    if assign["mode"] >= len(gx100.SWITCH_MODES):
      errors.append(f"{where}: mode {assign['mode']} outside 0..1")
  return errors, warnings


def validate_memory(raw, label):
  """Check one raw memory.

  :param label: prefix of every message, e.g. ``"memory 31"``.
  :returns: ``(errors, warnings)``, two lists of messages.
  """
  errors = _block_errors(raw.get("paramSet", {}), label)
  if errors:
    return errors, []
  warnings = []
  memory = gx100.Memory(raw)
  chain = memory.chain()
  if not chain:
    errors.append(f"{label}: empty effect chain")
  if len(chain) > gx100.MAX_CHAIN:
    warnings.append(f"{label}: chain has {len(chain)} items (a parallel section can exceed 15)")
  kinds = collections.Counter()
  for index in chain:
    item = memory.fx_item(index)
    kinds[item["type"]] += 1
    errors += _range_errors(item, index, label)
  control_errors, control_warnings = _control_messages(memory, chain, label)
  errors += control_errors
  warnings += control_warnings
  if kinds["AIRD PREAMP"] > MAX_AIRD_PREAMPS:
    errors.append(f"{label}: more than {MAX_AIRD_PREAMPS} AIRD PREAMP")
  for kind, count in kinds.items():
    if count > MAX_SAME_TYPE:
      errors.append(f"{label}: {count} x {kind} exceeds the limit of {MAX_SAME_TYPE}")
  if not memory.name:
    warnings.append(f"{label}: empty name")
  return errors, warnings


def validate_liveset(liveset):
  """Check a parsed liveset and all its memories.

  :returns: ``(errors, warnings)``, two lists of messages.
  """
  missing = [key for key in ("name", "formatRev", "device", "data") if key not in liveset]
  if missing:
    return [f"missing top level key {key!r}" for key in missing], []
  errors, warnings = [], []
  if liveset["device"] != "GX-100":
    errors.append(f"device is {liveset['device']!r}, expected 'GX-100'")
  memories = liveset["data"][0] if liveset["data"] else []
  if not 1 <= len(memories) <= gx100.MAX_MEMORIES:
    errors.append(f"{len(memories)} memories, expected 1 to {gx100.MAX_MEMORIES}")
  for number, raw in enumerate(memories, 1):
    memory_errors, memory_warnings = validate_memory(raw, f"memory {number}")
    errors += memory_errors
    warnings += memory_warnings
  return errors, warnings


def main(argv):
  """Validate the file named in ``argv[1]`` and return the exit status."""
  if len(argv) != 2:
    print(__doc__)
    return 2
  errors, warnings = validate_liveset(gx100.load_tsl(argv[1]))
  for line in warnings[:MAX_PRINTED_WARNINGS]:
    print("WARNING", line)
  for line in errors[:MAX_PRINTED_ERRORS]:
    print("ERROR", line)
  print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
  return 1 if errors else 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
