# Tests

## Run
From the repository root:

```
python -m unittest discover tests
```

`test_factory_presets_fit_spec` needs the user's backup (`backups/GX-100_backup.tsl`, never committed)
and is skipped without it. The other tests use only files of the repo: the tool tests run on the
sample library in `fixtures/` ([`fixtures/README.md`](fixtures/README.md)), so they do not depend on
the presets of `presets/`; the library checks run on every library of `presets/`.

## What `test_repository.py` covers
| Class | Behaviour |
|---|---|
| `RepositoryTest` | Every markdown link and file path in backticks points to an existing file; no file holds a path of a personal computer. |

## What `test_gx100.py` covers
| Class | Behaviour |
|---|---|
| `EncodingTest` | Signed parameter values (value + 32768, 4 nibbles MSB first) and enum labels. |
| `SpecTest` | `spec/` matches `tools/make_spec.py`, every effect type has a consistent entry, spot checks of Tone Studio facts, factory presets fit the ranges, every library's bank map is complete (200 unique valid names, its protected memories exist). |
| `KnowledgeTest` | Slot labels, library folders and their settings, every library names an existing rig, every named slot has tone research (except the bank map's `Without tone research:` line), the rules of every rig fit the spec, effect names in hints, the `context` text of the sample library (with the file-level rig sections). |
| `MemoryTest` | Name, memory level and tempo, serial chain links, block checks, controller functions and ON/OFF assigns (factory bytes 16-44), assigns switched off. |
| `BuildTest` | A built memory validates and describes back; defaults, zeroed slots and items, bypassed effects, rejected presets. |
| `DuplicateTest` | Several blocks of one type are numbered 1, 2 in chain order, like the factory presets. |
| `ValidateTest` | The hardware files are valid; missing block, out of range value, 3 AIRD PREAMP, invalid controls and assigns, and wrong device are reported. |
| `PresetSheetTest` | The preset sheet lists every preset in the matrix and in its own section, with settings, controls and a relative link to the research; the built line; dated release paths; effects not yet heard listed. |
| `BuildPresetsTest` | The `build` command: the library's protected memories and listed protected and out of range slots refused, names must match the bank map, source files must exist, effects not verified need `allow_unverified`, rig rules filled or enforced, assigns cleared, live controls written or refused, errors name the slot. |

Tests build on `hardware/import_test.tsl` (a real one-memory liveset), not on the user's backup.

## `hardware/`: files to try on the pedal
Small livesets the user imports in BOSS TONE STUDIO (LIBRARIAN) and writes to a spare memory, to answer
a question the files alone cannot. The unit tests check that they stay valid. Results go in
`docs/verification.md` (table "Hardware tests waiting for results").

| File | Question | Status |
|---|---|---|
| `import_test.tsl` | Does Tone Studio import an edited `.tsl` and does the pedal play it as intended? (1 memory, "IMPORT TEST") | Waiting for results |
| `name_test.tsl` | Does the display show all 16 name characters? (4 memories: `ABCDEFGHIJKLMNOP`, `WWWWWWWWWWWWWWWW`, `ROCKNROLL SINGR`, `1234567890123456`) | Waiting for results |

## Adding a test
- Add a method to the class of the behaviour it checks, with a one-line docstring saying what must hold.
- Use `tests/hardware/import_test.tsl` or a memory built in the test; never write to `backups/`.
  Tests needing the backup use `@unittest.skipUnless(BACKUP.exists(), ...)`.
- A new hardware file: build it with `tools/gx100_cli.py build ... --mode only_new`, add it to
  `hardware/`, to the table above and to `docs/verification.md`.
