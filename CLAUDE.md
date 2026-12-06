# GX-100 preset knowledge repo (personal project, public)
Goal: turn text descriptions of a sound into GX-100 presets by editing .tsl liveset files.

## Rules
- NEVER modify the user's backup (`backups/`). Slot 200 (" RUmine?") is protected.
- Nothing is sent to the pedal (no SysEx). The user imports OUT.tsl in BOSS TONE STUDIO (LIBRARIAN) and writes it to the pedal.
- Before writing a preset run `tools/gx100_cli.py context SLOT` and follow the checklist in `docs/building.md`. Presets live in a dated library folder `presets/<date>-<name>/` (list in `presets/README.md`); release it with `tools/gx100_cli.py release BACKUP presets/<date>-<name>` (writes `out/<date>-<name>/`, log it in the library README; a new version renames the folder to the new date with `git mv`), always run `tools/validate_tsl.py` on the result.
- Work bank by bank: the user listens on the pedal and gives corrections before the next bank.
- Slot numbers and names come from the library's approved bank map (`presets/<date>-<name>/bank-map.md`, names max 16 ASCII chars).
- Every effect in `spec/effects.json` is `verified`: 7 on the pedal (`source: hardware`), the others against BOSS TONE STUDIO 2.0.3's effect definitions (`source: tone-studio`, `docs/verification.md`). Use the GX-100's full range for the closest match to the original (user decision 2026-12-06); raw values as in `knowledge/gx100/effect-parameters.md`.
- `spec/*.json` and `knowledge/gx100/effect-parameters.md` are generated: edit `tools/make_spec.py` and rerun it.
- Code: clean code practices; working, efficient, simple and easy to read. English, 2-space indentation, no em dash. Run `python -m unittest discover tests` after changes.
- Docstrings: Sphinx style (`:param:`, `:returns:`, `:raises:`), pertinent information only (no restating the code).
- Commits: technical format. Header `type(scope): imperative summary` (max 72 chars; types feat, fix, refactor, docs, test, chore), blank line, body as a bullet list (`- `) of the main changes and added files, one short straightforward item each, wrapped at 72.
- Never commit Roland documents (manual PDFs), BOSS TONE STUDIO files (`local/tone-studio/`), the user's backups or factory presets: link the official pages instead. Licenses: code MIT, everything else CC BY 4.0 (README). The README drawings are original (`tools/make_images.py`); no product photos.

## Layout (general vs personal: `docs/adapting.md`)
General, for any GX-100:
- `docs/`: how to use the repo. `building.md` (workflow, presets file format, checks), `designing-presets.md` (general method, effect rules, agents), `researching-tones.md` (tone research template, confidence, sources), `adapting.md` (another rig, other songs, research brief, listening loop), `verification.md` (how effects were verified, hardware tests waiting for results).
- `knowledge/gx100/`: the pedal (index, versions, sources in `knowledge/gx100/README.md`). `effect-parameters.md` (every effect, slot order, values, raw encoding), `sound-design.md` (models for target tones), `tsl-format.md` (every byte of a memory), `controls.md`, `hardware.md`, `operation.md`.
- `tools/`, `spec/`, `tests/` (with a sample rig and library in `tests/fixtures/`).

Personal, one folder per owner, named with the date and the owner (the user: `deric-augusto`):
- `rigs/<date>-<owner>/`: the user's equipment (`rigs/README.md`). `gear.md` (guitar, Marshall, Vox wah, connections), `rig.json` (rules the build enforces, rig lines of the preset sheet), `calibration.md` (global listening corrections), `blueprints/` (Marshall, Strat, Vox; the GX-100 sheet is in `knowledge/gx100/blueprints/`; generated: edit `tools/blueprints/`, run `tools/make_blueprints.py`; cite parts by number, e.g. `GX-100 #28 INPUT`; numbers are stable).
- `presets/<date>-<name>/`: a library (`presets/README.md`): `bank-map.md` (what the user wants, 200 slot names, songs, open choices, library settings: rig, tone research, protected memories), `tones/` (original guitar tone of each song and style: gear, studio, confidence, sources; read the song's file before building its preset), `conventions.md` (how its presets are designed), `corrections.md` (listening corrections by bank: record them after each bank), `README.md` (files, build log), the presets files (`*.json`).
- Every file reference must resolve (a test checks it); no personal paths in tracked files (a test checks it) and no secrets.
