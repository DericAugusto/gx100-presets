"""Generate the GX-100 effect spec and its knowledge reference.

Writes ``spec/effects.json``, ``spec/fx_types.json``, ``spec/enums.json`` and
``knowledge/gx100/effect-parameters.md`` from the tables in this module, which are
the single source for effect parameters. Sources, versions and confidence
levels are described in ``knowledge/gx100/README.md``.

Value text syntax in :data:`PARAMS`:

* ``"0..100"``: numeric range, stored raw as displayed (signed values allowed).
* ``"0.1..10.0 s"``: decimal range, stored as tenths (raw 1..100) unless
  :data:`RAW_RANGES` gives another raw range.
* ``"A, B, C"``: option list, stored as the 0-based index.
* ``"@NAME"``: option list from :data:`LISTS`.
* ``", BPM"`` suffix: the 18 raw values above the range select tempo-synced
  note values (:data:`NOTE_VALUES`).

Run after editing the tables, then run the tests: ``python tools/make_spec.py``
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "spec"
REFERENCE = ROOT / "knowledge" / "gx100" / "effect-parameters.md"
UPDATED = "2026-12-06"

# Effect type id (byte 0 of a fxItem block) -> name, from the MIDI Implementation.
FX_TYPES = {
  0: "AC GUITAR SIM", 1: "AC RESONANCE", 2: "AIRD PREAMP", 3: "AIRD BASS PREAMP",
  4: "CHORUS", 5: "BASS CHORUS", 6: "PRIME CHORUS", 7: "CLASSIC VIBE",
  8: "COMPRESSOR", 9: "X COMPRESSOR", 10: "X BASS COMP", 11: "DEFRETTER",
  12: "BASS DEFRETTER", 13: "DELAY", 14: "DELAY PLUS", 15: "ANALOG DELAY",
  16: "SPACE ECHO", 17: "SHIMMER DELAY", 18: "TWIST", 19: "WARP",
  20: "PARAMETRIC EQ", 21: "GRAPHIC EQ", 22: "FLANGER", 23: "BASS FLANGER",
  24: "PRIME FLANGER", 25: "BASS PRIME FLANGER", 26: "HARMONIST",
  27: "BASS HARMONIST", 28: "PHRASE LOOP", 29: "DIVIDER", 30: "SPLITTER",
  31: "MIXER", 32: "NOISE SUPPRESSOR", 33: "OCTAVE", 34: "POLY OCTAVE",
  35: "BASS OCTAVE", 36: "BOOSTER", 37: "OVERDRIVE", 38: "BASS OVERDRIVE",
  39: "DISTORTION", 40: "BASS DISTORTION", 41: "FUZZ", 42: "BASS FUZZ",
  43: "X OVERDRIVE", 44: "X BASS OVERDRIVE", 45: "X DISTORTION", 46: "METAL DISTORTION",
  47: "BASS METAL DISTORTION", 48: "OVERTONE", 49: "PAN", 50: "FOOT VOLUME",
  51: "PEDAL BEND", 52: "BASS PEDAL BEND", 53: "WAH", 54: "BASS WAH",
  55: "PHASER", 56: "BASS PHASER", 57: "PRIME PHASER", 58: "PRIME BASS PHASER",
  59: "SCRIPT PHASER", 60: "PITCH SHIFTER", 61: "BASS PITCH SHIFTER", 62: "REVERB",
  63: "REVERB PLUS", 64: "SHIMMER REVERB", 65: "TERA ECHO", 66: "RING MODULATOR",
  67: "ROTARY", 68: "S-BEND", 69: "BASS S-BEND", 70: "SLOW GEAR",
  71: "BASS SLOW GEAR", 72: "TOUCH WAH", 73: "BASS TOUCH WAH", 74: "TREMOLO",
  75: "VIBRATO", 76: "PRIME VIBRATO", 77: "SEND/RETURN", 78: "SLICER",
  79: "HUMANIZER", 80: "FEEDBACKER", 81: "SITAR SIM",
  82: "AUTO WAH",
}

# Parameters per effect in STORED slot order, with Parameter Guide 03 names and value texts.
# Slot order, raw ranges and option orders checked against BOSS TONE STUDIO 2.0.3 (slot n = bytes
# 3 + 4n of the fxItem block).
PARAMS = {
  "AC GUITAR SIM": [
    ("BODY", "0..100"), ("LOW", "-50..+50"), ("HIGH", "-50..+50"), ("LEVEL", "0..100"),
  ],
  "AC RESONANCE": [
    ("TYPE", "NATURAL, WIDE, BRIGHT"), ("RESONANCE", "0..100"), ("TONE", "-50..+50"),
    ("LEVEL", "0..100"),
  ],
  "SLOW GEAR": [
    ("SENS", "0..100"), ("RISE TIME", "0..100"), ("LEVEL", "0..100"),
  ],
  "BASS SLOW GEAR": [
    ("SENS", "0..100"), ("RISE TIME", "0..100"), ("LEVEL", "0..100"),
  ],
  "DEFRETTER": [
    ("SENS", "0..100"), ("DEPTH", "0..100"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"),
    ("ATTACK", "0..100"), ("RESONANCE", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "BASS DEFRETTER": [
    ("SENS", "0..100"), ("ATTACK", "0..100"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "WAH": [
    ("WAH TYPE", "CRY WAH, VO WAH, FAT WAH, LIGHT WAH, 7STRING WAH, RESO WAH"),
    ("PEDAL POSITION", "0..100"), ("PEDAL MIN", "0..100"), ("PEDAL MAX", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "BASS WAH": [
    ("PEDAL POSITION", "0..100"), ("PEDAL MIN", "0..100"), ("PEDAL MAX", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "TOUCH WAH": [
    ("FILTER MODE", "LPF, BPF, HPF"), ("POLARITY", "DOWN, UP"), ("SENS", "0..100"),
    ("FREQUENCY", "0..100"), ("RESONANCE", "0..100"), ("DECAY", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "BASS TOUCH WAH": [
    ("FILTER MODE", "LPF, BPF"), ("POLARITY", "DOWN, UP"), ("SENS", "0..100"),
    ("FREQUENCY", "0..100"), ("RESONANCE", "0..100"), ("DECAY", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "COMPRESSOR": [
    ("TYPE", "BOSS COMP, D-COMP, ORANGE"), ("SUSTAIN", "0..100"), ("ATTACK", "0..100"),
    ("LEVEL", "0..100"), ("TONE", "-50..+50"), ("DIRECT MIX", "0..100"),
  ],
  "X COMPRESSOR": [
    ("ATTACK", "0..100"), ("LEVEL", "0..100"), ("TONE", "-50..+50"), ("RATIO", "@RATIO"),
    ("DIRECT MIX", "0..100"), ("SUSTAIN", "0..100"),
  ],
  "X BASS COMP": [
    ("ATTACK", "0..100"), ("LEVEL", "0..100"), ("TONE", "-50..+50"), ("RATIO", "@RATIO"),
    ("DIRECT MIX", "0..100"), ("THRESHOLD", "0..100"),
  ],
  "BOOSTER": [
    ("TYPE", "MID BOOST, CLEAN BOOST, TREBLE BOOST"), ("BOOST", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "OVERDRIVE": [
    ("TYPE", "@OVERDRIVE TYPE"), ("DRIVE", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "BASS OVERDRIVE": [
    ("DRIVE", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "X OVERDRIVE": [
    ("DRIVE", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "X BASS OVERDRIVE": [
    ("DRIVE", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "X DISTORTION": [
    ("DRIVE", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "METAL DISTORTION": [
    ("TYPE", "METAL DS, METAL ZONE, HM-2, METAL CORE"), ("DIST", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "BASS METAL DISTORTION": [
    ("DIST", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "DISTORTION": [
    ("TYPE", "@DISTORTION TYPE"), ("DIST", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "BASS DISTORTION": [
    ("TYPE", "BASS DS, BASS DI, HI BAND DRIVE"), ("DRIVE", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "FUZZ": [
    ("TYPE", "OCT FUZZ, '60S FUZZ, MUFF FUZZ"), ("FUZZ", "0..120"), ("TONE", "-50..+50"),
    ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"), ("DIRECT MIX", "0..100"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "BASS FUZZ": [
    ("FUZZ", "0..120"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("BOTTOM", "-50..+50"),
    ("DIRECT MIX", "0..100"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
  ],
  "AIRD PREAMP": [
    ("TYPE", "@AIRD TYPE"), ("GAIN", "0..120"), ("LEVEL", "0..100"), ("BASS", "0..100"),
    ("MIDDLE", "0..100"), ("TREBLE", "0..100"), ("PRESENCE", "0..100"),
    ("GAIN SW", "LOW, MID, HIGH"), ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"),
    ("BRIGHT SW", "OFF, ON"), ("SAG", "-10..+10"), ("RESONANCE", "-10..+10"),
    ("DIRECT MIX", "0..100"), ("SP TYPE", "@SP TYPE"), ("MIC TYPE", "@MIC TYPE"),
    ("MIC DISTANCE", "SHORT, MEDIUM, LONG"), ("MIC POSITION", "@MIC POSITION"),
    ("MIC LEVEL", "0..100"),
  ],
  "AIRD BASS PREAMP": [
    ("TYPE", "NATURAL BASS, X-DRIVE BASS, CONCERT, STUDIO BASS, SILVER TUBE, CLASSIC BLUE, SOLID STACK, FAT TUBE, DARK DRV"),
    ("GAIN", "0..120"), ("LEVEL", "0..100"), ("BASS", "0..100"), ("MIDDLE", "0..100"),
    ("TREBLE", "0..100"), ("PRESENCE", "0..100"), ("GAIN SW", "LOW, MID, HIGH"),
    ("SOLO SW", "OFF, ON"), ("SOLO LEVEL", "0..100"), ("BRIGHT SW", "OFF, ON"),
    ("SAG", "-10..+10"), ("RESONANCE", "-10..+10"), ("DIRECT MIX", "0..100"),
    ("SP TYPE", "@SP TYPE"), ("MIC TYPE", "@MIC TYPE"), ("MIC DISTANCE", "SHORT, MEDIUM, LONG"),
    ("MIC POSITION", "@MIC POSITION"), ("MIC LEVEL", "0..100"),
  ],
  "NOISE SUPPRESSOR": [
    ("THRESHOLD", "0..100"), ("RELEASE", "0..100"), ("DETECT", "INPUT, NS INPUT"),
  ],
  "DIVIDER": [
    ("MODE", "SINGLE, DUAL"), ("CH SELECT", "A, B"), ("MIX MODE", "SWITCH, MIX"),
    ("A:DYNAMIC", "OFF, POLARITY+, POLARITY-"), ("A:DYNAMIC SENS", "0..100"),
    ("A:FILTER", "OFF, LPF, HPF"), ("A:CUTOFF FREQ", "@DIVIDER FREQ"),
    ("B:DYNAMIC", "OFF, POLARITY+, POLARITY-"), ("B:DYNAMIC SENS", "0..100"),
    ("B:FILTER", "OFF, LPF, HPF"), ("B:CUTOFF FREQ", "@DIVIDER FREQ"),
  ],
  "MIXER": [
    ("MODE", "STEREO, PAN L/R"), ("A LEVEL", "0..100"), ("B LEVEL", "0..100"),
    ("A/B BALANCE", "100:0..0:100"), ("SPREAD", "0..100"),
  ],
  "PARAMETRIC EQ": [
    ("LOW GAIN", "-20..+20 dB"), ("HIGH GAIN", "-20..+20 dB"), ("LEVEL", "-20..+20 dB"),
    ("LOW-MID FREQ", "@FREQ"), ("LOW-MID Q", "@PEQ Q"), ("LOW-MID GAIN", "-20..+20 dB"),
    ("HIGH-MID FREQ", "@FREQ"), ("HIGH-MID Q", "@PEQ Q"), ("HIGH-MID GAIN", "-20..+20 dB"),
    ("LOW CUT", "@LOW CUT"), ("HIGH CUT", "@HIGH CUT"),
  ],
  "GRAPHIC EQ": [
    ("31.5Hz", "-20..+20 dB"), ("63Hz", "-20..+20 dB"), ("125Hz", "-20..+20 dB"),
    ("250Hz", "-20..+20 dB"), ("500Hz", "-20..+20 dB"), ("1kHz", "-20..+20 dB"),
    ("2kHz", "-20..+20 dB"), ("4kHz", "-20..+20 dB"), ("8kHz", "-20..+20 dB"),
    ("16kHz", "-20..+20 dB"), ("LEVEL", "-20..+20 dB"),
  ],
  "CHORUS": [
    ("TYPE", "MONO, DIR/EFX, STEREO, DUAL"), ("DIRECT LEVEL", "0..100"), ("RATE", "0..100, BPM"),
    ("DEPTH", "0..100"), ("EFFECT LEVEL", "0..100"), ("LOW CUT", "@LOW CUT"),
    ("HIGH CUT", "@HIGH CUT"), ("PRE-DELAY", "0.0..40.0 ms"), ("WAVEFORM", "TRI, SINE"),
    ("1:RATE", "0..100, BPM"), ("1:DEPTH", "0..100"), ("1:EFFECT LEVEL", "0..100"),
    ("1:PRE-DELAY", "0.0..40.0 ms"), ("1:WAVEFORM", "TRI, SINE"), ("1:LOW CUT", "@LOW CUT"),
    ("1:HIGH CUT", "@HIGH CUT"), ("2:RATE", "0..100, BPM"), ("2:DEPTH", "0..100"),
    ("2:EFFECT LEVEL", "0..100"), ("2:PRE-DELAY", "0.0..40.0 ms"), ("2:WAVEFORM", "TRI, SINE"),
    ("2:LOW CUT", "@LOW CUT"), ("2:HIGH CUT", "@HIGH CUT"), ("OUTPUT MODE", "MONO, STEREO"),
  ],
  "BASS CHORUS": [
    ("TYPE", "MONO, STEREO"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("LOW CUT", "@LOW CUT"), ("HIGH CUT", "@HIGH CUT"),
    ("DIRECT LEVEL", "0..100"),
  ],
  "PRIME CHORUS": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("EFFECT LEVEL", "0..100"),
    ("PRE-DELAY", "0.0..40.0 ms"), ("WAVEFORM", "TRI, SINE"), ("LOW CUT", "@LOW CUT"),
    ("HIGH CUT", "@HIGH CUT"), ("SWEETNESS", "0..100"), ("BELL", "0..100"),
    ("OUTPUT MODE", "MONO, STEREO"),
  ],
  "OVERTONE": [
    ("LOWER LEVEL", "0..100"), ("UPPER LEVEL", "0..100"), ("UNISON LEVEL", "0..100"),
    ("DIRECT LEVEL", "0..100"), ("DETUNE", "0..100"), ("OUTPUT MODE", "MONO, STEREO"),
    ("LOW", "-50..+50"), ("HIGH", "-50..+50"),
  ],
  "DELAY": [
    ("TIME", "1..2000 ms, BPM"), ("FEEDBACK", "0..100"), ("EFFECT LEVEL", "0..120"),
    ("DIRECT LEVEL", "0..100"), ("HIGH CUT", "@HIGH CUT"), ("CARRYOVER", "OFF, ON"),
  ],
  "DELAY PLUS": [
    ("TYPE", "MONO, DIR/EFX, STEREO, PAN, REVERSE, DUAL"), ("DIRECT LEVEL", "0..100"),
    ("MOD RATE", "0..100"), ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"),
    ("DUCK PRE", "0..100"), ("DUCK POST", "0..100"), ("CARRYOVER", "OFF, ON"),
    ("TIME", "1..2000 ms, BPM"), ("FEEDBACK", "0..100"), ("EFFECT LEVEL", "0..120"),
    ("HIGH CUT", "@HIGH CUT"), ("TAP TIME", "0..100%"), ("AUTO TRIGGER", "OFF, ON"),
    ("MODE", "SERIES, PARALLEL, L/R"), ("1:TYPE", "MONO, PAN, ANALOG, TAPE"),
    ("1:TIME", "1..2000 ms, BPM"), ("1:FEEDBACK", "0..100"), ("1:EFFECT LEVEL", "0..120"),
    ("1:HIGH CUT", "@HIGH CUT"), ("2:HIGH CUT", "@HIGH CUT"),
    ("2:TYPE", "MONO, PAN, ANALOG, TAPE"), ("2:TIME", "1..2000 ms, BPM"), ("2:FEEDBACK", "0..100"),
    ("2:EFFECT LEVEL", "0..120"),
  ],
  "ANALOG DELAY": [
    ("TYPE", "MONO, DIR/EFX"), ("TIME", "12..1200 ms, BPM"), ("FEEDBACK", "0..100"),
    ("EFFECT LEVEL", "0..120"), ("DIRECT LEVEL", "0..100"), ("HIGH CUT", "@HIGH CUT"),
    ("MOD RATE", "0..100"), ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"),
    ("DUCK PRE", "0..100"), ("DUCK POST", "0..100"), ("CARRYOVER", "OFF, ON"),
  ],
  "SPACE ECHO": [
    ("TIME", "1..2000 ms, BPM"), ("FEEDBACK", "0..100"), ("EFFECT LEVEL", "0..120"),
    ("DIRECT LEVEL", "0..100"), ("HIGH CUT", "@HIGH CUT"), ("MOD RATE", "0..100"),
    ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"), ("DUCK PRE", "0..100"),
    ("DUCK POST", "0..100"), ("HEAD", "1, 1+2, 1+3, 2+3, 1+2+3"), ("WOW FLUTTER", "0..100"),
    ("CARRYOVER", "OFF, ON"),
  ],
  "SHIMMER DELAY": [
    ("TIME", "1..2000 ms, BPM"), ("FEEDBACK", "0..100"), ("EFFECT LEVEL", "0..120"),
    ("DIRECT LEVEL", "0..100"), ("HIGH CUT", "@HIGH CUT"), ("MOD RATE", "0..100"),
    ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"), ("DUCK PRE", "0..100"),
    ("DUCK POST", "0..100"), ("PITCH", "-24..+24"), ("PITCH BALANCE", "0..100"),
    ("PITCH FEEDBACK", "0..100"), ("CARRYOVER", "OFF, ON"),
  ],
  "TWIST": [
    ("MODE", "RISE>FALL, RISE>FADE"), ("TRIGGER", "OFF, ON"), ("LEVEL", "0..100"),
    ("RISE TIME", "0..100"), ("FALL TIME", "0..100"), ("FADE TIME", "0..100"),
    ("CARRYOVER", "OFF, ON"),
  ],
  "WARP": [
    ("TIME", "1..2000 ms, BPM"), ("TRIGGER", "OFF, ON"), ("LEVEL", "0..100"),
    ("CARRYOVER", "OFF, ON"),
  ],
  "REVERB": [
    ("TYPE", "HALL S, HALL M, PLATE, ROOM, STUDIO"), ("TIME", "0.1..10.0 s"),
    ("PRE-DELAY", "0..200 ms"), ("EFFECT LEVEL", "0..100"), ("DENSITY", "1..10"),
    ("LOW CUT", "@REVERB LOW CUT"), ("HIGH CUT", "@REVERB HIGH CUT"), ("DIRECT LEVEL", "0..100"),
    ("CARRYOVER", "OFF, ON"),
  ],
  "REVERB PLUS": [
    ("TYPE", "HALL S, HALL M, PLATE, ROOM S, ROOM L, AMBIENCE, SPRING"), ("TIME", "0.1..10.0 s"),
    ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"), ("DENSITY", "1..10"),
    ("PRE-DELAY", "0..200 ms"), ("LOW CUT", "@LOW CUT"), ("HIGH CUT", "@HIGH CUT"),
    ("LOW DAMP", "-50..+50"), ("HIGH DAMP", "-50..+50"), ("MOD RATE", "0..100"),
    ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"), ("DUCK PRE", "0..100"),
    ("DUCK POST", "0..100"), ("DIRECT LEVEL", "0..100"), ("CARRYOVER", "OFF, ON"),
  ],
  "SHIMMER REVERB": [
    ("TIME", "0.1..10.0 s"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"),
    ("DENSITY", "1..10"), ("PRE-DELAY", "0..200 ms"), ("LOW CUT", "@LOW CUT"),
    ("HIGH CUT", "@HIGH CUT"), ("LOW DAMP", "-50..+50"), ("HIGH DAMP", "-50..+50"),
    ("MOD RATE", "0..100"), ("MOD DEPTH", "0..100"), ("DUCK SENS", "0..100"),
    ("DUCK PRE", "0..100"), ("DUCK POST", "0..100"), ("DIRECT LEVEL", "0..100"),
    ("1:PITCH", "-24..+24"), ("2:PITCH", "-24..+24"), ("1:LEVEL", "0..100"), ("2:LEVEL", "0..100"),
    ("CARRYOVER", "OFF, ON"),
  ],
  "TERA ECHO": [
    ("MODE", "MONO, DIR/EFX, STEREO"), ("SPREAD TIME", "0..100"), ("FEEDBACK", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("TONE", "-50..+50"), ("DIRECT LEVEL", "0..100"),
    ("TRIGGER", "OFF, ON"), ("CARRYOVER", "OFF, ON"),
  ],
  "FLANGER": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"),
    ("STEP RATE", "OFF, 0..100, BPM"), ("LOW CUT", "@LOW CUT"), ("EFFECT LEVEL", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "BASS FLANGER": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"),
    ("STEP RATE", "OFF, 0..100, BPM"), ("LOW CUT", "@LOW CUT"), ("EFFECT LEVEL", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "PRIME FLANGER": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"),
    ("TURBO", "OFF, ON"), ("WAVEFORM", "TRI, SINE"), ("STEP RATE", "OFF, 0..100, BPM"),
    ("SEPARATION", "0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180"),
    ("EFFECT LEVEL", "0..100"), ("LOW DAMP", "-100..0"), ("HIGH DAMP", "-100..0"),
    ("DIRECT MIX", "0..100"), ("LOW CUT", "@LOW CUT"), ("HIGH CUT", "@HIGH CUT"),
  ],
  "BASS PRIME FLANGER": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"),
    ("TURBO", "OFF, ON"), ("WAVEFORM", "TRI, SINE"), ("STEP RATE", "OFF, 0..100, BPM"),
    ("SEPARATION", "0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180"),
    ("EFFECT LEVEL", "0..100"), ("LOW DAMP", "-100..0"), ("HIGH DAMP", "-100..0"),
    ("DIRECT MIX", "0..100"), ("LOW CUT", "@LOW CUT"), ("HIGH CUT", "@HIGH CUT"),
  ],
  "PAN": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("WAVEFORM", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "PEDAL BEND": [
    ("PITCH MIN", "-24..+24"), ("PITCH MAX", "-24..+24"), ("PEDAL POSITION", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "BASS PEDAL BEND": [
    ("PITCH MIN", "-24..+24"), ("PITCH MAX", "-24..+24"), ("PEDAL POSITION", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "FOOT VOLUME": [
    ("VOLUME MIN", "0..100"), ("VOLUME MAX", "0..100"), ("CURVE", "SLOW1, SLOW2, NORMAL, FAST"),
    ("PEDAL POSITION", "0..100"),
  ],
  "HARMONIST": [
    ("VOICE", "1 VOICE, 2 MONO, 2 STEREO"), ("1:HARMONY", "@HARMONY"), ("1:LEVEL", "0..100"),
    ("1:PRE-DELAY", "0..300 ms, BPM"), ("1:FEEDBACK", "0..100"), ("2:HARMONY", "@HARMONY"),
    ("2:LEVEL", "0..100"), ("2:PRE-DELAY", "0..300 ms, BPM"), ("DIRECT LEVEL", "0..100"),
    ("1:C", "-24..+24"), ("1:Db", "-24..+24"), ("1:D", "-24..+24"),
    ("1:Eb", "-24..+24"), ("1:E", "-24..+24"), ("1:F", "-24..+24"),
    ("1:F#", "-24..+24"), ("1:G", "-24..+24"), ("1:Ab", "-24..+24"),
    ("1:A", "-24..+24"), ("1:Bb", "-24..+24"), ("1:B", "-24..+24"),
    ("2:C", "-24..+24"), ("2:Db", "-24..+24"), ("2:D", "-24..+24"),
    ("2:Eb", "-24..+24"), ("2:E", "-24..+24"), ("2:F", "-24..+24"),
    ("2:F#", "-24..+24"), ("2:G", "-24..+24"), ("2:Ab", "-24..+24"),
    ("2:A", "-24..+24"), ("2:Bb", "-24..+24"), ("2:B", "-24..+24"),
  ],
  "BASS HARMONIST": [
    ("VOICE", "1 VOICE, 2 MONO, 2 STEREO"), ("1:HARMONY", "@HARMONY"), ("1:LEVEL", "0..100"),
    ("1:PRE-DELAY", "0..300 ms, BPM"), ("1:FEEDBACK", "0..100"), ("2:HARMONY", "@HARMONY"),
    ("2:LEVEL", "0..100"), ("2:PRE-DELAY", "0..300 ms, BPM"), ("DIRECT LEVEL", "0..100"),
    ("1:C", "-24..+24"), ("1:Db", "-24..+24"), ("1:D", "-24..+24"),
    ("1:Eb", "-24..+24"), ("1:E", "-24..+24"), ("1:F", "-24..+24"),
    ("1:F#", "-24..+24"), ("1:G", "-24..+24"), ("1:Ab", "-24..+24"),
    ("1:A", "-24..+24"), ("1:Bb", "-24..+24"), ("1:B", "-24..+24"),
    ("2:C", "-24..+24"), ("2:Db", "-24..+24"), ("2:D", "-24..+24"),
    ("2:Eb", "-24..+24"), ("2:E", "-24..+24"), ("2:F", "-24..+24"),
    ("2:F#", "-24..+24"), ("2:G", "-24..+24"), ("2:Ab", "-24..+24"),
    ("2:A", "-24..+24"), ("2:Bb", "-24..+24"), ("2:B", "-24..+24"),
  ],
  "OCTAVE": [
    ("-2 OCT", "0..100"), ("-1 OCT", "0..100"), ("DIRECT LEVEL", "0..100"),
  ],
  "POLY OCTAVE": [
    ("RANGE", "0..100"), ("OCTAVE LEVEL", "0..100"), ("DIRECT LEVEL", "0..100"),
  ],
  "BASS OCTAVE": [
    ("-2 OCT", "0..100"), ("-1 OCT", "0..100"), ("DIRECT LEVEL", "0..100"),
  ],
  "CLASSIC VIBE": [
    ("MODE", "CHORUS, VIBRATO"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"),
    ("EFFECT LEVEL", "0..100"),
  ],
  "PHASER": [
    ("STAGE", "4 STAGE, 8 STAGE, 12 STAGE"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"),
    ("RESONANCE", "0..100"), ("MANUAL", "0..100"), ("STEP RATE", "OFF, 0..100, BPM"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "BASS PHASER": [
    ("STAGE", "4 STAGE, 8 STAGE, 12 STAGE"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"),
    ("RESONANCE", "0..100"), ("MANUAL", "0..100"), ("STEP RATE", "OFF, 0..100, BPM"),
    ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "PRIME PHASER": [
    ("STAGE", "2 STAGE, 4 STAGE, 8 STAGE, 16 STAGE, 24 STAGE"), ("RATE", "0..100, BPM"),
    ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"), ("WAVEFORM", "TRI, SINE"),
    ("STEP RATE", "OFF, 0..100, BPM"), ("BI-PHASE", "OFF, ON"),
    ("SEPARATION", "0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180"),
    ("LOW DAMP", "-100..0"), ("HIGH DAMP", "-100..0"), ("LOW CUT", "@LOW CUT"),
    ("HIGH CUT", "@HIGH CUT"), ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "PRIME BASS PHASER": [
    ("STAGE", "2 STAGE, 4 STAGE, 8 STAGE, 16 STAGE, 24 STAGE"), ("RATE", "0..100, BPM"),
    ("DEPTH", "0..100"), ("RESONANCE", "0..100"), ("MANUAL", "0..100"), ("WAVEFORM", "TRI, SINE"),
    ("STEP RATE", "OFF, 0..100, BPM"), ("BI-PHASE", "OFF, ON"),
    ("SEPARATION", "0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180"),
    ("LOW DAMP", "-100..0"), ("HIGH DAMP", "-100..0"), ("LOW CUT", "@LOW CUT"),
    ("HIGH CUT", "@HIGH CUT"), ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "SCRIPT PHASER": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("EFFECT LEVEL", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "PITCH SHIFTER": [
    ("VOICE", "1 VOICE, 2 MONO, 2 STEREO"), ("DIRECT LEVEL", "0..100"), ("1:PITCH", "-24..+24"),
    ("1:MODE", "FAST, MEDIUM, SLOW, MONO"), ("1:FINE", "-50..+50"),
    ("1:PRE-DELAY", "0..300 ms, BPM"), ("1:LEVEL", "0..100"), ("1:FEEDBACK", "0..100"),
    ("2:PITCH", "-24..+24"), ("2:MODE", "FAST, MEDIUM, SLOW, MONO"), ("2:FINE", "-50..+50"),
    ("2:PRE-DELAY", "0..300 ms, BPM"), ("2:LEVEL", "0..100"),
  ],
  "BASS PITCH SHIFTER": [
    ("VOICE", "1 VOICE, 2 MONO, 2 STEREO"), ("DIRECT LEVEL", "0..100"), ("1:PITCH", "-24..+24"),
    ("1:MODE", "FAST, MEDIUM, SLOW, MONO"), ("1:FINE", "-50..+50"),
    ("1:PRE-DELAY", "0..300 ms, BPM"), ("1:LEVEL", "0..100"), ("1:FEEDBACK", "0..100"),
    ("2:PITCH", "-24..+24"), ("2:MODE", "FAST, MEDIUM, SLOW, MONO"), ("2:FINE", "-50..+50"),
    ("2:PRE-DELAY", "0..300 ms, BPM"), ("2:LEVEL", "0..100"),
  ],
  "RING MODULATOR": [
    ("INTELLIGENT", "OFF, ON"), ("FREQUENCY", "0..100"), ("MOD RATE", "0..100, BPM"),
    ("MOD DEPTH", "0..100"), ("EFFECT LEVEL", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "ROTARY": [
    ("SPEED SELECT", "SLOW, FAST"), ("SLOW RATE", "0..100, BPM"), ("FAST RATE", "0..100, BPM"),
    ("EFFECT LEVEL", "0..100"), ("RISE TIME", "0..100"), ("FALL TIME", "0..100"),
    ("MIC DISTANCE", "0..100"), ("ROTOR/HORN", "100:0..0:100"), ("DRIVE", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "TREMOLO": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("WAVEFORM", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("TRIGGER", "OFF, ON"), ("RISE TIME", "0..100"),
    ("DIRECT MIX", "0..100"),
  ],
  "VIBRATO": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("TRIGGER", "OFF, ON"), ("RISE TIME", "0..100"),
    ("EFFECT LEVEL", "0..100"),
  ],
  "PRIME VIBRATO": [
    ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("COLOR", "0..100"), ("EFFECT LEVEL", "0..100"),
    ("TRIGGER", "OFF, ON"), ("RISE TIME", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "S-BEND": [
    ("TRIGGER", "OFF, ON"), ("PITCH", "-3oct, -2oct, -1oct, +1oct, +2oct, +3oct, +4oct"),
    ("RISE TIME", "0..100"), ("FALL TIME", "0..100"),
  ],
  "BASS S-BEND": [
    ("TRIGGER", "OFF, ON"), ("PITCH", "-3oct, -2oct, -1oct, +1oct, +2oct, +3oct, +4oct"),
    ("RISE TIME", "0..100"), ("FALL TIME", "0..100"),
  ],
  "PHRASE LOOP": [
    ("LOOP LEVEL", "0..100"),
  ],
  "SEND/RETURN": [
    ("MODE", "NORMAL, DIRECT MIX, BRANCH OUT"), ("SEND LEVEL", "0..200"),
    ("RETURN LEVEL", "0..200"), ("ADJUST", "0..100"), ("INVERT", "OFF, ON"),
  ],
  "SLICER": [
    ("PATTERN", "P1..P20"), ("RATE", "0..100, BPM"), ("TRIGGER", "OFF, ON"),
    ("EFFECT LEVEL", "0..100"), ("ATTACK", "0..100"), ("DUTY", "1..99"), ("DIRECT MIX", "0..100"),
  ],
  "HUMANIZER": [
    ("MODE", "PICKING, AUTO"), ("VOWEL1", "a, e, i, o, u"), ("VOWEL2", "a, e, i, o, u"),
    ("SENS", "0..100"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"), ("MANUAL", "0..100"),
    ("LEVEL", "0..100"),
  ],
  "FEEDBACKER": [
    ("MODE", "NORMAL, OSC"), ("TRIGGER", "OFF, ON"), ("DEPTH", "0..100"), ("RISE TIME", "0..100"),
    ("OCT RISE TIME", "0..100"), ("FEEDBACK", "0..100"), ("OCT FEEDBACK", "0..100"),
    ("VIB RATE", "0..100"), ("VIB DEPTH", "0..100"),
  ],
  "SITAR SIM": [
    ("SENS", "0..100"), ("DEPTH", "0..100"), ("TONE", "-50..+50"), ("EFFECT LEVEL", "0..100"),
    ("RESONANCE", "0..100"), ("BUZZ", "0..100"), ("DIRECT MIX", "0..100"),
  ],
  "AUTO WAH": [
    ("FILTER MODE", "LPF, BPF, HPF"), ("RATE", "0..100, BPM"), ("DEPTH", "0..100"),
    ("EFFECT LEVEL", "0..100"), ("FREQUENCY", "0..100"), ("RESONANCE", "0..100"),
    ("WAVEFORM", "TRI, SINE"), ("DIRECT MIX", "0..100"),
  ],
}

FREQ = [
  "20.0 Hz", "25.0 Hz", "31.5 Hz", "40.0 Hz", "50.0 Hz", "63.0 Hz", "80.0 Hz", "100 Hz", "125 Hz",
  "160 Hz", "200 Hz", "250 Hz", "315 Hz", "400 Hz", "500 Hz", "630 Hz", "800 Hz", "1.00 kHz",
  "1.25 kHz", "1.60 kHz", "2.00 kHz", "2.50 kHz", "3.15 kHz", "4.00 kHz", "5.00 kHz", "6.30 kHz",
  "8.00 kHz", "10.0 kHz", "12.5 kHz",
]
_INTERVALS = ["-2oct", "-14th", "-13th", "-12th", "-11th", "-10th", "-9th", "-1oct", "-7th", "-6th",
              "-5th", "-4th", "-3rd", "-2nd", "UNISON", "+2nd", "+3rd", "+4th", "+5th", "+6th",
              "+7th", "+1oct", "+9th", "+10th", "+11th", "+12th", "+13th", "+14th", "+2oct", "USER"]
# Tempo-synced note values, longest first. Rates store them after the maximum in this
# order (RATE 101 = 2/1); times and pre-delays in reverse order (DELAY TIME 2001 = 1/32).
NOTE_VALUES = ["2/1", "1/1D", "1/1", "1/2D", "1/1T", "1/2", "1/4D", "1/2T", "1/4", "1/8D", "1/4T",
               "1/8", "1/16D", "1/8T", "1/16", "1/32D", "1/16T", "1/32"]

# Shared option lists in STORED order (raw value = index), with their confidence.
LISTS = {
  "FREQ": FREQ,
  "LOW CUT": ["FLAT"] + FREQ,
  "HIGH CUT": FREQ + ["FLAT"],
  "REVERB LOW CUT": ["FLAT"] + FREQ[:17],
  "REVERB HIGH CUT": FREQ[15:] + ["FLAT"],
  "DIVIDER FREQ": FREQ[7:24],
  "PEQ Q": ["0.5", "1", "2", "4", "8", "16"],
  "RATIO": ["1:1", "1.2:1", "1.4:1", "1.6:1", "1.8:1", "2:1", "2.3:1", "2.6:1", "3:1", "3.5:1",
            "4:1", "5:1", "6:1", "8:1", "10:1", "12:1", "20:1", "INF:1"],
  "MIC POSITION": ["CENTER"] + [f"{i}cm" for i in range(1, 11)],
  "HARMONY": _INTERVALS,
  "AIRD TYPE": [
    "TRANSPARENT", "NATURAL", "BOUTIQUE", "SUPREME", "MAXIMUM", "JUGGERNAUT", "X-CRUNCH",
    "X-HI GAIN", "X-MODDED", "JC-120", "TWIN COMBO", "DELUXE COMBO", "TWEED COMBO",
    "DIAMOND AMP", "BRIT STACK", "RECTI STACK", "MATCH COMBO", "BG COMBO", "ORNG STACK",
    "BGNR UB METAL", "X-ULTRA", "X-OPTIMA", "X-TITAN"],
  "AIRD BASS TYPE": [
    "NATURAL BASS", "X-DRIVE BASS", "CONCERT", "STUDIO BASS", "SILVER TUBE", "CLASSIC BLUE",
    "SOLID STACK", "FAT TUBE", "DARK DRV"],
  "SP TYPE": [
    "OFF", "ORIGINAL", '1x8"', '1x10"', '1x12"', '2x12"', '4x10"', '4x12"', '8x12"', 'B1x15"',
    'B1x18"', 'B2x15"', 'B4x10"', 'B8x10"'] + [f"USER{i}" for i in range(1, 17)],
  "MIC TYPE": ["DYN57", "DYN421", "CND451", "CND87", "FLAT", "RBN121", "BLEND A", "BLEND B",
               "BLEND C"],
  "OVERDRIVE TYPE": ["NATURAL OD", "WARM OD", "BLUES OD", "OD-1", "CRUNCH", "T-SCREAM",
                     "TURBO OD", "CENTA OD", "SD-1"],
  "DISTORTION TYPE": ["DIST", "A-DIST", "FAT DS", "LEAD DS", "RAT", "GUV DS", "DIST+", "DS-1"],
}
LIST_NOTES = {
  "FREQ": "1/3 octave series; 6 indexes also verified on the pedal.",
  "REVERB LOW CUT": "Index 10 = 160 Hz verified on the pedal.",
  "REVERB HIGH CUT": "Index 9 = 5.00 kHz verified on the pedal.",
  "AIRD TYPE": ("Firmware 2.00 types X-ULTRA, X-OPTIMA, X-TITAN are stored last (20-22), "
                "verified on the pedal; Tone Studio displays them after X-MODDED."),
  "MIC TYPE": ("2.00 mics (RBN121, BLEND A-C) stored after FLAT; Tone Studio displays FLAT last. "
               "Pre-2.00 factory presets use index 4 (FLAT)."),
  "OVERDRIVE TYPE": "SD-1 (firmware 2.00) stored last; Tone Studio displays it after OD-1.",
  "DISTORTION TYPE": "DS-1 (firmware 2.00) stored last; Tone Studio displays it after DIST.",
}

# Raw ranges that differ from the displayed range.
_PRE_DELAYS = ["CHORUS.PRE-DELAY", "CHORUS.1:PRE-DELAY", "CHORUS.2:PRE-DELAY",
               "PRIME CHORUS.PRE-DELAY"]
_STEP_RATES = [f"{name}.STEP RATE" for name in (
  "FLANGER", "BASS FLANGER", "PRIME FLANGER", "BASS PRIME FLANGER", "PHASER", "BASS PHASER",
  "PRIME PHASER", "PRIME BASS PHASER")]
_SCALE_STEPS = [f"{name}.{voice}:{note}" for name in ("HARMONIST", "BASS HARMONIST")
                for voice in (1, 2)
                for note in ("C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B")]
RAW_RANGES = {
  "AC GUITAR SIM.LOW": (0, 100), "AC GUITAR SIM.HIGH": (0, 100),
  "MIXER.A/B BALANCE": (0, 100), "ROTARY.ROTOR/HORN": (0, 100),
  **{key: (0, 80) for key in _PRE_DELAYS},
  **{key: (0, 119) for key in _STEP_RATES},
  **{key: (0, 48) for key in _SCALE_STEPS},
}

# How raw values map to displayed values when it is not obvious.
RAW_NOTES = {
  "AC GUITAR SIM.LOW": "raw 0..100, display = raw - 50 (factory presets)",
  "AC GUITAR SIM.HIGH": "raw 0..100, display = raw - 50 (factory presets)",
  "MIXER.A/B BALANCE": "raw 0..100, 50 = 50:50",
  "ROTARY.ROTOR/HORN": "raw 0..100, 50 = 50:50",
  "REVERB.TIME": "tenths of a second (15 = 1.5 s), verified",
  "AIRD PREAMP.MIC POSITION": "0 = CENTER, then cm (5 = 5 cm), verified on U50-4",
  "AIRD PREAMP.GAIN SW": "Tone Studio label: MIDDLE",
  "AIRD BASS PREAMP.GAIN SW": "Tone Studio label: MIDDLE",
  "REVERB PLUS.TYPE": "Tone Studio caps it at 4 (ROOM L); factory presets use 5 and 6",
  **{key: "half milliseconds (8 = 4.0 ms)" for key in _PRE_DELAYS},
  **{key: "0 OFF, 1..101 = 0..100, 102..119 note values" for key in _STEP_RATES},
  **{key: "semitones + 24 (24 = no shift)" for key in _SCALE_STEPS},
}

# Provenance of each effect's slot table (see knowledge/gx100/README.md). HARDWARE: compared byte
# by byte with the pedal. TONE_STUDIO: slot order, raw ranges and option orders equal to
# BOSS TONE STUDIO 2.0.3. Effects in either set have status "verified".
HARDWARE = {"COMPRESSOR", "X DISTORTION", "AIRD PREAMP", "NOISE SUPPRESSOR", "PARAMETRIC EQ",
            "ANALOG DELAY", "REVERB"}
TONE_STUDIO = set(FX_TYPES.values())
NOTES = {
  "AIRD PREAMP": "TYPE uses the stored order (see AIRD TYPE list), not the manual order.",
  "CHORUS": "Slot order corrected 2026-12-05: LOW CUT, HIGH CUT come before PRE-DELAY, WAVEFORM.",
  "FOOT VOLUME": ("Stored order differs from both Roland lists (which put PEDAL POSITION first); "
                  "factory presets store 0, 100, NORMAL, 100. Tone Studio calls CURVE VOLUME CURVE."),
  "HARMONIST": "KEY is a per-memory MASTER setting (efct block), not an effect slot.",
  "SPLITTER": "No parameters (Tone Studio defines none). Internal split point of a parallel chain.",
  "OVERDRIVE": "TYPE uses the stored order (see OVERDRIVE TYPE list).",
  "DISTORTION": "TYPE uses the stored order (see DISTORTION TYPE list).",
  "REVERB PLUS": "TYPE 5 AMBIENCE and 6 SPRING exist although Tone Studio's range stops at 4.",
  "SHIMMER REVERB": "Firmware 2.05 raised its effect level: older settings sound louder.",
  "SHIMMER DELAY": "Firmware 2.05 raised its effect level: older settings sound louder.",
}

CATEGORIES = {
  "Amp": ["AIRD PREAMP", "AIRD BASS PREAMP"],
  "Dynamics": ["COMPRESSOR", "X COMPRESSOR", "X BASS COMP", "NOISE SUPPRESSOR", "SLOW GEAR",
               "BASS SLOW GEAR"],
  "Drive": ["BOOSTER", "OVERDRIVE", "X OVERDRIVE", "DISTORTION", "X DISTORTION",
            "METAL DISTORTION", "FUZZ", "BASS OVERDRIVE", "X BASS OVERDRIVE", "BASS DISTORTION",
            "BASS METAL DISTORTION", "BASS FUZZ"],
  "EQ": ["PARAMETRIC EQ", "GRAPHIC EQ"],
  "Wah and filter": ["WAH", "BASS WAH", "TOUCH WAH", "BASS TOUCH WAH", "AUTO WAH", "HUMANIZER"],
  "Pedal and volume": ["FOOT VOLUME", "PEDAL BEND", "BASS PEDAL BEND"],
  "Pitch": ["OCTAVE", "BASS OCTAVE", "POLY OCTAVE", "PITCH SHIFTER", "BASS PITCH SHIFTER",
            "HARMONIST", "BASS HARMONIST", "S-BEND", "BASS S-BEND", "OVERTONE"],
  "Modulation": ["CHORUS", "BASS CHORUS", "PRIME CHORUS", "CLASSIC VIBE", "FLANGER",
                 "BASS FLANGER", "PRIME FLANGER", "BASS PRIME FLANGER", "PHASER", "BASS PHASER",
                 "PRIME PHASER", "PRIME BASS PHASER", "SCRIPT PHASER", "TREMOLO", "VIBRATO",
                 "PRIME VIBRATO", "ROTARY", "PAN", "SLICER", "RING MODULATOR"],
  "Delay": ["DELAY", "DELAY PLUS", "ANALOG DELAY", "SPACE ECHO", "SHIMMER DELAY", "TERA ECHO"],
  "Reverb": ["REVERB", "REVERB PLUS", "SHIMMER REVERB"],
  "Simulators and special": ["AC GUITAR SIM", "AC RESONANCE", "DEFRETTER", "BASS DEFRETTER",
                             "SITAR SIM", "FEEDBACKER", "TWIST", "WARP"],
  "Routing and utility": ["DIVIDER", "SPLITTER", "MIXER", "SEND/RETURN", "PHRASE LOOP"],
}

_RANGE = re.compile(r"^(-?\+?\d+(?:\.\d+)?)\.\.(-?\+?\d+(?:\.\d+)?)(?: ?[a-zA-Z%]+)?$")


def parse_values(text):
  """Return the stored options or raw range described by a value text.

  :param text: value text in the :data:`PARAMS` syntax.
  :returns: ``(options, raw_range)``; either may be ``None``.
  """
  if text.startswith("@"):
    return LISTS.get(text[1:]), None
  if text.endswith(", BPM"):
    _, raw_range = parse_values(text[:-len(", BPM")])
    return None, raw_range and (raw_range[0], raw_range[1] + len(NOTE_VALUES))
  if text == "P1..P20":
    return [f"P{i}" for i in range(1, 21)], None
  match = _RANGE.match(text)
  if match:
    low, high = match.groups()
    scale = 10 if "." in low + high else 1
    return None, (round(float(low) * scale), round(float(high) * scale))
  if "," in text and not re.search(r"\d\.\.", text):
    return [item.strip() for item in text.split(",")], None
  return None, None


def provenance(effect):
  """Return the status and source of an effect's slot table.

  :returns: ``("verified", "hardware")``, ``("verified", "tone-studio")`` or
    ``("documented", "roland")``.
  """
  if effect in HARDWARE:
    return "verified", "hardware"
  if effect in TONE_STUDIO:
    return "verified", "tone-studio"
  return "documented", "roland"


def effect_entry(name, type_id):
  """Build the effects.json entry and the enum lists of one effect."""
  params = PARAMS.get(name, [])
  ranges, enums = {}, {}
  for param, text in params:
    key = f"{name}.{param}"
    options, raw_range = parse_values(text)
    if options:
      enums[key] = options
      raw_range = (0, len(options) - 1)
    raw_range = RAW_RANGES.get(key, raw_range)
    if raw_range:
      ranges[param] = list(raw_range)
  status, source = provenance(name)
  entry = {"type_id": type_id, "status": status, "source": source,
           "slots": [p for p, _ in params], "values": [t for _, t in params], "ranges": ranges}
  return entry, enums


def render_reference(effects):
  """Return the markdown reference of every effect, grouped by category."""
  out = [
    "# GX-100 effect parameters (generated, do not edit)",
    "",
    f"Generated by `tools/make_spec.py` on {UPDATED}. Sources and confidence: `knowledge/gx100/README.md`.",
    "Slot n of an effect = parameter n of its fxItem block (bytes 3+4n..6+4n, value + 32768).",
    "Raw value = displayed value unless noted; option lists store the 0-based index.",
    "Status: **verified, hardware** (compared byte by byte with the pedal), **verified, tone-studio**",
    "(slot order, raw ranges and option orders equal to BOSS TONE STUDIO 2.0.3).",
    "`@NAME` = shared list at the end. `, BPM` = the 18 raw values after the maximum select note",
    f"values ({', '.join(NOTE_VALUES)}): rates store them in this order (RATE 101 = 2/1), times and",
    "pre-delays in reverse order (DELAY TIME 2001 = 1/32, 2018 = 2/1).",
    "",
  ]
  for category, names in CATEGORIES.items():
    out += [f"## {category}", ""]
    for name in names:
      entry = effects[name]
      out.append(f"### {name} (id {entry['type_id']}, {entry['status']}, {entry['source']})")
      if name in NOTES:
        out.append(NOTES[name])
      if entry["slots"]:
        out += ["", "| Slot | Parameter | Values | Raw note |", "|---|---|---|---|"]
        for index, (param, text) in enumerate(zip(entry["slots"], entry["values"])):
          note = RAW_NOTES.get(f"{name}.{param}", "")
          out.append(f"| {index} | {param} | {text} | {note} |")
      out.append("")
  out += ["## Shared lists (stored order, raw value = index)", ""]
  for list_name, values in LISTS.items():
    note = LIST_NOTES.get(list_name, "")
    out.append(f"- **{list_name}**: {', '.join(values)}." + (f" {note}" if note else ""))
  return "\n".join(out) + "\n"


def write_json(path, data):
  """Write ``data`` as indented UTF-8 JSON."""
  path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check_tables():
  """Check that the tables name only known effects.

  :raises SystemExit: if :data:`CATEGORIES` does not list every effect once,
    or another table names an unknown effect.
  """
  listed = [name for names in CATEGORIES.values() for name in names]
  if sorted(listed) != sorted(FX_TYPES.values()):
    raise SystemExit("CATEGORIES must list every effect of FX_TYPES once")
  unknown = (set(PARAMS) | HARDWARE | TONE_STUDIO | set(NOTES)) - set(FX_TYPES.values())
  if unknown:
    raise SystemExit(f"unknown effects in the tables: {sorted(unknown)}")


def build():
  """Write the spec JSON files and the knowledge reference."""
  check_tables()
  listed = [name for names in CATEGORIES.values() for name in names]
  ids = {name: type_id for type_id, name in FX_TYPES.items()}
  effects, enums = {}, {}
  for name in listed:
    effects[name], effect_enums = effect_entry(name, ids[name])
    enums.update(effect_enums)
  SPEC_DIR.mkdir(exist_ok=True)
  by_id = dict(sorted(effects.items(), key=lambda item: item[1]["type_id"]))
  write_json(SPEC_DIR / "effects.json", by_id)
  write_json(SPEC_DIR / "fx_types.json", {str(k): v for k, v in FX_TYPES.items()})
  write_json(SPEC_DIR / "enums.json", {"enums": enums, "raw_notes": RAW_NOTES})
  REFERENCE.write_text(render_reference(effects), encoding="utf-8")
  print(f"effects: {len(effects)}, enums: {len(enums)}, reference: {REFERENCE.name}")


if __name__ == "__main__":
  build()
