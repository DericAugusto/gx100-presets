# GX-100 Presets

**Describe a sound in words, get a BOSS GX-100 preset.** This repository turns text descriptions of
guitar tones (a song, an artist, a style) into ready-to-load presets for the BOSS GX-100, by writing
the liveset files (`.tsl`) that BOSS TONE STUDIO imports. It holds a library of 196 presets, one bank per
song, artist or style, each one as close as possible to the studio recording of its song, made for one
real rig. Everything is organised so a fork can keep the GX-100 knowledge and swap the rig or the
songs ([Make it yours](#make-it-yours)).

![BOSS GX-100](https://img.shields.io/badge/BOSS_GX--100-firmware_2.05-1f6feb)
![BOSS TONE STUDIO](https://img.shields.io/badge/BOSS_TONE_STUDIO-2.0.3-1f6feb)
![Python](https://img.shields.io/badge/Python-3.10+-3776ab?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-22c55e)
![Presets](https://img.shields.io/badge/presets-bank_by_bank-f59e0b)

![The rig: Stratocaster into a Vox wah, into the GX-100, into the Marshall FX RETURN](docs/images/rig.svg)

## Why
Programming 200 memories with the pedal's knobs is slow. Here each preset is a few lines of JSON:
the effect chain and the values that matter. A Python builder writes them into a liveset, checks
every byte against the pedal's specification, and the result is imported in one step. Presets are
then tuned bank by bank, listening on the real rig.

## How it works
```mermaid
flowchart LR
  A["Sound description<br/>song, artist, tone"] --> B["Preset library<br/>presets/LIBRARY/*.json"]
  B --> C["Builder<br/>tools/gx100_cli.py release"]
  C --> D["Validator<br/>tools/validate_tsl.py"]
  D --> E["Dated liveset and sheet<br/>out/DATE-NAME/"]
  E --> F["BOSS TONE STUDIO<br/>LIBRARIAN import"]
  F --> G["GX-100<br/>U01-1 to U50-4"]
  G -. "listen, correct, next bank" .-> A
```

1. **Describe** the target sound. The tone research (each library's [`tones/`](presets/2026-12-06-deric-augusto-rock-br-fr-tones/tones/README.md)) says how
   the original was made; the GX-100 knowledge ([`knowledge/gx100/`](knowledge/gx100/)) maps it to amp
   models, pedals and effect settings for the rig ([`rigs/2026-12-06-deric-augusto/`](rigs/2026-12-06-deric-augusto/README.md)).
2. **Define** the preset in a library of `presets/` (today
   [`presets/2026-12-06-deric-augusto-rock-br-fr-tones/`](presets/2026-12-06-deric-augusto-rock-br-fr-tones/README.md)): slot, name and effect chain.
3. **Release** the library: one dated, validated liveset plus its sheet (matrix, rig settings,
   footswitches, every preset explained).
4. **Import** the `.tsl` in BOSS TONE STUDIO (LIBRARIAN) and write it to the pedal. Nothing is sent to
   the pedal from this repository.
5. **Listen and correct**, then move to the next bank.

## The gear (this rig)
| | Equipment | Role | Official links |
|:---:|---|---|---|
| <img src="docs/images/gx-100.svg" width="200" alt="BOSS GX-100"> | **[BOSS GX-100](knowledge/gx100/blueprints/gx-100.svg)**<br/>Guitar effects processor, firmware 2.05, with the BT-DUAL Bluetooth adaptor | Makes the whole tone: amp models, pedals, effects | [Product](https://www.boss.info/global/products/gx-100/) · [Manuals](https://www.boss.info/global/support/by_product/gx-100/owners_manuals/) · [Updates](https://www.boss.info/global/support/by_product/gx-100/updates_drivers/) · [BT-DUAL](https://www.boss.info/global/support/by_product/bt-dual/owners_manuals/) |
| <img src="docs/images/stratocaster-hss.svg" width="200" alt="Fender Stratocaster HSS"> | **[Fender Stratocaster HSS](rigs/2026-12-06-deric-augusto/blueprints/stratocaster-hss.svg)**<br/>Made in Mexico, 2018 (Player series) | Bridge humbucker, middle and neck single coils | [Product](https://shop.fender.com/en-DE/electric-guitars/stratocaster/player-stratocaster-hss/0144522500.html) · [Manuals](https://support.fender.com/hc/en-us/articles/43339315080859-Fender-Guitar-Service-Manuals) |
| <img src="docs/images/marshall-mg100dfx.svg" width="200" alt="Marshall MG100DFX"> | **[Marshall MG100DFX](rigs/2026-12-06-deric-augusto/blueprints/marshall-mg100dfx.svg)**<br/>100 W solid-state 1x12 combo | Power amp and speaker, fed through its FX RETURN | Owner's manual (no longer published by Marshall) |
| <img src="docs/images/vox-v847a-wah.svg" width="200" alt="Vox wah pedal"> | **[Vox V847-A wah](rigs/2026-12-06-deric-augusto/blueprints/vox-v847a-wah.svg)**<br/>Classic wah pedal, buffered bypass | Classic wah before the GX-100 (the GX-100 also models it: VO WAH) | [Product](https://voxamps.com/product/v847-wah-pedal/) · [Manual](https://voxamps.com/wp-content/uploads/support/WahV845_V847_OM_EFGS1.pdf) |

Software: [BOSS TONE STUDIO for GX-100](https://www.boss.info/global/support/by_product/gx-100/updates_drivers/)
2.0.3 on Windows (USB) to import and write presets, and the BTS for GX-100 phone app over Bluetooth. Click a
name in the Equipment column to open its technical blueprint (views, dimensions, every control and jack).
The drawings in this README are original illustrations.

## The rig
| Step | Connection | Setting |
|:---:|---|---|
| 1 | Guitar to wah INSTRUMENT jack | |
| 2 | Wah AMPLIFIER jack to GX-100 INPUT | |
| 3 | GX-100 OUTPUT L/MONO to Marshall FX RETURN (rear) | GX-100: OUTPUT SELECT `TUBE COMBO 112 RETURN`, OUTPUT SETTING `-10 dBu` |
| | Marshall | EFFECTS LOOP MIX fully clockwise, FX LEVEL switch `-10dBV`, volume with MASTER |
| | Every preset | AIRD PREAMP SP TYPE `OFF`: the Marshall speaker is the real cabinet |

The Marshall preamp is bypassed, so each preset's amp model defines the sound. Step-by-step setup and
every control of each device: [`rigs/2026-12-06-deric-augusto/gear.md`](rigs/2026-12-06-deric-augusto/gear.md); everything about the rig:
[`rigs/2026-12-06-deric-augusto/README.md`](rigs/2026-12-06-deric-augusto/README.md).

## Quick start
```sh
python tools/gx100_cli.py describe backups/GX-100_backup.tsl          # list memory names
python tools/gx100_cli.py describe backups/GX-100_backup.tsl 200      # show one memory
python tools/gx100_cli.py release backups/GX-100_backup.tsl presets/2026-12-06-deric-augusto-rock-br-fr-tones
# -> out/2026-12-06-deric-augusto-rock-br-fr-tones/2026-12-06-deric-augusto-rock-br-fr-tones.tsl and .md
python tools/validate_tsl.py out/2026-12-06-deric-augusto-rock-br-fr-tones/2026-12-06-deric-augusto-rock-br-fr-tones.tsl
python -m unittest discover tests
```
The build needs a liveset exported from your own pedal (LIBRARIAN > Import > GX-100, then Export >
File) as `backups/GX-100_backup.tsl`. Preset format and options: [`docs/building.md`](docs/building.md).

A preset definition:
```json
{
  "slot": 31,
  "name": "CNUMB VERSE",
  "effects": [
    {"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
    {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}},
    {"type": "REVERB", "params": {"TYPE": "HALL M", "TIME": 25}}
  ]
}
```

## Repository layout
| Path | Content | In a fork |
|---|---|---|
| [`docs/`](docs/) | How to use it: [building](docs/building.md) (workflow, preset format), [designing presets](docs/designing-presets.md), [researching tones](docs/researching-tones.md), [adapting](docs/adapting.md) (another rig, other songs), [verification](docs/verification.md) | Keep |
| [`knowledge/gx100/`](knowledge/gx100/) | The GX-100: every effect and value, the `.tsl` format, controls, hardware, operation, which model gives which tone | Keep |
| [`rigs/`](rigs/README.md) | Personal: one folder per owner's rig, dated: [`2026-12-06-deric-augusto/`](rigs/2026-12-06-deric-augusto/README.md) (gear, rules every preset must follow, listening calibration, blueprints) | Replace with yours |
| [`presets/`](presets/README.md) | Personal: preset libraries, one dated folder per owner and taste: [`2026-12-06-deric-augusto-rock-br-fr-tones/`](presets/2026-12-06-deric-augusto-rock-br-fr-tones/README.md) (bank map, original tone of each song, 196 presets, build log) | Replace or add yours |
| [`spec/`](spec/) | Effect tables used by the builder, generated by `tools/make_spec.py` | Keep |
| [`tools/`](tools/), [`tests/`](tests/) | Builder, validator, generators and their tests ([`tools/README.md`](tools/README.md), [`tests/README.md`](tests/README.md)) | Keep |
| `backups/`, `out/` | Your pedal export, the dated releases (`out/<date>-<name>/`) and readable copies (`out/readable/`): local only, never committed | Yours |

Index of the GX-100 knowledge, its sources and firmware coverage (2.05, BOSS TONE STUDIO 2.0.3):
[`knowledge/gx100/README.md`](knowledge/gx100/README.md).

## Make it yours
- **Another rig** (other guitar, amp, headphones, PA): add your rig to [`rigs/`](rigs/README.md) (example
  `rigs/2026-12-06-deric-augusto/rig.json`) ([`docs/adapting.md`](docs/adapting.md#another-rig)).
- **Other songs**: create a library `presets/<date>-<name>/` with your bank map, research the songs in
  its `tones/`, design and release ([`docs/adapting.md`](docs/adapting.md#other-songs-or-styles)).
- **Same pedal**: [`knowledge/gx100/`](knowledge/gx100/), `spec/` and `tools/` work as they are.

## Status
- **Effects**: all 83 verified: 7 byte by byte on the pedal, the others against BOSS TONE STUDIO
  2.0.3's effect definitions ([`docs/verification.md`](docs/verification.md)).
- **Presets**: [`presets/2026-12-06-deric-augusto-rock-br-fr-tones/`](presets/2026-12-06-deric-augusto-rock-br-fr-tones/README.md), 196
  presets in banks U01-U49, designed and reviewed; first listening test on the pedal pending.
- **Next**: import test in BOSS TONE STUDIO, then listening bank by bank
  ([`rigs/2026-12-06-deric-augusto/calibration.md`](rigs/2026-12-06-deric-augusto/calibration.md)).

## License
| Part | License |
|---|---|
| Code: `tools/`, `tests/` | [MIT](LICENSE) |
| Everything else: documents, knowledge base, drawings, blueprints, presets, `spec/` tables, READMEs, `CLAUDE.md` | [CC BY 4.0](LICENSE-CC-BY-4.0) |

Reuse and adapt anything, also in your own projects, with credit to this repository.

## Disclaimer
Personal, non-commercial project, not affiliated with or endorsed by BOSS, Roland, Fender, Marshall or
Vox. Product names are trademarks of their owners and are used only to identify the equipment; the
licenses above cover only this project's original work, not those trademarks. Manuals, factory presets
and BOSS TONE STUDIO files are not included: get them from the official links above. The drawings and
blueprints are original illustrations, and the presets in `presets/` are original work.
