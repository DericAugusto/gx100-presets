# GX-100 sound design reference

Updated 2026-12-05. What each model emulates (Parameter Guide 03 descriptions) and how to combine
blocks. Parameters and raw values: `effect-parameters.md`. Model names are given for orientation only.

## Amps (AIRD PREAMP TYPE, stored index)
| Idx | Type | Emulates / character |
|---|---|---|
| 0 | TRANSPARENT | Very flat, wide; acoustic and clean pedal platform |
| 1 | NATURAL | Plain clean |
| 2 | BOUTIQUE | Pick-sensitive crunch |
| 3 | SUPREME | Crunch with 4x12 character |
| 4 | MAXIMUM | Higher-gain vintage Marshall |
| 5 | JUGGERNAUT | Big metal stack |
| 6 | X-CRUNCH | BOSS MDP crunch |
| 7 | X-HI GAIN | BOSS MDP high gain, wide range |
| 8 | X-MODDED | BOSS MDP extreme gain with definition |
| 9 | JC-120 | Roland JC-120 (clean, chorus) |
| 10 | TWIN COMBO | Fender Twin Reverb |
| 11 | DELUXE COMBO | Fender Deluxe Reverb |
| 12 | TWEED COMBO | Fender Bassman 4x10 (tweed) |
| 13 | DIAMOND AMP | VOX AC30 |
| 14 | BRIT STACK | Marshall 1959 (Plexi) |
| 15 | RECTI STACK | Mesa/Boogie Dual Rectifier, modern channel |
| 16 | MATCH COMBO | Matchless DC-30 |
| 17 | BG COMBO | Mesa/Boogie combo (lead) |
| 18 | ORNG STACK | Orange Rockerverb, dirty channel |
| 19 | BGNR UB METAL | Bogner Uberschall |
| 20 | X-ULTRA | BOSS high gain, dense mids (firmware 2.00) |
| 21 | X-OPTIMA | BOSS high gain balanced for a band mix (2.00) |
| 22 | X-TITAN | BOSS tight high gain with edge (2.00) |

Bass amps (AIRD BASS PREAMP): NATURAL BASS (clean), X-DRIVE BASS (MDP), CONCERT (Ampeg SVT), STUDIO BASS
(Markbass Little Mark III), SILVER TUBE (Fender Bassman 100), CLASSIC BLUE (Acoustic 360), SOLID STACK
(Gallien-Krueger 800RB), FAT TUBE (Orange AD200B), DARK DRV (Darkglass B7K).

Amp controls: GAIN 0-120, GAIN SW LOW/MID/HIGH, BRIGHT SW, SAG and RESONANCE -10..+10 (power amp
feel and low-end response), SOLO SW/LEVEL (lead boost inside the amp), DIRECT MIX.

## Cabinet and microphone (inside AIRD PREAMP)
- SP TYPE: OFF, ORIGINAL (the amp's own cabinet), 1x8, 1x10, 1x12, 2x12, 4x10, 4x12, 8x12, bass
  cabinets B1x15, B1x18, B2x15, B4x10, B8x10, USER1-16 (loaded IRs). OFF when feeding a real cabinet
  through an amp RETURN.
- MIC TYPE: DYN57 (SM57), DYN421 (MD 421), CND451 (C451B), CND87 (U87), RBN121 (R-121),
  BLEND A/B/C (SM57 + R-121 mixes: A more 57, B equal, C more 121), FLAT (room sound).
- MIC DISTANCE SHORT/MEDIUM/LONG, MIC POSITION CENTER or 1-10 cm off the speaker centre.

## Drive pedals
| Block | Types (emulates) |
|---|---|
| BOOSTER | MID BOOST (mid push, solos), CLEAN BOOST, TREBLE BOOST (bright) |
| OVERDRIVE | NATURAL OD, WARM OD, BLUES OD (BOSS BD-2), OD-1 (BOSS OD-1), CRUNCH (amp-like), T-SCREAM (Ibanez TS-808), TURBO OD (BOSS OD-2), CENTA OD (Klon Centaur), SD-1 (BOSS SD-1) |
| DISTORTION | DIST, A-DIST (MDP), FAT DS, LEAD DS, RAT (ProCo RAT), GUV DS (Marshall Guv'nor), DIST+ (MXR Distortion+), DS-1 (BOSS DS-1) |
| METAL DISTORTION | METAL DS, METAL ZONE (BOSS MT-2), HM-2 (BOSS HM-2), METAL CORE (BOSS ML-2) |
| FUZZ | OCT FUZZ (octave fuzz), '60S FUZZ (Fuzz Face), MUFF FUZZ (Big Muff) |
| X OVERDRIVE, X DISTORTION | BOSS MDP drives that adapt to each pitch range |

Type lists above are in stored order (checked against BOSS TONE STUDIO, see reference).

## Dynamics, EQ, filters
- COMPRESSOR: BOSS COMP (CS-3), D-COMP (MXR Dyna Comp), ORANGE (Orange Squeezer). X COMPRESSOR: MDP.
- NOISE SUPPRESSOR: THRESHOLD, RELEASE, DETECT (INPUT or NS INPUT).
- PARAMETRIC EQ (4 bands + cuts), GRAPHIC EQ (10 bands 31.5 Hz-16 kHz).
- WAH: CRY WAH (Cry Baby), VO WAH (VOX V846), FAT WAH, LIGHT WAH, 7STRING WAH, RESO WAH.
- TOUCH WAH and AUTO WAH (envelope or LFO filters), HUMANIZER (vowels), SLOW GEAR (volume swells).

## Modulation
CHORUS (MONO, DIR/EFX, STEREO, DUAL), PRIME CHORUS (BOSS wide chorus), CLASSIC VIBE (Uni-Vibe), FLANGER,
PRIME FLANGER, PHASER (4/8/12 stages), PRIME PHASER, SCRIPT PHASER (MXR Phase 90), TREMOLO, VIBRATO,
ROTARY (Leslie), PAN, SLICER, RING MODULATOR, OVERTONE.

## Pitch
OCTAVE, POLY OCTAVE (chords), PITCH SHIFTER, HARMONIST (diatonic harmony in the memory KEY),
PEDAL BEND (whammy on the pedal), S-BEND, FEEDBACKER (sustained feedback; only with TRIGGER ON,
see `docs/designing-presets.md`).

## Delay and reverb
- DELAY (up to 2000 ms), DELAY PLUS (stereo, pan, reverse, dual, ducking), ANALOG DELAY (
  up to 1200 ms), SPACE ECHO (Roland RE-201 tape echo), SHIMMER DELAY, TERA ECHO (dynamic ambience),
  TWIST and WARP (special effects).
- REVERB: HALL S, HALL M, PLATE, ROOM, STUDIO. REVERB PLUS adds ROOM S/L, AMBIENCE, SPRING (amp spring
  reverb) with modulation and ducking. SHIMMER REVERB (octave shimmer; louder since 2.05).

## Simulators
AC GUITAR SIM (electric to acoustic), AC RESONANCE (acoustic body for piezo), SITAR SIM, DEFRETTER
(fretless).

## Building a chain (general practice)
Typical serial order: COMPRESSOR, WAH or pitch, drive pedals, NOISE SUPPRESSOR, AIRD PREAMP, EQ,
modulation, FOOT VOLUME, delay, reverb. This is common practice, not a BOSS rule; the factory presets
use many variations.
