# Building presets

## Workflow
1. Write a `presets/<name>.json` file (format below). One file per bank or per batch is fine.
2. Build: `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/<name>.json out/<name>.tsl`
3. Validate: `python tools/validate_tsl.py out/<name>.tsl` (the build also validates before writing).
4. The user imports `out/<name>.tsl` in BOSS TONE STUDIO (LIBRARIAN) and writes it to the pedal.

`--mode full` (default) writes all 200 memories: built slots replace the backup's, the rest are copied unchanged. `--mode only_new` writes only the built memories, in slot order.

## PRESETS.json format
```json
{
  "template_memory": 200,
  "protected_slots": [200],
  "clear_assigns": true,
  "presets": [
    {
      "slot": 31,
      "name": "CNUMB VERSE",
      "memory_level": 100,
      "bpm": 64,
      "effects": [
        {"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
        {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}},
        {"type": "REVERB", "params": {"TYPE": "HALL M", "TIME": 25}, "on": true}
      ]
    }
  ]
}
```

| Key | Meaning |
|---|---|
| `template_memory` | Backup memory (1-200) copied for the non-effect blocks (LED, assigns, master settings). |
| `protected_slots` | Slots the build refuses to write. Always include 200. |
| `clear_assigns` | Disable all 20 ASSIGN entries in built memories (default `true`). |
| `slot` | Target memory, 1-200. Use the slot from the bank map in `docs/presets.md`. |
| `name` | At most 16 ASCII characters. Use the name from the bank map in `docs/presets.md`. |
| `memory_level`, `bpm` | Optional; template values are kept when omitted. |
| `effects` | Serial chain, in order, at most 15 items. Parallel chains are not supported yet. |
| `params` | Parameter names from `spec/effects.json` (`slots`). Enum parameters accept labels from `spec/enums.json`; numbers are raw stored values (see `raw_notes` in `spec/enums.json`). |
| `on` | Optional, default `true`. |

Parameters not given take the value of the first enabled instance of the same effect type in the backup (or 0 if the backup has none).

## Rules
- Use only effects with `"slot_order_verified": true` in `spec/effects.json`. The build prints a warning for the others.
- The build checks ranges from `spec/effects.json` and fails on any validation error.
