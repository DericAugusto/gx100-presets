# Preset libraries

A library is one folder, `presets/<date>-<name>/`: a set of up to 200 presets for the GX-100, the
taste of its owner, made for one rig of [`../rigs/`](../rigs/). The date is the date of the version;
the name gives the owner and what it plays.

| Library | Content |
|---|---|
| [`2026-12-06-deric-augusto-rock-br-fr-tones/`](2026-12-06-deric-augusto-rock-br-fr-tones/README.md) | Deric Augusto: 196 presets, banks U01-U49: classic rock, blues, metal, 80s, alternative, Brazilian rock, French songs and style banks, for the rig [`../rigs/2026-12-06-deric-augusto/`](../rigs/2026-12-06-deric-augusto/README.md) (Strat HSS into a Marshall MG100DFX) |

## What a library folder holds
| File | Content |
|---|---|
| `bank-map.md` | What the library plays: goals, the 200 slot names (the build checks every preset name against them), the songs, open choices, and the **Library settings** the tools read: `- Rig:` (link to its rig folder), `- Tone research:` (links to its files in `tones/`), `- Without tone research:` and `- Protected memories:` (slot labels; the build never writes a protected memory) |
| `conventions.md` | How its presets are designed on the rig (on top of [`../docs/designing-presets.md`](../docs/designing-presets.md)) |
| `corrections.md` | Listening corrections by bank, printed by `gx100_cli.py context` |
| `tones/` | The tone research of its songs, one file per artist group, with a `README.md` index ([`../docs/researching-tones.md`](../docs/researching-tones.md)) |
| `README.md` | What the library is, its files and the tone research each uses, the build log |
| `*.json` | The presets, one presets file per group of banks ([`../docs/building.md`](../docs/building.md#presets-file-format)) |

A release builds the folder into `out/<date>-<name>/` ([`../docs/building.md`](../docs/building.md#workflow)).

## A new version or a new library
- New version after listening corrections (steps: [`../docs/building.md`](../docs/building.md#after-a-listening-test)):
  on the same day as the folder's date keep the name (the release replaces that day's files);
  otherwise rename the folder to the new date (`git mv`), update its
  line in the table above and the links of the main [`README.md`](../README.md) (the reference test
  lists any one missed), edit the presets, release, and add a line to its build log. Git keeps the
  history; older releases stay in `out/`.
- Another taste: a new folder with its own `bank-map.md` (naming its rig), `conventions.md`,
  `corrections.md`, `tones/` and presets ([`../docs/adapting.md`](../docs/adapting.md#other-songs-or-styles)). `gx100_cli.py context`
  uses the newest library unless told otherwise (`context SLOT --library FOLDER`); the tests check every
  library of this folder.
