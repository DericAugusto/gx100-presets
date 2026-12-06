# GX-100 Presets

**Describe a sound in words, get a BOSS GX-100 preset.** This repository turns text descriptions of
guitar tones (a song, an artist, a style) into ready-to-load presets for the BOSS GX-100, by writing
the liveset files (`.tsl`) that BOSS TONE STUDIO imports. The goal is a library of 200 presets, one per
memory of the pedal, each one as close as possible to the studio recording of its song.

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
  A["Sound description<br/>song, artist, tone"] --> B["Preset definition<br/>presets/*.json"]
  B --> C["Builder<br/>tools/gx100_cli.py build"]
  C --> D["Validator<br/>tools/validate_tsl.py"]
  D --> E["Liveset<br/>out/*.tsl"]
  E --> F["BOSS TONE STUDIO<br/>LIBRARIAN import"]
  F --> G["GX-100<br/>U01-1 to U50-4"]
  G -. "listen, correct, next bank" .-> A
```

1. **Describe** the target sound. The knowledge base (`knowledge/`) maps it to amp models, pedals and
   effect settings.
2. **Define** the preset in `presets/*.json`: slot, name and effect chain.
3. **Build and validate** the liveset: values, ranges and memory layout are checked before writing.
4. **Import** the `.tsl` in BOSS TONE STUDIO (LIBRARIAN) and write it to the pedal. Nothing is sent to
   the pedal from this repository.
5. **Listen and correct**, then move to the next bank.

## The gear
| | Equipment | Role | Official links |
|:---:|---|---|---|
| <img src="docs/images/gx-100.svg" width="200" alt="BOSS GX-100"> | **[BOSS GX-100](knowledge/blueprints/gx-100.svg)**<br/>Guitar effects processor, firmware 2.05, with the BT-DUAL Bluetooth adaptor | Makes the whole tone: amp models, pedals, effects | [Product](https://www.boss.info/global/products/gx-100/) · [Manuals](https://www.boss.info/global/support/by_product/gx-100/owners_manuals/) · [Updates](https://www.boss.info/global/support/by_product/gx-100/updates_drivers/) · [BT-DUAL](https://www.boss.info/global/support/by_product/bt-dual/owners_manuals/) |
| <img src="docs/images/stratocaster-hss.svg" width="200" alt="Fender Stratocaster HSS"> | **[Fender Stratocaster HSS](knowledge/blueprints/stratocaster-hss.svg)**<br/>Made in Mexico, 2018 (Player series) | Bridge humbucker, middle and neck single coils | [Product](https://shop.fender.com/en-DE/electric-guitars/stratocaster/player-stratocaster-hss/0144522500.html) · [Manuals](https://support.fender.com/hc/en-us/articles/43339315080859-Fender-Guitar-Service-Manuals) |
| <img src="docs/images/marshall-mg100dfx.svg" width="200" alt="Marshall MG100DFX"> | **[Marshall MG100DFX](knowledge/blueprints/marshall-mg100dfx.svg)**<br/>100 W solid-state 1x12 combo | Power amp and speaker, fed through its FX RETURN | [Owner's manual](https://www.manualslib.com/manual/99252/Marshall-Amplification-Mg100dfx.html) (third-party copy; Marshall no longer hosts it) |
| <img src="docs/images/vox-wah.svg" width="200" alt="Vox wah pedal"> | **[Vox V847-A wah](knowledge/blueprints/vox-v847a-wah.svg)**<br/>Classic wah pedal, buffered bypass | Classic wah before the GX-100 (the GX-100 also models it: VO WAH) | [Product](https://voxamps.com/product/v847-wah-pedal/) · [Manual](https://voxamps.com/wp-content/uploads/support/WahV845_V847_OM_EFGS1.pdf) |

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
every control of each device: [`knowledge/gear.md`](knowledge/gear.md).

## Quick start
```sh
python tools/gx100_cli.py describe backups/GX-100_backup.tsl          # list memory names
python tools/gx100_cli.py describe backups/GX-100_backup.tsl 200      # show one memory
python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/u01.json out/u01.tsl
python tools/validate_tsl.py out/u01.tsl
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
| Path | Content |
|---|---|
| [`docs/`](docs/) | The project: goals, bank map and song list, build workflow, verification status |
| [`knowledge/`](knowledge/) | The pedal and the gear, dated and sourced (index: [`knowledge/README.md`](knowledge/README.md)) |
| [`spec/`](spec/) | Effect tables used by the builder, generated by `tools/make_spec.py` |
| [`presets/`](presets/) | Preset definitions (`*.json`) |
| [`tools/`](tools/) | Preset builder (`gx100.py`, `gx100_cli.py`, `validate_tsl.py`, `make_spec.py`) and drawing scripts; see [`tools/README.md`](tools/README.md) |
| [`tests/`](tests/) | Unit tests; `tests/hardware/` holds small `.tsl` files to try on the pedal ([`tests/README.md`](tests/README.md)) |
| `backups/`, `out/` | Your pedal export and build output: local only, never committed |

## Knowledge base
| File | Read it for |
|---|---|
| [`effect-parameters.md`](knowledge/effect-parameters.md) | Every effect: parameters, values, storage order |
| [`sound-design.md`](knowledge/sound-design.md) | Which amp, pedal and effect models give a target tone |
| [`tsl-format.md`](knowledge/tsl-format.md) | Every block and byte of a memory in a `.tsl` file |
| [`controls.md`](knowledge/controls.md) | Footswitches, expression pedal, assigns |
| [`operation.md`](knowledge/operation.md) | Using the pedal, BOSS TONE STUDIO, phones and computers |
| [`hardware.md`](knowledge/hardware.md) | Jacks, connections, firmware history |
| [`gear.md`](knowledge/gear.md) | The guitar, the Marshall, the wah and how they connect |
| [`method.md`](knowledge/method.md) | How the knowledge is built: change the equipment, research new artists |
| [`rig-calibration.md`](knowledge/rig-calibration.md) | Listening corrections for this rig |
| [`tones/`](knowledge/tones/) | The original guitar tone of every song in the bank map: gear, studio, sources |
| [`blueprints/`](knowledge/blueprints/) | Technical drawings of each device: views, dimensions, every control and jack |

Everything is checked against firmware 2.05 and BOSS TONE STUDIO 2.0.3 (see the firmware coverage in
[`knowledge/README.md`](knowledge/README.md)).

## Status
- **Effects**: 7 verified byte by byte (COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR,
  PARAMETRIC EQ, ANALOG DELAY, REVERB); 58 more match every factory preset. Details:
  [`docs/verification.md`](docs/verification.md).
- **Presets**: bank map of all 200 memories approved ([`docs/presets.md`](docs/presets.md)); built and
  tuned bank by bank.
- **Next**: first import test on the pedal, then bank U01.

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
