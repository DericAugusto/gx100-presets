# Design conventions of this library

How the presets of this library are designed, on top of the general method in
[`../../docs/designing-presets.md`](../../docs/designing-presets.md). Goal set by the owner: each preset
sounds as close as possible to the ORIGINAL studio recording of its song, using everything the GX-100
offers, on the rig of [`../../rigs/2026-12-06-deric-augusto/README.md`](../../rigs/2026-12-06-deric-augusto/README.md), and is practical live.

## The rig, as the design sees it
Strat HSS (position 1 = bridge Alnico 2 humbucker, 2 = humbucker inner coil + middle, 3 = middle,
4 = middle + neck, 5 = neck; single coils Alnico 5) -> Vox V847-A wah (real pedal, buffered bypass) ->
GX-100 -> Marshall MG100DFX FX RETURN (solid-state 1x12 power amp and speaker; its preamp is bypassed).
AIRD PREAMP SP TYPE OFF is applied by the build ([`../../rigs/2026-12-06-deric-augusto/rig.json`](../../rigs/2026-12-06-deric-augusto/rig.json)): no cabinet
simulation, so the mic settings do not matter.

## Worked example
[`u01-led-zeppelin.json`](u01-led-zeppelin.json): the target quality (read its notes).

## Conventions
- Template: `"template_memory": 200`, `"protected_slots": [200]`, `"clear_assigns": true`.
- Names exactly as in [`bank-map.md`](bank-map.md) (the build refuses others).
- Every preset: `memory_level` 100; a FOOT VOLUME (VOLUME MIN 0, MAX 100, CURVE NORMAL, PEDAL POSITION
  100) after the amp and EQ, before delay and reverb; `controls`: `exp1` FOOT VOL, `exp1_sw` OFF.
- CTL1 (`switches`): one meaningful live toggle per preset (solo push, delay, modulation, the song's
  second sound). Keep the level jump small. Several switches may share CTL1.
- Wah: a rocked wah (solos, rhythm wah) = the owner's REAL Vox pedal, no WAH block; say so in `live`.
  A parked/fixed wah tone (e.g. Money for Nothing, Starman) = an internal WAH block with a fixed PEDAL
  POSITION; EXP1 stays FOOT VOL.
- Levels: reference = U01 (AIRD LEVEL about 65 for rhythm). Solo presets louder by PARAMETRIC EQ LEVEL
  +3 dB (dB is predictable), not by guessing AIRD LEVEL. Clean amps: keep perceived level similar and
  say "match by ear" in notes.
- Lessons from the U01 review: vintage tones need less gain than you think (keep pick attack); noise
  suppressor THRESHOLD 15-25 for low/medium gain (do not cut sustain tails), 30-45 only for high gain
  metal; X DISTORTION as a boost needs low DRIVE; the Strat lacks Les Paul low-mid weight (PARAMETRIC
  EQ low-mid +2/+3 around 315-500 Hz, LOW CUT 80-100 Hz for the 1x12); avoid stacking boomy settings.
- Open choices of [`bank-map.md`](bank-map.md) (Feeling Good, Musica Urbana, Marvin, U40 songs, AM
  EXTRA, FR EXTRA, Alagados...): follow the proposal in the tone file and say so in `notes`. Undefined
  slots: design them from the tone file proposal and explain the choice in `notes`.
- After a listening test: corrections in [`corrections.md`](corrections.md) and in the preset file.
