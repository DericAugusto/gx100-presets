# Presets: what the user wants

## Sound goals
- Each preset sounds as close as possible to the studio recording of its song.
- Most faithful tones for: Cream (and Clapton), Dire Straits, Led Zeppelin, Pink Floyd, The Beatles. Dedicate presets song by song where the tone really differs.
- Very eclectic library: classic rock, blues, metal, pop-rock, indie, Brazilian rock, French songs and generic styles (jazz, blues, country).

## Layout rules
- All 200 memories, 50 banks of 4 (bank Unn = memories 4n-3 to 4n).
- Similar styles in nearby banks.
- Several timbres of one song go in consecutive slots of the same bank, in song order.
- A dedicated preset only when the sound really differs. Songs sharing a tone share a preset; their names go in the memo.
- Names: at most 16 ASCII characters.
- Default bank layout when nothing else applies: 1 clean, 2 crunch, 3 heavy rhythm, 4 lead.

## Bank map (approved 2026-12-05)
This table is the single source for slot names (checked by `tests/test_gx100.py`).

| Bank | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| U01 | ZEP RIFF HEAVY | HEARTBREAKER | HEARTBRK SOLO | WHOLE LOTTA LUV |
| U02 | SIBLY CLEAN | SIBLY SOLO | KASHMIR | ZEP EXTRA |
| U03 | SUNSHINE RIFF | SUNSHINE SOLO | WHITE ROOM | WHITE ROOM WAH |
| U04 | STRANGE BREW | BREW SOLO | COCAINE | LAYLA |
| U05 | SULTANS CLEAN | SULTANS SOLO | MONEY 4 NOTHING | ROMEO & JULIET |
| U06 | TIME | TIME SOLO | MONEY RIFF | MONEY SOLO |
| U07 | HAVE A CIGAR | CIGAR SOLO | SHINE ON INTRO | SHINE ON SOLO |
| U08 | INTERSTELLAR | INTERSTEL PSYCH | CNUMB VERSE | CNUMB SOLO |
| U09 | TWIST&SHOUT | COME TOGETHER | DAY TRIPPER | REVOLUTION |
| U10 | WMGGW RHYTHM | WMGGW SOLO | ACROSS UNIVERSE | LET IT BE |
| U11 | LITTLE WING | BOLD LOVE RHY | BOLD LOVE SOLO | LITTLE WING SOLO |
| U12 | WATCHTWR RHYTHM | WATCHTWR SOLO | PURPLE HAZE | FOXY LADY |
| U13 | TEXAS FLOOD | FLOOD SOLO | PRIDE & JOY | MARY HAD LAMB |
| U14 | BLUES CLEAN | BLUES CRUNCH | BLUES LEAD | BLUES SLIDE |
| U15 | JAZZ WARM | JAZZ CHORUS | JAZZ LEAD | JAZZ FUSION |
| U16 | COUNTRY CLEAN | CHICKEN PICK | COUNTRY CRUNCH | COUNTRY LEAD |
| U17 | BACK IN BLACK | THUNDERSTRUCK | ROCKNROLL SINGR | HIGHWAY HELL |
| U18 | LA GRANGE | FREEBIRD INTRO | FREEBIRD SOLO | CARRY ON |
| U19 | HOTEL CALI | HOTEL SOLO | DREAMS | THE CHAIN |
| U20 | ERUPTION | IM THE ONE | HOT TEACHER | BEAT IT |
| U21 | DOVER LEAD | DOVER ALT | CRAZY TRAIN | CRAZY SOLO |
| U22 | PUPPETS CLEAN | PUPPETS RHYTHM | PUPPETS SOLO | FADE CLEAN |
| U23 | FADE HEAVY | FADE SOLO | TROOPER RHYTHM | TROOPER SOLO |
| U24 | WAR PIGS | WAR PIGS SOLO | PARANOID | PARANOID SOLO |
| U25 | ACE OF SPADES | BLITZKRIEG | JOHNNY B GOODE | 50S ROCKNROLL |
| U26 | JUNGLE INTRO | JUNGLE RIFF | SWEET CHILD INT | SWEET CHILD SOLO |
| U27 | NOV RAIN CLEAN | NOV RAIN SOLO | DONT CRY | DONT CRY SOLO |
| U28 | LIVIN PRAYER | STILL LOVING U | STILL LOV SOLO | WIND OF CHANGE |
| U29 | KILLER QUEEN | SOMEBODY LOVE | BOHEMIAN SOLO | BOHEMIAN HEAVY |
| U30 | SPACE ODDITY | STARMAN | ROCKET MAN | UNDER PRESSURE |
| U31 | ROADHOUSE | DREAM ON CLEAN | DREAM ON HEAVY | SUPERSTITION |
| U32 | WANNA BE YOURS | 505 | DO I WANNA KNOW | R U MINE |
| U33 | SNAP OUT OF IT | FLUORESCENT | ARABELLA | AM EXTRA |
| U34 | LESS I KNOW | LET IT HAPPEN | CREEP VERSE | CREEP CHORUS |
| U35 | NO SURPRISES | LOSING RELIGION | FEELING GOOD | HAPPY TOGETHER |
| U36 | AINDA E CEDO | MUSICA URBANA | EDUARDO MONICA | PAIS E FILHOS |
| U37 | LANTERNA | CUIDE BEM AMOR | ALAGADOS | MEU ERRO |
| U38 | BETE BALANCO | DIA NASCER FELIZ | POR VOCE | EXAGERADO |
| U39 | INVADIR PRAIA | A SUA MANEIRA | MARVIN | POSANDO STAR |
| U40 | SKANK | O RAPPA | KID ABELHA | BIQUINI TITAS |
| U41 | TEMMENE AU VENT | FAIS PAS CI | RESISTE | FR EXTRA |
| U42 | CLEAN TWIN | CLEAN JC | CLEAN CHORUS | CLEAN COMP |
| U43 | CRUNCH PLEXI | CRUNCH BRIT | CRUNCH TWEED | CRUNCH VOX |
| U44 | GAIN RECTO | GAIN 5150 | GAIN METAL | GAIN MODERN |
| U45 | LEAD SUSTAIN | LEAD DELAY | LEAD WARM | LEAD SCREAM |
| U46 | AMBIENT REV | AMBIENT DELAY | AMBIENT PAD | AMBIENT DARK |
| U47 | FUNK CLEAN | REGGAE | POP CLEAN | POP CRUNCH |
| U48 | ACOUSTIC SIM | FINGERSTYLE | ACOUSTIC BRIGHT | ACOUSTIC WARM |
| U49 | FUZZ | OCTAVE FUZZ | EXPERIMENT | NOISE |
| U50 | TEST 1 | TEST 2 | TEST 3 |  RUmine? |

Shared presets (no dedicated slot): Hot for Teacher solo (HOT TEACHER), Livin on a Prayer solo (LIVIN PRAYER), Logical Song (POP CLEAN), Sign o the Times (FUNK CLEAN).

## Original song and artist list (as given, with interpretations)
Led Zeppelin: Whole Lotta Love, Black Dog, Rock and Roll, Immigrant Song, Since I've Been Loving You, Kashmir, Heartbreaker.
Van Halen and shred: Eruption, Beat It (EVH solo; the user first wrote "Thriller"), I'm the One, Hot for Teacher, Cliffs of Dover.
Metal: Master of Puppets, The Trooper, Fade to Black, War Pigs, Paranoid, Ace of Spades, Crazy Train.
Guns N' Roses and 80s: Welcome to the Jungle, November Rain, Sweet Child o' Mine, Don't Cry, Living on a Prayer, Still Loving You, Wind of Change, Dream On (Aerosmith).
Classic rock: Carry On Wayward Son, La Grange, Live Wire, Free Bird, Hotel California, Sultans of Swing, Sunshine of Your Love, White Room, Strange Brew, Cocaine, Layla, Roadhouse Blues, Superstition, Johnny B. Goode, Twist and Shout.
Pink Floyd: Time, Money, Have a Cigar, Shine On You Crazy Diamond, Interstellar Overdrive.
Beatles and Clapton: While My Guitar Gently Weeps, Across the Universe.
Hendrix and blues: All Along the Watchtower, Bold as Love, Little Wing, Texas Flood, Pride and Joy, Mary Had a Little Lamb.
AC/DC: Back in Black, Thunderstruck, Rock n Roll Singer, Live Wire.
Others: Bohemian Rhapsody, Killer Queen, Somebody to Love, Under Pressure, Space Oddity, Starman, Rocket Man, Blitzkrieg Bop, Feeling Good, Losing My Religion, Creep, No Surprises, Happy Together (artist to confirm), The Chain, Dreams.
Arctic Monkeys and indie: I Wanna Be Yours, 505, Do I Wanna Know, R U Mine, Snap Out of It, Fluorescent Adolescent, Arabella, The Less I Know the Better, Let It Happen.
Brazilian: Lanterna dos Afogados, Ainda e Cedo, Cuide Bem do Seu Amor (artist to confirm), Bete Balanco, Pro Dia Nascer Feliz, Por Voce, Posando de Star (artist to confirm), Nos Vamos Invadir Sua Praia, A Sua Maneira, Musica Urbana, Marvin; bands in general: Kid Abelha, Blitz, Biquini Cavadao, Skank, O Rappa, Titas.
French: Je t'emmene au vent, Fais pas ci fais pas ca, Resiste.
