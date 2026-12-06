# User's gear: guitar and amplifier

Updated 2026-12-06. Sources: Fender and Marshall documents (official), Fuzzfaced spec database, retailer
and forum pages (unofficial, marked). The guitar model is inferred from its serial prefix (MX = Mexico,
18 = 2018); confirm it with the checks below.

## Guitar: Fender Stratocaster HSS, made in Mexico, 2018
2018 is the year the Player Series replaced the Standard Series (Player announced June 2018).
**Most likely a Player Stratocaster HSS** (every MX18 HSS found in listings is a Player; inference).

### Confirm the model (30 seconds)
| Check | Player HSS (likely) | Standard HSS (possible) |
|---|---|---|
| Frets | 22 | 21 |
| Bridge | 2-point tremolo (2 pivot posts) | Vintage tremolo, 6 screws in a row |
| Headstock logo | Thin "spaghetti" logo | Large black CBS-style logo |
| Position 1, turn each tone knob | Tone 2 changes the sound | Neither changes it |

### Player Stratocaster HSS (2018-2024)
Source: Fender service manual 014-4522/4523 Rev. B (2018). Part numbers `Strat #n` refer to
[`blueprints/stratocaster-hss.svg`](blueprints/stratocaster-hss.svg) (fret positions and wiring are there too).

| Item | Spec |
|---|---|
| Pickups | Bridge `Strat #13`: Player Series Alnico 2 humbucker ("Shawbucker" in Fender's parts list). Neck `#11`, middle `#12`: Player Series Alnico 5 single coils (neck north, middle south) |
| Output (Fender service manual) | Humbucker 7.6 kOhm, neck 7.44 kOhm, middle 8.0 kOhm: humbucker only moderately hotter |
| Controls | Master volume `#15`; Tone 1 `#16` = neck and middle; Tone 2 `#17` = bridge humbucker (in position 2 both tones act); all pots 250k, one .022 uF tone capacitor `#18`; 5-way selector `#14` |
| Body, neck | Alder; maple "Modern C" neck; 25.5" (647.7 mm) scale, 9.5" radius, 22 medium jumbo frets, 42 mm synthetic bone nut |
| Hardware, strings | 2-point synchronized tremolo `#20` with bent steel saddles; factory strings .009-.042 |

| Switch position (1 = bridge) | Pickups | Character |
|---|---|---|
| 1 | Bridge humbucker (both coils) | Hum-free, thickest, most output: riffs, high gain |
| 2 | Middle + one humbucker coil, auto split (inner coil per retailers; Fender's chart does not name it) | Quacky, Strat in-between sound |
| 3 | Middle | Thin, funky single coil |
| 4 | Neck + middle | Classic Strat in-between sound |
| 5 | Neck | Warm, round single coil |

The Standard HSS differs: ceramic pickups (brighter, lower output), Tone 1 = neck, Tone 2 = middle, no
tone control on the bridge humbucker, 21 frets.

### Implications for presets
- There is no bridge single coil: songs recorded on a Strat bridge single coil need position 2 or EQ.
  Each preset memo should say which switch position it was voiced for.
- Single coils hum with gain: use NOISE SUPPRESSOR in driven presets meant for positions 3-5.
- Presets voiced for the neck single coil break up more on the humbucker: lower gain for humbucker riffs.
- The guitar volume knob cleans up crunch presets (one preset for clean and crunch parts).

## GX-100 extras
- BOSS BT-DUAL Bluetooth adaptor installed in the rear Bluetooth ADAPTOR port (user, 2026-12-06): phone
  app "BTS for GX-100" and music streaming work. Steps: `knowledge/gx100/operation.md`, Computers and phones.

## Amplifier: Marshall MG100DFX
Solid-state 1x12 combo, MG "DFX" series (about 2002-2009, unofficial), discontinued. Source: Marshall
MG100DFX/MG100HDFX owner's manual (pages 3-6) and Marshall's MG-100DFX schematic
(dated 2002-05-31, not published by Marshall; facts only), unless marked. Part numbers `MG100DFX #n` refer to
[`blueprints/marshall-mg100dfx.svg`](blueprints/marshall-mg100dfx.svg): 1-24 front and 25-30 rear (the
manual's numbering, rear offset by 24), 31-41 cabinet.

| Item | Spec |
|---|---|
| Power | 100 W RMS into 4 Ohm; one 12" Celestion (reported G12-100MG, unofficial) |
| Channels | Clean (modes Clean, Crunch) and Overdrive (modes OD1, OD2): 4 sounds |
| Effects | Digital FX (DFX, 4 types) and a separate digital reverb |
| Effects loop | **Parallel**, after the preamp and before DFX and reverb (schematic); EFFECTS LOOP MIX is a dual-gang pot that crossfades dry and RETURN |
| Input impedance | INPUT 1 MOhm, CD IN 5.6 kOhm (stereo, summed to mono); emulated output +4 dBV, before MASTER |
| Size, weight | 590 x 526 x 277 mm, 22.4 kg (manual; 590 x 253 x 270 mm, 12.8 kg is the MG100HDFX head); closed back |

### Front panel (`MG100DFX #1-24`, manual numbering)
| # | Control | Type | Function |
|---|---|---|---|
| 1 | INPUT | Jack | Guitar input |
| 2 | Clean GAIN | Knob | Clean mode: clean to mild bluesy breakup. Crunch mode: '70s crunch to JCM800-style roar |
| 3 | CLEAN/CRUNCH | Push switch | Out = Clean, in = Crunch |
| 4 | Clean BASS | Knob | Warmth and low end; works with FDD |
| 5 | Clean MIDDLE | Knob | Down = hollow, up = more body |
| 6 | Clean TREBLE | Knob | Brightness and cut |
| 7 | CHANNEL SELECT | Push switch | Out = Clean channel, in = Overdrive. Disabled while the footswitch is plugged in |
| 8 | OD LED | LED | Red = Overdrive channel active |
| 9 | Overdrive GAIN | Knob | Low = classic rock and blues, high = hard rock, soloing |
| 10 | OD1/OD2 | Push switch | Out = OD1, in = OD2 (more gain) |
| 11 | Overdrive BASS | Knob | Low end; works with FDD |
| 12 | Overdrive MIDDLE | Knob | Down = hollow, up = more body |
| 13 | Overdrive TREBLE | Knob | Top-end sizzle and definition |
| 14 | Overdrive CONTOUR | Knob | Mids: 0 = traditional, woody; middle = heavier; 10 = scooped, modern |
| 15 | Overdrive VOLUME | Knob | Overdrive channel level (the clean channel has none) |
| 16 | DFX PRESET/ADJUST | Knob, 4 segments | CHR/DLY (adjusts delay time), DLY (delay time), CHR (speed; max = vibrato), FLG (speed; max = vibrato) |
| 17 | FX LEVEL | Knob | DFX wet level, after the loop (printed FX LEVEL, like the rear switch) |
| 18 | REVERB LEVEL | Knob | Reverb wet level, after the loop (not switchable by the footswitch) |
| 19 | EFFECTS LOOP MIX | Knob | Fully clockwise = only the RETURN signal (no dry), fully anticlockwise = dry |
| 20 | MASTER VOLUME | Knob | Power amp level, after the line-out tap; keeps the channel balance |
| 21 | FDD | Push switch | In = on: Frequency Dependent Damping, valve-amp-like speaker response |
| 22 | CD IN | Jack | Headphone output of a player, to play along; joins the mixer after the loop |
| 23 | EMULATED LINE OUT / HEADPHONES | Jack | Speaker-emulated output for recording or headphones; MASTER at 0 for silence |
| 24 | POWER | Switch, LED | On/off |

### Rear panel (`MG100DFX #25-30`; manual rear items 1-6)
| # | Item | Function |
|---|---|---|
| 25 | MAINS INPUT | Power cable (voltage per region, printed below it; fuse T1.6AL for 230 V, T3.15AL for 100/117 V) |
| 26 | LOUDSPEAKER | Internal speaker jack, printed INTERNAL (4 Ohm), minimum total impedance 4 Ohm |
| 27 | FX RETURN | Input from an effects unit's output: **the GX-100 connects here** |
| 28 | FX SEND | Output to an effects unit's input (not used in this setup) |
| 29 | FX LEVEL | Switch printed +4dBV / -10dBV: out = +4dBV (rack units), in = -10dBV (pedals, this rig) |
| 30 | FOOTSWITCH | Supplied 2-button footswitch (PEDL-90004 per listings): left = channel, right = DFX on/off |

### What still acts with the GX-100 in FX RETURN
Signal order (schematic): INPUT -> preamp (#2-15) -> FX SEND tap -> EFFECTS LOOP MIX (#19, dry vs
RETURN) -> DFX (#16, #17) and reverb (#18) in parallel -> mixer (+ CD IN #22) -> line out tap (#23) ->
MASTER VOLUME (#20) -> power amp with FDD (#21) -> speaker.
- Bypassed: the preamp controls #2-15 (with LOOP MIX fully clockwise no dry signal passes).
- Acting: FX LEVEL switch #29, LOOP MIX #19, DFX #16-17, REVERB LEVEL #18, MASTER VOLUME #20, FDD #21.
  Keep FX LEVEL #17 and REVERB LEVEL #18 at 0 and FDD off so the GX-100 preset defines the sound;
  the Marshall reverb can still be added on purpose.

## External Vox wah with the GX-100
The user's wah: **V847-A** (buffered, so it doesn't load the Strat when off; chosen for value: the V845
has no buffer, the V846-HW costs about twice as much). Sources: wah research 2026-12-06,
Vox site (vendor), reviews (unofficial), PRM p.46, p.70-71, REF p.92. Part numbers `Vox #n` refer to
[`blueprints/vox-v847a-wah.svg`](blueprints/vox-v847a-wah.svg).

- Jacks: INSTRUMENT `Vox #7` on the right side (from the guitar), AMPLIFIER `#6` on the left (to the
  GX-100), as printed on the top. DC 9V `#8`: centre negative; its side is not confirmed by Vox.
- Power: 9 V adaptor or 9 V battery `#15`; the battery is connected only while a plug is in INSTRUMENT,
  so unplug it after playing. No battery door: remove the 4 screws in the rubber feet `#14` to open the
  bottom cover `#13`. Battery life about 100 h (Vox).
- Wah on/off: press the treadle `#1` fully toe down until the toe switch `#11` clicks.
- Size 102 x 252 x 75 mm (toe down, with feet), 1.673 kg with battery.

| Model | Bypass (unofficial except V846-HW) |
|---|---|
| V846-HW | True bypass, battery only (vendor) |
| V847-A | Buffered input (Vox), not true bypass (unofficial) |
| V845 | Neither: may load the guitar slightly when off |

| | A: before the GX-100 (default) | B: in the GX-100 SEND/RETURN loop |
|---|---|---|
| Wiring | Guitar -> wah INSTRUMENT `Vox #7`; wah AMPLIFIER `#6` -> GX-100 INPUT `GX-100 #28` | GX-100 SEND `#32` -> wah INSTRUMENT; wah AMPLIFIER -> GX-100 RETURN `#34` |
| Position | Before every block (classic: before drive) | Where the SEND/RETURN block sits (before or after drive, per memory) |
| Sound | Inductor wah sees the pickups, as designed (general knowledge) | Fed by the 1 kOhm SEND buffer: usually thinner, narrower sweep (general knowledge) |
| Setup | None | SEND/RETURN block ON, MODE NORMAL, levels at unity (`knowledge/gx100/operation.md`) |

Avoid two wahs: memories meant for the external wah have no WAH block, and in CONTROL FUNCTION set EXP1
to FOOT VOL (with a FOOT VOLUME block) or OFF, and the toe switch to another function. Factory presets
use EXP1 = FV/WAH and toe switch = WAH (PRM p.119). WAH functions only appear when a WAH block is in the
chain.

Alternative without the pedal: the internal WAH block, WAH TYPE VO WAH (models the Vox V846), PEDAL
MIN/MAX for the sweep, EXP1 = WAH or FV/WAH. WAH is not yet verified in `spec/effects.json`.

## Connecting the GX-100 to the MG100DFX
BOSS recommends feeding an input that is not coloured by a preamp (a RETURN jack). No BOSS OUTPUT SELECT
matches a solid-state Marshall; TUBE COMBO 112 is the closest cabinet (1x12) by analogy (inference).

| | A: amp FX RETURN (chosen by the user) | B: amp INPUT, clean channel (not used) |
|---|---|---|
| Wiring | GX-100 OUTPUT L/MONO -> MG FX RETURN | GX-100 OUTPUT L/MONO -> MG INPUT |
| GX-100 OUTPUT SELECT | TUBE COMBO 112 RETURN (compare JC-120 RETURN) | TUBE COMBO 112 INPUT (compare JC-120 INPUT) |
| Marshall settings | LOOP MIX fully clockwise, FX LEVEL switch -10dBV, volume with MASTER | Clean mode, GAIN about 2-3, EQ at 5, FDD off, digital FX and reverb off |
| AIRD PREAMP SP TYPE | OFF (the real speaker is the cabinet) | OFF |
| Pros | Bypasses the Marshall preamp: GX-100 amps sound as modelled | Simple, always works |
| Cons | Marshall tone knobs inactive (no dry leakage expected at full MIX: crossfade pot, schematic) | Marshall preamp colours every preset; hot presets can push it into breakup |

A third option, the 4-cable method, uses the Marshall channels for drive and the GX-100 for pedals and
time effects; it needs the Marshall footswitch for channels and suits this project poorly.

For headphones or recording from the GX-100: OUTPUT SELECT LINE/PHONES and SP TYPE ON. Don't use the
Marshall's emulated line out for GX-100 tones.

## Setup chosen (2026-12-05)
Connection A: GX-100 into the Marshall FX RETURN, OUTPUT SELECT TUBE COMBO 112 RETURN. The Marshall
preamp is bypassed so each preset's AIRD PREAMP model defines the tone; the Marshall adds only its
power amp and speaker. Every preset sets AIRD PREAMP SP TYPE to OFF.

### Setup steps (menus in `knowledge/gx100/operation.md`; part numbers from `blueprints/`)
1. Both units off, Marshall MASTER VOLUME `MG100DFX #20` at 0.
2. Cables: guitar `Strat #19` -> wah INSTRUMENT `Vox #7`; wah AMPLIFIER `Vox #6` -> GX-100 INPUT
   `GX-100 #28`; GX-100 OUTPUT L/MONO `GX-100 #30` -> Marshall FX RETURN `MG100DFX #27`. Leave GX-100
   OUTPUT R `#29`, SEND `#32`, RETURN `#34` and the Marshall INPUT `MG100DFX #1` empty.
3. Marshall rear FX LEVEL switch `MG100DFX #29`: pressed in, -10dBV.
4. Power on the GX-100 (`GX-100 #41`), then the Marshall (`MG100DFX #24`); off in reverse order.
5. GX-100 [IN/OUT SETTINGS] `GX-100 #14` > <OUTPUT SELECT> (knob [2] `#3`) > knob [4] `#5`: TUBE COMBO 112 RETURN.
6. GX-100 [IN/OUT SETTINGS] > <OUTPUT SETTING>: -10 dBu.
7. GX-100 [IN/OUT SETTINGS] > <INPUT SETTINGS>: GUITAR, SENS so the yellow peak just flashes.
8. Marshall: EFFECTS LOOP MIX `MG100DFX #19` fully clockwise, FX LEVEL knob `#17` and REVERB LEVEL `#18`
   at 0, FDD `#21` off, raise MASTER VOLUME `#20` slowly.
9. Volume: [OUTPUT LEVEL] `GX-100 #15` on the GX-100 and MASTER VOLUME `MG100DFX #20` on the Marshall.

## To confirm with the user
1. Guitar model (checks above) and whether the pickups are original.
2. RETURN check by ear: with LOOP MIX full, no dry signal should be audible, and the Marshall reverb,
   DFX and FDD should act on the GX-100 sound (schematic); confirm on the real amp.
