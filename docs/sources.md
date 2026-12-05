# Sources and licensing

## Sources
- Roland GX-100 Parameter Guide v2.00, "TARGET list": parameter order per effect (used for fxItem slot order).
- Roland GX-100 MIDI Implementation v2.00: effect type ids (0-82) and block layout.
- The user's own BOSS TONE STUDIO backup (`backups/`): ground truth for the format, enum stored order and default parameter values.
- Not yet used: `bg777-pc.elf` and `effect_parameter.js` from the installed Tone Studio, which hold the official parameter tables (see `docs/project.md`).

All tables derived from these sources live in `tools/make_spec.py`, which generates `spec/effects.json`, `spec/fx_types.json` and `spec/enums.json`. Edit `make_spec.py` and rerun it; do not edit the generated files by hand.

## Licensing
- Roland manuals and liveset files are Roland or user data and must not be redistributed. Keep this repository private.
- Liveset exports (`*.tsl`) are gitignored except the small hand-made hardware tests in `tests/hardware/`.
- Default effect values are learned at build time from the user's backup and are never stored in the repository.
