# Researching original guitar tones

How to write the tone research of a library: what the guitarist really used on each song of its bank
map (`presets/<date>-<name>/bank-map.md`): guitars, pickups, amps, effects, studio processing and
tuning, with sources. One file per artist group, in the library's folder
`presets/<date>-<name>/tones/`, listed in its bank map line `- Tone research:`. The files describe the
originals and give hints for the library's rig (`rigs/<date>-<owner>/gear.md`); the presets are built
from them and [`../knowledge/gx100/sound-design.md`](../knowledge/gx100/sound-design.md) (GX-100 models).
`gx100_cli.py context` finds a song's section by the slot labels in its heading, and its rig hints by
the `### For our rig` subsection and the file-level `## Rig by era` and `## For our rig` sections:
keep these headings.

## Template of a file
```
# <Artist group>: guitar tones
Updated YYYY-MM-DD. Guitarists: ... Slots: Uxx-n ... (slot names of the library that uses the file).

## Rig by era
| Era / album | Guitars | Amps | Effects | Studio | Confidence |

## <Song> (<album>, <year>) - slots <Uxx-n NAME>, ...
| Item | Original | Confidence | Sources |
|---|---|---|---|
| Recording | studio, producer, engineer, date | | |
| Guitarist and part | who plays which part (rhythm, solo, overdubs) | | |
| Guitar and pickup | model, pickup position | | |
| Amp and settings | model, channel, settings if known | | |
| Effects and order | pedals, rack, order | | |
| Studio processing | mics, doubling, Leslie, ADT, compression, chamber/plate reverb, tape echo, tape speed | | |
| Tuning | standard, Eb, drop D, capo... | | |
| Tone | gain level, EQ character, dynamics, what makes it recognisable | | |
| Live variant | only if it differs and could matter | | |

### For our rig (proposal, not verified)
- Pickup position and guitar volume/tone use on the library's guitar (from its rig's `rigs/<date>-<owner>/gear.md`).
- GX-100 candidates: AIRD PREAMP type, drive pedal, effects, using model names from
  `knowledge/gx100/effect-parameters.md` and `knowledge/gx100/sound-design.md`; why each one.
- Pitfalls (e.g. the part needs a Gibson humbucker, a Leslie, an octave, a second guitar).

## Sources
1. [Title](URL) - type (interview, book, magazine, official, gear database, forum), what it supports.
```

## Confidence and sources
| Level | Meaning |
|---|---|
| confirmed | Primary source (the guitarist, engineer or producer, in an interview or book), or two independent reliable sources agree |
| likely | One reliable source, or several secondary sources agree |
| disputed | Sources disagree: every version is listed with its source |
| unknown | Not found; say so instead of guessing |

Source tiers, best first: interviews with the guitarist, engineer or producer (Guitar Player, Guitar World,
Premier Guitar, Sound On Sound, Mix, Vintage Guitar, Rolling Stone, Brazilian and French music press);
books (e.g. Babiuk "Beatles Gear", Ryan and Kehew "Recording The Beatles", Fitch "Pink Floyd Gear",
Kramer); official artist or manufacturer pages and signature-gear notes; gear databases (Equipboard,
GuitarGeek rig diagrams), only as support; forums and videos, only to document disputes.
