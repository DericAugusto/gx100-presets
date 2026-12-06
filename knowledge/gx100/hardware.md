# BOSS GX-100 hardware and system

Updated 2026-12-06. Sources: boss.info product, specification and update pages; Reference Manual and
Parameter Guide (v2.00 content). Items marked (unofficial) come from retailers or forums.

## Overview
| Item | Value |
|---|---|
| Released | March 2022 |
| Amp modelling | AIRD: 23 guitar amps, 9 bass amps (since firmware 2.00) |
| Effects | 83 effect block types; BOSS advertises 170 effects (154 at launch) |
| Per memory | Up to 15 blocks incl. 2 amps, plus DIVIDER/MIXER, SEND/RETURN, PHRASE LOOP |
| Speakers | 13 cabinet types with mic simulation, 16 user IR slots (WAV, via BTS IR Loader) |
| Memories | 200 user (U01-1 .. U50-4) + 100 presets |
| Display | 480 x 272 colour touch screen |
| Audio | 48 kHz, AD 24-bit, DA 32-bit, 32-bit float processing |
| Looper | 38 s mono, 19 s stereo |
| Tuner | Mono chromatic, +/-0.1 cent (polyphonic mode removed in 2.04) |
| Size, weight | 460 x 193 x 73 mm (94 mm with pedal), 3.5 kg |
| Power | Adaptor PSB-1U (supplied, 9 V 2 A, centre negative), unit draws 1.2 A |

## Jacks and connectors
`#` is the part number on the blueprint [`blueprints/gx-100.svg`](blueprints/gx-100.svg) (cite as `GX-100 #28 INPUT`).

| # | Jack | Type | Use | Level, impedance |
|---|---|---|---|---|
| 28 | INPUT | 1/4" phone | Guitar or bass | -10 dBu nominal, +18 dBu max, 1 MOhm |
| 30, 29 | OUTPUT L/MONO, R | 1/4" phone x2 | Amp, mixer, recorder (L alone = mono) | -10 dBu or +4 dBu (OUTPUT SETTING, both jacks), 1 kOhm out, load 10 kOhm or more |
| 31 | PHONES | stereo 1/4" phone | Headphones | -10 dBu, 44 Ohm out, load 44 Ohm or more |
| 32, 34 | SEND, RETURN | 1/4" phone | Effects loop block, 4-cable method | -10 dBu; SEND 1 kOhm out, load 10 kOhm or more; RETURN 1 MOhm, +8 dBu max |
| 33 | GND LIFT | switch | Lift if the loop causes hum | |
| 35 | AMP CTL 1, 2 | one 1/4" TRS jack (two circuits; tip/ring split not confirmed) | Switch amp channels (AMP CTL1/2 in each memory) | |
| 36 | CTL 3, 4/EXP 2 | 1/4" TRS | External expression pedal (EV-5, EV-30, FV-500L/H) or footswitch (FS-5U, FS-5L, FS-6, FS-7) | |
| 37, 38 | MIDI OUT, IN | 5-pin DIN (photo and BOSS figure; the spec gives no type) | MIDI control, program change, clock | |
| 39 | Bluetooth ADAPTOR | dedicated connector, rear panel | BT-DUAL adaptor (fitted on the user's unit): audio streaming and app editing | |
| 40 | USB (COMPUTER) | Type B | Audio interface (playback MAIN 1-2, DRY 3-4), MIDI, BOSS TONE STUDIO, firmware update | 48 kHz |
| 41 | POWER | switch | Power on/off (AUTO OFF after 20 min by factory default) | |
| 42 | DC IN | adaptor jack (5.5 x 2.1 mm per retailer) | PSB-1U, 9 V 2 A, centre negative (Roland support); unit draws 1.2 A | |
| 45, 43, 44 | Ground terminal, cord hook, security slot | rear panel | Earth connection; holds the adaptor cord; anti-theft lock | |

Rear order, seen from behind (pedal end on the left): #45 ground terminal, #28 INPUT, #29 OUTPUT R,
#30 L/MONO, #31 PHONES, #32 SEND, #33 GND LIFT, #34 RETURN, #35 AMP CTL 1, 2, #36 CTL 3, 4/EXP 2,
#37 MIDI OUT, #38 IN, #39 Bluetooth adaptor, #40 USB, #41 POWER, #42 DC IN, #43 cord hook, #44
security slot. Panel controls (#1-27) and what they do: blueprint parts table and `operation.md`.

There is no AUX input (use USB or BT-DUAL for backing tracks).

## Connection setups and OUTPUT SELECT (system setting)
| Setup | Wiring | OUTPUT SELECT |
|---|---|---|
| Amp front input | OUTPUT L/MONO -> amp INPUT | "<amp> INPUT" type |
| Amp return (recommended by BOSS) | OUTPUT -> amp FX RETURN / power amp in | "<amp> RETURN" type |
| Mixer, PA, recording, headphones | OUTPUT L/R or PHONES | LINE/PHONES (+4 dBu for line gear) |
| 4-cable method | INPUT <- guitar; SEND -> amp INPUT; amp FX SEND -> RETURN; OUTPUT -> amp FX RETURN | Place SEND/RETURN where the amp preamp should be; usually no AIRD PREAMP |

OUTPUT SELECT values, OUTPUT SETTING (-10 dBu for amps), GLOBAL EQ, input settings and every other
system setting, with the steps to change them: `operation.md`. None of them is stored in memories.

Power on: GX-100 first, then the amp; off in reverse order.

## Firmware history (System Program)
| Version | Date | Changes relevant to presets |
|---|---|---|
| 1.00-1.13 | 2022-2023 | Launch (23 amps incl. bass, 154 effects) and fixes |
| 2.00 | Sep 2024 | Amps X-ULTRA, X-OPTIMA, X-TITAN; 6 bass amps; mics RBN121, BLEND A/B/C; effects SD-1, DS-1, SLICER, HUMANIZER, FEEDBACKER, SITAR SIM, AUTO WAH; presets P04-1..P05-4 |
| 2.01-2.03 | Oct-Dec 2024 | Fixes (user IR, SOLO SW, carryover) |
| 2.04 | Mar 2026 | Polyphonic tuner removed; OUTPUT SELECT off without amp block |
| 2.05 | May 2026 | SHIMMER REVERB and SHIMMER DELAY louder; FILTER MODE fix on memory change |

BOSS TONE STUDIO: 2.0.0 (Sep 2024, IR Loader), 2.0.3 (Mar 2026, requires system 2.04+).
Update: hold WRITE at power-on, copy files to the "GX-100" USB drive.

## Not confirmed
USB recording channel count (playback MAIN 1-2 and DRY 3-4 is documented), AMP CTL 1, 2 tip/ring split,
DC plug size, preset numbering P01-1..P25-4.
