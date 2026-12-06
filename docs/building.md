# Building presets

## Workflow
1. For each slot, follow the checklist below and write the preset in `presets/<name>.json` (format
   below). One file per bank is the rule: the user listens bank by bank.
2. Build into a folder per bank, only the new memories:
   `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/<name>.json out/<name>/<name>.tsl --mode only_new`
3. Validate: `python tools/validate_tsl.py out/<name>/<name>.tsl` (the build also validates before writing).
4. Sheet: `python tools/gx100_cli.py sheet presets/<name>.json out/<name>/<name>.md` (matrix, each preset
   explained, loading steps, rig settings, live controls). Sheet-only keys: request `title` and `setup`
   (list of lines); preset `song`, `guitar`, `live`.
5. The user imports the `.tsl` in BOSS TONE STUDIO (LIBRARIAN), drags the memories onto their slots and
   listens with the sheet at hand.

`--mode full` (default) writes all 200 memories: built slots replace the backup's, the rest are copied unchanged. `--mode only_new` writes only the built memories, in slot order.

## PRESETS.json format
```json
{
  "template_memory": 200,
  "protected_slots": [200],
  "clear_assigns": true,
  "allow_unverified": [],
  "presets": [
    {
      "slot": 31,
      "name": "CNUMB VERSE",
      "memory_level": 100,
      "bpm": 64,
      "source": "knowledge/tones/pink-floyd.md#comfortably-numb",
      "notes": "Position 4, AC30-like clean; verse only (solo is U08-4).",
      "effects": [
        {"type": "COMPRESSOR", "params": {"SUSTAIN": 40}},
        {"type": "AIRD PREAMP", "params": {"TYPE": "DIAMOND AMP", "GAIN": 40}},
        {"type": "REVERB", "params": {"TYPE": "HALL M", "TIME": 25}, "on": true}
      ],
      "controls": {
        "switches": [{"source": "CTL1", "toggle": "REVERB", "mode": "TOGGLE"}]
      }
    }
  ]
}
```

| Key | Meaning |
|---|---|
| `template_memory` | Backup memory (1-200) copied for the non-effect blocks (LED, assigns, master settings). |
| `protected_slots` | Slots the build refuses to write. 200 is always protected, listed or not. |
| `clear_assigns` | Disable all 20 ASSIGN entries in built memories (default `true`). |
| `allow_unverified` | Effect types the build accepts although not `verified` in `spec/effects.json` (default none). Only after the user agrees to use them. |
| `slot` | Target memory, 1-200. Use the slot from the bank map in `docs/presets.md`. |
| `name` | The name of the slot in the bank map of `docs/presets.md`, exactly; the build refuses any other. |
| `source` | The tone file (and section anchor) the preset follows, e.g. `knowledge/tones/metal.md#...`. The build refuses a missing file and warns when `source` is absent. |
| `notes` | Free text, not written to the pedal: guitar position and controls, choices made, what to listen for. |
| `memory_level`, `bpm` | Optional; template values are kept when omitted. |
| `effects` | Serial chain, in order, at most 15 items. Parallel chains are not supported yet. |
| `params` | Parameter names from `spec/effects.json` (`slots`). Enum parameters accept labels from `spec/enums.json`; numbers are raw stored values (see `raw_notes` in `spec/enums.json`). |
| `on` | Optional, default `true`. |
| `controls` | Optional live controls, see below. Without it the template's controller functions are kept. |

## Live controls (`controls`)
```json
"controls": {
  "exp1": "FOOT VOL",
  "exp1_sw": "OFF",
  "switches": [
    {"source": "CTL1", "toggle": "ANALOG DELAY", "mode": "TOGGLE"},
    {"source": "CTL1", "toggle": "COMPRESSOR"}
  ]
}
```

| Key | Meaning |
|---|---|
| `exp1`, `exp2` | Pedal function: `OFF`, `FOOT VOL`, `PEDAL FX`, `FV/PEDAL FX`, `FV+TUNER`, `FV+TUNE/PFX`. A foot volume function needs a `FOOT VOLUME` effect in the chain. |
| `ctl1`..`ctl4`, `exp1_sw` | Switch function, a CTLFUNC label of `knowledge/controls.md` (`OFF`, `BPM TAP`, `TUNER`, `PFX`, `LOOP CTL`, ...). |
| `switches` | Up to 20 footswitch assigns, written to assign(1), assign(2)... Each switches the first chain effect of type `toggle` on and off. |
| `source` | `CTL1`-`CTL4`, `EXP1 SW`, `MAN1`-`MAN4` (manual mode), `NUM1`-`NUM4`, `CUR NUM`, `BANK DOWN`, `BANK UP`. Several switches may share a source: one press toggles them all. |
| `mode` | `TOGGLE` (default) or `MOMENT` (on while held). |

Labels ignore case and spaces (`CTL 1` = `CTL1`). A switch source gets its own function set to `OFF`, so
one press does one thing; setting it to anything else in the same preset is an error. Assign bytes not
listed here take the factory values. The per-memory functions apply only when the controller's system
PREF is MEMORY (`knowledge/controls.md`).

Parameters not given take the value of the first enabled instance of the same effect type in the backup (or 0 if the backup has none).

## Rules (enforced by the build)
- Names match the bank map; slot 200 and `protected_slots` are refused.
- Only effects with `"status": "verified"` in `spec/effects.json`, unless listed in `allow_unverified`.
- `knowledge/rig.json` lists parameters every preset must use with the current rig (now AIRD PREAMP
  `SP TYPE OFF`, as the pedal feeds the Marshall FX RETURN): the build fills them in and refuses a
  preset that sets another value.
- Ranges from `spec/effects.json`, controller functions and assigns (target in the chain, ON/OFF 0-1);
  any validation error stops the build.

## Checklist for each preset
Conventions for the whole library (controls, wah, levels, gain): `knowledge/preset-design.md`.

1. Print the slot's knowledge: `python tools/gx100_cli.py context U22-2` (tone section, rig rules,
   calibration, parameters of the effects named in the rig hints).
2. Read the tone section: which part the slot is (rhythm, solo, clean), the original guitar, amp,
   effects, studio processing and tuning, and their confidence. Treat `unknown` as unknown: choose by
   the described tone and say so in `notes`.
3. Pick the Strat position and controls (`knowledge/gear.md`, `Strat #14`) and write them in `notes`.
4. Pick the AIRD PREAMP type and drive or effects from `knowledge/sound-design.md`; use only names the
   context printed (they come from the spec). Effects that are not verified need the user's agreement
   and `allow_unverified`.
5. Set values within the printed ranges, then apply the calibration lines.
6. Set `source` and `notes`, build, validate, and give the user the list of slots and what to listen for.
7. After the listening test, write the corrections in `knowledge/rig-calibration.md` and update the
   preset JSON.
