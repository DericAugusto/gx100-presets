# Project context

## Goal
Generate the 200 GX-100 memories by editing a BOSS TONE STUDIO liveset (`.tsl`) instead of configuring the pedal one memory at a time. What each preset should sound like is in `docs/presets.md`.

## Hardware and software
- Pedal: BOSS GX-100, firmware System Program 2.05.
- Software: BOSS TONE STUDIO for GX-100 2.0.3 (Windows), USB driver 1.0.1. GX-100 connected by USB to a Windows PC.
- Amplifier: Marshall MG100DFX (MG Series 100 DFX combo).

## User files
- `backups/GX-100_backup.tsl`: original export of the pedal (internal name `backup_2026-11-28`). Memories 1-100 are the BOSS factory presets, 101-199 repeat 1-99, and 200 (" RUmine?", U50-4) is the user's manual test.

## Open questions
- Guitar model and pickups (ask before tuning gain and EQ).
- Signal path to the Marshall MG100DFX (amp clean channel versus line/headphones).
- Pedal display width for names (`tests/hardware/name_test.tsl`).
- Whether Tone Studio imports edited `.tsl` files (`tests/hardware/claude_test.tsl`).
- Effects needed by many presets but not yet verified: WAH, CHORUS, FUZZ, OCTAVE, PHASER, ROTARY, AC GUITAR SIM.
- Volume balance between presets (same loudness, solos louder?) and footswitch/expression assigns.
- Undefined slots: ZEP RIFF HEAVY, ZEP EXTRA, AM EXTRA, FR EXTRA, INTERSTEL PSYCH, DOVER ALT, TEST 1-3. Songs without a slot: Black Dog, Rock and Roll, Immigrant Song, Live Wire.
- Artists to confirm: Happy Together, Cuide Bem do Seu Amor, Posando de Star.
- Official parameter tables: `bg777-pc.elf` and `effect_parameter.js` from the installed Tone Studio (access was denied once; the user may attach them).
