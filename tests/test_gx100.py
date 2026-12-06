"""Unit tests for the GX-100 tools.

Run from the repository root: ``python -m unittest discover tests``
"""
import copy
import pathlib
import re
import sys
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import gx100  # noqa: E402
import gx100_cli  # noqa: E402
import knowledge  # noqa: E402
import preset_sheet  # noqa: E402
import make_spec  # noqa: E402
import validate_tsl  # noqa: E402

HARDWARE = ROOT / "tests" / "hardware"
IMPORT_TEST = HARDWARE / "import_test.tsl"
BACKUP = ROOT / "backups" / "GX-100_backup.tsl"
SAMPLE_LIBRARY = ROOT / "tests" / "fixtures" / "presets" / "2026-01-01-sample"
SAMPLE_RIG = ROOT / "tests" / "fixtures" / "rigs" / "2026-01-01-sample"
FACTORY_MEMORIES = 100
SAMPLE_EFFECTS = [
  {"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
  {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}},
  {"type": "REVERB", "params": {"TYPE": "HALL M", "TIME": 25}},
]


def load_test_memories():
  """Return the raw memories of ``tests/hardware/import_test.tsl``."""
  return gx100.load_tsl(IMPORT_TEST)["data"][0]


def slot_value(item, effect, slot_name):
  """Return the stored value of a named parameter of a decoded fxItem."""
  return item["slots"][gx100.EFFECTS[effect]["slots"].index(slot_name)]


class EncodingTest(unittest.TestCase):
  """Parameter and nibble encoding."""

  def test_param_round_trip(self):
    """Signed values survive encode then decode."""
    for value in (-32768, -50, -1, 0, 1, 120, 2010, 32767):
      self.assertEqual(gx100.decode_param(gx100.encode_param(value)), value)

  def test_param_out_of_range(self):
    """Values outside the 16-bit stored range are rejected."""
    for value in (-32769, 32768):
      with self.assertRaises(ValueError):
        gx100.encode_param(value)

  def test_nibbles_msb_first(self):
    """Nibbles are stored most significant first."""
    self.assertEqual(gx100.encode_nibbles(0x1234), [1, 2, 3, 4])
    self.assertEqual(gx100.decode_nibbles([1, 2, 3, 4]), 0x1234)

  def test_labels(self):
    """Enum labels convert to stored indexes and back; numbers pass through."""
    raw = gx100.raw_for("AIRD PREAMP", "TYPE", "DIAMOND AMP")
    self.assertEqual(gx100.label_for("AIRD PREAMP", "TYPE", raw), "DIAMOND AMP")
    self.assertEqual(gx100.raw_for("AIRD PREAMP", "GAIN", 40), 40)
    with self.assertRaises(ValueError):
      gx100.raw_for("AIRD PREAMP", "TYPE", "NO SUCH AMP")


class SpecTest(unittest.TestCase):
  """Consistency of ``spec/`` with its generator and the docs."""

  def test_spec_is_up_to_date(self):
    """spec/effects.json matches the tables of tools/make_spec.py."""
    for name, entry in gx100.EFFECTS.items():
      expected, _ = make_spec.effect_entry(name, entry["type_id"])
      self.assertEqual(entry, expected, name)
    self.assertEqual(gx100.FX_TYPES, make_spec.FX_TYPES)

  def test_every_effect_type_has_an_entry(self):
    """All effect types have an entry with a matching id, a known status and at most 44 slots."""
    self.assertEqual(set(gx100.EFFECTS), set(gx100.FX_TYPES.values()))
    for name, entry in gx100.EFFECTS.items():
      self.assertEqual(gx100.FX_TYPES[entry["type_id"]], name)
      self.assertIn((entry["status"], entry["source"]), (
        ("verified", "hardware"), ("verified", "tone-studio"), ("documented", "roland")), name)
      self.assertLessEqual(len(entry["slots"]), gx100.FX_SLOT_COUNT, name)

  def test_tone_studio_facts(self):
    """Spot checks of facts taken from BOSS TONE STUDIO 2.0.3 and the pedal."""
    hardware = {name for name, entry in gx100.EFFECTS.items() if entry["source"] == "hardware"}
    self.assertEqual(hardware, {"COMPRESSOR", "X DISTORTION", "AIRD PREAMP", "NOISE SUPPRESSOR",
                                "PARAMETRIC EQ", "ANALOG DELAY", "REVERB"})
    ranges = {name: entry["ranges"] for name, entry in gx100.EFFECTS.items()}
    self.assertEqual(ranges["CHORUS"]["PRE-DELAY"], [0, 80])
    self.assertEqual(ranges["DELAY"]["TIME"], [1, 2018])
    self.assertEqual(ranges["FLANGER"]["STEP RATE"], [0, 119])
    self.assertEqual(ranges["ANALOG DELAY"]["DIRECT LEVEL"], [0, 100])
    self.assertEqual(gx100.ENUMS["OVERDRIVE.TYPE"][-1], "SD-1")
    self.assertEqual(gx100.ENUMS["AIRD PREAMP.MIC TYPE"][4], "FLAT")

  @unittest.skipUnless(BACKUP.exists(), "user backup not available")
  def test_factory_presets_fit_spec(self):
    """Every slot value of the factory presets is inside its spec range."""
    memories = gx100.load_tsl(BACKUP)["data"][0][:FACTORY_MEMORIES]
    for number, raw in enumerate(memories, 1):
      errors, _ = validate_tsl.validate_memory(raw, f"memory {number}")
      self.assertEqual(errors, [])

  def test_bank_maps(self):
    """Every library of presets/ names 200 slots with valid, unique names; its protected memories exist."""
    for folder in knowledge.libraries():
      with self.subTest(library=folder.name):
        names = knowledge.load_bank_map(folder / knowledge.BANK_MAP_NAME)
        self.assertEqual(sorted(names), list(range(1, gx100.MAX_MEMORIES + 1)))
        self.assertEqual(len(set(names.values())), gx100.MAX_MEMORIES)
        for name in names.values():
          self.assertTrue(name.strip(), "empty name")
          self.assertLessEqual(len(name), gx100.NAME_LENGTH, name)
          self.assertTrue(name.isascii(), name)
        self.assertLessEqual(knowledge.protected_slots(folder), set(names))


class KnowledgeTest(unittest.TestCase):
  """Slot labels, tone research coverage, rig rules and the context text."""

  def test_slot_labels(self):
    """Labels and memory numbers convert both ways."""
    self.assertEqual(knowledge.slot_label(31), "U08-3")
    self.assertEqual(knowledge.parse_slot("U08-3"), 31)
    self.assertEqual(knowledge.parse_slot("u50-4"), 200)
    self.assertEqual(knowledge.parse_slot("86"), 86)
    for text in ("0", "201", "U51-1"):
      with self.subTest(text=text), self.assertRaises(ValueError):
        knowledge.parse_slot(text)

  def test_library_folders(self):
    """The newest library is found, a file finds its library, a folder without a bank map is refused."""
    self.assertEqual(knowledge.library(), knowledge.libraries()[-1])
    self.assertEqual(knowledge.library(SAMPLE_LIBRARY / "u01-sample.json"), SAMPLE_LIBRARY)
    with self.assertRaises(ValueError):
      knowledge.library(ROOT / "docs")

  def test_library_settings(self):
    """A library declares its rig, tone research, slots without research and protected memories."""
    self.assertEqual(knowledge.rig_folder(SAMPLE_LIBRARY), SAMPLE_RIG)
    self.assertEqual([p.name for p in knowledge.research_files(SAMPLE_LIBRARY)], ["sample.md"])
    self.assertEqual(knowledge.unresearched_slots(SAMPLE_LIBRARY), {1, 4})
    self.assertEqual(knowledge.protected_slots(SAMPLE_LIBRARY), {4})

  def test_every_slot_has_tone_research(self):
    """In every library, each slot is cited by its tone research, except those it lists."""
    for folder in [SAMPLE_LIBRARY, *knowledge.libraries()]:
      with self.subTest(library=folder.name):
        names = knowledge.load_bank_map(folder / knowledge.BANK_MAP_NAME)
        missing = set(names) - set(knowledge.tone_sections(knowledge.research_files(folder)))
        self.assertEqual(missing, knowledge.unresearched_slots(folder))

  def test_every_library_names_a_rig(self):
    """Every library of presets/ links an existing rig of rigs/."""
    for folder in knowledge.libraries():
      with self.subTest(library=folder.name):
        self.assertIn(knowledge.rig_folder(folder), knowledge.rigs())

  def test_rig_rules_fit_spec(self):
    """Every rig rule of every rig names a real effect parameter and option."""
    for rig in [SAMPLE_RIG, *knowledge.rigs()]:
      for effect, params in knowledge.load_rig_rules(rig).items():
        for name, value in params.items():
          with self.subTest(rig=rig.name, effect=effect, param=name):
            self.assertIn(name, gx100.EFFECTS[effect]["slots"])
            gx100.raw_for(effect, name, value)

  def test_effects_named_prefers_longer_names(self):
    """``X DISTORTION`` is not also reported as ``DISTORTION``."""
    self.assertCountEqual(knowledge.effects_named("X DISTORTION then REVERB"),
                          ["X DISTORTION", "REVERB"])

  def test_context(self):
    """The context of a slot has its name, tone section, rig rules, corrections and effects."""
    text = knowledge.context(2, SAMPLE_LIBRARY)
    for part in ("U01-2", "SAMPLE RIFF", "tests/fixtures/presets/2026-01-01-sample/tones/sample.md",
                 "tests/fixtures/rigs/2026-01-01-sample/rig.json", "SP TYPE OFF",
                 "Sample global rule", "GAIN 60 -> 50", "AIRD PREAMP [verified]"):
      self.assertIn(part, text)
    self.assertNotIn("STYLE CLEAN: LEVEL", text)  # another bank's correction

  def test_context_has_file_level_rig_sections(self):
    """A slot's context holds its file's rig by era and rig hints, once, with their effects."""
    text = knowledge.context(knowledge.parse_slot("U01-2"), SAMPLE_LIBRARY)
    self.assertEqual(text.count("## For our rig (proposal, not verified)"), 1)
    self.assertEqual(text.count("## Rig by era"), 1)
    self.assertIn("BRIT STACK gain HIGH", text)
    self.assertIn("ANALOG DELAY [verified]", text)


class MemoryTest(unittest.TestCase):
  """Editing one memory."""

  def setUp(self):
    self.memory = gx100.Memory(copy.deepcopy(load_test_memories()[0]))

  def test_name(self):
    """Names are padded in the file, read back trimmed, and limited to 16 ASCII characters."""
    self.memory.name = "CNUMB VERSE"
    self.assertEqual(self.memory.name, "CNUMB VERSE")
    self.assertEqual(len(self.memory.block("common")), 129)
    for bad in ("COMFORTABLY NUMB!", "CAFÉ"):
      with self.assertRaises(ValueError):
        self.memory.name = bad

  def test_level_and_bpm(self):
    """Memory level and tempo round trip through the efct block."""
    self.memory.memory_level = 120
    self.memory.bpm = 97.5
    self.assertEqual((self.memory.memory_level, self.memory.bpm), (120, 97.5))

  def test_serial_chain(self):
    """A serial chain runs through the first items; unused items point to themselves."""
    self.memory.set_serial_chain(3)
    self.assertEqual(self.memory.chain(), [0, 1, 2])
    efct = self.memory.block("efct")
    self.assertEqual(efct[gx100.CHAIN_NEXT + 2], 0)
    self.assertEqual(efct[gx100.CHAIN_NEXT + 10], 11)
    for count in (0, gx100.MAX_CHAIN + 1):
      with self.assertRaises(ValueError):
        self.memory.set_serial_chain(count)

  def test_set_block_checks(self):
    """Blocks keep their length and hold 7-bit bytes only."""
    led = self.memory.block("led")
    with self.assertRaises(ValueError):
      self.memory.set_block("led", led + [0])
    with self.assertRaises(ValueError):
      self.memory.set_block("led", [0x80] + led[1:])

  def test_controls_and_toggle_assign(self):
    """Controller functions and an ON/OFF assign are written and read back."""
    self.memory.set_controls({"EXP1": "FOOT VOL", "CTL2": "BPM TAP"})
    self.memory.set_toggle_assign(1, 4, "CTL2", "MOMENT")
    controls = self.memory.controls()
    self.assertEqual((controls["EXP1"], controls["CTL2"]), ("FOOT VOL", "OFF"))
    self.assertEqual(self.memory.block("common")[32], 1)
    self.assertEqual(self.memory.assigns()[0], {"assign": 1, "item": 4, "target": 1, "min": 0,
                                                "max": 1, "source": 12, "mode": 1})
    with self.assertRaises(ValueError):
      self.memory.set_toggle_assign(2, 0, "PEDAL")
    with self.assertRaises(ValueError):
      self.memory.set_controls({"EXP1": "WAH"})

  def test_assign_tail_matches_factory(self):
    """Bytes 16-44 of a built assign equal those of the factory assigns."""
    for i in range(1, gx100.ASSIGN_COUNT + 1):
      self.assertEqual(self.memory.block(f"assign({i})")[16:], gx100.ASSIGN_TAIL)

  def test_disable_assigns(self):
    """Every ASSIGN SW byte is switched off."""
    self.memory.disable_assigns()
    for i in range(1, gx100.ASSIGN_COUNT + 1):
      self.assertEqual(self.memory.block(f"assign({i})")[0], 0)


class BuildTest(unittest.TestCase):
  """Building a memory from a real liveset."""

  def setUp(self):
    self.memories = load_test_memories()
    self.library = gx100.TypeLibrary(self.memories)

  def build(self, effects, name="X"):
    """Build a memory on the first test memory."""
    return gx100.build_memory(self.memories[0], self.library, name, effects)

  def test_build_and_describe(self):
    """A built memory validates and describes back to the requested values."""
    template = copy.deepcopy(self.memories[0])
    memory = self.build(SAMPLE_EFFECTS, "CNUMB VERSE")
    self.assertEqual(self.memories[0], template, "template modified")
    memory.disable_assigns()  # the template's assigns target items of its own chain
    errors, _ = validate_tsl.validate_memory(memory.raw, "built")
    self.assertEqual(errors, [])
    described = memory.describe()
    self.assertEqual(described["name"], "CNUMB VERSE")
    self.assertEqual([e["type"] for e in described["effects"]],
                     ["COMPRESSOR", "AIRD PREAMP", "REVERB"])
    preamp = described["effects"][1]["params"]
    self.assertEqual((preamp["TYPE"], preamp["GAIN"]), ("DIAMOND AMP", 40))

  def test_defaults_and_blank_items(self):
    """Unset parameters come from the library; slots and items past the chain are zeroed."""
    memory = self.build([{"type": "REVERB"}])
    reverb = memory.fx_item(0)
    used = len(gx100.EFFECTS["REVERB"]["slots"])
    self.assertEqual(reverb["slots"][:used], self.library.slots_for("REVERB")[:used])
    self.assertEqual(set(reverb["slots"][used:]), {0})
    blank = {"type_id": 0, "type": "AC GUITAR SIM", "on": 0, "dup": 0,
             "slots": [0] * gx100.FX_SLOT_COUNT}
    for index in range(1, gx100.FX_ITEM_COUNT):
      self.assertEqual(memory.fx_item(index), blank)

  def test_off_effect(self):
    """``"on": false`` writes a bypassed item."""
    memory = self.build([{"type": "REVERB", "on": False}])
    self.assertEqual(memory.fx_item(0)["on"], 0)

  def test_invalid_presets(self):
    """Bad names, chain lengths, effect types, parameters and labels are rejected."""
    cases = {
      "long name": ([{"type": "REVERB"}], "COMFORTABLY NUMB!"),
      "empty chain": ([], "X"),
      "long chain": ([{"type": "REVERB"}] * (gx100.MAX_CHAIN + 1), "X"),
      "unknown type": ([{"type": "NOPE"}], "X"),
      "unknown param": ([{"type": "REVERB", "params": {"NOPE": 1}}], "X"),
      "unknown label": ([{"type": "REVERB", "params": {"TYPE": "NOPE"}}], "X"),
    }
    for case, (effects, name) in cases.items():
      with self.subTest(case), self.assertRaises(ValueError):
        self.build(effects, name)


class DuplicateTest(unittest.TestCase):
  """Several blocks of one type are numbered like the factory presets."""

  def test_copies_numbered(self):
    """A single block stores 0; two blocks of one type store 1 and 2 in chain order."""
    memories = load_test_memories()
    effects = [{"type": "PARAMETRIC EQ", "params": {}}, *SAMPLE_EFFECTS,
               {"type": "PARAMETRIC EQ", "params": {}}]
    memory = gx100.build_memory(memories[0], gx100.TypeLibrary(memories), "X", effects)
    self.assertEqual([memory.fx_item(i)["dup"] for i in range(len(effects))], [1, 0, 0, 0, 2])


class ValidateTest(unittest.TestCase):
  """Detection of invalid livesets."""

  def setUp(self):
    self.liveset = gx100.load_tsl(IMPORT_TEST)
    self.memory = gx100.Memory(self.liveset["data"][0][0])

  def test_hardware_files_validate(self):
    """The hardware test files are valid livesets."""
    for path in HARDWARE.glob("*.tsl"):
      errors, _ = validate_tsl.validate_liveset(gx100.load_tsl(path))
      self.assertEqual(errors, [], path.name)

  def test_missing_block(self):
    """A memory without one of its 43 blocks is an error."""
    del self.memory.raw["paramSet"][gx100.BLOCK_PREFIX + "led"]
    errors, _ = validate_tsl.validate_liveset(self.liveset)
    self.assertEqual(len(errors), 1)

  def test_value_out_of_range(self):
    """A slot value outside its spec range is an error."""
    index = self.memory.chain()[0]
    item = self.memory.fx_item(index)
    item["slots"][0] = 9999
    self.memory.set_fx_item(index, item["type_id"], item["on"], item["slots"], item["dup"])
    errors, _ = validate_tsl.validate_liveset(self.liveset)
    self.assertEqual(len(errors), 1)
    self.assertIn("=9999 outside", errors[0])

  def test_too_many_preamps(self):
    """More than two AIRD PREAMP in a chain is an error."""
    library = gx100.TypeLibrary(self.liveset["data"][0])
    memory = gx100.build_memory(self.memory.raw, library, "X", [{"type": "AIRD PREAMP"}] * 3)
    memory.disable_assigns()
    errors, _ = validate_tsl.validate_memory(memory.raw, "built")
    self.assertEqual(errors, ["built: more than 2 AIRD PREAMP"])

  def test_invalid_controls(self):
    """An assign outside the chain, a bad ON/OFF range and an unknown function are errors."""
    self.memory.set_toggle_assign(1, gx100.FX_ITEM_COUNT - 1, "CTL1")
    assign = self.memory.block("assign(2)")
    assign[10:14] = gx100.encode_param(5)  # MAX 5
    self.memory.set_block("assign(2)", assign)
    common = self.memory.block("common")
    common[32] = 9
    self.memory.set_block("common", common)
    errors, _ = validate_tsl.validate_liveset(self.liveset)
    self.assertEqual(errors, ["memory 1: EXP1 function 9 outside 0..5",
                              "memory 1: assign 1 targets item 20, not in the chain",
                              "memory 1: assign 2: ON/OFF MIN 0 MAX 5 outside 0..1"])

  def test_wrong_device(self):
    """A liveset of another device is an error."""
    self.liveset["device"] = "GT-1000"
    errors, _ = validate_tsl.validate_liveset(self.liveset)
    self.assertEqual(errors, ["device is 'GT-1000', expected 'GX-100'"])


class BuildPresetsTest(unittest.TestCase):
  """The ``build`` command's handling of a presets file request."""

  BANK_MAP = {31: "CNUMB VERSE", 32: "CNUMB SOLO", 200: " RUmine?"}
  RIG_RULES = {"AIRD PREAMP": {"SP TYPE": "OFF"}}

  def setUp(self):
    self.memories = load_test_memories()

  def build(self, slot, name="CNUMB VERSE", effects=SAMPLE_EFFECTS, controls=None, **request):
    """Run the build of one preset."""
    preset = {"slot": slot, "name": name, "effects": effects,
              "source": "tones/sample.md"}
    if controls is not None:
      preset["controls"] = controls
    request = {"template_memory": 1, "presets": [preset], **request}
    return gx100_cli.build_presets(request, self.memories, self.BANK_MAP, self.RIG_RULES, {200},
                                   SAMPLE_LIBRARY)

  def test_builds_slot_and_clears_assigns(self):
    """The preset lands in its slot with all assigns off."""
    memory = gx100.Memory(self.build(31)[31])
    self.assertEqual(memory.name, "CNUMB VERSE")
    assign_switches = {memory.block(f"assign({i})")[0] for i in range(1, gx100.ASSIGN_COUNT + 1)}
    self.assertEqual(assign_switches, {0})

  def test_library_protected_memory_is_refused(self):
    """A memory the library protects is refused even when the presets file omits it."""
    with self.assertRaises(SystemExit):
      self.build(200, " RUmine?", protected_slots=[])

  def test_protected_and_invalid_slots(self):
    """Listed protected slots and slots outside 1-200 are refused."""
    for slot, request in ((31, {"protected_slots": [31]}), (0, {}), (201, {})):
      with self.subTest(slot=slot), self.assertRaises(SystemExit):
        self.build(slot, **request)

  def test_name_must_match_bank_map(self):
    """A name other than the bank map's is refused."""
    with self.assertRaisesRegex(SystemExit, "slot 31: name .* bank map .*U08-3"):
      self.build(31, name="CNUMB SOLO")

  def test_missing_source_file(self):
    """A source that does not exist is refused."""
    request = {"template_memory": 1, "presets": [
      {"slot": 31, "name": "CNUMB VERSE", "effects": SAMPLE_EFFECTS, "source": "tones/x.md#y"}]}
    with self.assertRaisesRegex(SystemExit, "source"):
      gx100_cli.build_presets(request, self.memories, self.BANK_MAP, self.RIG_RULES, {200},
                              SAMPLE_LIBRARY)

  def test_unverified_effect_needs_allowance(self):
    """An effect without verified status needs ``allow_unverified``."""
    effects = [{"type": "CHORUS", "params": {}}, *SAMPLE_EFFECTS]
    documented = {**gx100.EFFECTS["CHORUS"], "status": "documented"}
    with mock.patch.dict(gx100.EFFECTS, {"CHORUS": documented}):
      with self.assertRaisesRegex(SystemExit, "CHORUS .*not verified"):
        self.build(31, effects=effects)
      self.assertIn(31, self.build(31, effects=effects, allow_unverified=["CHORUS"]))

  def test_rig_rules(self):
    """Rig rules fill omitted parameters and refuse contradicting ones."""
    preamp = gx100.Memory(self.build(31)[31]).describe()["effects"][1]
    self.assertEqual(preamp["params"]["SP TYPE"], "OFF")
    effects = [{"type": "AIRD PREAMP", "params": {"SP TYPE": "ON"}}]
    with self.assertRaisesRegex(SystemExit, "SP TYPE must be OFF"):
      self.build(31, effects=effects)

  def test_controls(self):
    """Switches toggle the first effect of their type; sources and pedals get their functions."""
    effects = [*SAMPLE_EFFECTS, {"type": "FOOT VOLUME"}]
    controls = {"exp1": "FOOT VOL", "exp1_sw": "OFF", "switches": [
      {"source": "CTL1", "toggle": "REVERB"},
      {"source": "CTL1", "toggle": "COMPRESSOR", "mode": "MOMENT"},
      {"source": "MAN2", "toggle": "AIRD PREAMP"}]}
    raw = self.build(31, effects=effects, allow_unverified=["FOOT VOLUME"], controls=controls)[31]
    described = gx100.Memory(raw).describe()
    assigns = [(a["assign"], a["item"], a["source"], a["mode"]) for a in described["assigns"]]
    self.assertEqual(assigns, [(1, 3, "CTL1", "TOGGLE"), (2, 1, "CTL1", "MOMENT"),
                               (3, 2, "MAN2", "TOGGLE")])
    controls = described["controls"]
    self.assertEqual((controls["EXP1"], controls["CTL1"]), ("FOOT VOL", "OFF"))
    self.assertEqual(gx100.Memory(raw).block("common")[24], 0)  # MANUAL 2 function
    errors, _ = validate_tsl.validate_memory(raw, "built")
    self.assertEqual(errors, [])

  def test_invalid_controls(self):
    """Unknown keys, labels, sources and effects, controller conflicts and a lone FOOT VOL are refused."""
    cases = {
      "unknown key": ({"ctl9": "OFF"}, "unknown controller"),
      "unknown label": ({"exp1": "WAH"}, "unknown EXP1 function"),
      "unknown source": ({"switches": [{"source": "EXP3", "toggle": "REVERB"}]}, "switch source"),
      "absent effect": ({"switches": [{"source": "CTL1", "toggle": "ANALOG DELAY"}]}, "no ANALOG DELAY"),
      "conflict": ({"ctl1": "BPM TAP", "switches": [{"source": "CTL1", "toggle": "REVERB"}]},
                   "CTL1 is a switch source"),
      "no foot volume": ({"exp1": "FV/PEDAL FX"}, "needs a FOOT VOLUME"),
    }
    for case, (controls, message) in cases.items():
      with self.subTest(case), self.assertRaisesRegex(SystemExit, f"slot 31: .*{message}"):
        self.build(31, controls=controls)

  def test_invalid_preset_names_the_slot(self):
    """Library errors are reported with the slot number."""
    effects = [{"type": "REVERB", "params": {"TYPE": "CATHEDRAL"}}]
    with self.assertRaisesRegex(SystemExit, "slot 31: "):
      self.build(31, effects=effects)


class PresetSheetTest(unittest.TestCase):
  """The preset sheet generated from a presets file."""

  def test_sheet_has_matrix_and_presets(self):
    """The sheet lists every preset in the matrix and in its own section with its settings."""
    request = {"title": "Bank X", "presets": [{
      "slot": 31, "name": "CNUMB VERSE", "song": "Comfortably Numb verse",
      "source": "tones/sample.md#sample-song", "effects": [
        {"type": "X DISTORTION", "on": False, "params": {"TONE": -5}}, *SAMPLE_EFFECTS],
      "controls": {"exp1": "FOOT VOL", "switches": [{"source": "CTL1", "toggle": "X DISTORTION"}]}}]}
    text = preset_sheet.render(request, ROOT / "out" / "x", library=SAMPLE_LIBRARY)
    for part in ("# Bank X", "| U08-3 | CNUMB VERSE | Comfortably Numb verse",
                 "(X DISTORTION) > COMPRESSOR", "## U08-3 CNUMB VERSE", "TONE -5",
                 "](../../tests/fixtures/presets/2026-01-01-sample/tones/sample.md)",
                 "Sample connection line.", "Sample control line.", "CTL1 toggles X DISTORTION"):
      self.assertIn(part, text)

  def test_built_line_under_title(self):
    """A release sheet says when and from what it was built, right under the title."""
    request = {"presets": [{"slot": 1, "name": "ZEP RIFF HEAVY", "effects": SAMPLE_EFFECTS}]}
    text = preset_sheet.render(request, ROOT / "out", "lib 2026-12-06", "Built 2026-12-06.",
                               SAMPLE_LIBRARY)
    self.assertTrue(text.startswith("# lib 2026-12-06\n\nBuilt 2026-12-06.\n"))

  def test_release_paths_are_dated(self):
    """A release takes the dated name of its library folder: folder, liveset and sheet."""
    folder, tsl, md = gx100_cli.release_paths(SAMPLE_LIBRARY, "/x")
    self.assertEqual(folder, pathlib.Path("/x/2026-01-01-sample"))
    self.assertEqual((tsl.name, md.name), ("2026-01-01-sample.tsl", "2026-01-01-sample.md"))
    with self.assertRaises(SystemExit):
      gx100_cli.release_paths("presets/rock-br-fr-tones", "/x")

  def test_unheard_effects_listed_with_slots(self):
    """Effects never heard on the pedal are listed with their slots; hardware-tested ones are not."""
    presets = [{"slot": 1, "effects": [{"type": "FEEDBACKER"}, {"type": "COMPRESSOR"}]}]
    self.assertEqual(preset_sheet._unheard(presets), ["FEEDBACKER (U01-1)"])


if __name__ == "__main__":
  unittest.main()
