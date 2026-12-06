# Preset design guide
Updated 2026-12-06. How to turn the tone research into GX-100 presets (PRESETS.json), for a person or
an AI agent. Used to build the 200-memory library; the build steps are in `docs/building.md`.

You design BOSS GX-100 presets (PRESETS.json) for a group of banks. Goal set by the user: each preset
sounds as close as possible to the ORIGINAL studio recording of its song, using everything the GX-100
offers, on the user's real rig, and is practical live.

## Read first
- `CLAUDE.md` (rules; English; no em dash character, plain hyphen only).
- `docs/building.md` (PRESETS.json format including `controls`, `source`, `notes`, sheet keys
  `song`, `guitar`, `live`; the checklist for each preset).
- `presets/u01-led-zeppelin.json`: the worked example and the target quality (read its notes).
- `knowledge/gear.md` (the rig), `knowledge/sound-design.md` (what each GX-100 model emulates),
  `knowledge/controls.md`.
- For each of your slots run `python tools/gx100_cli.py context Uxx-n` (tone research, rig rules,
  calibration, parameters of the effects named in the hints). Read the whole tone file of your group
  too. Parameters and options of any effect: `grep -n -A 25 "^### <EFFECT>" knowledge/effect-parameters.md`
  or `spec/effects.json` (`slots`, `values`) and `spec/enums.json`.

## The rig
Strat HSS (position 1 = bridge Alnico 2 humbucker, 2 = humbucker inner coil + middle, 3 = middle,
4 = middle + neck, 5 = neck; single coils Alnico 5) -> Vox V847-A wah (real pedal, buffered bypass) ->
GX-100 -> Marshall MG100DFX FX RETURN (solid-state 1x12 power amp and speaker; its preamp is bypassed).
AIRD PREAMP SP TYPE OFF is applied by the build (`knowledge/rig.json`): no cabinet simulation, so the
mic settings do not matter.

## Effects (user decision 2026-12-06: use the GX-100's full potential)
- Every effect type is `verified` (2026-12-06): 7 on the pedal (`source: hardware`), the others
  against BOSS TONE STUDIO's own definition (`source: tone-studio`). Use any of them when the
  original needs it; `allow_unverified` is no longer needed.
- Limits: chain at most 15 items, at most 2 AIRD PREAMP per memory.
- FEEDBACKER: feedback is applied only while TRIGGER is ON ([parameter guide v2.00, FEEDBACKER](https://static.roland.com/manuals/gx-100_parameter_v200/en-US/96275211157990795.html));
  TRIGGER OFF (the Tone Studio default) gives nothing. Store TRIGGER ON and switch the block itself.
  MODE NORMAL follows the played pitch (DEPTH only); MODE OSC uses RISE TIME, FEEDBACK, OCT and VIB.
  CHORUS / PRIME CHORUS PRE-DELAY is in half milliseconds (14 = 7 ms).

## Conventions for the whole library
- Template: `"template_memory": 200`, `"protected_slots": [200]`, `"clear_assigns": true`.
- Names exactly as in `docs/presets.md` (the build refuses others).
- Every preset: `memory_level` 100; a FOOT VOLUME (VOLUME MIN 0, MAX 100, CURVE NORMAL, PEDAL POSITION
  100) after the amp and EQ, before delay and reverb; `controls`: `exp1` FOOT VOL, `exp1_sw` OFF.
- CTL1 (`switches`): one meaningful live toggle per preset (solo push, delay, modulation, the song's
  second sound). Keep the level jump small. Several switches may share CTL1.
- Wah: a rocked wah (solos, rhythm wah) = the user's REAL Vox pedal, no WAH block; say so in `live`.
  A parked/fixed wah tone (e.g. Money for Nothing, Starman) = an internal WAH block with a fixed PEDAL
  POSITION; EXP1 stays FOOT VOL.
- Levels: reference = U01 (AIRD LEVEL about 65 for rhythm). Solo presets louder by PARAMETRIC EQ LEVEL
  +3 dB (dB is predictable), not by guessing AIRD LEVEL. Clean amps: keep perceived level similar and
  say "match by ear" in notes.
- Lessons from the U01 review: vintage tones need less gain than you think (keep pick attack); noise
  suppressor THRESHOLD 15-25 for low/medium gain (do not cut sustain tails), 30-45 only for high gain
  metal; X DISTORTION as a boost needs low DRIVE; the Strat lacks Les Paul low-mid weight (PARAMETRIC
  EQ low-mid +2/+3 around 315-500 Hz, LOW CUT 80-100 Hz for the 1x12); avoid stacking boomy settings.
- Notes must flag disputed/unknown facts and approximations (things the GX-100 cannot do: talk box,
  guitar synth, 12-string, mandolin...). `source`: the tone file path with `#` and the song heading.
- Open choices in `docs/project.md` (Feeling Good, Musica Urbana, Marvin, U40 songs, AM EXTRA, FR EXTRA,
  Alagados...): follow the proposal in the tone file and say so in `notes`. Undefined slots in your
  range: design them from the tone file proposal and explain the choice in `notes`.

## Output and checks
- One PRESETS.json per group of banks in `presets/` (e.g. `presets/u05-u08-dire-straits-floyd.json`).
- Check each file alone in a scratch folder (never `out/` or `backups/`):
  `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/<file>.json <tmp>/<file>.tsl --mode only_new`,
  `python tools/validate_tsl.py <tmp>/<file>.tsl`, `python tools/gx100_cli.py sheet presets/<file>.json <tmp>/<file>.md`.
  Fix every error, then reread every preset against its tone section once more (self-review).
- The whole library: `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/ out/gx100-library/gx100-library.tsl`
  and `python tools/gx100_cli.py sheet presets/ out/gx100-library/gx100-library.md`.
- After the user's listening test: corrections to `knowledge/rig-calibration.md` and the preset JSON.

## Running the design with AI agents
What worked for the library (2026-12): one agent per group of banks (2-6 banks, one or two tone
files), a strong reasoning model for design judgment, at most 5 at once, each reading this guide; the
main session reviews, then one independent reviewer agent checks the presets against the research
(given the files, not the designer's conclusions) and its proposals are applied before delivery.
