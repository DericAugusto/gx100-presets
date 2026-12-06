# Style archetypes: reference tones
Updated 2026-12-06. Not songs: each slot is a generic sound defined by players/records that made it. Slots:
U15 JAZZ WARM, JAZZ CHORUS, JAZZ LEAD, JAZZ FUSION; U16 COUNTRY CLEAN, CHICKEN PICK, COUNTRY CRUNCH,
COUNTRY LEAD; U42 CLEAN TWIN, CLEAN JC, CLEAN CHORUS, CLEAN COMP; U43 CRUNCH PLEXI, CRUNCH BRIT, CRUNCH
TWEED, CRUNCH VOX; U44 GAIN RECTO, GAIN 5150, GAIN METAL, GAIN MODERN; U45 LEAD SUSTAIN, LEAD DELAY,
LEAD WARM, LEAD SCREAM; U46 AMBIENT REV, AMBIENT DELAY, AMBIENT PAD, AMBIENT DARK; U47 FUNK CLEAN, REGGAE,
POP CLEAN, POP CRUNCH; U48 ACOUSTIC SIM, FINGERSTYLE, ACOUSTIC BRIGHT, ACOUSTIC WARM; U49 FUZZ, OCTAVE FUZZ,
EXPERIMENT, NOISE.

Rules for this file: levels as in `README.md`. "snippet" after a source number means only the search result
text was read (page blocked or not opened). Knob values from tone-guide sites are not given as facts. GX-100
verified effects (`spec/effects.json`): COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR, PARAMETRIC
EQ, ANALOG DELAY, REVERB. Anything else below is marked (unverified) and needs a real-preset comparison
(`docs/verification.md`). AIRD PREAMP TYPE names: see `knowledge/gx100/sound-design.md`. Strat HSS positions: 1 bridge
humbucker, 2 bridge+middle, 3 middle, 4 middle+neck, 5 neck.

## Amp families (reference for U42-U44)
| Family | Documented facts | Confidence | Sources |
|---|---|---|---|
| Fender Twin Reverb (blackface) | 85 W, two 12" Jensen C12K in the current reissue (originals C12N), normal and vibrato channels, reverb and vibrato; the usual "clean headroom" reference | confirmed (Fender page) | 1 | Official Fender page refused access (403), so these specs stay at snippet level.
| Roland JC-120 | 1975, solid state, 120 W stereo (two 60 W power amps), two 12" speakers, Dimensional Space Chorus in true stereo (VIB/CHORUS switch, SPEED, DEPTH on channel 2), spring reverb and DISTORTION on channel 2, BRI switch per channel; described as the clean benchmark | confirmed (Roland) | 2, 3 |
| Marshall Plexi (1959 Super Lead) | 100 W, first built 1965 for Pete Townshend, Plexiglas panel, KT66 then EL34; JTM45 before it was a Fender Bassman derivative; year disputed (1965, 1966, early 1967) | confirmed / date disputed | 4 | marshall.com page returned 404, not retried.
| Marshall JCM800 (2203 100 W, 2204 50 W) | master-volume amp, 2203 launched 1975 (JMP), JCM800 name from 1981; Slash used a 2203 with 6550 tubes (tech Ace); Zakk Wylde 2203 for about 25 years, preamp and master both high | likely (retail/history pages) | 5 snippet |
| Fender tweed | 5E3 Deluxe: 15 W, two 6V6, 1955-60, rich overdrive that cleans up with guitar volume (Neil Young 1959 Deluxe). 5F6-A Bassman: 1958, 40-50 W, four 10" Jensen, copied nearly verbatim by Marshall for the JTM45 | likely | 6 snippet |
| Vox AC30 | 1959; AC30/6 (mid-60s Top Boost) has three channels (vibrato, normal, brilliant), about 30 W from four EL84 (Class AB), two Celestion G12 Alnico 15 W speakers; Brian May's rig inspired by Rory Gallagher's, The Edge named as a leading player; May's channel is not stated by the opened page (other pages disagree) | confirmed (Guitar World page opened) | 7 |
| Mesa Dual Rectifier | debuted 1992 after late-1980s development, "defined the sound of heavy music in the 1990s"; the 2025 reissue has Red (high gain), Orange (mid gain) and Green sounds, tube or silicon rectifier, Bold/Spongy feel, 100 W, 5 x 12AX7, 4 x 6L6; users named: Foo Fighters, Alice in Chains, Tool, Korn, Soundgarden (Hetfield and Hammett from a snippet) | confirmed (Guitar World page opened) | 8 |
| Peavey 5150 | launched 1991 with Peavey, designed by James Brown, rebranded 6505 when Eddie left (2004 or 2005, the page contradicts itself), EVH 5150 III from 2007 built by Fender (100 W; 50 W in 2011), three channels, eight 12AX7 and four 6L6; Eddie: "a difference between being just loud and having what I call a warm, brown sound"; Wikipedia says production began 1992 and the Soldano SLO-100 origin is from a snippet only | confirmed (MusicRadar page opened), year disputed | 9 |

## U15 Jazz - JAZZ WARM, JAZZ CHORUS, JAZZ LEAD, JAZZ FUSION
| Item | Original | Confidence | Sources |
|---|---|---|---|
| Wes Montgomery (JAZZ WARM) | Gibson L-5 archtop with one humbucker at the neck, played with the thumb (warm, dark attack), tone rolled back; heavy flatwounds (about .013-.056 or .014-.058, forum level); amp reported as Fender Super Reverb (other pages: Twin Reverb, Standel), settings not documented | likely (guitar, thumb); amp disputed | 10, 11 snippet |
| Joe Pass (JAZZ WARM) | Gibson ES-175 from 1963 (Jazzmaster at Synanon), D'Aquisto from 1970, Ibanez endorsement 1980-90 (disliked); Polytone Mini-Brute (110 W solid state, 12"), "Polytone 102" quoted in Guitar Player April 1976 as warm and round | confirmed (guitars), likely (amp quote via snippet) | 12, 13 snippet |
| Pat Metheny (JAZZ CHORUS) | ES-175N (1960, bridge pickup removed) with a warm neck tone; two Lexicon digital delays, 14 ms left and 26 ms right, with slight pitch modulation = the chorus; preamp like an Acoustic 134; now uses Kemper Fender Twin or JC-120 models on tour | likely (delay times from one source), confirmed (current Twin/JC-120 models) | 14, 15 snippet |
| Pat Metheny (JAZZ LEAD) | Roland GR-300 synth with G-303 controller since 1980 (analog, tuned daily), strongly processed, soft attack; Ibanez PM100 with a Charlie Christian type pickup | confirmed | 14 |
| Scott Henderson (JAZZ FUSION) | Strat-type guitars (Suhr signature, vintage Strat feel), 1971 Marshall Plexi (with master volume mod by Suhr) for solos, Fender Bandmaster for cleans, modded Tube Screamer, Voodoo Lab pedal into the TS for low-end "girth"; 4x12 with Greenbacks; says he cannot get his tone from modelers | likely (all from snippets; guitar.com page blocked) | 16 snippet |
| Allan Holdsworth (JAZZ FUSION) | Headless guitars (Steinberger, later Bill DeLap), SynthAxe used sparingly; old rig: Marshall 50 W heads with 4x12 for lead, two Marshall 100 for cleans with a short Dynachord stereo delay; later Yamaha DG1000 preamp, Yamaha DG-80 amps, UD Stomp (eight delays); long delays on Intellifex via volume pedal; legato, sax-like phrasing | likely (one primary interview as snippet) | 17 snippet |

### For our rig (proposal, not verified)
- JAZZ WARM: Strat position 5 (neck), tone at 3-4, flatwound-like darkness comes from the pick-less thumb and the tone knob. AIRD PREAMP TYPE TRANSPARENT or TWIN COMBO (verified effect), GAIN low, BRIGHT SW off, TREBLE below MIDDLE; COMPRESSOR light (verified), REVERB ROOM or PLATE small (verified). No delay.
- JAZZ CHORUS: TYPE JC-120, CHORUS (type STEREO, unverified) or PRIME CHORUS (unverified); for the Metheny effect a CHORUS is simpler than two ANALOG DELAYs (verified, TIME min 12 ms; 14 and 26 ms are possible but there is one delay block).
- JAZZ LEAD: TRANSPARENT or NATURAL, neck pickup, soft attack: SLOW GEAR (unverified) or FOOT VOLUME swells; ANALOG DELAY medium plus REVERB HALL M.
- JAZZ FUSION: BRIT STACK (Marshall 1959) with T-SCREAM (unverified) or X DISTORTION (verified) low drive; position 4 or 5 for Henderson; Holdsworth style adds ANALOG DELAY 2 repeats and long REVERB; PARAMETRIC EQ for a mid push.
- Pitfalls: no archtop body or flatwounds; the Strat will be brighter and thinner, so cut TREBLE and presence.

## U16 Country - COUNTRY CLEAN, CHICKEN PICK, COUNTRY CRUNCH, COUNTRY LEAD
| Item | Original | Confidence | Sources |
|---|---|---|---|
| Brent Mason (all four) | Customised 1968 Tele (Glaser B-Bender, Gibson mini-humbucker neck, Duncan Vintage Stack middle blended), PRS signature; amps 1965 Bassman (Kye Kennedy), Matchless DC-30, PRS "H" for high gain; cabinets Celestion G12T-75 or Vintage 30; pedal order: wah, volume, Wampler Ego Compressor, GE-7 EQ, boosts (RC Booster, BB Preamp), Red Llama, Hot Wired V2; Stereo Memory Man, Faux Tape Echo and Faux Spring on a separate loop; NYXL 10-46, Herco thumbpick; no knob values given | confirmed (rig list), settings unknown | 18, 19 snippet |
| Brad Paisley (CRUNCH, LEAD) | Amps AC30 (handwired), Dr. Z Z-Wreck, Bruno Underground 30, Dr. Z Remedy; Boss CS-2 compressor, Hermida Zen Drive, Keeley-modded Tube Screamer, Boss DD-2, Empress Super Delay, Wampler Analog Echo; tech: "95% of the time" one pedal and one amp (2009 article, rig changes often) | confirmed (2009) | 20 |
| Albert Lee (CHICKEN PICK, LEAD) | Tele since 1963; '53 Tele bought 1972 (favourite); plays the lead (bridge) pickup "all of the time", sometimes out of phase (phase switch his only mod); likes the "inherent distortion" of old pickups; Music Man signature (three Duncan single coils, B-Bender option); clean Fender Twin in an interview shoot | confirmed (guitar), amp likely | 21, 22 snippet |
| Slapback and compression | No artist-confirmed delay time or compressor knob values exist in the sources found. Gear guides (not artists): single-repeat slapback about 80-150 ms (Tonestakr, Tonemirror), under 200 ms (Guitar World), 50-100 ms (Grab Your Guitar); Mason about 90-120 ms at 20 % mix and a Demeter Compulator around 11 o'clock sustain (Tonestakr, not Mason); Paisley guessed 150-250 ms (forum, Tonestakr). Danny Gatton: one repeat on a Boss DD-2 (forum) or an Echoplex at 80-120 ms (GuitarGangsters), disputed; no compressor documented. Proposals below stay mine | disputed / unknown | 39, 40 snippet |

### For our rig (proposal, not verified)
- COUNTRY CLEAN / CHICKEN PICK: Strat position 2 (bridge+middle, quack and snap; the bridge humbucker is too thick for chicken pickin, position 2 or 4 clean); DELUXE COMBO or TWIN COMBO, BRIGHT SW on, GAIN low; COMPRESSOR (verified) type D-COMP or BOSS COMP, SUSTAIN moderate, ATTACK fast, before the amp; ANALOG DELAY (verified) about 80-120 ms, FEEDBACK 0-10, as slapback (value is a proposal); REVERB ROOM light.
- COUNTRY CRUNCH: TWEED COMBO or MATCH COMBO (Matchless DC-30, a Mason amp) near breakup; position 2 or 4; optional T-SCREAM (unverified) tone up, drive low (Paisley).
- COUNTRY LEAD: DIAMOND AMP (AC30 for Paisley) or BOUTIQUE, mild boost with X DISTORTION (verified) low DRIVE, ANALOG DELAY and REVERB for the lead lift.
- Pitfalls: B-Bender and pedal-steel bends are not on a Strat; the Strat HSS has no bridge single coil, so the Tele bite is approximate; NOISE SUPPRESSOR (verified) for single-coil hum.

## U42 Clean - CLEAN TWIN, CLEAN JC, CLEAN CHORUS, CLEAN COMP
| Item | Original | Confidence | Sources |
|---|---|---|---|
| CLEAN TWIN | Fender Twin Reverb (85 W, 2x12 Jensen); Andy Summers: "I started off with a Fender Twin" and early tone "from my hands and judicious twiddling of knobs on the Twin" | confirmed | 1, 23 |
| CLEAN JC | Roland JC-120 (see family table); Summers used JC-120 and JC-60 combos mainly in studio from Zenyatta Mondatta, live the chorus came from a Roland SDD-320 Dimension D | likely (secondary summary) | 2, 24 snippet |
| CLEAN CHORUS | JC chorus is stereo (dry on one speaker, modulated on the other); Summers: chorus plus Echoplex "very characteristic of the Police sound"; Electric Mistress (flanger-like) on "Walking on the Moon" | confirmed (Summers), likely (gear detail) | 2, 23, 24 |
| CLEAN COMP | Nile Rodgers: 1960 "Hitmaker" Strat, neck pickup only, guitar volume 10, neck tone 10, miked Deluxe Reverb (volume 4, treble 7, bass 5) mixed under a direct track; Neve 33609 compressor and Pultec EQP-1A3 (settings unknown); thin pick, .009-.042 | confirmed (Guitar World list) | 25 |

### For our rig (proposal, not verified)
- CLEAN TWIN: TWIN COMBO, GAIN low (about 20-30), BRIGHT SW on or off by ear, SP TYPE ORIGINAL, REVERB PLATE or ROOM (verified). Position 4 or 2.
- CLEAN JC: JC-120, GAIN low, flat EQ, CHORUS STEREO (unverified) rate slow, depth mid. Put the chorus after the amp (GX-100 serial order).
- CLEAN CHORUS: JC-120 plus PRIME CHORUS or CHORUS (unverified); for Summers add ANALOG DELAY (verified) 8th-note repeats, FEEDBACK about 25 (proposal; Echoplex settings were not found).
- CLEAN COMP: COMPRESSOR (verified) BOSS COMP, SUSTAIN 40-50, ATTACK 60, LEVEL to match; DELUXE COMBO, position 2 or 4, muted 16th chops. Bridge humbucker is unsuitable for this slot.

## U43 Crunch - CRUNCH PLEXI, CRUNCH BRIT, CRUNCH TWEED, CRUNCH VOX
| Item | Original | Confidence | Sources |
|---|---|---|---|
| CRUNCH PLEXI | Eddie Van Halen "brown sound": Plexi Super Lead on a Variac, usual claim about 89-90 V, tone-guide knob values conflict (not used here); reported by EVH in a 1978 Guitar Player ("it's a brown sound"); tech Robin Leiren: Sylvania 6CA7 tubes | likely (voltage), knobs disputed | 26 snippet |
| CRUNCH BRIT | JCM800 2203 style: master volume amp, preamp high gives the crunch (Zakk Wylde preamp and master high; Slash 2203 with 6550); Andy Summers used 100 W Marshalls (JMP 1959 or 1992) | likely | 5 snippet, 23 |
| CRUNCH TWEED | 5E3 Deluxe overdrive that cleans up with the guitar volume (Neil Young, "Cinnamon Girl", "Down by the River"); 5F6-A Bassman as Clapton "Blues Breakers" amp | likely | 6 snippet |
| CRUNCH VOX | AC30 Top Boost, chime and breakup; Brian May treble booster into AC30; Edge 1964 AC30/6 Top Boost; Jonny Greenwood AC30 for cleans plus a Shredmaster and Fender Eighty Five for dirt | likely | 7 snippet, 27 snippet |

### For our rig (proposal, not verified)
- CRUNCH PLEXI: BRIT STACK, GAIN about 50-60, GAIN SW MID, presence moderate; position 2 or 4 (single coils), or position 1 for more drive. Brown character: lower MIDDLE a little, REVERB light. The Variac sag is approximated with SAG up and RESONANCE up.
- CRUNCH BRIT: MAXIMUM (higher-gain vintage Marshall) or BRIT STACK with X DISTORTION (verified) as a push; position 1 for Slash/Zakk style.
- CRUNCH TWEED: TWEED COMBO, GAIN 60-70, tone low, use the guitar volume to clean up; no pedal.
- CRUNCH VOX: DIAMOND AMP, GAIN mid, TREBLE up, BRIGHT SW on; ANALOG DELAY (verified) short for the Edge feel.
- Pitfall: a Variac drop and real cabinet are not modeled; settings need ear tuning.

## U44 Gain - GAIN RECTO, GAIN 5150, GAIN METAL, GAIN MODERN
| Item | Original | Confidence | Sources |
|---|---|---|---|
| GAIN RECTO | Mesa Dual Rectifier (Hetfield and Hammett from the 1990s) | likely | 8 snippet |
| GAIN METAL (Black Album) | Hetfield: ESP MX-220 with EMG 81 bridge; Mesa Mark IIC++: Vol 1 9.5, Treble 5, Bass 2, Middle 0, Master 4, Lead Drive 6, Lead Master 4, Presence 3; graphic EQ 80 Hz +2, 750 Hz -12, 6.6 kHz +3; Aphex EQF-2 EQs (1.2 kHz cut) and CX-1 in the loop; modified JCM800 restores mids; many layered tracks; .011-.048, D standard, 1960B Vintage 30 | confirmed (Guitar World article, settings as printed) | 28 |
| GAIN 5150 | EVH/Peavey 5150, three-channel EVH 5150 III (clean, crunch, lead); the Soldano-derived lead channel is high gain but tight | likely | 9 snippet |
| GAIN MODERN | Misha Mansoor: Axe-Fx (Freeman BE-100 model, bright on, gain about 6, EQ near noon), Tube Screamer tightening the bass and highs before the amp, noise gate built into his pedal, "use as little gain as you can get away with", EVH 5150 III as power amp in 2012; Peavey Invective signature | confirmed (interview paraphrase) | 29 snippet |

### For our rig (proposal, not verified)
- GAIN RECTO: RECTI STACK, GAIN 70-80, scooped but not zero MIDDLE; position 1 (bridge humbucker). NOISE SUPPRESSOR (verified) before the amp; PARAMETRIC EQ (verified) with a cut near 750 Hz to 1.2 kHz as in the Black Album chain.
- GAIN 5150: X-HI GAIN or X-ULTRA (BOSS models) as closest to the 5150; T-SCREAM or X DISTORTION (verified) with drive 0-20 and level up as the tightening boost (Mansoor's TS tip).
- GAIN METAL: JUGGERNAUT or BGNR UB METAL, GAIN 70, METAL ZONE (unverified) is unnecessary with these amps; stay with X DISTORTION low.
- GAIN MODERN: X-TITAN or X-OPTIMA (BOSS); gain about 55-60 on a 0-120 scale (proposal), strict NOISE SUPPRESSOR threshold.
- Pitfall: only the bridge humbucker (Alnico 2) tolerates high gain without hiss; keep GAIN lower than expected and rely on the boost and gate.

## U45 Lead - LEAD SUSTAIN, LEAD DELAY, LEAD WARM, LEAD SCREAM
| Item | Original | Confidence | Sources |
|---|---|---|---|
| LEAD SUSTAIN (Gilmour) | Ram's Head Big Muff; Guitar Player: "That probably is a Big Muff" (live "Echoes"); tone guides: Muff sustain about 70 %, tone 30-40 %, MXR digital delay about 370 ms on The Wall, Hiwatt 100 W (fan site, not a primary source) | likely (Big Muff), knobs unknown | 30 snippet |
| LEAD DELAY (Edge-style rhythmic) | dotted-eighth delay: time = 60000 / BPM x 0.75 ms; Korg SDD-3000 (Korg's page: three units in his rack) and EH Memory Man; AC30 | likely (formula and units), settings fan-sourced | 31 snippet, 32 snippet |
| LEAD WARM (Clapton "woman tone") | 1964 SG Standard, vintage humbuckers; Marshall JTM45/100 Super 100 on the normal channel, all amp controls and volume at 10; solo on the neck pickup with volume 10 and guitar tone rolled to 1 (verses on the bridge pickup, tone 10); single 1960B with Greenbacks; Clapton 1968: use either pickup with all the bass off, with both turn the tone to 1 or 0 | confirmed (Guitar World page opened), pickup choice disputed in other sources | 41 |
| LEAD WARM (Santana) | Mesa/Boogie Mark I cranked, neck pickup, natural amp compression for sustain; "Europa" guitar disputed (1975 SG Special vs PRS, PRS does not fit 1976); no interview opened | likely, disputed | 42 snippet |
| LEAD SCREAM | EVH 5150 or JCM800 lead channel; Slash 2203 with 6550 | likely | 5, 9 snippet |

### For our rig (proposal, not verified)
- LEAD SUSTAIN: MUFF FUZZ (unverified) low-mid sustain into DIAMOND AMP or BRIT STACK, or a high-gain amp with SOLO SW on; ANALOG DELAY (verified) 370-450 ms, FEEDBACK 25-30, plus REVERB HALL M (verified); position 5 or 4.
- LEAD DELAY: ANALOG DELAY with TIME in BPM mode (dotted eighth), FEEDBACK about 30, effect level about 50-60 (proposal); DIAMOND AMP.
- LEAD WARM: neck pickup (5) with the Strat tone knob at 3-5 (Clapton method: knob down, amp up); BRIT STACK (Plexi, normal-channel feel) with GAIN high and TREBLE moderate, or BG COMBO (Mesa combo) for Santana; BOUTIQUE as a lower-gain option; ANALOG DELAY and REVERB. WARM OD (unverified) as push.
- LEAD SCREAM: bridge humbucker (1), MAXIMUM or X-HI GAIN with SOLO SW on and SOLO LEVEL about 20 as a lead boost; NOISE SUPPRESSOR.
- Pitfall: Gilmour's tone needs a Big Muff plus a loud tube amp; the MUFF FUZZ is not verified, check against a factory preset first.

## U46 Ambient - AMBIENT REV, AMBIENT DELAY, AMBIENT PAD, AMBIENT DARK
| Item | Original | Confidence | Sources |
|---|---|---|---|
| Shimmer reverb | Eno/Lanois technique on U2 "The Unforgettable Fire": pitch shifter (+1 octave) inside a feedback loop with a long reverb (Eventide H910 or H3000 era), then EQ to roll off the highs; examples "With or Without You" infinite guitar and "4th of July" (ValhallaDSP essay) | likely (secondary explanation) | 33 snippet |
| Delay-based ambience | The Edge delays (see U45); Jonny Greenwood: Roland RE-201 Space Echo, Boss RV-3, volume pedal, Vox AC30 | likely | 32 snippet, 27 snippet |
| AMBIENT PAD, DARK | Explosions in the Sky (MusicRadar rig tour, opened): Fender Twin Reverb and Dual Showman Reverb, Boss RV-3 reverb on all three, Line 6 DL4 and Ibanez DE7 delays, ZVex Distortron for the volume-swell washes of "Greet Death" (Mark Smith), expression pedal on the DL4 to lengthen decay; no dedicated volume pedal mentioned. Guides disagree where to put a volume pedal (start of chain, before delays, or after reverb in the loop; secondary sites) | confirmed (rig), swell placement disputed | 43, 44 snippet |

### For our rig (proposal, not verified)
- AMBIENT REV: REVERB (verified) HALL M, TIME 6-8 s, PRE-DELAY 30-60 ms, EFFECT LEVEL 60+, HIGH CUT low; or SHIMMER REVERB (unverified).
- AMBIENT DELAY: ANALOG DELAY (verified) 500+ ms, FEEDBACK 40-50, HIGH CUT lowered, then REVERB (verified); SPACE ECHO (unverified).
- AMBIENT PAD: clean TRANSPARENT amp (Twin-like cleans as in Explosions in the Sky: TWIN COMBO), slow volume swells with FOOT VOLUME or SLOW GEAR (unverified), long REVERB (RV-3 style) plus SHIMMER DELAY (unverified); delay decay long, as Smith does with an expression pedal.
- AMBIENT DARK: tone knob low, PARAMETRIC EQ (verified) cutting above 4 kHz, REVERB with LOW CUT up and HIGH CUT down, ANALOG DELAY feedback high.
- Pitfall: GX-100 shimmer models are unverified; all trails need CARRYOVER ON in REVERB and ANALOG DELAY.

## U47 Funk, Reggae, Pop - FUNK CLEAN, REGGAE, POP CLEAN, POP CRUNCH
| Item | Original | Confidence | Sources |
|---|---|---|---|
| FUNK CLEAN | Nile Rodgers (see U42 CLEAN COMP): neck pickup, muted chucking, voicings of at most three strings | confirmed | 25 |
| REGGAE | Chinna Smith: Fender Telecaster (1968, bought in Kingston) on most recordings (interview snippet). Technique (staccato off-beat chop, muted then released) and amps (Fender Twin, Roland Jazz Chorus, Vox) are common to guides; pickup disputed: neck for warmth with tone slightly down (one guide) vs Tele bridge for tight clarity (another); Twin treble 4-5 and JC-120 treble 5 are jazz-style guide values, not reggae sources. No Guitar Player or Sound On Sound article found | disputed (pickup), likely (amps) | 34 snippet, 45 snippet |
| POP CLEAN | Andy Summers (see U42); Jonny Greenwood AC30 cleans | confirmed | 23, 27 snippet |
| POP CRUNCH | Green Day, Billie Joe Armstrong (Premier Guitar rig rundown, 2013 updated 2021, opened): two 100 W Marshall 1959 SLP reissues modded by Martin Golub (one crunch mod, one SE Lead mod), "set to noon" mid-focused EQ, 1960B with Vintage 30s, CAE 3+ SE preamp for cleans, Boss BD-2 on solos, MXR Carbon Copy delay; guitars: Fernandes Strat copy with a JB humbucker in the bridge, Les Paul Jr with P-90 | confirmed (rig), settings "noon" only | 46 |

### For our rig (proposal, not verified)
- FUNK CLEAN: DELUXE COMBO, position 4, COMPRESSOR (verified), optional WAH (VOX V847-A in front, hardware). CLEAN, quick attack.
- REGGAE: JC-120 or TWIN COMBO, flat clean, position 4 (neck side, tone knob slightly down) or 2, short REVERB ROOM, bass cut, stabs only; the pickup and reverb choices are mine, sources disagree.
- POP CLEAN: JC-120 with PRIME CHORUS (unverified) or TWIN COMBO and ANALOG DELAY (verified).
- POP CRUNCH: BRIT STACK at medium gain with MIDDLE and other EQ near noon (Armstrong), position 1 (a bridge humbucker fits his JB and P-90 guitars); optional BLUES OD (unverified, BD-2) for solos; ANALOG DELAY (verified) light.

## U48 Acoustic - ACOUSTIC SIM, FINGERSTYLE, ACOUSTIC BRIGHT, ACOUSTIC WARM
| Item | Original | Confidence | Sources |
|---|---|---|---|
| BOSS AC-3 (manufacturer) | Four modes (Standard, Jumbo, Enhanced, Piezo), TOP and BODY knobs shape the virtual body, built-in acoustic-tuned reverb, G.AMP OUT for an amp and LINE OUT for PA or recorder; positioned for an acoustic sound without a second guitar, on stage or in the studio; no stage setup instructions | confirmed (BOSS page opened) | 47 |
| Simulating an acoustic | Forum-level only: sim circuits boost highs and cut mids; place sim first in the chain, no drive before it; single coils (Strat 2 or 4) work best; piezo and sim disagree among forum posters | disputed (forums) | 35 snippet |
| Reference players | No player-based interview found for acoustic simulation; only product pages and forums | unknown | 35, 47 |

### For our rig (proposal, not verified)
- ACOUSTIC SIM (modes mirror the AC-3: Standard = dreadnought, Jumbo = more low end and sparkle, Enhanced = sharper attack for fingerstyle): AC GUITAR SIM (unverified; its parameters are in `knowledge/gx100/effect-parameters.md`) first in the chain, then AIRD PREAMP TYPE TRANSPARENT (verified), PARAMETRIC EQ (verified) with a mid cut and treble lift, REVERB ROOM (verified). Position 2 or 4. Fingerstyle: COMPRESSOR light; acoustic bright: raise presence and BRIGHT SW; acoustic warm: neck position 5, lower treble.
- Pitfall: a magnetic Strat will not match a flat-top; AC RESONANCE (unverified) is meant for piezo pickups.

## U49 Fuzz and noise - FUZZ, OCTAVE FUZZ, EXPERIMENT, NOISE
| Item | Original | Confidence | Sources |
|---|---|---|---|
| FUZZ, OCTAVE FUZZ (Hendrix) | Fuzz Face with Marshall 100 W stack; Octavia (built by Roger Mayer, distorted octave-up) on "Purple Haze" (IEEE Spectrum); Mayer: the Fuzz Face is unstable with temperature and reacts badly to a coil's output impedance and wah; "people overestimate how much gear shaped" his sound; pedal order from rig sites: wah, Fuzz Face, Octavia, Uni-Vibe, amp (not primary) | confirmed (Mayer interviews), order likely | 36, 37 snippet |
| NOISE, EXPERIMENT (Sonic Youth) | Fender Jazzmasters and Jaguars (Duncan or DiMarzio pickups), Peavey Roadmaster head and Marshall 1960B 4x12 (Moore), Rat, Big Muff, MXR Blue Box pedals ("variants of distortion"), unusual tunings, Mesa Mark III (Ranaldo on Dirty) | likely (several summaries) | 38 snippet |
| EXPERIMENT (Greenwood) | Radiohead: Digitech Whammy, Small Stone, Space Echo, killswitch stutter, Shredmaster, Tele Plus | likely | 27 snippet |

### For our rig (proposal, not verified)
- FUZZ: '60S FUZZ (unverified; Fuzz Face) before a BRIT STACK, guitar volume about 7 to clean up; Strat with pickup in 4 or 5. A wah before it may squeal (Mayer); the Vox wah is first in the real chain, so test.
- OCTAVE FUZZ: OCT FUZZ (unverified) or OCTAVE (unverified) into the amp; play above the 12th fret for the octave tone.
- EXPERIMENT: PITCH SHIFTER or RING MODULATOR (unverified) plus ANALOG DELAY high FEEDBACK (verified), REVERB.
- NOISE: MUFF FUZZ (unverified) or X DISTORTION (verified) full drive into BRIT STACK, feedback with volume; NOISE SUPPRESSOR OFF.
- Pitfall: all fuzz and pitch models are unverified; a preset must not be written until they are compared with a real preset.

## Open questions
- Slapback times (U16) and Echoplex settings (U42) have no artist-confirmed values; Henderson amp settings and Holdsworth gear details need primary sources; U46 swell placement and reggae pickup are disputed; no acoustic-simulation player interview found.
- Pages that refused access (not bypassed): guitar.com Henderson interview, Vintage Guitar Henderson page, Valhalla essay (403); mesaboogie archive and amnesta (certificate expired). Second pass: fender.com (403) and marshall.com (404) refused or missing, skipped.

## Sources
1. [Fender: '65 Twin Reverb](https://www.fender.com/products/65-twin-reverb) - official (via search result): 85 W, 2x12 Jensen C12K.
2. [Roland: JC-120](https://www.roland.com/us/products/jc-120/) - official, opened: stereo, chorus, reverb, controls.
3. [Roland: Jazz Chorus series](https://www.roland.com/us/promos/jc_40_years/) - official (snippet): 1975 launch, design intent.
4. [Wikipedia: Marshall Super Lead](https://en.wikipedia.org/wiki/Marshall_Super_Lead) - reference (snippet): 1965 origin, Plexiglas, date conflict.
5. [Sweetwater: History of the JCM800 2203](https://www.sweetwater.com/insync/the-history-of-the-legendary-marshall-jcm800-2203/) - retailer (snippet): 2203, Slash and Zakk Wylde.
6. [Equipboard: Tweed amps guide](https://equipboard.com/posts/tweed-amps-guide) - gear database (snippet): 5E3, 5F6-A.
7. [Guitar World: History of the Vox AC30](https://www.guitarworld.com/features/history-of-the-vox-ac30) - magazine, opened: AC30/6 circuit, speakers, May, Edge.
8. [Mesa/Boogie: Dual Rectifier](https://archive.mesaboogie.com/amplifiers/electric/rectifier-series/dual-rectifier/index.html) - official (snippet; certificate expired); [Guitar World 2025 launch, opened](https://www.guitarworld.com/gear/guitar-amp-heads/mesa-boogie-dual-rectifier-launch-2025).
9. [Wikipedia: Peavey 5150](https://en.wikipedia.org/wiki/Peavey_5150) and [MusicRadar: EVH 5150 III](https://www.musicradar.com/news/guitars/in-praise-of-evh-5150-iii-head-542385) - magazine, opened (Wikipedia: snippet).
10. [Tone Twin: Four on Six](https://tone-twin.com/community/four-on-six-wes-montgomery-amp-settings-831cfbea) - tone site, opened: L-5, neck, Super Reverb attribution, no settings.
11. [The Guitar Plugged: Wes Montgomery](https://www.theguitarplugged.com/guitarists/wes-montgomery) - tone site (snippet): thumb, tone knob.
12. [Jazz Atelier: Joe Pass gear](https://jazzatelier.com/2008/11/21/gears-guitar-amps-used-by-joe-pass/) - blog, opened: ES-175, D'Aquisto, Mini-Brute.
13. [Joe Pass search results incl. Guitar Player 1976 quote](https://www.tdpri.com/threads/joe-pass%E2%80%A6-what-amp.502696/) - forum (snippet): "Polytone 102".
14. [Premier Guitar: Pat Metheny rig rundown](https://www.premierguitar.com/videos/rig-rundown/pat-metheny?rebelltitem=11) - magazine, opened: GR-300, Ibanez, Kemper Twin/JC-120.
15. [Equipboard: Pat Metheny](https://equipboard.com/pros/pat-metheny) - gear database (snippet): Lexicon delays 14 and 26 ms.
16. [Guitar.com: Scott Henderson interview](https://guitar.com/features/scott-henderson-interview-effected-by-fusion/) - magazine (page 403, search snippets only).
17. [Guitar World: Holdsworth final interview](https://www.guitarworld.com/artists/final-interview-allan-holdsworth-talks-synthaxes-jaw-dropping-solos-and-more) - interview (snippet).
18. [Premier Guitar: Rig Rundown Brent Mason](https://www.premierguitar.com/gear/rig-rundown-brent-mason) - magazine, opened.
19. [Equipboard: Brent Mason](https://equipboard.com/pros/brent-mason) - gear database (snippet): 2021 board.
20. [Premier Guitar: Front to Back with Brad Paisley's Rig](https://www.premierguitar.com/gear/front-to-back-with-brad-paisleys-rig) - magazine, opened (2009, tech Chad Weaver).
21. [Guitar Player: Albert Lee talks Telecasters](https://www.guitarplayer.com/gear/it-sounded-so-live-so-electric-albert-lee-talks-telecasters) - interview, opened (page truncated).
22. [TDPRI: Albert Lee sound](https://www.tdpri.com/threads/albert-lee-sound.56822/) - forum (snippet).
23. [Guitar Player: How Andy Summers changed the sound of rock guitar](https://www.guitarplayer.com/guitarists/how-andy-summers-changed-the-sound-of-rock-guitar) - interview, opened.
24. [Police Equipment wiki: Andy Summers Effects](https://the-police-equipment.fandom.com/wiki/Andy_Summers_Effects) - fan wiki (snippet).
25. [Guitar World: Nile Rodgers on Le Freak](https://www.guitarworld.com/features/the-secrets-behind-nile-rodgers-tone-on-chics-le-freak) - magazine, opened.
26. [Legendary Tones: EVH brown sound](https://legendarytones.com/edward-van-halen-brown-sound/) and [Jas Obrecht: EVH 1980 interview](https://jasobrecht.substack.com/p/eddie-van-halen-the-complete-1980) - snippet, Variac claims.
27. [Uber Pro Audio: Jonny Greenwood rig](https://www.uberproaudio.com/who-plays-what/221-radiohead-jonny-greenwood-guitar-gear-rig-and-equipment) - gear site (snippet).
28. [Guitar World: Hetfield on "Sad But True"](https://www.guitarworld.com/gear/secrets-behind-metallica-sad-but-true) - magazine, opened: amp and EQ settings.
29. [Sweetwater: Modern metal tone with Misha Mansoor](https://www.sweetwater.com/insync/how-to-dial-in-a-modern-metal-tone-with-misha-mansoor/) and [URM EP90](https://urm.academy/ep90-misha-mansoor/) - interview (snippet).
30. [Kitrae: David Gilmour Tone Building](https://www.kitrae.net/music/David_Gilmour_Tone_Building_1_2.html) - fan site (snippet).
31. [Korg: SDD-3000 news](https://www.korg.com/us/news/2014/1101/) - manufacturer (snippet).
32. [Amnesta: Study of The Edge's delay](https://www.amnesta.net/edge_delay/) - fan study (snippet, certificate expired).
33. [ValhallaDSP: Eno/Lanois, U2 and the shimmer effect](https://valhalladsp.com/2010/05/04/enolanois-u2-and-the-shimmer-effect/) - developer essay (snippet, page 403).
34. [Jamaica Observer: Earl "Chinna" Smith](https://www.jamaicaobserver.com/2017/09/16/talking-blues-with-earl-chinna-smith/) - interview (snippet).
35. [TDPRI: Acoustic simulator pedal](https://www.tdpri.com/threads/acoustic-simulator-pedal.347448/) - forum (snippet), documents the dispute.
36. [Premier Guitar: Roger Mayer talks fuzz](https://www.premierguitar.com/gear/roger-mayer-talks-fuzz) - interview, opened.
37. [IEEE Spectrum: Jimi Hendrix was a systems engineer](https://spectrum.ieee.org/jimi-hendrix-systems-engineer) - magazine (snippet): Purple Haze chain.
38. [Premier Guitar: Thurston Moore, Free Noise](https://www.premierguitar.com/artists/thurston-moore-free-noise) and [Guitar Chalk: Sonic Youth](https://www.guitarchalk.com/sonic-youth-amp-settings/) - magazine/tone site (snippet).
39. [Tonestakr: Brent Mason](https://tonestakr.com/guitarists/brent-mason/), [Guitar Chalk: Brent Mason](https://www.guitarchalk.com/brent-mason-amp-settings/), [TDPRI: Brad Paisley delay](https://www.tdpri.com/threads/brad-paisley-delay-settings.31832/) - gear guides and forum (snippet), not artist-confirmed.
40. [TDPRI: Danny Gatton delay](https://www.tdpri.com/threads/delaysetting-for-sun-records-danny-gatton.523802/) and [GuitarGangsters: Danny Gatton](https://guitargangsters.net/danny-gatton-guitars-gear/) - forum and gear guide (snippet).
41. [Guitar World: Clapton, Sunshine of Your Love](https://www.guitarworld.com/features/eric-clapton-cream-sunshine-of-your-love-tone) - magazine, opened.
42. [Tone Twin: Santana Europa](https://tone-twin.com/community/europa-santana-amp-settings-fc8eb170) - tone site (snippet), disputes the guitar.
43. [MusicRadar: Rig tour Explosions In The Sky](https://www.musicradar.com/news/guitars/rig-tour-explosions-in-the-sky-641876) - magazine, opened.
44. [Reverb: Guitarists and gear of post-rock](https://reverb.com/news/the-guitarists-and-gear-of-post-rock) and [Riffhard: Slowdive tone](https://www.riffhard.com/how-to-get-a-slowdive-guitar-tone/) - retail and guide (snippet).
45. [Wikipedia: Ska stroke](https://en.wikipedia.org/wiki/Ska_stroke) and reggae guides (snippet) - technique only.
46. [Premier Guitar: Rig Rundown Green Day](https://www.premierguitar.com/videos/rig-rundown/green-day) - magazine, opened.
47. [BOSS: AC-3 Acoustic Simulator](https://www.boss.info/us/products/ac-3/) - manufacturer, opened.
