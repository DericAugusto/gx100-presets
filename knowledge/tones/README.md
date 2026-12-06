# Original guitar tones

What the guitarist really used on each song of the bank map (`docs/presets.md`): guitars, pickups,
amps, effects, studio processing and tuning, with sources. One file per artist group. These files only
describe the originals and give translation hints; the presets themselves are built later from them,
`gear.md` (our rig) and `sound-design.md` (GX-100 models).

## Template of a file
```
# <Artist group>: guitar tones
Updated YYYY-MM-DD. Guitarists: ... Slots: Uxx-n ... (names from docs/presets.md).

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
- Strat HSS position (`Strat #14`, 1 = bridge humbucker ... 5 = neck), guitar volume/tone use.
- GX-100 candidates: AIRD PREAMP type, drive pedal, effects, using model names from
  `effect-parameters.md` and `sound-design.md`; why each one.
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

## Files
| File | Artists | Slots |
|---|---|---|
| [`led-zeppelin.md`](led-zeppelin.md) | Led Zeppelin | U01-U02 |
| [`cream-clapton.md`](cream-clapton.md) | Cream and Clapton | U03-U04 |
| [`dire-straits.md`](dire-straits.md) | Dire Straits | U05 |
| [`pink-floyd.md`](pink-floyd.md) | Pink Floyd | U06-U08 |
| [`beatles.md`](beatles.md) | The Beatles | U09-U10 |
| [`hendrix.md`](hendrix.md) | Jimi Hendrix | U11-U12 |
| [`srv-blues.md`](srv-blues.md) | Stevie Ray Vaughan and blues | U13-U14 |
| [`acdc.md`](acdc.md) | AC/DC | U17 |
| [`classic-rock-us.md`](classic-rock-us.md) | US classic rock | U18-U19 |
| [`roots-punk-hardrock.md`](roots-punk-hardrock.md) | Roots, punk and hard rock | U25, U31 |
| [`shred.md`](shred.md) | Van Halen and shred | U20-U21 |
| [`metal.md`](metal.md) | Metal | U22-U24 |
| [`80s-hard-rock.md`](80s-hard-rock.md) | 80s hard rock | U26-U28 |
| [`queen-bowie-elton.md`](queen-bowie-elton.md) | Queen, Bowie, Elton John | U29-U30 |
| [`arctic-monkeys-tame-impala.md`](arctic-monkeys-tame-impala.md) | Arctic Monkeys and Tame Impala | U32-U34 |
| [`alt-pop.md`](alt-pop.md) | 90s alternative and pop | U34-U35, U47 |
| [`brazil-1.md`](brazil-1.md) | Brazilian rock 1 | U36-U38 |
| [`brazil-2.md`](brazil-2.md) | Brazilian rock 2 | U39-U40 |
| [`french.md`](french.md) | French songs | U41 |
| [`styles.md`](styles.md) | Generic styles | U15-U16, U42-U49 |
