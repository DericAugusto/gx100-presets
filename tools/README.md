# Tools

Python 3.10+, standard library only. Run every script from the repository root.

## Presets
| Script | Purpose | Usage |
|---|---|---|
| `gx100.py` | Module: reads, decodes, edits and writes `.tsl` livesets (blocks, effect items, chain, names, controller functions, footswitch assigns) with the tables in `spec/`. Imported by the other tools and the tests. | `import gx100` |
| `gx100_cli.py` | `describe` lists memory names or shows memories as JSON (one object per memory, not one document); `build` turns a presets file (`*.json`) or a library folder into a validated liveset (the library's protected memories never written, names from the bank map, verified effects, rig rules, live controls); `release` builds a dated library folder (`presets/<date>-<name>/`) into a liveset and sheet of the same name (`out/<date>-<name>/`); `context` prints what one slot needs (`context U22-2`); `sheet` writes the preset sheet of a presets file or folder; `readable` and `readable-all` write indented readable copies to `out/readable/`. | `python tools/gx100_cli.py release backups/GX-100_backup.tsl presets/<date>-<name>` |
| `knowledge.py` | Module: preset libraries in `presets/` and their settings, bank map, tone sections by slot, the library's rig (`rigs/<date>-<owner>/rig.json`), calibration and correction notes, and the `context` text of a slot (cited sections plus the file's rig by era and rig hints). | `import knowledge` |
| `preset_sheet.py` | Renders the preset sheet of a presets file (matrix, each preset explained, loading, rig settings, live controls); used by `gx100_cli.py sheet`. | `python tools/gx100_cli.py sheet presets/<date>-<name>/<file>.json <tmp>/<file>.md` |
| `validate_tsl.py` | Checks a liveset before import: blocks, 7-bit bytes, chain, parameter ranges, effect count limits, controller functions and assigns that are on. Exit status 1 on errors. | `python tools/validate_tsl.py out/<date>-<name>/<date>-<name>.tsl` |
| `make_spec.py` | Single source of the effect tables. Generates `spec/*.json` and `knowledge/gx100/effect-parameters.md`: edit its tables, rerun it, then run the tests. | `python tools/make_spec.py` |

Presets file format and the build workflow: [`docs/building.md`](../docs/building.md).

## Drawings
All drawings are original SVG art (no product photos).

| Script | Purpose | Usage |
|---|---|---|
| `make_images.py` | README pictures into `docs/images/`: `docs/images/rig.svg` (connection diagram) and one picture per device. | `python tools/make_images.py` |
| `make_blueprints.py` | Technical blueprints into `knowledge/gx100/blueprints/` (GX-100) and `rigs/2026-12-06-deric-augusto/blueprints/` (the devices of that rig, `RIG_OUT`): A3 sheets with views, dimensions, numbered parts and tables. | `python tools/make_blueprints.py` |
| `blueprints/strat_outline.py` | The approved Stratocaster outline (body, pickguard, headstock, frets, tuner and string positions), shared by the README picture and the Strat blueprint. | `from blueprints.strat_outline` |

### `blueprints/` package
- `kit.py`: shared drawing kit: SVG primitives (`line`, `rect`, `circle`, `ellipse`, `polygon`, `path`,
  `text`), parts (`part`), dimensions (`dim`), callouts, tables, notes, title block and the A3 `sheet`.
- `gx100.py`, `marshall.py`, `stratocaster.py`, `vox_wah.py`: one sheet each, laid out the same way:
  docstring (contents and sources), constants and data tables (`PARTS`, `JACKS`, notes), helpers, views,
  tables and notes, `draw()`.

Part numbers on the sheets are cited by the knowledge files (`GX-100 #28 INPUT`, convention in
[`rigs/README.md`](../rigs/README.md#blueprint-references)): never renumber or reuse them; new parts get new numbers.

To add a device sheet: create `blueprints/<device>.py` with `FILE = "<name>.svg"` and `draw()` returning
`kit.sheet(title, description, body, block)`; wrap every drawn part in `kit.part(...)` with a callout
number matching `PARTS`; add the module to `DEVICES` in `make_blueprints.py` and update the sheet
numbers in the title blocks.

## Checks after a change
```sh
python -m unittest discover tests     # see tests/README.md
```
Generated files (`spec/`, `knowledge/gx100/effect-parameters.md`, `docs/images/`, `knowledge/gx100/blueprints/`, `rigs/*/blueprints/`)
are never edited by hand: change the script and rerun it.
