# GX-100 controls: footswitches, expression pedal, assigns

Updated 2026-12-06. Sources: MIDI Implementation ver.2.04, Parameter Guide 03, factory presets,
BOSS TONE STUDIO 2.0.3 definitions (option lists, address map, assign target table; verified
2026-12-06, code T). Byte positions: `tsl-format.md`. Confidence codes as in `README.md`.

## Hardware controls (V)
- 8 footswitches (numbers from [`blueprints/gx-100.svg`](blueprints/gx-100.svg)): BANK DOWN `GX-100 #18`,
  BANK UP `#19`, 1-4 `#21-24`, CTL1 = C1 `#25`, CTL2/TUNER `#20`. Long press CTL2 toggles memory/manual mode.
- EXP1 `#17`: built-in pedal with toe switch (EXP1 SW, indicator `#16`). EXP2 / CTL3,4: external
  TRS jack `#36`. AMP CTL 1, 2: TRS jack `#35`.
- Memory mode: switches 1-4 select memories. Manual mode: switches 1-4 act as stomp switches
  (MANUAL 1-4 functions or assigns with sources MAN 1-4).

## Per-memory controller functions (common bytes 16-49)
Each controller has a fixed function, used when its system PREF is MEMORY (D). Lists, ranges and
orders confirmed by Tone Studio (T). Tone Studio 2.0.3 labels PFX as **WAH** (same index) and shows
the EXP functions as OFF, FOOT VOL, WAH, FV/WAH, FV+TU, FV+TU/WAH in one of its lists; the builder
uses the labels below. A new memory gets NUM/BANK functions 1, CUR NUM and MANUAL OFF, CTL2 TUNER/MAN,
other CTL and EXP1 SW OFF, EXP1 FV/PEDAL FX, EXP2 OFF, all modes TOGGLE (T).

| List | Values |
|---|---|
| NUMFUNC (NUM 1-4; index 1 = BANK DOWN/UP for the bank switches) | 0 OFF, 1 own number, 2 MEMORY -1, 3 MEMORY +1, 4 BPM TAP, 5 TUNER, 6 MEMORY/MAN, 7 TUNER/MAN, 8 MAN/TUNER, 9 AMP CTL 1, 10 AMP CTL 2, 11 PFX, 12 DIV CH.SEL, 13 SEND/RETURN, 14 LOOP CTL, 15 LOOP STOP, 16 LOOP CLEAR, 17 MIDI START |
| CNUMFUNC (CUR NUM, MANUAL 1-4) | 0 OFF, 1 BPM TAP, 2 TUNER, 3 MEMORY/MAN, 4 TUNER/MAN, 5 MAN/TUNER, 6 AMP CTL 1, 7 AMP CTL 2, 8 PFX, 9 DIV CH.SEL, 10 SEND/RETURN, 11 LOOP CTL, 12 LOOP STOP, 13 LOOP CLEAR, 14 MIDI START |
| CTLFUNC (CTL 1-4, EXP1 SW) | 0 OFF, 1 BANK DOWN, 2 BANK UP, 3 MEMORY -1, 4 MEMORY +1, 5 BPM TAP, 6 TUNER, 7 MEMORY/MAN, 8 TUNER/MAN, 9 MAN/TUNER, 10 AMP CTL 1, 11 AMP CTL 2, 12 PFX, 13 DIV CH.SEL, 14 SEND/RETURN, 15 LOOP CTL, 16 LOOP STOP, 17 LOOP CLEAR, 18 MIDI START |
| EXPFUNC (EXP1, EXP2) | 0 OFF, 1 FOOT VOL, 2 PEDAL FX, 3 FV/PEDAL FX, 4 FV+TUNER, 5 FV+TUNE/PFX |
| MODE (all switches) | 0 TOGGLE, 1 MOMENT |

PEDAL FX = the first pedal-type effect in the chain (WAH, PEDAL BEND, ...). If the chain has several,
the first one (or the one on branch A) is used (D).

## Assigns (20 per memory)
An assign makes a SOURCE move one TARGET parameter between MIN and MAX.

SOURCE (byte 14): 0-3 NUM 1-4, 4-7 MAN 1-4, 8 CUR NUM, 9 BANK DOWN, 10 BANK UP, 11-14 CTL 1-4,
15 EXP 1 SW, 16 EXP 1, 17 EXP 2, 18 INT PDL, 19 WAVE PDL, 20 INPUT, 21-51 CC#1-31, 52-83 CC#64-95 (T).

INT PDL TRIGGER (byte 18): 0 MEM CHANGE, 1-4 NUM 1-4, 5-8 MAN 1-4, 9 CUR NUM, 10 BANK DOWN,
11 BANK UP, 12-15 CTL 1-4, 16 EXP 1 SW, 17-19 EXP 1 PDL-LO/MID/HI, 20 EXP 2, 21-83 CC as above (T).
MEM CHANGE works only since firmware 2.04 (bug fix).

WAVE RATE note values (byte 16, 101-118): double whole, dotted whole, whole, dotted half, triplet whole,
half, dotted quarter, triplet half, quarter, dotted 8th, triplet quarter, 8th, dotted 16th, triplet 8th,
16th, dotted 32nd, triplet 16th, 32nd (T: 2/1, 1/1D, 1/1, 1/2D, 1/1T, 1/2, 1/4D, 1/2T, 1/4, 1/8D,
1/4T, 1/8, 1/16D, 1/8T, 1/16, 1/32D, 1/16T, 1/32).

### Target index (bytes 2-5) (T, F)
TARGET = index into one table of 741 (effect, parameter) pairs (Tone Studio's assign target table,
verified 2026-12-06); TARGET FX ITEM (byte 1) names the fxItem.
- 0 = no target. 1 = ON/OFF of the effect in TARGET FX ITEM (most factory assigns).
- Every parameter of every effect is assignable: target = first index of the effect + slot index.
  Checked for all 82 effects with parameters; the only exception is FOOT VOLUME (485 PEDAL POSITION
  = slot 3, 486 VOLUME MIN = slot 0, 487 VOLUME MAX = slot 1, 488 CURVE = slot 2).
- TARGET MIN and MAX use the parameter's raw values (`effect-parameters.md`): option lists in stored
  order, tempo-synced values above the numeric maximum.
- 693-698 MASTER: MEMORY LEVEL, BPM, KEY, INPUT SETTING, AMP CTL1, AMP CTL2. 699 TUNER ON/OFF.
  700 MIDI CC#, 701 MIDI PC# (send MIDI with bytes 29-44). 702-740: SLICER and later effects.

First index of each effect (all 82 confirmed by Tone Studio):

| First index | Effects (first index of each) |
|---|---|
| 2-162 | AC GUITAR SIM 2, AC RESONANCE 6, SLOW GEAR 10, BASS SLOW GEAR 13, DEFRETTER 16, BASS DEFRETTER 23, WAH 28, BASS WAH 34, TOUCH WAH 39, BASS TOUCH WAH 47, COMPRESSOR 55, X COMPRESSOR 61, X BASS COMP 67, BOOSTER 73, OVERDRIVE 81, BASS OVERDRIVE 89, X OVERDRIVE 96, X BASS OVERDRIVE 103, X DISTORTION 110, METAL DISTORTION 117, BASS METAL DISTORTION 125, DISTORTION 132, BASS DISTORTION 140, FUZZ 148, BASS FUZZ 156 |
| 163-482 | AIRD PREAMP 163, AIRD BASS PREAMP 182, NOISE SUPPRESSOR 201, DIVIDER 204, MIXER 215, PARAMETRIC EQ 220, GRAPHIC EQ 231, CHORUS 242, BASS CHORUS 266, PRIME CHORUS 273, OVERTONE 283, DELAY 291, DELAY PLUS 297, ANALOG DELAY 322, SPACE ECHO 334, SHIMMER DELAY 347, TWIST 361, WARP 368, REVERB 372, REVERB PLUS 381, SHIMMER REVERB 398, TERA ECHO 418, FLANGER 426, BASS FLANGER 434, PRIME FLANGER 442, BASS PRIME FLANGER 456, PAN 470, PEDAL BEND 475, BASS PEDAL BEND 480 |
| 485-740 | FOOT VOLUME 485, HARMONIST 489, BASS HARMONIST 522, OCTAVE 555, POLY OCTAVE 558, BASS OCTAVE 561, CLASSIC VIBE 564, PHASER 568, BASS PHASER 576, PRIME PHASER 584, PRIME BASS PHASER 599, SCRIPT PHASER 614, PITCH SHIFTER 618, BASS PITCH SHIFTER 631, RING MODULATOR 644, ROTARY 650, TREMOLO 660, VIBRATO 667, PRIME VIBRATO 672, S-BEND 679, BASS S-BEND 683, PHRASE LOOP 687, SEND/RETURN 688, SLICER 702, HUMANIZER 709, FEEDBACKER 717, SITAR SIM 726, AUTO WAH 733 |

Example: CTL1 toggles a delay in fxItem 6: SW 1, TARGET FX ITEM 5, TARGET 1, MIN 0, MAX 1 (stored
32768, 32769), SOURCE 11, MODE 0 (TOGGLE). Same pattern as the factory presets (F).

## What factory presets do (F)
- EXP1 = FV/PEDAL FX, EXP1 SW = PFX (toe switch toggles volume and wah): 95 of 100.
- 4-7 assigns per memory, nearly all effect ON/OFF from MAN 1-4 (sources 4-7) and CTL1 (source 11).

## Recipes for built presets
Supported by the builder through the preset key `controls` (`docs/building.md`).
- Volume pedal: put a FOOT VOLUME in the chain and set `"exp1": "FOOT VOL"` (common byte 32 = 1), or
  `"FV/PEDAL FX"` (3) with a WAH too.
- Wah on the pedal: put a WAH in the chain, `"exp1": "PEDAL FX"` (2), or `"FV/PEDAL FX"` with
  `"exp1_sw": "PFX"` (byte 31 = 12) so the toe switch selects volume or wah.
- Effect on a footswitch: `"switches": [{"source": "CTL1", "toggle": "ANALOG DELAY"}]` writes the factory
  pattern above (TARGET 1, MIN 0, MAX 1, SOURCE 11) and sets CTL1's own function to OFF, as factory
  presets do (one exception: memory 76 keeps CTL1 = BPM TAP with a CTL1 assign).
- Solo boost on CTL1: a switch toggling a BOOSTER item. A parameter target such as AIRD PREAMP SOLO SW
  (index 163 + 8 = 171) is not supported by the builder yet.
- Without `controls` the builder copies common from the template (memory 200: EXP1 OFF, CTL1 LOOP CTL)
  and clears all assigns.
