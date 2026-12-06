# Rig calibration
Updated 2026-12-06. What the user's listening tests on the real rig taught us (`gear.md`: Strat HSS,
GX-100 into the Marshall MG100DFX FX RETURN). The tone files describe the originals; this file says how
our rig differs and how to correct for it. `python tools/gx100_cli.py context SLOT` prints the Global
section and every line naming the slot's bank.

## How to add an entry
- After each listening test, write one line per correction, with the date, the bank or slot label and
  what changed: `- 2026-12-10 U22-2 PUPPETS RHYTHM: GAIN 70 -> 60, too fizzy through the Marshall.`
- A correction that held on three or more presets of different banks becomes a Global rule.
- Fixed settings the rig requires (not taste) go in `rig.json`, where the build enforces them.

## Global
| Date | Rule | Evidence |
|---|---|---|
| 2026-12-06 | AIRD PREAMP SP TYPE OFF in every preset (in `rig.json`) | The Marshall's speaker is the cabinet (`gear.md`) |

## Corrections by bank
No listening test yet.
