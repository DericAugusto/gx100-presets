# Verification

Status of every effect is in `spec/effects.json` (`status`) and `knowledge/gx100/effect-parameters.md`.

## Current status (2026-12-06)
Every effect type (83) has `"status": "verified"`; `source` says how:

| Source | Effects | How |
|---|---|---|
| `hardware` (7) | COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR, PARAMETRIC EQ, ANALOG DELAY, REVERB | Memory U50-4 compared byte by byte with Tone Studio screens (2026-11) |
| `tone-studio` (76) | All the others | Compared with BOSS TONE STUDIO 2.0.3's effect definitions (2026-12-06, below) |

The 100 factory presets still fit every range (`tests/test_gx100.py` rechecks this when the backup is
present).

## Tone Studio comparison (2026-12-06)
Every effect was checked against BOSS TONE STUDIO for GX-100 2.0.3 (firmware 2.00 features enabled).
Only facts are kept, in `tools/make_spec.py`; no Tone Studio file is part of this repository.

- Mapping: the fxItem block holds type (byte 0), switch (1), duplication (2), then 44 parameters at
  byte 3+4n, 4 nibbles each, offset 32768 (`knowledge/gx100/tsl-format.md`). This reproduces the slot
  tables of the 7 hardware-verified effects exactly.
- Compared for each effect: slot order (name per slot), raw min/max and option lists. Where Tone
  Studio displays options in another order it gives a display-to-stored index table; the stored
  order is used (it reproduces the hardware-verified AIRD TYPE order).
- Inferred orders settled, all as previously inferred: OVERDRIVE TYPE (SD-1 stored last), DISTORTION
  TYPE (DS-1 last), MIC TYPE (FLAT 4, RBN121 5, BLEND A-C 6-8), PEQ Q (0.5, 1, 2, 4, 8, 16),
  HARMONY (same order; labels now -1oct, UNISON, +1oct).
- Corrected:
  - CHORUS PRE-DELAY, 1:PRE-DELAY, 2:PRE-DELAY and PRIME CHORUS PRE-DELAY store half milliseconds,
    raw 0-80 (was tenths, 0-400). Factory value 8 = 4.0 ms.
  - ANALOG DELAY DIRECT LEVEL is 0-100 (was 0-120).
  - Tempo-synced parameters now have raw ranges: maximum + 18 note values (RATE 0-118, DELAY TIME
    1-2018, ANALOG DELAY TIME 12-1218, PRE-DELAY 0-318). STEP RATE: 0 OFF, 1-101 = 0-100, 0-119.
  - New option lists: X COMPRESSOR and X BASS COMP RATIO (1:1 .. INF:1, 18 steps), MIC POSITION
    (CENTER, 1cm .. 10cm). HARMONIST user scale steps: raw 0-48, 24 = no shift.
- Kept on purpose:
  - REVERB PLUS TYPE 0-6: Tone Studio caps it at 4 (ROOM L) although its label list has 7 entries;
    factory presets use 5 (AMBIENCE) and 6 (SPRING).
  - Labels and names kept from the Parameter Guide where Tone Studio only words them differently:
    GAIN SW `MID` (Tone Studio: MIDDLE), EFFECT LEVEL of the drive effects (LEVEL), DISTORTION DIST
    (DRIVE), SLOW GEAR LEVEL (EFFECT LEVEL), TOUCH WAH FILTER MODE (FILTER), FOOT VOLUME CURVE
    (VOLUME CURVE), CLASSIC VIBE EFFECT LEVEL (LEVEL), SHIMMER REVERB 1:PITCH (PITCH 1).

## How to verify on the pedal
Useful to promote an effect to `hardware`, or when a sound does not match its settings.
1. On the pedal, set the effect in a spare memory with distinctive values (every parameter different).
2. Export the memory with Tone Studio and take screenshots of its parameters.
3. Run `python tools/gx100_cli.py describe BACKUP.tsl N` and compare every value.
4. Add the effect to `HARDWARE` in `tools/make_spec.py`, run it, run the tests.

## Not supported by the builder yet
- Parallel chains (DIVIDER, SPLITTER, MIXER).
- Assigns and controller functions (the template's values are copied; assigns are cleared).

## Hardware tests waiting for results
| File | Question |
|---|---|
| `tests/hardware/import_test.tsl` | Does Tone Studio import an edited `.tsl` and does the pedal play it as intended? |
| `tests/hardware/name_test.tsl` | Does the pedal display show all 16 name characters? |
| Any built preset | Does EXP1 work as a volume pedal per memory (FOOT VOLUME block, common byte 32 set) with the PREF of EXP1 set to MEMORY? |

Record results here when the user reports them.
