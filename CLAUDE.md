# GX-100 preset knowledge repo (personal project, public)
Goal: turn text descriptions of a sound into GX-100 presets by editing .tsl liveset files.

## Rules
- NEVER modify the user's backup (`backups/`). Slot 200 (" RUmine?") is protected.
- Nothing is sent to the pedal (no SysEx). The user imports OUT.tsl in BOSS TONE STUDIO (LIBRARIAN) and writes it to the pedal.
- Before writing a preset run `tools/gx100_cli.py context SLOT` and follow the checklist in `docs/building.md`. Build with `tools/gx100_cli.py build BACKUP PRESETS.json OUT.tsl`, always run `tools/validate_tsl.py OUT.tsl`.
- Work bank by bank: the user listens on the pedal and gives corrections before the next bank.
- Slot numbers and names come from the approved bank map in `docs/presets.md` (names max 16 ASCII chars).
- Every effect in `spec/effects.json` is `verified`: 7 on the pedal (`source: hardware`), the others against BOSS TONE STUDIO 2.0.3's effect definitions (`source: tone-studio`, `docs/verification.md`). Use the GX-100's full range for the closest match to the original (user decision 2026-12-06); raw values as in `knowledge/effect-parameters.md`.
- `spec/*.json` and `knowledge/effect-parameters.md` are generated: edit `tools/make_spec.py` and rerun it.
- Code: clean code practices; working, efficient, simple and easy to read. English, 2-space indentation, no em dash. Run `python -m unittest discover tests` after changes.
- Docstrings: Sphinx style (`:param:`, `:returns:`, `:raises:`), pertinent information only (no restating the code).
- Commits: technical format. Header `type(scope): imperative summary` (max 72 chars; types feat, fix, refactor, docs, test, chore), blank line, body as a bullet list (`- `) of the main changes and added files, one short straightforward item each, wrapped at 72.
- Never commit Roland documents (manual PDFs), BOSS TONE STUDIO files (`local/tone-studio/`), the user's backups or factory presets: link the official pages instead. Licenses: code MIT, everything else CC BY 4.0 (README). The README drawings are original (`tools/make_images.py`); no product photos.

## Docs (the project)
- `docs/project.md`: setup, user files, open questions.
- `docs/presets.md`: what the user wants, bank map (200 names), song list.
- `docs/building.md`: PRESETS.json format and build workflow.
- `docs/verification.md`: how to verify effects, hardware tests waiting for results.

## Knowledge (the pedal; index, versions and sources in `knowledge/README.md`)
- `knowledge/effect-parameters.md`: every effect, slot order, values, raw encoding.
- `knowledge/sound-design.md`: amp, pedal and effect models for target tones.
- `knowledge/tsl-format.md`: every block and byte of a memory.
- `knowledge/controls.md`: footswitches, expression pedal, assigns.
- `knowledge/hardware.md`: jacks, connections, firmware history.
- `knowledge/operation.md`: using the pedal and Tone Studio: panel, memories, system settings, import, backup.
- `knowledge/gear.md`: user's guitar and amp, connection to the GX-100.
- `knowledge/preset-design.md`: how to design presets from the tone research (conventions, checks, agents).
- `knowledge/method.md`: how to change the equipment or research new artists (brief, review checklist).
- `knowledge/rig.json` (rules the build enforces) and `knowledge/rig-calibration.md` (listening corrections: record them after each bank).
- `knowledge/tones/`: original guitar tone of each song and style (gear, studio, confidence, sources); read the song's file before building its preset.
- `knowledge/blueprints/`: technical SVG drawings of each device (generated: edit `tools/blueprints/` and run `tools/make_blueprints.py`). Cite parts by their number, e.g. `GX-100 #28 INPUT` (convention in `knowledge/README.md`); numbers are stable.
