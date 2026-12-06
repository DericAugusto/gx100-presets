# Deric Augusto's rig (2026-12-06)

The equipment between the guitar and the speaker that the presets of
[`../../presets/2026-12-06-deric-augusto-rock-br-fr-tones/`](../../presets/2026-12-06-deric-augusto-rock-br-fr-tones/README.md)
are made for. A library names its rig in its bank map (`- Rig:`); the folder name carries the date
and the owner's name. Another owner adds a folder `rigs/<date>-<owner>/`
([`../../docs/adapting.md`](../../docs/adapting.md#another-rig)); the GX-100 knowledge in
[`../../knowledge/gx100/`](../../knowledge/gx100/README.md) stays valid.

## This rig
| Device | Model | Role |
|---|---|---|
| Guitar | Fender Stratocaster HSS, made in Mexico 2018 (probably Player series) | Position 1 = bridge humbucker ... 5 = neck |
| Wah | Vox V847-A | Before the GX-100, rocked by foot where a preset says so |
| Processor | BOSS GX-100 with BT-DUAL adaptor, edited with BOSS TONE STUDIO on Windows (USB driver 1.0.1); system and Tone Studio versions in [`knowledge/gx100/README.md`](../../knowledge/gx100/README.md) | All the tone: amp models, pedals, effects |
| Amplifier | Marshall MG100DFX, fed through its FX RETURN | Power amp and 1x12 speaker only (its preamp is bypassed) |

## Files
[`gear.md`](gear.md) (every device and setup step), [`rig.json`](rig.json) (today AIRD PREAMP SP TYPE
OFF: the Marshall speaker is the real cabinet), [`calibration.md`](calibration.md),
[`blueprints/`](blueprints/); what each holds: [`../README.md`](../README.md#what-a-rig-folder-holds).

## Blueprints
Parts are cited as **device #number name** ([`../README.md`](../README.md#blueprint-references)):

| Prefix | Blueprint | Numbers |
|---|---|---|
| `GX-100` | [`knowledge/gx100/blueprints/gx-100.svg`](../../knowledge/gx100/blueprints/gx-100.svg) | 1-27 top panel, 28 and up rear and sides |
| `MG100DFX` | [`blueprints/marshall-mg100dfx.svg`](blueprints/marshall-mg100dfx.svg) | 1-24 front panel and 25-30 rear (the manual's numbering), 31 and up cabinet |
| `Strat` | [`blueprints/stratocaster-hss.svg`](blueprints/stratocaster-hss.svg) | Guitar parts, controls and wiring |
| `Vox` | [`blueprints/vox-v847a-wah.svg`](blueprints/vox-v847a-wah.svg) | Wah parts, jacks and power |

## Your pedal export (local, never committed)
`backups/GX-100_backup.tsl`: a liveset exported from the pedal (LIBRARIAN > [Import] > [GX-100], then
[Export] > [FILE]); every build starts from it. In this rig's export (internal name
`backup_2026-11-28`) memories 1-100 are the BOSS factory presets, 101-199 repeat 1-99, and 200
(" RUmine?", U50-4) is the owner's own memory: the build never writes it.

## Open questions
- Guitar: Player or Standard HSS, and original pickups (checks in [`gear.md`](gear.md)).
- RETURN check by ear on the Marshall: no dry signal at full LOOP MIX; reverb, DFX and FDD act on the
  GX-100 sound (expected from the schematic, [`gear.md`](gear.md)).

## Sources
| Source | Edition | Used for |
|---|---|---|
| Fender service manual, Player Strat HSS 014-4522/4523 ([PDF](https://www.fmicassets.com/Damroot/Original/10001/SM_014452XXXX_Player_Strat_HSS_Rev_A.pdf)) | Rev. B, 2018-04 | Guitar parts, wiring, switch chart, pickups ([`gear.md`](gear.md), [`blueprints/`](blueprints/)) |
| Marshall MG100DFX/MG100HDFX owner's manual (no longer published by Marshall) | read 2026-12-06 | Amp controls, rear panel, specs |
| Vox V845/V847 owner's manual ([PDF](https://voxamps.com/wp-content/uploads/support/WahV845_V847_OM_EFGS1.pdf)) and V847 product page | read 2026-12-06 | Wah jacks, power, battery, size |
