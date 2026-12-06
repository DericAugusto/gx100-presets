# GX-100 .tsl format

Updated 2026-12-06. Sources: MIDI Implementation ver.2.04 (block layout), BOSS TONE STUDIO 2.0.3
definitions (address map, effect definitions, chain editor; read 2026-12-06), the user's backup (checks).
Status per item: verified (V), Tone Studio 2.0.3 definitions (T), factory data (F), documented (D),
inferred (I). See `README.md`. "Default" = the value Tone Studio gives a new memory.

## File (V)
- JSON, written compact on one line by Tone Studio: `{"name", "formatRev": "0000", "device": "GX-100",
  "data": [[memory, ...]]}` with 1 to 200 memories. `tools/gx100.py` reads and rewrites it byte for byte.
- Memory: `{"memo": "", "paramSet": {"User_patch%<block>": ["2-digit hex", ...]}}`.
- Every array element is one 7-bit byte (00-7F). Array index = linear offset in the block
  (MIDI address `HH LL` = `HH*128 + LL`).
- 43 blocks per memory: `common` (129), `led` (28), `assign(1)`..`assign(20)` (45 each), `efct` (62),
  `fxItem(1)`..`fxItem(20)` (179 each).

## Multi-byte values (V)
One nibble per byte, most significant first: 2 bytes = 0-255, 4 bytes = 0-65535, 8 bytes = 32 bits.
Effect parameters and assign MIN/MAX are signed: stored = value + 32768.

## common (129 bytes)
| Bytes | Content | Values |
|---|---|---|
| 0-15 | Name (V, T) | ASCII 32-126, space padded, 16 chars max; default "INIT MEMORY" |
| 16-21 | Function of NUM 1-4, BANK DOWN, BANK UP (T) | NUMFUNC 0-17, see `controls.md`; default 1 (own number / bank) |
| 22-26 | Function of CUR NUM, MANUAL 1-4 (T) | CNUMFUNC 0-14; default 0 OFF |
| 27-31 | Function of CTL 1-4, EXP1 SW (T, F) | CTLFUNC 0-18; default 0 OFF, CTL2 8 (TUNER/MAN) |
| 32-33 | Function of EXP1, EXP2 (T, F) | EXPFUNC 0-5: 0 OFF, 1 FOOT VOL, 2 PEDAL FX, 3 FV/PEDAL FX, 4 FV+TUNER, 5 FV+TUNE/PFX; default EXP1 3, EXP2 0 |
| 34-49 | Mode of the switches above, same order (T) | 0 TOGGLE, 1 MOMENT |
| 50-52 | Reserved in Tone Studio's map (T); the MIDI Implementation puts INPUT SETTING at 50 (D) | Factory: 0, 0, 1. Keep the template's bytes |
| 53-104 | MEMORY MIDI 1-4, 13 bytes each (T) | CH 1 byte (0 OFF, 1-16); BANK MSB, BANK LSB, PC#, CC1# 2 nibbles each; CC1 value 1 byte (0-127); CC2# 2 nibbles; CC2 value 1 byte. 2-nibble fields: 0 OFF, then 1-128 (BANK, CC# = value 0-127; PC# = 1-128) |
| 105-108 | Play screen knob 1-4: fx item (T) | 0-19 |
| 109-124 | Play screen knob 1-4: parameter (T) | 4 nibbles, 0-740 assign target index; default knob 4 = 693 (MEMORY LEVEL) |
| 125-128 | Reserved (T) | 0 |

Factory presets (F): 95 use EXP1 = 3 (FV/PEDAL FX) with EXP1 SW = 12 (PFX). The user's memory 200 has
EXP1 = 0 (OFF) and CTL1 = 15 (LOOP CTL). Whether these per-memory functions apply depends on the
system PREF setting (MEMORY or SYSTEM) of each controller.

## led (28 bytes)
Bytes 0-19 reserved (0) (T). Bytes 20-27: "ON OFF STATE", 32-bit value (8 nibbles) (T); bitmask of
latched switch states: bit 1-4 NUM 1-4, 5 BANK DOWN, 6 BANK UP, 7-10 CTL 1-4, 11 CUR NUM, 12 EXP SW
(D, F). No per-memory LED colour exists (D, T).

## assign(1..20) (45 bytes each)
| Bytes | Content | Values |
|---|---|---|
| 0 | SW (V, T) | 0 OFF, 1 ON |
| 1 | TARGET FX ITEM (T, F) | 0-19 = fxItem 1-20 holding the target |
| 2-5 | TARGET (T, F) | 4 nibbles, 0-740 target index (see `controls.md`) |
| 6-9, 10-13 | TARGET MIN, MAX (T, F) | 4 nibbles, value + 32768 (-32768..32767), inside the target's range; default 0, 1 |
| 14 | SOURCE (T, F) | 0-83, see `controls.md`; default 11 (CTL 1) |
| 15 | MODE (T, F) | 0 TOGGLE, 1 MOMENT |
| 16-17 | WAVE PEDAL rate, waveform (T) | rate 0-100 or 101-118 note values (2/1 first); 0 SAW, 1 TRI, 2 SINE; default 20, TRI |
| 18-20 | INTERNAL PEDAL trigger, time, curve (T) | trigger 0-83; time 0-100; 0 LINEAR, 1 SLOW RISE, 2 FAST RISE; default 12 (CTL 1), 30, LINEAR |
| 21-24, 25-28 | ACT RANGE LO, HI (T, F) | 4 nibbles. Tone Studio edits them in steps of 128 (display 0-127): LO 0-16128, HI 128-16256, HI at least LO + 128. Factory assigns store 0 and 16383 (full range) |
| 29-30 | MIDI CH, CC# (T) | 0 SYSTEM, 1-16; 0-127 |
| 31-38 | MIDI CC VALUE MIN, MAX (T) | 4 nibbles each, 0-16383; default 0, 16383 |
| 39 | MIDI CC TWO BYTE MODE (T) | 0 OFF, 1 ON (was listed as reserved) |
| 40 | MIDI PC# (T) | stored 0-127 = PC 1-128 |
| 41-44 | MIDI BANK MSB, LSB (T) | 2 nibbles each: 0 OFF, 1-128 = bank 0-127 |

An assign is applied only if all its values are consistent (MIN/MAX in range, ACT HI >= ACT LO).

## efct (62 bytes)
| Bytes | Content | Values |
|---|---|---|
| 0-1 | MEMORY LEVEL (V, T) | 2 nibbles, 0-200 (default and factory: 100) |
| 2-5 | BPM (V, T) | 4 nibbles, 400-2500 = 40.0-250.0 x10 (default 1200) |
| 6 | KEY (T) | 0-11: C(Am), Db(Bbm), D(Bm), Eb(Cm), E(C#m), F(Dm), F#(D#m), G(Em), Ab(Fm), A(F#m), Bb(Gm), B(G#m) |
| 7-8 | AMP CTL1, AMP CTL2 (T) | 0 OFF, 1 ON |
| 9 | CARRYOVER (T) | 0 OFF, 1 ON; default ON |
| 10 | TEMPO HOLD (T) | 0 OFF, 1 ON (per memory) |
| 11 | INPUT SENS (T) | 0-100; default 50 |
| 12 | CHAIN TOP (V, T) | item + 1 (0 = none) |
| 13-61 | NEXT of item 0-48 (V, T) | next item + 1; 0 = end of chain |

### Effect chain (V, F)
- The chain is a linked list over items 0-48; items 0-19 are `fxItem(1..20)`.
- Unused items point to themselves (byte 13+i = i+1); this is what Tone Studio writes.
- Limits enforced by Tone Studio's chain editor (T, same as the pedal's messages in `operation.md`):
  - At most 15 effect blocks. DIVIDER, SPLITTER, MIXER, PHRASE LOOP and SEND/RETURN do not count
    (the specs' "15+3").
  - At most 9 blocks of one type (THE NUMBER OF SAME FX IS LIMITED TO 9). Two PARAMETRIC EQ, two
    NOISE SUPPRESSOR, two COMPRESSOR... are allowed; factory presets have them (F).
  - AIRD PREAMP and AIRD BASS PREAMP: at most 2 together.
  - One DIVIDER (with its SPLITTER and MIXER), one PHRASE LOOP, one SEND/RETURN.
  - DSP load: Tone Studio asks the connected pedal whether a block still fits; there is no offline
    rule, so a `.tsl` cannot be checked for DSP load before loading it (DSP classes: `operation.md`).
- Parallel chain order in the list: pre effects, DIVIDER, branch A, SPLITTER, branch B, MIXER, post
  effects (factory memory 1: ... OVERDRIVE, DIVIDER, AIRD PREAMP, SPLITTER, AIRD PREAMP, MIXER, ...).
  The builder supports serial chains only.

## fxItem(1..20) (179 bytes each)
| Bytes | Content | Values |
|---|---|---|
| 0 | Effect type id (V) | 0-82, see `effect-parameters.md` |
| 1 | ON/OFF (V) | 0, 1 |
| 2 | Duplication number (T, F) | 0 when the type is alone in the chain; 1-9 when it appears more than once (Tone Studio gives each copy the lowest free number, shown as "PEQ 1", "PEQ 2", also in assign and pedal labels). Factory: copies numbered 1, 2 |
| 3+4n .. 6+4n | Parameter slot n, n = 0-43 (V) | 4 nibbles, value + 32768 |

- Slot meanings per type: `effect-parameters.md`. Tone Studio addresses a parameter by its byte
  offset in this block: address 3+4n = slot n (address 1 = ON/OFF).
- `tools/gx100.py` writes duplication number 0 for every item, also for copies of one type. Tone
  Studio would write 1, 2; whether the pedal needs it is unknown (I: probably a display label only).
- Slots past the type's last parameter keep data of the previously selected type (F): ignore on read,
  write zeros. Items not in the chain also keep old data.

## Encoding rules (summary)
- Numeric parameters: raw = displayed value, signed (F, 41 parameters show negative raw values).
  Exception: AC GUITAR SIM LOW/HIGH store 0..100 for -50..+50 (F).
- Decimal parameters: raw = value x 10 (V for REVERB TIME, Tone Studio for the others), except
  CHORUS and PRIME CHORUS PRE-DELAY: half milliseconds, raw 0-80 = 0.0-40.0 ms (Tone Studio).
- Option lists: raw = 0-based index in STORED order (V). Options added by firmware 2.00 are appended
  at the end of their list (V for AIRD TYPE, Tone Studio for MIC TYPE, OVERDRIVE and DISTORTION TYPE).
- Frequencies, Q, cut filters: raw = index in a shared list (V, lists in `effect-parameters.md`).
- Tempo-synced parameters (`, BPM` in the reference): the 18 raw values after the numeric maximum
  select note values (Tone Studio). Rates: 2/1 first (RATE 101 = 2/1, 118 = 1/32); times and
  pre-delays: 1/32 first (DELAY TIME 2001 = 1/32, 2018 = 2/1). STEP RATE: 0 OFF, 1-101 = 0-100.
