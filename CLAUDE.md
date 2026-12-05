# GX-100 preset knowledge repo (personal, private)
Goal: turn text descriptions of a sound into GX-100 presets by editing .tsl liveset files.

## Rules
- NEVER modify the user's backup (`backups/`). Slot 200 (" RUmine?") is protected.
- Nothing is sent to the pedal (no SysEx). The user imports OUT.tsl in BOSS TONE STUDIO (LIBRARIAN) and writes it to the pedal.
- Build with `tools/gx100_cli.py build BACKUP PRESETS.json OUT.tsl`, always run `tools/validate_tsl.py OUT.tsl`.
- Work bank by bank: the user listens on the pedal and gives corrections before the next bank.
- Slot numbers and names come from the approved bank map in `docs/presets.md` (names max 16 ASCII chars).
- Use only effects with `slot_order_verified` in `spec/effects.json`: COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR, PARAMETRIC EQ, ANALOG DELAY, REVERB. Others need a comparison with a real preset first (`docs/verification.md`).
- `spec/effects.json`, `fx_types.json`, `enums.json` are generated: edit `tools/make_spec.py` and rerun it.
- Code: clean code practices; working, efficient, simple and easy to read. English, 2-space indentation, no em dash. Run `python -m unittest discover tests` after changes.
- Docstrings: Sphinx style (`:param:`, `:returns:`, `:raises:`), pertinent information only (no restating the code).
- Commits: technical format. Header `type(scope): imperative summary` (max 72 chars; types feat, fix, refactor, docs, test, chore), blank line, body as a bullet list (`- `) of the main changes and added files, one short straightforward item each, wrapped at 72.
- Roland data must not be redistributed; keep this repo private.

## Docs
- `docs/project.md`: hardware, user files, open questions.
- `docs/presets.md`: what the user wants, bank map (200 names), song list.
- `docs/tsl-format.md`: decoded .tsl format.
- `docs/building.md`: PRESETS.json format and build workflow.
- `docs/verification.md`: what is verified, hardware tests waiting for results.
- `docs/sources.md`: data sources and licensing.
