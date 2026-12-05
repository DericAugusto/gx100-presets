"""Validate a GX-100 .tsl file before importing it into BOSS TONE STUDIO.

Usage: ``python tools/validate_tsl.py file.tsl``

Exit status is 0 when no error is found. Warnings do not fail the check.
"""
import collections
import sys

import gx100

EXPECTED_BLOCKS = (
  ["common", "led"] + [f"assign({i})" for i in range(1, 21)] + ["efct"]
  + [f"fxItem({i})" for i in range(1, 21)]
)
BLOCK_SIZES = {"common": 129, "led": 28, "efct": gx100.EFCT_SIZE}
BLOCK_SIZES.update({f"assign({i})": 45 for i in range(1, 21)})
BLOCK_SIZES.update({f"fxItem({i})": gx100.FX_BLOCK_SIZE for i in range(1, 21)})
MAX_SAME_TYPE = 9
MAX_AIRD_PREAMPS = 2


def validate_memory(raw, label):
  """Return ``(errors, warnings)`` for one raw memory."""
  errors, warnings = [], []
  param_set = raw.get("paramSet", {})
  expected_keys = {gx100.BLOCK_PREFIX + name for name in EXPECTED_BLOCKS}
  if set(param_set) != expected_keys:
    missing = sorted(expected_keys - set(param_set))
    extra = sorted(set(param_set) - expected_keys)
    errors.append(f"{label}: block mismatch, missing={missing[:3]} extra={extra[:3]}")
    return errors, warnings
  for name in EXPECTED_BLOCKS:
    values = param_set[gx100.BLOCK_PREFIX + name]
    if len(values) != BLOCK_SIZES[name]:
      errors.append(f"{label}: block {name} has {len(values)} bytes, expected {BLOCK_SIZES[name]}")
    try:
      ints = [int(v, 16) for v in values]
    except ValueError:
      errors.append(f"{label}: block {name} holds a non hex value")
      continue
    if any(not 0 <= v <= 0x7F for v in ints):
      errors.append(f"{label}: block {name} holds a byte above 0x7F")
  if errors:
    return errors, warnings
  memory = gx100.Memory(raw)
  chain = memory.chain()
  if not chain:
    errors.append(f"{label}: empty effect chain")
  if len(chain) > 15:
    warnings.append(f"{label}: chain has {len(chain)} items (a parallel section can exceed 15)")
  kinds = collections.Counter()
  for index in chain:
    item = memory.fx_item(index)
    kinds[item["type"]] += 1
    spec = gx100.EFFECTS.get(item["type"])
    if item["type_id"] not in gx100.FX_TYPES:
      errors.append(f"{label}: item {index + 1} has unknown type id {item['type_id']}")
      continue
    if spec is None:
      warnings.append(f"{label}: item {index + 1} ({item['type']}) is not in spec/effects.json")
      continue
    for slot_name, value in zip(spec["slots"], item["slots"]):
      bounds = spec["ranges"].get(slot_name)
      if bounds and not bounds[0] <= value <= bounds[1]:
        errors.append(
          f"{label}: {item['type']}.{slot_name}={value} outside {bounds[0]}..{bounds[1]}")
  if kinds["AIRD PREAMP"] > MAX_AIRD_PREAMPS:
    errors.append(f"{label}: more than {MAX_AIRD_PREAMPS} AIRD PREAMP")
  for kind, count in kinds.items():
    if count > MAX_SAME_TYPE:
      errors.append(f"{label}: {count} x {kind} exceeds the limit of {MAX_SAME_TYPE}")
  if not memory.name.strip():
    warnings.append(f"{label}: empty name")
  return errors, warnings


def validate_liveset(liveset):
  """Return ``(errors, warnings)`` for a parsed liveset."""
  errors, warnings = [], []
  for key in ("name", "formatRev", "device", "data"):
    if key not in liveset:
      errors.append(f"missing top level key {key!r}")
  if errors:
    return errors, warnings
  if liveset["device"] != "GX-100":
    errors.append(f"device is {liveset['device']!r}, expected 'GX-100'")
  memories = liveset["data"][0] if liveset["data"] else []
  if not 1 <= len(memories) <= gx100.MAX_MEMORIES:
    errors.append(f"{len(memories)} memories, expected 1 to {gx100.MAX_MEMORIES}")
  for number, raw in enumerate(memories, 1):
    mem_errors, mem_warnings = validate_memory(raw, f"memory {number}")
    errors += mem_errors
    warnings += mem_warnings
  return errors, warnings


def main(argv):
  if len(argv) != 2:
    print(__doc__)
    return 2
  errors, warnings = validate_liveset(gx100.load_tsl(argv[1]))
  for line in warnings[:20]:
    print("WARNING", line)
  for line in errors[:50]:
    print("ERROR", line)
  print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
  return 1 if errors else 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
