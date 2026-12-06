# Rig calibration
Updated 2026-12-06. What listening tests on this rig taught, as rules for every preset
([`gear.md`](gear.md): Strat HSS, GX-100 into the Marshall MG100DFX FX RETURN). The tone files describe
the originals; this file says how the rig differs and how to correct for it.
`python tools/gx100_cli.py context SLOT` prints the Global section, then the library's corrections for
the slot's bank (`presets/<date>-<name>/corrections.md`).

## How to add an entry
- Corrections of single presets go to the library's `presets/<date>-<name>/corrections.md`, dated, with the slot label.
- A correction that held on three or more presets of different banks becomes a Global rule here.
- Fixed settings the rig requires (not taste) go in `rig.json`, where the build enforces them.

## Global
| Date | Rule | Evidence |
|---|---|---|
| 2026-12-06 | AIRD PREAMP SP TYPE OFF in every preset (in `rig.json`) | The Marshall's speaker is the cabinet (`gear.md`) |
