# Designing presets

Updated 2026-12-06. How to turn the tone research into GX-100 presets (presets files, `*.json`), for a
person or an AI agent. The conventions of a library (rig, levels, wah, worked example) are in its
`presets/<date>-<name>/conventions.md`; the build steps and the file format are in
[`building.md`](building.md).

## Read first
- `CLAUDE.md` (rules; English; no em dash character, plain hyphen only).
- [`building.md`](building.md): the presets file format (`controls`, `source`, `notes`, sheet keys
  `song`, `guitar`, `live`) and the checklist for each preset.
- The library's `presets/<date>-<name>/conventions.md` and its worked example.
- The library's rig (bank map line `- Rig:`, a folder of [`../rigs/`](../rigs/README.md)), [`../knowledge/gx100/sound-design.md`](../knowledge/gx100/sound-design.md)
  (what each GX-100 model emulates), [`../knowledge/gx100/controls.md`](../knowledge/gx100/controls.md).
- For each slot run `python tools/gx100_cli.py context Uxx-n` (tone research, rig rules, calibration,
  parameters of the effects named in the hints). Read the whole tone file of the group too.
  Parameters and options of any effect: `grep -n -A 25 "^### <EFFECT>" knowledge/gx100/effect-parameters.md`
  or `spec/effects.json` (`slots`, `values`) and `spec/enums.json`.

## Effects (decision 2026-12-06: use the GX-100's full potential)
- Every effect type is `verified` (2026-12-06): 7 on the pedal (`source: hardware`), the others
  against BOSS TONE STUDIO's own definition (`source: tone-studio`). Use any of them when the
  original needs it; `allow_unverified` is no longer needed.
- Limits: chain at most 15 items, at most 2 AIRD PREAMP per memory.
- FEEDBACKER: feedback is applied only while TRIGGER is ON ([parameter guide v2.00, FEEDBACKER](https://static.roland.com/manuals/gx-100_parameter_v200/en-US/96275211157990795.html));
  TRIGGER OFF (the Tone Studio default) gives nothing. Store TRIGGER ON and switch the block itself.
  MODE NORMAL follows the played pitch (DEPTH only); MODE OSC uses RISE TIME, FEEDBACK, OCT and VIB.
- CHORUS / PRIME CHORUS PRE-DELAY is in half milliseconds (14 = 7 ms).

## Every preset
- Notes flag disputed or unknown facts and approximations (things the GX-100 cannot do: talk box,
  guitar synth, 12-string, mandolin...). `source`: the tone file path with `#` and the song heading.
- Names exactly as in the library's bank map (the build refuses others).

## Output and checks
- One presets file per group of banks in the library folder.
- Check each file alone in a scratch folder (never `out/` or `backups/`), with the build and sheet
  commands of [`building.md`](building.md) (`--mode only_new`). Fix every error, then reread every preset
  against its tone section once more (self-review).
- Release the whole library ([`building.md`](building.md)) and add a line to its build log.
- After a listening test: corrections to the library's `presets/<date>-<name>/corrections.md` and the preset file.

## Listening corrections
First moves for common complaints, one or two at a time, in small steps (the user listens again):

| Complaint | Try first | Then |
|---|---|---|
| Too fizzy, harsh | AIRD PREAMP GAIN down 10-15; PRESENCE or TREBLE down | PARAMETRIC EQ HIGH CUT lower (8 -> 6.3 kHz) |
| Too quiet or too loud against the others | PARAMETRIC EQ LEVEL in 1-2 dB steps (predictable) | AIRD PREAMP LEVEL, then match by ear |
| Boomy, muddy | PARAMETRIC EQ LOW CUT higher; BASS down | Less low-mid boost |
| Thin | PARAMETRIC EQ low-mid +2/+3 dB around 315-500 Hz | BASS up |
| Too much gain, no pick attack | GAIN down; drive pedal DRIVE down | A lower-gain AIRD PREAMP type |
| Noise between notes / tails cut off | NOISE SUPPRESSOR THRESHOLD up / down | RELEASE |

A correction may depart from a library convention (for example a solo at +5 dB instead of +3): the
line in `presets/<date>-<name>/corrections.md` records why, and it wins over the convention for that slot.

## Running the design with AI agents
What worked for the first library (2026-12): one agent per group of banks (2-6 banks, one or two tone
files), a strong reasoning model for design judgment, at most 5 at once, each reading this guide and the
library conventions; the main session reviews, then one independent reviewer agent checks the presets
against the research (given the files, not the designer's conclusions) and its proposals are applied
before delivery.
