# Tests

## Run
From the repository root:

```
python -m unittest discover tests
```

`test_factory_presets_fit_spec` needs the user's backup (`backups/GX-100_backup.tsl`, never committed)
and is skipped without it. The other tests use only files of the repo.

## What `test_gx100.py` covers
| Class | Behaviour |
|---|---|
| `EncodingTest` | Signed parameter values (value + 32768, 4 nibbles MSB first) and enum labels. |
| `SpecTest` | `spec/` matches `tools/make_spec.py`, every effect type has a consistent entry, spot checks of Tone Studio facts, factory presets fit the ranges, the bank map in `docs/presets.md` is complete (200 unique names, slot 200 is " RUmine?"). |
| `KnowledgeTest` | Slot labels, every named slot has tone research (except `UNRESEARCHED_SLOTS`), rig rules fit the spec, effect names in hints, the `context` text (with the file-level rig sections). |
| `MemoryTest` | Name, memory level and tempo, serial chain links, block checks, controller functions and ON/OFF assigns (factory bytes 16-44), assigns switched off. |
| `BuildTest` | A built memory validates and describes back; defaults, zeroed slots and items, bypassed effects, rejected presets. |
| `ValidateTest` | The hardware files are valid; missing block, out of range value, 3 AIRD PREAMP, invalid controls and assigns, and wrong device are reported. |
| `PresetSheetTest` | The preset sheet lists every preset in the matrix and in its own section, with settings, controls and a relative link to the research. |
| `BuildPresetsTest` | The `build` command: slot 200 always protected, listed protected and out of range slots refused, names must match the bank map, source files must exist, effects not verified need `allow_unverified`, rig rules filled or enforced, assigns cleared, live controls written or refused, errors name the slot. |

Tests build on `hardware/claude_test.tsl` (a real one-memory liveset), not on the user's backup.

## `hardware/`: files to try on the pedal
Small livesets the user imports in BOSS TONE STUDIO (LIBRARIAN) and writes to a spare memory, to answer
a question the files alone cannot. The unit tests check that they stay valid. Results go in
`docs/verification.md` (table "Hardware tests waiting for results").

| File | Question | Status |
|---|---|---|
| `claude_test.tsl` | Does Tone Studio import an edited `.tsl` and does the pedal play it as intended? (1 memory, "CLAUDE TEST") | Waiting for results |
| `name_test.tsl` | Does the display show all 16 name characters? (4 memories: `ABCDEFGHIJKLMNOP`, `WWWWWWWWWWWWWWWW`, `ROCKNROLL SINGR`, `1234567890123456`) | Waiting for results |

## Adding a test
- Add a method to the class of the behaviour it checks, with a one-line docstring saying what must hold.
- Use `tests/hardware/claude_test.tsl` or a memory built in the test; never write to `backups/`.
  Tests needing the backup use `@unittest.skipUnless(BACKUP.exists(), ...)`.
- A new hardware file: build it with `tools/gx100_cli.py build ... --mode only_new`, add it to
  `hardware/`, to the table above and to `docs/verification.md`.
