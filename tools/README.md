# Tools

Python 3.10+, standard library only. Run every script from the repository root.

## Presets
| Script | Purpose | Usage |
|---|---|---|
| `gx100.py` | Library: reads, decodes, edits and writes `.tsl` livesets (blocks, effect items, chain, names, controller functions, footswitch assigns) with the tables in `spec/`. Imported by the other tools and the tests. | `import gx100` |
| `gx100_cli.py` | `describe` lists memory names or shows memories as JSON; `build` turns a PRESETS.json into a validated liveset (slot 200 always protected, names from the bank map, verified effects, rig rules, live controls); `context` prints what one slot needs (`context U22-2`); `pretty` and `pretty-all` write indented readable copies to `out/`. | `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/u01.json out/u01.tsl [--mode only_new]` |
| `knowledge.py` | Library: bank map, tone sections by slot, rig rules (`knowledge/rig.json`), calibration notes, and the `context` text of a slot (cited sections plus the file's rig by era and rig hints). | `import knowledge` |
| `preset_sheet.py` | Renders the preset sheet of a PRESETS.json (matrix, each preset explained, loading, rig settings, live controls); used by `gx100_cli.py sheet`. | `python tools/gx100_cli.py sheet presets/u01.json out/u01/u01.md` |
| `validate_tsl.py` | Checks a liveset before import: blocks, 7-bit bytes, chain, parameter ranges, effect count limits, controller functions and assigns that are on. Exit status 1 on errors. | `python tools/validate_tsl.py out/u01.tsl` |
| `make_spec.py` | Single source of the effect tables. Generates `spec/*.json` and `knowledge/effect-parameters.md`: edit its tables, rerun it, then run the tests. | `python tools/make_spec.py` |

PRESETS.json format and the build workflow: [`docs/building.md`](../docs/building.md).

## Drawings
All drawings are original SVG art (no product photos).

| Script | Purpose | Usage |
|---|---|---|
| `make_images.py` | README pictures into `docs/images/`: `rig.svg` (connection diagram) and one picture per device. | `python tools/make_images.py` |
| `make_blueprints.py` | Technical blueprints into `knowledge/blueprints/`: A3 sheets with views, dimensions, numbered parts and tables. | `python tools/make_blueprints.py` |
| `strat_outline.py` | The approved Stratocaster outline (body, pickguard, headstock, frets, tuner and string positions), shared by the README picture and the Strat blueprint. | `import strat_outline` |

### `blueprints/` package
- `kit.py`: shared drawing kit: SVG primitives (`line`, `rect`, `circle`, `ellipse`, `polygon`, `path`,
  `text`), parts (`part`), dimensions (`dim`), callouts, tables, notes, title block and the A3 `sheet`.
- `gx100.py`, `marshall.py`, `stratocaster.py`, `vox_wah.py`: one sheet each, laid out the same way:
  docstring (contents and sources), constants and data tables (`PARTS`, `JACKS`, notes), helpers, views,
  tables and notes, `draw()`.

Part numbers on the sheets are cited by the knowledge files (`GX-100 #28 INPUT`, convention in
[`knowledge/README.md`](../knowledge/README.md)): never renumber or reuse them; new parts get new numbers.

To add a device sheet: create `blueprints/<device>.py` with `FILE = "<name>.svg"` and `draw()` returning
`kit.sheet(title, description, body, block)`; wrap every drawn part in `kit.part(...)` with a callout
number matching `PARTS`; add the module to `DEVICES` in `make_blueprints.py` and update the sheet
numbers in the title blocks.

## Checks after a change
```sh
python -m unittest discover tests     # see tests/README.md
```
Generated files (`spec/`, `knowledge/effect-parameters.md`, `docs/images/`, `knowledge/blueprints/`)
are never edited by hand: change the script and rerun it.
