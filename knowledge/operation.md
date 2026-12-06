# Operating the GX-100 and BOSS TONE STUDIO

Updated 2026-12-06. Applies to System Program 2.05 and BOSS TONE STUDIO (BTS) for GX-100 2.0.3 (Windows).
How to do things on the pedal and in BTS: panel, play screen, chain editing, controllers, memories,
SEND/RETURN loop, looper, system settings, computers and phones, import of `.tsl` files, backup and reset. Footswitch and pedal function lists are in `controls.md`; jacks and wiring in
`hardware.md`.

Sources (PDFs in `manuals/`, page = PDF page):
- **REF**: Reference Manual eng03 (2024). **PRM**: Parameter Guide eng03 (2024).
- **MIDI**: MIDI Implementation eng02 (2026-03-01), system address map and program change table.
- **BTS**: BTS for GX-100 PC Owner's Manual, HTML v2.0.0, the newest found
  (`static.roland.com/manuals/gx-100_bts_pc_v200/en-US/`); cited by page id.
- **UPD**: boss.info System Program 2.05 and BTS 2.0.3 download pages.
- **Tone Studio 2.0.3 definitions**: the program's address map, option lists and chain editor rules,
  read from a local install 2026-12-06 (facts only, see `README.md`).

Everything is official unless marked (inference) or (unofficial). Screen buttons are written `<NAME>`,
hardware controls `[NAME]`.

## Panel
`#` = part number on [`blueprints/gx-100.svg`](blueprints/gx-100.svg) (cite as `GX-100 #20 C2/TUNER`).

| # | Control | Play mode function | Source |
|---|---|---|---|
| 18, 19 | BANK [down] [up] | Select bank; with BANK MODE WAIT1/WAIT2 the display blinks until a number is pressed | REF p.16, PRM p.106 |
| 21-24 | [1]-[4] | MEMORY mode: select memory in the bank. MANUAL mode: assigned functions | REF p.16, p.22 |
| 25 | [C1] (CTL1) | Function set in CONTROL FUNCTION (per memory or system) | PRM p.69 |
| 20 | [C2/TUNER] (CTL2) | Press: tuner on/off. Long press (factory): manual mode | REF p.14, p.21 |
| 17, 16 | EXP1 pedal; toe switch indicator EXP 1 SW | Pedal: FV, WAH... per CONTROL FUNCTION. Press the toe hard: PEDAL FX on/off | REF p.85, PRM p.69-71 |
| 15 | [OUTPUT LEVEL] | Overall volume (value shown top right) | REF p.13 |
| 2-5 | Knobs [1]-[4] | Edit the parameters shown at the screen bottom (set in KNOB SETTINGS); turn while pressed for big steps | REF p.20, p.27 |
| 6 | [SELECT] | Play screen: change memory. Edit: select; press = selected effect on/off | REF p.18, p.26 |
| 7, 8 | PAGE [<] [>] | Play screen modes: tuner, number (default), name, control, chain | REF p.18-19 |
| 9 | [EFFECTS] | Effect chain screen | REF p.26 |
| 10 | [CTL/EXP] | CONTROL FUNCTION, ASSIGN SETTINGS, KNOB SETTINGS, MEMORY MIDI | REF p.20, p.52 |
| 11 | [MENU] | System menu | REF p.39 |
| 14 | [IN/OUT SETTINGS] | Input, output and global EQ settings | REF p.8, p.12 |
| 13 | [WRITE] | WRITE, EXCHANGE, INITIALIZE, INSERT; held at power on: updater | REF p.36-38 |
| 12 | [EXIT] | Leave a screen; hold on the play screen: unlock LOCK; hold + press [SELECT]: delete effect from chain | PRM p.105, REF p.34 |
| 33 | GND LIFT (rear) | Normally off; LIFT against hum from the SEND/RETURN loop | REF p.3 |
| 1 | Touch screen (480x272) | Swipe number or name to change memory, drag parameters, touch icons | REF p.16-19 |

## Memories
| Item | Value | Source |
|---|---|---|
| User | U01-1..U50-4 (200), writable | REF p.16 |
| Preset | P01-1..P25-4 (100), read only; copy by writing to a user memory | REF p.16 |
| Bank | 4 memories ([1]-[4]); REF p.16 says "three", a manual error | REF p.16 |
| Index n (1-200) | bank = (n-1)//4+1, number = (n-1)%4+1 (1 = U01-1, 200 = U50-4); MIDI PC 0-199 = user, 200-299 = preset | MIDI |
| Unsaved edits | Lost on power off (auto off included) or memory change | REF p.36, PRM p.104 |
| Name | 16 characters in the `.tsl` (project format); the manuals give no limit | `tsl-format.md` |

Selecting: BANK [up]/[down] then [1]-[4], or swipe the number on screen, or turn [SELECT] (REF p.16-18).
Carryover between memories needs the same chain and types in both plus MASTER > CARRYOVER ON (REF p.35).

### WRITE menu ([WRITE], REF p.36-38, PRM p.115-118)
| Function | Steps |
|---|---|
| WRITE (save, rename, save elsewhere) | [WRITE] > <WRITE> (or knob [1]) > knob [1] picks U01-1..U50-4 (hold and turn: jump banks) > edit name > <EXEC: [WRITE]> or [WRITE] |
| EXCHANGE (swap two user memories) | Select memory > [WRITE] > <EXCHANGE> (knob [2]) > knob [1] picks the other > [WRITE] > <OK> |
| INITIALIZE (reset all effects) | [WRITE] > <INITIALIZE> (knob [3]) > knob [1] picks memory > [WRITE] > <OK> |
| INSERT (shift later memories back) | [WRITE] > <INSERT> (knob [4]) > knob [1] picks position > [WRITE] > <OK>. U50-4 is deleted |

Name editing (also for input setting names): PAGE [<] [>] move the cursor, turn [SELECT] change the
character, turn [2] character type, turn [3] upper/lower case, press [3] delete, press [4] insert space,
<DELETE ALL> clear (REF p.37-38).

### Tuner (REF p.14-15, PRM p.106-108)
Start with [C2/TUNER], PAGE [<] from the play screen, or the EXP pedal at minimum (FV+TUNER functions).
[SELECT] switches mono or True Temperament, normal or streaming display (polyphonic removed in 2.04).
Knobs: [1] REF. PITCH 435-445 Hz (440), [2] TUNER OUTPUT MUTE/BYPASS/THRU, [3] TT TYPE, [4] TT OFFSET.
Exit: press the tuner switch again (inference from the TUNER function, PRM p.70).

### Tempo (PRM p.65, p.70, p.109)
MASTER BPM 40-250 is stored per memory; MASTER > TEMPO HOLD ON keeps the BPM across memories. Tap tempo
needs a switch set to BPM TAP in CONTROL FUNCTION. With MENU > MIDI > SYNC CLOCK set to an external
clock, MASTER BPM is overridden; INTERNAL uses it.

## Play screen (REF p.16-20)
PAGE [<] [>] cycle the modes: tuner, memory number (power-on default), memory name, control, chain.

| Mode | Shows |
|---|---|
| Tuner | Tuner (as [C2/TUNER]) |
| Memory number, memory name | Large number or name; the 4 KNOB SETTINGS parameters at the bottom (drag or turn [1]-[4]) |
| Control | Touch buttons mirroring the footswitches; in MANUAL mode, the ASSIGN NUM on each switch |
| Chain | Chain, view only; [EFFECTS] or <EFFECTS> to edit |

Output level meter at the upper right; the menu icon opens [MENU]. No memo field exists on the pedal
(none documented). Footswitch LED colours follow MENU > COLOR MODE (TYPE 1 by effect type, colours not
published; TYPE 2 white plus red, yellow, blue). PEDAL FX indicator: toe switch state.

## [EFFECTS]: chain editing (REF p.26-35, PRM p.65-68)
Press [EFFECTS] (or touch <EFFECTS>): chain in the centre, the selected block's parameters at the bottom
(4 per page, PAGE [<] [>]). <EFFECTS PALETTE> shows every effect (bass effects after guitar effects).

| Task | Touch | Buttons only ([EFFECTS] toggles palette/chain focus, REF p.34) |
|---|---|---|
| Select block | Touch icon | Turn [SELECT] |
| On/off | Touch the selected icon again | Press [SELECT] |
| Edit | Drag bottom parameters; PAGE for more | Turn [1]-[4] (pressed = coarse) |
| All parameters (KNOB VIEW) | Long press icon, or menu icon > <KNOB VIEW> | Long press [SELECT] |
| Insert | Palette: drag icon onto a "+" in the chain | Chain: select the block before the spot; [EFFECTS]; turn [SELECT] to the effect; press [SELECT] |
| Replace | Drag palette icon onto a block > <OK> | Palette: pick effect; [EFFECTS]; pick block; [EFFECTS]; hold [EFFECTS] + press [SELECT] |
| Move | Hold and drag the icon | Hold [SELECT] down and turn |
| Delete | Drag the block onto the palette (turns blue) > <OK>, or menu icon > <DELETE> | Hold [EXIT] + press [SELECT] |

- The model inside a block (amp TYPE, delay TYPE...) is a parameter; replacing changes the block.
- Confirmations: <DON'T SHOW AGAIN> or MENU > PLAY OPTION DELETE/OVERWRITE WARNING OFF.
- Deleting a block that is an assign target turns that assign OFF (REF p.54).
- No copy/paste or effect library on the pedal (none documented); use BTS.

### Limits (REF p.28-29, p.91-92, PRM p.66-68)
| Item | Limit |
|---|---|
| Blocks per chain | 15 effect blocks (CHAIN IS FULL!); DIVIDER/SPLITTER/MIXER, PHRASE LOOP and SEND/RETURN are not counted, hence the specs' "15+3" (Tone Studio 2.0.3 chain editor, verified 2026-12-06) |
| Same effect | 9 (two PARAMETRIC EQ etc. are fine) |
| AIRD PREAMP + AIRD BASS PREAMP | 2 together (Tone Studio) |
| PHRASE LOOP, SEND/RETURN, DIVIDER/MIXER pair | 1 each |
| DSP | Palette icons grey out; DSP RESOURCE IS FULL! / CAN NOT OVERWRITE! No numeric budget published |

DSP classes (PRM p.66-68): large = AIRD PREAMP, AIRD BASS PREAMP, ANALOG DELAY, TERA ECHO, REVERB+,
SHIMMER REVERB, OVERTONE, PRIME CHORUS/PHASER/VIBRATO/FLANGER; medium = X DISTORTION, X-OD, DISTORTION,
BOOSTER, OD, FUZZ, METAL, X-COMP, DELAY PLUS, SPACE ECHO; small = COMPRESSOR, REVERB, PARAMETRIC EQ,
DELAY, NOISE SUPPRESSOR, FOOT VOLUME, WAH, DIVIDER, MIXER, SEND/RETURN (lists not exhaustive).

### DIVIDER/MIXER: parallel chain (PRM p.48-49, REF p.34-35)
Dragging DIVIDER/MIXER into the chain adds both and creates channels A and B between them.
- DIVIDER MODE SINGLE: only A or B sounds (CH SELECT). MIX MODE SWITCH cuts the old channel's tails;
  MIX keeps them. Switch live with footswitch function DIV CH.SEL or an assign to DIVIDER CH SELECT.
- DIVIDER MODE DUAL: A and B both sound; optional DYNAMIC split (by picking strength) and FILTER split
  (low/high pass at a cutoff) per channel.
- MIXER: MODE STEREO or PAN L/R, A/B levels; A/B BALANCE and SPREAD in DUAL.
- Pedal functions (WAH, FOOT VOLUME, PEDAL BEND) act on the first such block, or the one on channel A.
- Byte layout of a parallel chain: `tsl-format.md`.

### MASTER block (PRM p.65, REF p.10, p.35)
Last block of the chain, stored per memory: MEMORY LEVEL, BPM, KEY (for HARMONIST), INPUT SETTING
(SYSTEM or 1-10), AMP CTL1/2, CARRYOVER, TEMPO HOLD. Carryover between memories needs the same blocks in
the same order with the same types; within a memory each delay/reverb has its own CARRYOVER.

### User IR
AIRD PREAMP SP TYPE USER1-16 select user cabinet IRs, loaded with BTS [IR LOADER] (PRM p.11); no loading
on the pedal.

## [CTL/EXP]: controllers (REF p.20-25, p.52-58, PRM p.69-102)
Four screens. Value lists and `.tsl` bytes are in `controls.md`. Save each change in the memory with
[WRITE].

| Screen | Steps | Content |
|---|---|---|
| <CONTROL FUNCTION> | [SELECT] picks a controller row; [1]-[4] edit | FUNC, MODE (TOGGLE/MOMENT), PREF (MEMORY = per memory, SYSTEM = shared) for BANK, [1]-[4], EXP1 SW, CTL1-4, CUR NUM, MANUAL 1-4, EXP1, EXP2. Pedal functions appear only if the block is in the chain |
| <ASSIGN SETTINGS> | [SELECT] picks NUM 1-20, press [SELECT] = on (green); [1]-[4] edit; PAGE for more | SW, TARGET (category, parameter), MIN, MAX, SOURCE, MODE, ACT LOW/HIGH, then source-specific items (INPUT SENS, INT PDL, WAVE PDL, MIDI CC/PC) |
| <KNOB SETTINGS> | [SELECT] picks knob 1-4; [2] CATEGORY, [3] TARGET | Parameters on the play screen knobs (no MIDI targets) |
| MEMORY MIDI | [SELECT] picks set 1-4; [1]-[4] edit | CH, BANK MSB/LSB, PC#, CC1#/VALUE, CC2#/VALUE sent on memory change |

Assign rules (PRM p.98-100): switch off = MIN, on = MAX; pedal heel = MIN, toe = MAX; MIN > MAX reverses;
changing TARGET can reset MIN/MAX; ACT LOW/HIGH limit the pedal travel used (0/127 for switches).
Quick assign: in [EFFECTS], long press the knob [1]-[4] of a parameter; ASSIGN SETTINGS opens on the
first free NUM with the target set; press [SELECT] to turn it on (ASSIGN SETTINGS IS FULL! if 20 used).
MANUAL mode: [1]-[4] run the assigns with SOURCE MAN 1-4 (REF p.23-25).

## SEND/RETURN loop (PRM p.49-50, p.70, REF p.3, p.92)
Rear SEND (out, 1 kOhm, -10 dBu) and RETURN (in, 1 MOhm, -10 dBu, max +8 dBu), mono. The SEND/RETURN
block (one per chain) sends its input to SEND and outputs RETURN, at its place in the chain.

| Parameter | Values |
|---|---|
| ON/OFF | OFF, ON. Footswitch function SEND/RETURN toggles it |
| MODE | NORMAL (RETURN replaces the signal), DIRECT MIX (RETURN mixed with dry), BRANCH OUT (SEND only, RETURN ignored) |
| SEND LEVEL, RETURN LEVEL | 0-200 (unity probably 100, unconfirmed) |
| ADJUST | 0-100, phase alignment for DIRECT MIX |
| INVERT | OFF, ON (RETURN phase) |

Use: [EFFECTS] > palette > drag SEND/RETURN to the spot (drive pedal: before AIRD PREAMP; time effects:
after it) > MODE NORMAL > set levels so on/off doesn't jump in volume > [WRITE]. GND LIFT to LIFT if the
loop hums. 4-cable method (Roland support): guitar -> INPUT, SEND -> amp INPUT, amp FX SEND -> RETURN,
OUTPUT L/MONO -> amp FX RETURN; the block replaces AIRD PREAMP (amp preamp in the loop).

## Looper (REF p.87-90, PRM p.51, p.106)
- Block PHRASE LOOP (one per chain), parameter LOOP LEVEL 0-100 (100 = live level). At the end of the
  chain the loop keeps its effects; before delay/reverb it plays through them.
- System ([MENU] > PLAY OPTION): LOOP MODE MONO 38 s or STEREO 19 s; LOOP REC ACTION REC>PLAY>DUB or
  REC>DUB>PLAY.
- Footswitches in CONTROL FUNCTION: LOOP CTL (one switch does everything), LOOPER STOP, LOOPER CLEAR. REF
  example: CTL1 = LOOP CTL, CTL3 = STOP, CTL4 = CLEAR (external FS-6/FS-7).

| LOOP CTL press (REC>PLAY>DUB) | Result | LED TYPE 1 / TYPE 2 |
|---|---|---|
| Press, empty | Record | Red / red |
| Press | Play (loop length set) | Green / blue |
| Press, press | Overdub, back to play | Orange / yellow |
| Two quick presses | Stop, phrase kept | Green blink / blue blink |
| Long press | Erase | Blue / blue |

Memory change and power off are not documented: expect the loop to be lost (inference; test).

## [IN/OUT SETTINGS] (system, PRM p.112-114)
| Item | Reach | Values |
|---|---|---|
| INPUT SETTINGS | <INPUT SETTINGS> or knob [1] | NUM 1-10 (knob [1]), GUITAR/BASS (knob [3]), SENS -20..+20 dB (knob [4]), name (<NAME EDIT>, save with [WRITE]); [SELECT] picks the active one (blue = SYSTEM) |
| OUTPUT SELECT | <OUTPUT SELECT> or knob [2] | Knob [4] or [SELECT]; values below |
| GLOBAL EQ | <GLOBAL EQ> | ON/OFF; LOW, LOW-MID, HIGH-MID, HIGH GAIN and LEVEL -20..+20 dB; MID FREQ 20.0 Hz-12.5 kHz; MID Q 0.5-16; LOW CUT FLAT, 20.0 Hz-12.5 kHz; HIGH CUT 20.0 Hz-12.5 kHz, FLAT. Applies to the output of every memory |
| OUTPUT SETTING | <OUTPUT SETTING> | -10 dBu (guitar amp), +4 dBu (keyboard amp, mixer, recorder). Reference level, not volume |

Input level: GUITAR, then raise SENS until the yellow peak indicator flashes on a strong strum (REF p.9).
Each memory chooses MASTER > INPUT SETTING = 1-10 or SYSTEM (REF p.10).

OUTPUT SELECT values (stored index 0-14, MIDI): 0 LINE/PHONES, 1 JC-120 RETURN, 2 JC-120 INPUT,
3 KATANA-100/212 RETURN, 4 KATANA-100/212 INPUT, 5 KATANA-100 RETURN, 6 KATANA-100 INPUT, 7 TUBE COMBO 212
RETURN, 8 TUBE COMBO 212 INPUT, 9 TUBE COMBO 112 RETURN, 10 TUBE COMBO 112 INPUT, 11 TUBE STACK 412 RETURN,
12 TUBE STACK 412 INPUT, 13 BASS AMP WITH TWEETER, 14 BASS AMP NO TWEETER. Since 2.04 inactive when the
memory has no amp block. BOSS recommends a RETURN input (REF p.13).

## [MENU] (system, REF p.39-40, PRM p.103-111)
Press [MENU], touch an icon (some open a sub-menu), drag the icons or turn knobs [1]-[4]. Without touch:
[SELECT] picks the icon row, knobs [1]-[4] open an item.

| Item | Values | Purpose |
|---|---|---|
| CONTROL MODE | MEMORY, MANUAL | What [1]-[4] do (also long press [C2]) |
| HARDWARE SETTINGS > AMP CONTROL | AMP CTL1, 2: LATCH, PULSE, INVERT | Signal type of the AMP CTL jacks |
| HARDWARE SETTINGS > EXP HOLD | EXP1, EXP2: OFF, ON | Keep the pedal position across memories with the same EXP function |
| HARDWARE SETTINGS > PEDAL CALIBRATION | THRESHOLD 1-16 | EXP1 calibration, toe switch sensitivity (below) |
| HARDWARE SETTINGS > LCD BRIGHTNESS | 1-10 | |
| HARDWARE SETTINGS > COLOR MODE | TYPE 1, TYPE 2 | Effect colours by type, or white plus red/yellow/blue |
| HARDWARE SETTINGS > AUTO OFF | OFF, 20 MIN (factory), 1, 5, 10 HOURS | Auto power off; unsaved edits are lost |
| HARDWARE SETTINGS > Bluetooth | name AUDIO 1/MIDI 1..9 | Needs the BT-DUAL adaptor |
| HARDWARE SETTINGS > LOCK | KNOB, BUTTON, OUTPUT LEVEL, TOUCH SCREEN | Lock controls; unlock: hold [EXIT] |
| PLAY OPTION | BANK MODE WAIT1/WAIT2/IMMEDIATE; BANK EXTENT MIN/MAX; LOOP MODE MONO 38 s/STEREO 19 s; LOOP REC ACTION; DELETE and OVERWRITE WARNING | Bank behaviour and range, looper, warnings |
| TUNER | See Tuner | |
| MIDI > MIDI SETTING | RX/TX CHANNEL, THRU, SYNC CLOCK, CLOCK OUT, CC# per switch and pedal | |
| MIDI > PROGRAM MAP BANK1-3 | FIX/PROG; PC 1-128 to memories | |
| USB | EFX OUT, MIX, DRY OUT, DRY TO EFX 0-200%; DIRECT MONITOR; LOOPBACK; USB DRIVER VENDOR/GENERIC | DIRECT MONITOR must be ON to hear the pedal (not saved, ON at power on). VENDOR for Windows |
| FACTORY RESET | FROM, TO: SYSTEM, U01-1..U50-4 | See Backup |

Elsewhere: PREF (MEMORY or SYSTEM per switch) and KNOB SETTINGS are under [CTL/EXP] (PRM p.69, p.101).
KNOB SETTINGS and TEMPO HOLD are stored per memory (`tsl-format.md`).

### System settings: stored ranges and defaults (Tone Studio 2.0.3 definitions, verified 2026-12-06)
System data is not part of a `.tsl` memory; these are the values after a system reset.

| Setting | Stored values | Default |
|---|---|---|
| OUTPUT SELECT | 0-14 as listed above (0 is labelled LINE/PHONES (RECORDING)) | 0 LINE/PHONES |
| OUTPUT SETTING (LEVEL SELECT) | 0 -10 dBu, 1 +4 dBu | -10 dBu |
| EXP1 HOLD, EXP2 HOLD | 0 OFF, 1 ON | ON |
| PREF of each controller (NUM 1-4, BANK DOWN/UP, CUR NUM, MANUAL 1-4, CTL 1-4, EXP1 SW, EXP1, EXP2) | 0, 1 (MEMORY, SYSTEM) | 0 (MEMORY; label order inferred from Tone Studio's list) |
| System controller functions and modes | Same lists as the per-memory ones (`controls.md`) | NUM/BANK own function, CTL2 TUNER/MAN, EXP1 FV/PEDAL FX, others OFF, TOGGLE |
| CONTROL MODE | 0-3 (0 MEMORY, 1 MANUAL) | MEMORY |
| INPUT SETTING (system) | 0-9 = setting 1-10; each: INST TYPE GUITAR/BASS, INPUT LEVEL -20..+20 dB | 1, GUITAR, 0 dB |
| GLOBAL EQ | SW OFF/ON; gains and LEVEL -20..+20 dB; MID FREQ index of the 20.0 Hz-12.5 kHz list; Q 0.5-16 | ON, all 0 dB, LOW-MID 400 Hz, HIGH-MID 4.00 kHz, Q 1, cuts FLAT |
| BANK MODE | WAIT1, WAIT2, IMMEDIATE | WAIT1 |
| BANK EXTENT MIN/MAX | 0-74 (U01-P25) | 0-74 |
| AUTO OFF | 0 OFF, 1 10 HOURS, 2 5 HOURS, 3 1 HOUR, 4 20 MIN | 20 MIN |
| COLOR MODE | TYPE 1, TYPE 2 | TYPE 1 |
| LOOP MODE, REC ACTION | MONO/STEREO; REC->PLAY->DUB, REC->DUB->PLAY | MONO, REC->PLAY->DUB |
| TUNER REF. PITCH | 435-445 Hz | 440 Hz |
| MIDI SYNC CLOCK | AUTO, INTERNAL, MIDI(AUTO), USB(AUTO) | INTERNAL |
| USB EFX OUT, MIX, DRY OUT, DRY TO EFX | 0-200% | 100% |

Saving system settings: no step is documented; only USB DIRECT MONITOR is stated as not saved, so the
others are kept automatically (inference; check after a power cycle).

### EXP1 calibration (REF p.83-85)
1. [MENU] > <HARDWARE SETTINGS> > <PEDAL CALIBRATION>.
2. Heel down, press [WRITE] ("OK"). Toe down, press [WRITE] ("OK").
3. Press the toe hard: the PEDAL FX indicator must light. To change sensitivity, redo the toe step with
   THRESHOLD (knob [4]).
4. Press [WRITE]: "COMPLETED!". "OUT OF RANGE! SET AGAIN." means a step was wrong.
Do it when the volume pedal does not fully cut or PEDAL FX does not switch.

## BOSS TONE STUDIO 2.0.3 (Windows)
Setup: install the GX-100 Driver 1.0.1 first; pedal MENU > USB > USB DRIVER = VENDOR; connect USB, power
on the pedal, start BTS, pick "GX-100" (first launch). BTS 2.0.3 needs System Program 2.04+. Windows 10:
if BTS can't connect, allow apps to access the microphone (UPD, BTS 116337803185734667). Without the
pedal, livesets can be edited but not written. Top buttons: EDITOR, LIBRARIAN, WRITE, TUNER, MENU,
IR LOADER, BOSS TONE EXCHANGE.

### LIBRARIAN (project workflow)
| Task | Steps | Source |
|---|---|---|
| Import a `.tsl` | [Import] > [FILE] > choose file > [Open]: added as a liveset | BTS 116483595185741835 |
| Back up all user memories | [Import] > [GX-100] > name > [OK] > "Completed!!" | BTS 116461451185740299 |
| Save a liveset as `.tsl` | [Export] > pick liveset > [FILE] > name > [Save] | BTS 116482187185741323 |
| Write a whole liveset | [Export] > pick liveset > [GX-100] > "Completed!!". Memories past 200 are not written | BTS 116475147185740811 |
| Write some memories | Drag memories (Shift/Ctrl for several) onto a user memory in the GX-100 list. Red area = overwrite, red line = insert. Non-consecutive selections land consecutive | BTS 116493579185742859 |
| Move, delete | Alt + drag moves; [Delete] key deletes (no undo) | BTS 118029323185745163, 116507659185744395 |

Limits: 300 memories per liveset, 30 livesets kept in BTS (BTS 116485003185742347). Every overwrite of
a pedal memory is final; back up first.

Editor: [WRITE] (upper right) > pick a user memory > optional name > [WRITE]; [INITIALIZE] resets a memory
(BTS 116434571185738763).

## Backup, reset, update
| Task | How | Content |
|---|---|---|
| Memories backup | LIBRARIAN [Import] > [GX-100], then [Export] > [FILE] | User memories only (`.tsl`) |
| Full backup | BTS [MENU] > ALL DATA BACKUP; can be written back | All parameters incl. memories and system settings (BTS 116568843185755147, REF p.46). File reportedly `.alb`, restore all or nothing (unofficial) |
| Factory reset | [MENU] > <FACTORY RESET> > knob [1] FROM, knob [2] TO (SYSTEM, U01-1..U50-4; all = SYSTEM to U50-4) > <EXEC: [WRITE]> > <OK> | Resets the chosen range; presets untouched (REF p.43-45) |
| Firmware update | Hold [WRITE] at power on until "GX-100 Updater", connect USB, copy the update files to the "GX-100" drive root, eject, wait for "COMPLETE", power off. Never cut power during it | Back up first (UPD) |
| Firmware version | Lower right of the startup screen | UPD |

## Computers and phones (researched 2026-12-06)
Sources: REF p.46-51, PRM p.104-110, BTS PC and mobile manuals v2.0.0, GX-100 Driver 1.0.1 readme,
boss.info download pages, App Store and Google Play, Roland support FAQs (article ids in the research
notes). Unofficial and inferred items are marked.

| Device | Link | What works |
|---|---|---|
| Windows 10/11 (x86/x64) or macOS 11+ | USB cable, driver 1.0.1, USB DRIVER = VENDOR | BTS 2.0.3: editor, librarian, `.tsl` import/export, ALL DATA BACKUP, IR LOADER, TONE EXCHANGE; audio interface (playback MAIN 1-2, DRY 3-4); MIDI; firmware update |
| iPhone, iPad (iOS/iPadOS 16+) | Bluetooth (BT-DUAL) | App "BTS for GX-100" 2.0.4: editor, librarian, files and iCloud Drive, TONE EXCHANGE, tuner, backup; audio streaming from the phone |
| iPhone, iPad | USB cable, USB DRIVER = GENERIC + power cycle | Audio interface for iOS recording apps (GarageBand...). Cable: USB-C to USB-B, or Lightning to USB Camera Adapter (inference) |
| Android 7.0+ | Bluetooth (BT-DUAL) | App "BTS for GX-100" 2.0.3, same as iOS with Google Drive; Location must be ON |
| Android | USB cable | Not documented by BOSS: treat as unsupported |

Both mobile apps need system 2.04+, connect over Bluetooth only and have no IR LOADER. The old name
"GX-100 Editor" (REF p.51) is the same app. Users report slow patch transfers over Bluetooth, about
10-15 s each (unofficial).

### Bluetooth: BT-DUAL adaptor (optional)
- Install (REF p.49): power off and unplug; remove the cover screw of the rear Bluetooth ADAPTOR port;
  plug in the BT-DUAL and fix it with the same screw.
- Specs (Roland FAQ): Bluetooth 4.2, about 10 m, powered by the GX-100, one device per function (audio
  and app can be two phones).
- Audio (play along): hold the BT-DUAL button until it blinks fast, pick "GX-100 Audio" in the phone's
  Bluetooth settings. Music comes out of OUTPUT and PHONES; volume on the phone. One way only: the
  GX-100 can't send audio to the phone (record with a cable).
- App: open BTS for GX-100 > [Bluetooth MIDI DEVICE] > "GX-100" (iOS: tap "Pair") > back > [OK].
  Always connect from inside the app, never from the phone settings. Problems: forget "GX-100 MIDI" in
  the phone settings and reconnect. Several units: MENU > HARDWARE SETTINGS > Bluetooth ID 1-9.

### Windows: audio interface (driver readme, PRM p.110)
| Windows device | Direction | Content | Level (MENU > USB) |
|---|---|---|---|
| MAIN (GX-100), record | GX-100 to PC | Processed sound (+ PC audio if LOOPBACK ON) | EFX OUT LEVEL 0-200% |
| DRY (GX-100), record | GX-100 to PC | Clean guitar | DRY OUT 0-200% |
| MAIN (GX-100), playback | PC to GX-100 | Mixed at the output, no effects | MIX LEVEL 0-200% |
| DRY (GX-100), playback | PC to GX-100 | Through the effects (re-amping) | DRY TO EFX 0-200% |

48 kHz; converters AD 24-bit, DA 32-bit (REF p.92). ASIO device "GX-100", no ASIO Direct Monitor: turn
DAW input monitoring off and listen on the GX-100 (DIRECT MONITOR ON). Driver panel: Start > BOSS >
GX-100 (buffer sizes). MIDI ports "GX-100" and "GX-100 DAW CTRL" (purpose undocumented); program
changes from a DAW switch memories; no MIDI bulk dump (backups via BTS).

| Task | Steps |
|---|---|
| Record | DAW device "GX-100" (ASIO); track input MAIN (and DRY on a second track for a clean copy); monitoring off; record |
| Re-amp | Record DRY; route that track's output to DRY; record a new track from MAIN while tweaking the tone |
| Stream | LOOPBACK ON: guitar and PC audio together on MAIN; select "MAIN (GX-100)" as the input in OBS/Discord |
| User IR | BTS [IR LOADER] > [LOAD] > WAV 44.1/48/96 kHz, 16/24-bit > USER-1..16; pick in AIRD PREAMP SP TYPE USER1-16 |

Windows 10: if BTS can't connect, allow apps to use the microphone (Settings > Privacy). Don't
power-cycle the GX-100 or unplug USB while an app uses it.

## Errors (REF p.91)
OUT OF RANGE! SET AGAIN. (calibration), ASSIGN SETTINGS IS FULL!, CHAIN IS FULL!, DSP RESOURCE IS FULL!,
CAN NOT OVERWRITE!, THE NUMBER OF SAME FX IS LIMITED TO 9., USB MIDI OFFLINE! (USB cable). REF has no
troubleshooting table.

## Unknowns
1. Whether system settings save without a step (inference: yes). Defaults: see the system settings
   table (Tone Studio); [C1]'s default system function is OFF.
2. Knob shortcuts for <GLOBAL EQ> and <OUTPUT SETTING>; layout of the [MENU] icons.
3. Whether a `.tsl` carries system data (the project's files show none: `tsl-format.md`).
4. Whether [Export] > [GX-100] always starts at U01-1 and what happens to memories past the liveset count.
5. ALL DATA BACKUP steps and whether it includes IR user data; whether factory reset clears IR data and
   input setting names; whether firmware updates keep memories.
6. No BTS manual for 2.0.3 found (newest v2.0.0). Firmware 2.05 notes list bug fixes only.
7. SEND/RETURN level defaults and unity; whether SEND carries signal with the block off; whether a loop
   survives a memory change; LOOP MODE defaults.
8. Bluetooth latency; Android USB; which functions iOS GENERIC mode limits; whether the mobile app
   imports a PC `.tsl` (very likely, same liveset format).
9. How to drop an effect on lane B by touch; user IR format and whether IRs travel in a `.tsl`.
   (Settled 2026-12-06 by Tone Studio: 15 effect blocks plus DIVIDER/MIXER, looper and SEND/RETURN;
   KNOB SETTINGS and TEMPO HOLD are per memory.)
