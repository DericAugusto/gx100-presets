# BOSS GX-100: the pedal

Updated: 2026-12-06. Facts about the GX-100 itself, valid for anyone who owns one: effects and values,
the `.tsl` file format, controls, hardware and operation, with the versions and sources they come from.

## Versions this knowledge applies to
| Item | Version | Note |
|---|---|---|
| Pedal system program | 2.05 (May 2026) | Latest release; installed on the repository owner's pedal (startup screen shows "2.05 0198", checked 2026-12-06) |
| BOSS TONE STUDIO for GX-100 | 2.0.3 (Mar 2026) | Latest release; installed; requires system 2.04+ |
| Owner's backup analysed | `backups/GX-100_backup.tsl` (exported 2026-11-28) | 100 factory presets in 1-100, the owner's own memory in 200 |

## Firmware coverage (checked 2026-12-06)
Every source covers System Program 2.00 or later, and the changes after it are recorded here. So the
knowledge applies to 2.05 build 0198. Release notes: boss.info GX-100 "Updates & Drivers" pages.

| Source | Covers | Proof |
|---|---|---|
| Reference Manual eng03, Parameter Guide eng03 | 2.00 | They contain the 2.00 additions: X-ULTRA, BLEND A, AUTO WAH, SITAR SIM, COLOR MODE, AUTO OFF 20 MIN |
| MIDI Implementation eng02 | 2.04 | Titled "GX-100 ver.2.04" |
| BTS PC manual (HTML) | BTS 2.0.0 | Newest edition published |
| Owner's backup | 2.05 | Exported from the repository owner's pedal |

| Release | Change | Where it is reflected |
|---|---|---|
| 2.01, 2.02, 2.03 | Fixes: user IR silent in some slots, noise on memory change, SOLO SW, stability, carryover | No data change |
| 2.04 | Polyphonic tuner removed; OUTPUT SELECT disabled without an amp block; INT PDL TRIGGER MEM CHANGE fixed | `hardware.md`, `operation.md`, `controls.md` |
| 2.05 | SHIMMER REVERB and SHIMMER DELAY louder; FILTER MODE fix on memory change | `hardware.md`, `sound-design.md` |
| BTS 2.0.1, 2.0.3 | MIC TYPE names after saving; AMP TYPE order in the assign screen; 2.0.3 needs system 2.04+ | No data change (orders come from the MIDI Implementation) |

No parameter, range, option list or memory byte changed after 2.00 (the 2.0x notes list only fixes and
the tuner removal); the manuals' 2.00 content therefore matches 2.05.

## Sources
| Source | Edition | Used for |
|---|---|---|
| BOSS GX-100 Reference Manual (`GX-100_Reference_eng03_W.pdf`) | 03 (2024, newest) | Panel, connections, operation, system settings |
| BOSS GX-100 Parameter Guide (`GX-100_prm_eng03_W.pdf`) | 03 (2024, newest) | Parameter names, ranges, options, model descriptions |
| BOSS GX-100/GX-10 MIDI Implementation (`GX-100_GX-10_MIDI_Imple_eng02_W.pdf`) | 02, "GX-100 ver.2.04", 2026-03-01 | Block layout, assign target order (= slot order), lists |
| BOSS GX-100 Startup Guide (`GX-100_guide_eng02_W.pdf`) | 02 (2022) | Quick connection overview |
| boss.info product, specification and update pages | read 2026-12-05 | Hardware, firmware history |
| Factory presets in the owner's backup | exported from the pedal on 2.05; content from the factory | Checks slot order and raw encodings against real data |
| Byte comparison of memory U50-4 with Tone Studio screens | 2026-11 | Verified slot order of 7 effects |
| BOSS TONE STUDIO for GX-100 definitions (effect parameters, option lists, address map, assign target table, chain editor rules; [download](https://www.boss.info/global/support/by_product/gx-100/updates_drivers/)) | 2.0.3, read 2026-12-06 | Slot order, raw ranges and option orders of every effect (`docs/verification.md`); memory block layout and defaults (`tsl-format.md`); controller lists and assign targets (`controls.md`); chain limits and system defaults (`operation.md`) |

The PDFs are in `knowledge/manuals/`, downloaded 2026-12-06 from `static.roland.com/assets/media/pdf/` (newest
editions on boss.info). They are gitignored: Roland documents are kept locally for private use and never
committed. Re-download them from the same URLs if missing. BOSS TONE STUDIO for GX-100 has an HTML
manual only (boss.info, GX-100 support, Owner's Manuals). Effect parameters were also checked
against BOSS TONE STUDIO 2.0.3 (`docs/verification.md`); no Tone Studio file is part of this
repository.

## Confidence levels
- **verified**: compared byte by byte with values shown by the pedal or Tone Studio (`source:
  hardware` for effects), or equal to BOSS TONE STUDIO's own effect definition (`source: tone-studio`).
- **factory**: consistent with every value of the 100 factory presets (order and range). Swaps of two
  parameters with the same range cannot be detected this way.
- **Tone Studio (T)**: facts other than effect parameters (controls, memory layout, in `controls.md` and
  `tsl-format.md`) taken from BOSS TONE STUDIO 2.0.3's own definitions (2026-12-06); effects taken from
  them are `verified` with `source: tone-studio`.
- **documented**: Roland documents only; never seen in real data.
- **inferred**: deduced (stated with its evidence); verify before relying on it.

## Files
| File | Read it when |
|---|---|
| [`effect-parameters.md`](effect-parameters.md) | Setting any effect: slot order, values, raw encoding (generated from `tools/make_spec.py`) |
| [`sound-design.md`](sound-design.md) | Choosing amps, pedals and effects for a target tone |
| [`tsl-format.md`](tsl-format.md) | Writing any byte of a `.tsl`: file layout, memory blocks, chain, encodings |
| [`controls.md`](controls.md) | Footswitches, expression pedal, assigns |
| [`hardware.md`](hardware.md) | Jacks, connections, firmware history |
| [`operation.md`](operation.md) | Using the pedal and BOSS TONE STUDIO: panel, screens, chain editing, controllers, loop, looper, system settings, `.tsl` import, backup |
| [`blueprints/gx-100.svg`](blueprints/gx-100.svg) | Finding a jack, knob or footswitch: technical drawing, every part numbered (`GX-100 #28 INPUT`; generated by `tools/make_blueprints.py`) |

## Key facts for preset building
1. Slot n of an effect = Tone Studio parameter address 3+4n; every effect's slot table matches
   Tone Studio 2.0.3. It follows the MIDI Implementation ASSIGN TARGET order, except FOOT VOLUME.
2. Option lists use the STORED order: options added by firmware 2.00 are appended at the end
   (Tone Studio displays them elsewhere and translates).
3. The pedal leaves old data past an effect's last parameter; write zeros there.
4. The expression pedal works only if common byte 32 (EXP1 Function) is not OFF. A preset sets it in
   `controls` (`exp1`); otherwise it keeps the value of the template memory (`template_memory`).
5. Firmware 2.05 raised SHIMMER REVERB and SHIMMER DELAY levels.
