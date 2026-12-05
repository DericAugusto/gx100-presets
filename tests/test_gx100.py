"""Unit tests for the GX-100 tools.

Run from the repository root: ``python -m unittest discover tests``
"""
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import gx100  # noqa: E402
import validate_tsl  # noqa: E402

HARDWARE = ROOT / "tests" / "hardware"
CLAUDE_TEST = HARDWARE / "claude_test.tsl"


class EncodingTest(unittest.TestCase):
  """Parameter and nibble encoding."""

  def test_param_round_trip(self):
    """Signed values survive encode then decode."""
    for value in (-32768, -50, -1, 0, 1, 120, 2010, 32767):
      self.assertEqual(gx100.decode_param(gx100.encode_param(value)), value)

  def test_param_out_of_range(self):
    """Values outside the 16-bit stored range are rejected."""
    with self.assertRaises(ValueError):
      gx100.encode_param(32768)

  def test_nibbles_msb_first(self):
    """Nibbles are stored most significant first."""
    self.assertEqual(gx100.encode_nibbles(0x1234), [1, 2, 3, 4])


class SpecTest(unittest.TestCase):
  """Consistency of the files in ``spec/``."""

  def test_effect_ids_match_fx_types(self):
    """Every effect id in effects.json matches fx_types.json."""
    for name, entry in gx100.EFFECTS.items():
      self.assertEqual(gx100.FX_TYPES[entry["type_id"]], name)

  def test_slot_count(self):
    """No effect declares more than 44 slots."""
    for name, entry in gx100.EFFECTS.items():
      self.assertLessEqual(len(entry["slots"]), gx100.FX_SLOT_COUNT, name)

  def test_bank_map(self):
    """The bank map in docs/presets.md has 50 ordered banks of 4 valid, unique names."""
    banks = []
    for line in (ROOT / "docs" / "presets.md").read_text(encoding="utf-8").splitlines():
      match = re.match(r"\| U(\d\d) \|(.*)\|\s*$", line)
      if match:
        banks.append((int(match.group(1)), match.group(2).split("|")))
    self.assertEqual([number for number, _ in banks], list(range(1, 51)))
    names = []
    for number, cells in banks:
      self.assertEqual(len(cells), 4, f"U{number:02d}")
      names += [cell[1:-1] for cell in cells]  # drop the table padding spaces
    self.assertEqual(len(set(names)), 200)
    for name in names:
      self.assertTrue(name.strip(), "empty name")
      self.assertLessEqual(len(name), gx100.NAME_LENGTH, name)
      self.assertTrue(name.isascii(), name)
    self.assertEqual(names[199], " RUmine?")


@unittest.skipUnless(CLAUDE_TEST.exists(), "hardware test file missing")
class BuildTest(unittest.TestCase):
  """Building a memory from a real liveset."""

  def setUp(self):
    self.liveset = gx100.load_tsl(CLAUDE_TEST)
    self.memories = self.liveset["data"][0]
    self.library = gx100.TypeLibrary(self.memories)

  def test_hardware_files_validate(self):
    """The hardware test files are valid livesets."""
    for path in HARDWARE.glob("*.tsl"):
      errors, _ = validate_tsl.validate_liveset(gx100.load_tsl(path))
      self.assertEqual(errors, [], path.name)

  def test_build_and_describe(self):
    """A built memory validates and describes back to the requested values."""
    effects = [
      {"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
      {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}},
      {"type": "REVERB", "params": {"TYPE": "HALL M", "TIME": 25}},
    ]
    memory = gx100.build_memory(self.memories[0], self.library, "CNUMB VERSE", effects)
    errors, _ = validate_tsl.validate_memory(memory.raw, "built")
    self.assertEqual(errors, [])
    self.assertEqual(memory.name, "CNUMB VERSE")
    chain = [memory.fx_item(i) for i in memory.chain()]
    self.assertEqual([item["type"] for item in chain],
                     ["COMPRESSOR", "AIRD PREAMP", "REVERB"])
    preamp_slots = gx100.EFFECTS["AIRD PREAMP"]["slots"]
    self.assertEqual(chain[1]["slots"][preamp_slots.index("GAIN")], 40)
    self.assertEqual(gx100.label_for("AIRD PREAMP", "TYPE",
                                     chain[1]["slots"][preamp_slots.index("TYPE")]),
                     "DIAMOND AMP")

  def test_name_too_long(self):
    """Names longer than 16 characters are rejected."""
    with self.assertRaises(ValueError):
      gx100.build_memory(self.memories[0], self.library, "COMFORTABLY NUMB!", [])

  def test_unknown_param(self):
    """Unknown parameter names are rejected."""
    with self.assertRaises(ValueError):
      gx100.build_memory(self.memories[0], self.library, "X",
                         [{"type": "REVERB", "params": {"NOPE": 1}}])


if __name__ == "__main__":
  unittest.main()
