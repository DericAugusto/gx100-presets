# Project context

## Goal
Generate the 200 GX-100 memories by editing a BOSS TONE STUDIO liveset (`.tsl`) instead of configuring the pedal one memory at a time. What each preset should sound like is in `docs/presets.md`.

## Hardware and software
- Pedal: BOSS GX-100, firmware System Program 2.05, with the BT-DUAL Bluetooth adaptor.
- Software: BOSS TONE STUDIO for GX-100 2.0.3 (Windows), USB driver 1.0.1. GX-100 connected by USB to a Windows PC.
- Guitar: Fender Stratocaster HSS, made in Mexico 2018 (probably Player series). Amplifier: Marshall MG100DFX, fed through its FX RETURN (OUTPUT SELECT TUBE COMBO 112 RETURN). Details: `knowledge/gear.md`.

## User files
- `backups/GX-100_backup.tsl`: original export of the pedal (internal name `backup_2026-11-28`). Memories 1-100 are the BOSS factory presets, 101-199 repeat 1-99, and 200 (" RUmine?", U50-4) is the user's manual test.

## Open questions
- Guitar: confirm Player or Standard HSS and original pickups (checks in `knowledge/gear.md`).
- RETURN check by ear on the Marshall: no dry signal at full LOOP MIX, reverb, DFX and FDD act on the GX-100 sound (expected from the schematic, `knowledge/gear.md`).
- Pedal display width for names (`tests/hardware/name_test.tsl`).
- Whether Tone Studio imports edited `.tsl` files (`tests/hardware/claude_test.tsl`).
- FOOT VOLUME is used since bank U01 (2026-12-06), because the user asked to use the GX-100 expression pedal live; confirm it works at the first listening test.
- Expression pedal: the template (memory 200) has EXP1 OFF; built presets need common byte 32 set (`knowledge/controls.md`).
- Volume balance between presets (same loudness, solos louder?) and footswitch/expression assigns.
- Undefined slots: ZEP RIFF HEAVY, ZEP EXTRA, AM EXTRA, FR EXTRA, INTERSTEL PSYCH, DOVER ALT, TEST 1-3. Songs without a slot: Black Dog, Rock and Roll, Immigrant Song, Live Wire.
- Song versions and targets to choose (details in `knowledge/tones/`): Feeling Good (Muse proposed: no version has a real guitar part), Musica Urbana (Capital Inicial 1986 proposed, or Legiao's blues), Alagados (Herbert's riff or Liminha's phaser guitar), Marvin (Titas 1984, 1988 live or 1997 acoustic), U40 band songs (proposed: Garota Nacional, Minha Alma, Como Eu Quero, Tedio) and whether BIQUINI TITAS means Biquini, Titas or both, AM EXTRA (AM FUZZ LEAD proposed), FR EXTRA (French rock crunch or 80s French pop clean chorus).
