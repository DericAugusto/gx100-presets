# Building presets

## Layout
- `presets/<date>-<name>/`: a library (what it holds: [`presets/README.md`](../presets/README.md#what-a-library-folder-holds)):
  its bank map (slot names the build checks, library settings), tone research, and one presets file
  (`*.json`) per group of banks (e.g. `presets/<date>-<name>/u05-u08-dire-straits-floyd.json`).
- `rigs/<date>-<owner>/`: the rig the library names in its bank map (`- Rig:`): rules the build applies,
  rig lines of the sheet, calibration ([`rigs/README.md`](../rigs/README.md)).
- `out/<date>-<name>/<date>-<name>.tsl` and `.md`: the release of that folder, same name, liveset and sheet
  side by side. The liveset name shown in BOSS TONE STUDIO is the file name.
- `out/readable/`: readable copies (`readable`, `readable-all`). `out/` is never committed.

## Workflow
1. For each slot, follow the checklist below and write the preset in its presets file of
   `presets/<date>-<name>/` (format below). The user listens bank by bank.
2. Try one file alone, only the new memories, in a scratch folder:
   `python tools/gx100_cli.py build backups/GX-100_backup.tsl presets/<date>-<name>/<file>.json <tmp>/<file>.tsl --mode only_new`
   and its sheet: `python tools/gx100_cli.py sheet presets/<date>-<name>/<file>.json <tmp>/<file>.md`.
   Sheet-only keys: request `title` and `setup` (list of lines); preset `song`, `guitar`, `live`.
3. Release the whole library, dated (all 200 memories, validated, sheet next to it):
   `python tools/gx100_cli.py release backups/GX-100_backup.tsl presets/<date>-<name>`
   then add a line to the build log of the library README. A new version after listening corrections:
   [`presets/README.md`](../presets/README.md#a-new-version-or-a-new-library).
4. The user imports the `.tsl` in BOSS TONE STUDIO (LIBRARIAN) and listens with the sheet at hand;
   then [After a listening test](#after-a-listening-test).

## After a listening test
For a request like "U22-2 is too fizzy, the U22-3 solo is too quiet":
1. `python tools/gx100_cli.py context U22-2`: the tone section, the rig rules and the corrections
   already made for the bank.
2. Change the preset in its presets file (which values: "Listening corrections" in
   [`designing-presets.md`](designing-presets.md#listening-corrections)); update its `notes`, and the
   request's `setup` lines if they quote a changed value.
3. Add one line per correction to `presets/<date>-<name>/corrections.md` (format in that file).
4. Version: on a new day, rename the folder to the new date first (`git mv`,
   [`presets/README.md`](../presets/README.md#a-new-version-or-a-new-library)); on the same day as the
   folder's date, keep the name: the release replaces that day's files in `out/`.
5. Release, validate (`python tools/validate_tsl.py out/<date>-<name>/<date>-<name>.tsl`), run
   `python -m unittest discover tests`, and add a row at the end of the build log table of the library
   README. Give the user the `.tsl` path and the slots to listen to again.

`--mode full` (default) writes all 200 memories: built slots replace the backup's, the rest are copied unchanged. `--mode only_new` writes only the built memories, in slot order.

## Presets file format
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
      "source": "tones/pink-floyd.md#comfortably-numb",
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
| `protected_slots` | Slots the build refuses to write, on top of the bank map's `Protected memories:`. |
| `clear_assigns` | Disable all 20 ASSIGN entries in built memories (default `true`). |
| `allow_unverified` | Effect types the build accepts although not `verified` in `spec/effects.json` (default none). Only after the user agrees to use them. |
| `slot` | Target memory, 1-200. Use the slot from the library's bank map. |
| `name` | The name of the slot in the library's bank map, exactly; the build refuses any other. |
| `source` | The tone file (and section anchor) the preset follows, relative to the library folder, e.g. `tones/metal.md#...`. The build refuses a missing file and warns when `source` is absent. |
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
| `ctl1`..`ctl4`, `exp1_sw` | Switch function, a CTLFUNC label of `knowledge/gx100/controls.md` (`OFF`, `BPM TAP`, `TUNER`, `PFX`, `LOOP CTL`, ...). |
| `switches` | Up to 20 footswitch assigns, written to assign(1), assign(2)... Each switches the first chain effect of type `toggle` on and off. |
| `source` | `CTL1`-`CTL4`, `EXP1 SW`, `MAN1`-`MAN4` (manual mode), `NUM1`-`NUM4`, `CUR NUM`, `BANK DOWN`, `BANK UP`. Several switches may share a source: one press toggles them all. |
| `mode` | `TOGGLE` (default) or `MOMENT` (on while held). |

Labels ignore case and spaces (`CTL 1` = `CTL1`). A switch source gets its own function set to `OFF`, so
one press does one thing; setting it to anything else in the same preset is an error. Assign bytes not
listed here take the factory values. The per-memory functions apply only when the controller's system
PREF is MEMORY (`knowledge/gx100/controls.md`).

Parameters not given take the value of the first enabled instance of the same effect type in the backup (or 0 if the backup has none).

## Rules (enforced by the build)
- Names match the bank map; the library's `Protected memories:` and `protected_slots` are refused.
- Only effects with `"status": "verified"` in `spec/effects.json`, unless listed in `allow_unverified`.
- The library's rig (`rigs/<date>-<owner>/rig.json`) lists parameters every preset must use
  with that equipment (for example AIRD PREAMP `SP TYPE OFF` when a real cabinet follows): the build fills them in and refuses a
  preset that sets another value.
- Ranges from `spec/effects.json`, controller functions and assigns (target in the chain, ON/OFF 0-1);
  any validation error stops the build.

## Checklist for each preset
General method: [`designing-presets.md`](designing-presets.md); conventions of the library (controls,
wah, levels, gain): `presets/<date>-<name>/conventions.md`.

1. Print the slot's knowledge: `python tools/gx100_cli.py context U22-2` (tone section, rig rules,
   calibration, parameters of the effects named in the rig hints).
2. Read the tone section: which part the slot is (rhythm, solo, clean), the original guitar, amp,
   effects, studio processing and tuning, and their confidence. Treat `unknown` as unknown: choose by
   the described tone and say so in `notes`.
3. Pick the pickup and guitar controls (the rig's `rigs/<date>-<owner>/gear.md`) and write them in `notes`.
4. Pick the AIRD PREAMP type and drive or effects from `knowledge/gx100/sound-design.md`; use only names the
   context printed (they come from the spec). Effects that are not verified need the user's agreement
   and `allow_unverified`.
5. Set values within the printed ranges, then apply the calibration lines.
6. Set `source` and `notes`, build, validate, and give the user the list of slots and what to listen for.
7. After the listening test, write the corrections in `presets/<date>-<name>/corrections.md`
   and update the presets file.
