# Verification status

## Verified
- File structure (43 blocks per memory, block sizes, 7-bit hex bytes): the user's full backup validates with 0 errors.
- Parameter slot order for COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR, PARAMETRIC EQ, ANALOG DELAY and REVERB: memory U50-4 (" RUmine?") was compared byte by byte with Tone Studio screenshots of the same memory.
- Enum stored order for AIRD PREAMP TYPE differs from the manual order; the stored order is in `spec/enums.json`.

## Not verified
- Slot order of every other effect in `spec/effects.json` (`"slot_order_verified": false`). To verify one: configure a memory on the pedal with distinctive values, export it, run `python tools/gx100_cli.py describe BACKUP.tsl N`, compare with the screenshots, then add the effect to `VERIFIED` in `tools/make_spec.py` and rerun it.
- Index-based parameters (EQ frequencies, cut filters): only the sample values in `raw_notes` are known.

## Not supported by the builder yet
- Parallel chains (DIVIDER, SPLITTER, MIXER): the validator warns about them in factory presets because they are not in `spec/effects.json`.
- Bass effects.

## Hardware tests waiting for results
| File | Question |
|---|---|
| `tests/hardware/claude_test.tsl` | Does Tone Studio import an edited `.tsl` and does the pedal play it as intended? |
| `tests/hardware/name_test.tsl` | Does the pedal display show all 16 name characters? |

Record results here when the user reports them.
