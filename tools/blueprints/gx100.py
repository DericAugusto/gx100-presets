"""Blueprint of the BOSS GX-100: top, rear and right side views, parts and jacks tables, rig notes.

Drawn at 1:2 (2 units per mm). Sources: overall size from the BOSS specification, part names and
functions from the BOSS manuals and Roland support pages; control and jack positions measured on
a straight top photo and a straight rear photo (approx. +/-3 mm); the side profile and the
treadle travel are estimates from angled photos.
Coordinates in mm: x from the left end (display side), y from the rear edge, h above the floor.
"""
from math import cos, radians, sin

from blueprints import kit
from blueprints.kit import INK, PHANTOM, W_DET, W_OUT, W_THIN, circle, line, path, polygon, rect, text

FILE = "gx-100.svg"

MM = 2                      # drawing units per mm
WIDTH, DEPTH, HEIGHT, MAX_HEIGHT = 460, 193, 73, 94
STEP_Y = 127                # rear edge of the footswitch strip (step in the top panel)
HOUSING_X = 379             # left edge of the pedal housing
BODY_H, FOOT_H = 57, 6.5    # rear face top and feet (approx.)
LOGO_DASH = "5 3"           # dashed boxes: printed logos and text

# Sheet layout (drawing units).
TOP_X, TOP_Y = 90, 100      # top view: rear-left corner
REAR_X, REAR_FLOOR = 90, 752
SIDE_X, SIDE_FLOOR = 120, 1052
TABLE_X = 1062

# Treadle in the side view: pivot (mm from the front, height), extent along the treadle from
# the pivot, thickness and the two end positions (angles chosen to meet the 73 and 94 mm specs).
PIVOT_F, PIVOT_H = 68, 40
TREADLE_BACK, TREADLE_FRONT, TREADLE_T = 119, -64, 12
TOE_DOWN, TOE_UP = 10.2, 21.1

RIG = {"gx-input", "gx-output-l", "gx-usb", "gx-bt"}   # parts connected in this rig

# (id, name as printed, kind, type, function); the list order gives the callout numbers.
PARTS = [
  ("gx-display", "Display", "screen", "colour touch LCD", "480 x 272 dots; swipe, drag, touch"),
  ("gx-knob-1", "1", "knob", "knob (push)", "Value above it; push: select; push+turn: big steps"),
  ("gx-knob-2", "2", "knob", "knob (push)", "Same as 1"),
  ("gx-knob-3", "3", "knob", "knob (push)", "Same as 1"),
  ("gx-knob-4", "4", "knob", "knob (push)", "Same as 1"),
  ("gx-select", "SELECT (ENTER: PUSH)", "knob", "knob (push)", "Play: memory. Edit: select; push: enter, FX on/off"),
  ("gx-page-left", "PAGE <", "button", "button", "Previous screen mode or page (tuner from play)"),
  ("gx-page-right", "PAGE >", "button", "button", "Next screen mode or page"),
  ("gx-effects", "EFFECTS", "button", "button", "Effect chain screen"),
  ("gx-ctl-exp", "CTL/EXP", "button", "button", "CONTROL FUNCTION, ASSIGN, KNOB SET., MEMORY MIDI"),
  ("gx-menu", "MENU", "button", "button", "Control mode, hardware, play option, MIDI, USB"),
  ("gx-exit", "EXIT (LOCK: HOLD)", "button", "button", "Back one screen; hold on play screen: unlock"),
  ("gx-write", "WRITE", "button", "button", "Write, exchange, initialize, insert memories"),
  ("gx-in-out", "IN/OUT SETTINGS", "button", "button", "INPUT SETTINGS, OUTPUT SELECT/SETTING, GLOBAL EQ"),
  ("gx-output-level", "OUTPUT LEVEL", "knob", "knob", "Overall volume of the unit"),
  ("gx-exp1-sw", "EXP 1 SW", "led", "indicator", "PEDAL FX indicator: lit while toe switch is on"),
  ("gx-exp1", "EXP 1 pedal", "pedal", "treadle + toe switch", "FV, WAH... per memory; press toe hard: EXP 1 SW"),
  ("gx-bank-down", "BANK (down)", "footswitch", "footsw. + indicator", "Previous bank"),
  ("gx-bank-up", "BANK (up)", "footswitch", "footsw. + indicator", "Next bank"),
  ("gx-c2", "C2/TUNER", "footswitch", "footsw. + indicator", "Factory: tuner; hold: MEMORY/MANUAL mode"),
  ("gx-fs-1", "1", "footswitch", "footsw. + indicator", "Memory 1 of the bank; MANUAL: assigned function"),
  ("gx-fs-2", "2", "footswitch", "footsw. + indicator", "Memory 2 of the bank; MANUAL: assigned function"),
  ("gx-fs-3", "3", "footswitch", "footsw. + indicator", "Memory 3 of the bank; MANUAL: assigned function"),
  ("gx-fs-4", "4", "footswitch", "footsw. + indicator", "Memory 4 of the bank; MANUAL: assigned function"),
  ("gx-c1", "C1", "footswitch", "footsw. + indicator", "CTL1: per-memory function (CONTROL FUNCTION)"),
  ("gx-logo", "GX-100 logo area", "label", "printed area", "BOSS GX-100 GUITAR EFFECTS PROCESSOR (not drawn)"),
  ("gx-aird-logo", "AIRD logo area", "label", "printed area", "A.I.R.D logo (not drawn)"),
  ("gx-input", "INPUT", "jack", "1/4\" phone jack", "Guitar input (here from the wah)"),
  ("gx-output-r", "OUTPUT R", "jack", "1/4\" phone jack", "Right output (stereo use)"),
  ("gx-output-l", "OUTPUT L/MONO", "jack", "1/4\" phone jack", "Left, or mono alone (here to the amp)"),
  ("gx-phones", "PHONES", "jack", "stereo 1/4\" phone", "Headphones"),
  ("gx-send", "SEND", "jack", "1/4\" phone jack", "Effects loop out (SEND/RETURN block)"),
  ("gx-gnd-lift", "GND LIFT", "switch", "slide switch", "Normally OFF; LIFT against loop hum"),
  ("gx-return", "RETURN", "jack", "1/4\" phone jack", "Effects loop in (SEND/RETURN block)"),
  ("gx-amp-ctl", "AMP CTL 1, 2", "jack", "1/4\" TRS jack", "Amp channel switching (2 circuits, one jack)"),
  ("gx-ctl-exp2", "CTL 3, 4/EXP 2", "jack", "1/4\" TRS jack", "External expression pedal or footswitch"),
  ("gx-midi-out", "MIDI OUT", "jack", "5-pin DIN (photo)", "MIDI to external devices"),
  ("gx-midi-in", "MIDI IN", "jack", "5-pin DIN (photo)", "MIDI from external devices"),
  ("gx-bt", "Bluetooth ADAPTOR", "jack", "dedicated connector", "BT-DUAL (here fitted): audio stream, app"),
  ("gx-usb", "USB (COMPUTER)", "jack", "USB B type", "Audio/MIDI interface, BOSS TONE STUDIO"),
  ("gx-power", "POWER", "switch", "rocker sw. (photo)", "On/off; AUTO OFF 20 min (factory)"),
  ("gx-dc-in", "DC IN", "jack", "DC jack", "Supplied AC adaptor PSB-1U only"),
  ("gx-cord-hook", "cord hook", "hook", "hook", "Holds the adaptor cord against pull-out"),
  ("gx-security", "security slot", "slot", "slot (lock icon)", "Anti-theft lock (photo; not in manual)"),
  ("gx-ground", "ground terminal", "terminal", "screw terminal", "To external earth when necessary"),
  ("gx-rear-logo", "rear logo area", "label", "printed area", "BOSS, GX-100, A.I.R.D logos (not drawn)"),
  ("gx-feet", "feet", "foot", "rubber feet", "Positions approx."),
]
NUM = {p[0]: i + 1 for i, p in enumerate(PARTS)}
INFO = {p[0]: p for p in PARTS}

JACKS = [
  ("INPUT", "1/4\" phone", "-10 dBu nom., +18 dBu max., 1 MOhm in"),
  ("OUTPUT L/MONO", "1/4\" phone", "-10 dBu nom., 1 kOhm out, load >= 10 kOhm"),
  ("OUTPUT R", "1/4\" phone", "as L/MONO; OUTPUT SETTING -10 or +4 dBu (L, R)"),
  ("PHONES", "stereo 1/4\" phone", "-10 dBu nom., 44 Ohm out, load >= 44 Ohm"),
  ("SEND", "1/4\" phone", "-10 dBu nom., 1 kOhm out, load >= 10 kOhm"),
  ("RETURN", "1/4\" phone", "-10 dBu nom., +8 dBu max., 1 MOhm in"),
  ("AMP CTL 1, 2", "1/4\" TRS phone", "LATCH/PULSE/INVERT; tip/ring split not conf."),
  ("CTL 3, 4/EXP 2", "1/4\" TRS phone", "EV-30, EV-5, FV-500L/H; FS-5U, 5L, 6, 7"),
  ("MIDI OUT, IN", "5-pin DIN", "spec gives no type; photo, BOSS figure"),
  ("USB COMPUTER", "USB B type", "audio MAIN 1-2, DRY 3-4 + MIDI; 48 kHz"),
  ("Bluetooth ADAPTOR", "dedicated connector", "BT-DUAL only (sold separately; fitted here)"),
  ("DC IN", "5.5 x 2.1 mm (retailer)", "PSB-1U 9 V 2 A, centre -; draw 1.2 A"),
]


KEY_POSITIONS = [
  "Footswitch centres x 53, 117, 182, 246, 311 at y 169 (front row).",
  "BANK down/up, C2 x 181, 246, 311 at y 111; knobs 1-4 x 35, 60, 86, 112.",
  "Screen 96 x 59 in a 116 x 84 bezel; step to footswitch strip y 127.",
  "Rear jack centres 31 above the floor; INPUT x 331 ... CTL 3,4/EXP 2 x 201.",
  "x from the display end, y from the rear edge (top view coordinates).",
]

RIG_NOTES = [
  "Guitar -> Vox V847-A wah -> INPUT (28).",
  "OUTPUT L/MONO (30) -> Marshall MG100DFX FX RETURN.",
  "  IN/OUT SETTINGS: OUTPUT SELECT TUBE COMBO 112 RETURN,",
  "  OUTPUT SETTING -10 dBu.",
  "USB (40) -> Windows PC, BOSS TONE STUDIO (LIBRARIAN import).",
  "BT-DUAL in the Bluetooth ADAPTOR bay (39) -> phone app.",
  "Not used: R, PHONES, SEND/RETURN, AMP CTL, CTL 3,4/EXP 2, MIDI.",
]

NOTES = [
  "1. Size per BOSS spec: 460 W x 193 D x 73 H mm, max. height 94 mm,",
  "   3.5 kg. Treadle positions in the side view are drawn to meet",
  "   73 and 94; which position BOSS measured is not stated.",
  "2. Controls and jacks measured on straight photos: approx. +/-3 mm.",
  "3. Side profile, feet, knob heights and pivot are approx.",
  "4. Dashed boxes = printed logos and text (not drawn).",
  "   Phantom line = treadle fully raised. Lettering not to scale.",
  "5. Indicator colours: MENU > HARDWARE SETTINGS > COLOR MODE.",
]


# Drawing helpers -----------------------------------------------------------------------------

def _part(pid, body):
  """Return a drawn part wrapped with its name, kind and function from ``PARTS``."""
  _, name, kind, _, function = INFO[pid]
  return kit.part(pid, name, kind, body, function)


def _callout(pid, x, y, tx, ty, r=10):
  """Return the numbered balloon of a part; parts used in this rig get a second ring around it."""
  ring = circle(tx, ty, r + 3, W_OUT) if pid in RIG else ""
  return ring + kit.callout(NUM[pid], x, y, tx, ty, r)


def _rig_ring(cx, cy, r):
  """Return the bold ring that marks a jack connected in this rig."""
  return circle(cx, cy, r, 2.6)


# Top view ------------------------------------------------------------------------------------

def _t(x, y):
  """Return the top view point in drawing units of a position in mm."""
  return TOP_X + x * MM, TOP_Y + y * MM


def _t_rect(x, y, w, h, weight=W_DET, fill="#fff", rx=0, dash=None):
  """Return a top view rectangle from its top-left corner and size in mm."""
  px, py = _t(x, y)
  return rect(px, py, w * MM, h * MM, weight, fill, rx, dash)


def _t_circle(x, y, r, weight=W_DET, fill="#fff"):
  """Return a top view circle from its centre and radius in mm."""
  px, py = _t(x, y)
  return circle(px, py, r * MM, weight, fill)


def _t_text(x, y, s, size=9, anchor="middle", weight=400, mono=True):
  """Return a top view text at a position in mm."""
  px, py = _t(x, y)
  return text(px, py, s, size, anchor, weight, mono)


def _triangle(x, y, size, direction):
  """Return a small filled panel arrow (mm) pointing up, down, left or right."""
  s = size / 2
  shapes = {"up": [(x - s, y + s), (x + s, y + s), (x, y - s)],
            "down": [(x - s, y - s), (x + s, y - s), (x, y + s)],
            "left": [(x + s, y - s), (x + s, y + s), (x - s, y)],
            "right": [(x - s, y - s), (x - s, y + s), (x + s, y)]}
  return polygon([_t(px, py) for px, py in shapes[direction]], W_THIN, INK)


def _button(pid, x, y, labels, label_y, extra=""):
  """Return a panel button 11 x 7 mm centred on (x, y) with its printed label lines."""
  body = _t_rect(x - 5.5, y - 3.5, 11, 7, rx=2) + extra
  body += "".join(_t_text(x, label_y + i * 4.6, s) for i, s in enumerate(labels))
  return _part(pid, body)


def _knob(pid, x, y, extra=""):
  """Return a top view knob centred on (x, y) mm; ``extra`` adds its printed label."""
  return _part(pid, _t_circle(x, y, 8) + _t_circle(x, y, 6) + _t_circle(x, y, 1.2, fill=INK) + extra)


def _footswitch(pid, x, y, bar_y, lettering=""):
  """Return a footswitch (nut and cap) with its indicator bar centred above it."""
  body = (_t_circle(x, y, 7.5) + _t_circle(x, y, 5.5) + _t_circle(x, y, 4, W_THIN) +
          _t_rect(x - 9.3, bar_y - 0.9, 18.6, 1.8, W_THIN, "#ccc") + lettering)
  return _part(pid, body)


def _top_body():
  """Return the top view outline: panel, step to the footswitch strip, pedal housing."""
  outline = [(0, 0), (WIDTH, 0), (WIDTH, DEPTH), (3.6, DEPTH), (3.6, STEP_Y), (0, STEP_Y)]
  out = [polygon([_t(x, y) for x, y in outline], W_OUT, "#fff")]
  out.append(line(*_t(3.6, STEP_Y), *_t(HOUSING_X, STEP_Y), W_DET))
  out.append(line(*_t(HOUSING_X, 0), *_t(HOUSING_X, DEPTH), W_DET))
  return "".join(out)


def _top_controls():
  """Return the display, knobs and buttons of the top panel."""
  out = []
  bezel = _t_rect(15, 11.2, 116.3, 84, W_OUT, rx=3) + _t_rect(26, 20, 96, 59, rx=1)
  bezel += _t_text(74, 52, "touch screen 480 x 272", 10, mono=False)
  bezel += "".join(_t_text(x, 89, n) for x, n in ((34.6, "1"), (60.2, "2"), (86.1, "3"), (112.2, "4")))
  out.append(_part("gx-display", bezel))
  for i, x in enumerate((34.6, 60.2, 86.1, 112.2)):
    out.append(_knob(f"gx-knob-{i + 1}", x, 109.6))
  out.append(_knob("gx-select", 180, 40, _t_text(180, 23.6, "SELECT") + _t_text(180, 28.6, "ENTER: PUSH")))
  page = _t_text(180.7, 55.4, "PAGE")
  out.append(_part("gx-page-left", _t_rect(163, 57.6, 11, 7, rx=2) + _triangle(168.6, 53.9, 3, "left") + page))
  out.append(_part("gx-page-right", _t_rect(187.4, 57.6, 11, 7, rx=2) + _triangle(192.9, 53.9, 3, "right")))
  out.append(_button("gx-effects", 222, 40, ["EFFECTS"], 33.4))
  out.append(_button("gx-ctl-exp", 246, 40, ["CTL/EXP"], 33.4))
  out.append(_button("gx-menu", 270.3, 40, ["MENU"], 33.4))
  out.append(_button("gx-exit", 222, 61.1, ["EXIT"], 54.4, _t_text(222, 69, "LOCK: HOLD")))
  out.append(_button("gx-write", 246, 61.1, ["WRITE"], 54.4))
  out.append(_button("gx-in-out", 270.3, 61.1, ["IN/OUT", "SETTINGS"], 49.8))
  pointer = line(*_t(311.7, 37), *_t(311.7, 33), W_DET)
  out.append(_knob("gx-output-level", 311.7, 40, pointer + _t_text(311.7, 27.4, "OUTPUT LEVEL")))
  out.append(_part("gx-exp1-sw", _t_rect(346.8, 39.6, 10, 1.8, W_THIN, "#ccc") +
                   _t_text(351.8, 35.4, "EXP 1 SW")))
  return "".join(out)


def _top_footswitches():
  """Return the footswitches with their indicators and printed lettering."""
  out = []
  bank = _triangle(180.6, 98.8, 7, "down") + _t_text(194, 102, "BANK", 20, "start", 700, False)
  out.append(_footswitch("gx-bank-down", 180.8, 111.2, 92.2, bank))
  out.append(_footswitch("gx-bank-up", 246, 111.2, 92.2, _triangle(246, 98.8, 7, "up")))
  c2 = (_t_text(265, 102.4, "C2", 30, "start", 700, False) + _t_text(301.5, 102, "/TUNER", 18, "start", 700, False) +
        _t_text(311, 123.3, "MEMORY/MANUAL: HOLD"))
  out.append(_footswitch("gx-c2", 311.3, 111.2, 92.2, c2))
  for i, (x, lx) in enumerate(((52.9, 28.2), (116.9, 88.4), (181.6, 152.8), (246, 216.2))):
    numeral = _t_text(lx, 161.5, str(i + 1), 28, "start", 700, False)
    out.append(_footswitch(f"gx-fs-{i + 1}", x, 168.9, 150, numeral))
  out.append(_footswitch("gx-c1", 310.5, 168.9, 150, _t_text(265.3, 161.5, "C1", 28, "start", 700, False)))
  return "".join(out)


def _top_pedal_and_logos():
  """Return the EXP 1 treadle and the printed logo areas."""
  treadle = (_t_rect(385.8, 9, 66, 183, W_OUT, rx=6) + _t_rect(390, 14, 57.6, 173, W_THIN, "url(#mesh)", rx=3) +
             _t_circle(381.5, 133, 1.6) + _t_circle(457.5, 133, 1.6) +
             _t_text(418.8, 4.5, "toe (rear)", 9))
  out = [_part("gx-exp1", treadle)]
  out.append(_part("gx-logo", _t_rect(137.4, 9.9, 152, 9.5, W_THIN, "none", dash=LOGO_DASH) +
                   _t_text(213, 17, "GX-100  (logo area)", 10)))
  out.append(_part("gx-aird-logo", _t_rect(311, 9.9, 41, 9.5, W_THIN, "none", dash=LOGO_DASH) +
                   _t_text(331.5, 17, "logo area")))
  return "".join(out)


def _top_annotations():
  """Return the callouts and dimensions of the top view."""
  below = DEPTH + 14          # balloon row under the view (mm)
  calls = [
    ("gx-display", (30, 11.2), (30, -14)), ("gx-logo", (150, 9.9), (150, -14)),
    ("gx-aird-logo", (330, 9.9), (330, -14)),
    ("gx-select", (172, 40), (150, 40)), ("gx-page-left", (168.6, 64.6), (168.6, 74)),
    ("gx-page-right", (192.9, 64.6), (192.9, 74)), ("gx-exit", (216.5, 61.1), (207.5, 58.5)),
    ("gx-effects", (227.5, 40), (234, 40)), ("gx-ctl-exp", (251.5, 40), (258, 40)),
    ("gx-menu", (275.8, 40), (284, 40)), ("gx-write", (251.5, 61.1), (258, 61.1)),
    ("gx-in-out", (275.8, 61.1), (284, 61.1)), ("gx-output-level", (319.7, 42), (331, 46)),
    ("gx-exp1-sw", (351.8, 41.4), (351.8, 51)),
    ("gx-bank-down", (173.3, 111.2), (158, 111.2)), ("gx-bank-up", (238.5, 112), (227, 115)),
    ("gx-c2", (303.8, 111.2), (292, 111.2)),
    ("gx-knob-1", (31, 116), (18, below)), ("gx-knob-2", (63, 117), (74, below)),
    ("gx-knob-3", (84, 117.4), (88, below)), ("gx-knob-4", (115.5, 116), (150, below)),
    ("gx-fs-1", (56.4, 174.8), (60, below)), ("gx-fs-2", (120.4, 174.8), (124, below)),
    ("gx-fs-3", (185.1, 174.8), (192, below)), ("gx-fs-4", (249.5, 174.8), (256, below)),
    ("gx-c1", (314, 174.8), (322, below)), ("gx-exp1", (420, 185), (420, below)),
  ]
  small = {"gx-effects", "gx-ctl-exp", "gx-menu", "gx-write", "gx-in-out"}   # balloons between buttons
  out = [_callout(pid, *_t(*dot), *_t(*ball), 8 if pid in small else 10) for pid, dot, ball in calls]
  x0, y0 = _t(0, 0)
  x1, y1 = _t(WIDTH, DEPTH)
  out.append(kit.dim(x0, y1, x1, y1, "460 (spec)", offset=-28 * MM))
  out.append(kit.dim(x0, y0, x0, y0 + STEP_Y * MM, "127 approx.", offset=-14))
  out.append(kit.dim(x0, y0, x0, y0 + 168.9 * MM, "169 approx. (footswitch row)", offset=-30))
  out.append(kit.dim(x0, y0, x0, y1, "193 (spec)", offset=-46))
  return "".join(out)


def _top_view():
  """Return the top view (1:2)."""
  return (kit.view_label(TOP_X + WIDTH, 52, "TOP VIEW", "1:2") + _top_body() + _top_controls() +
          _top_footswitches() + _top_pedal_and_logos() + _top_annotations())


# Rear view: seen from behind, so the pedal end is on the left -------------------------------

def _r(x, h):
  """Return the rear view point in drawing units; x in top-view mm (mirrored), h above the floor."""
  return REAR_X + (WIDTH - x) * MM, REAR_FLOOR - h * MM


def _r_box(x, h, w, hh, weight=W_DET, fill="#fff", rx=0, dash=None):
  """Return a rear view rectangle of w x hh mm centred on top-view position x and height h."""
  px, py = _r(x, h)
  return rect(px - w * MM / 2, py - hh * MM / 2, w * MM, hh * MM, weight, fill, rx, dash)


def _r_text(x, h, s, size=9):
  """Return a rear view text centred on top-view position x and height h."""
  return text(*_r(x, h), s, size, "middle")


def _jack(pid, x, label, row, h=31):
  """Return a 1/4 inch jack: nut, sleeve and hole, with its printed label on label row 0 or 1."""
  cx, cy = _r(x, h)
  body = (circle(cx, cy, 6.5 * MM, W_DET, "#fff") + circle(cx, cy, 4.5 * MM, W_THIN, "#fff") +
          circle(cx, cy, 3 * MM, W_DET, "#fff"))
  body += _r_text(x, (39.5, 46)[row], label)
  if pid in RIG:
    body += _rig_ring(cx, cy, 8.5 * MM)
  return _part(pid, body)


def _midi(pid, x, label):
  """Return a 5-pin DIN socket with its locking screw below and its printed label."""
  cx, cy = _r(x, 27.5)
  body = circle(cx, cy, 9.5 * MM, W_DET, "#fff") + circle(cx, cy, 8 * MM, W_THIN, "#fff")
  for a in (-180, -135, -90, -45, 0):
    body += circle(cx + 5 * MM * cos(radians(a)), cy + 5 * MM * sin(radians(a)), 1.4, W_THIN, INK)
  body += rect(cx - 1.5 * MM, cy + 6 * MM, 3 * MM, 2 * MM, W_THIN, "#fff")
  sx, sy = _r(x, 15.2)
  body += circle(sx, sy, 1.6 * MM, W_THIN, "#fff") + _r_text(x, 46, label)
  return _part(pid, body)


def _rear_body():
  """Return the rear face, the feet, the parts seen above it and the logo area."""
  out = [_r_box(WIDTH / 2, (BODY_H + FOOT_H) / 2, WIDTH, BODY_H - FOOT_H, W_OUT)]
  feet = "".join(_r_box(x, FOOT_H / 2, 26, FOOT_H) for x in (437, 27))
  out.append(_part("gx-feet", feet))
  # Parts standing above the rear edge, seen from behind (approx.): treadle end, two knobs.
  out.append(_r_box(418.9, 67, 66, 12))
  out.append(_r_text(418.9, 76, "treadle (toe end)", 9))
  for x in (311.7, 180):
    out.append(_r_box(x, 61.2, 16, 8.5, rx=4))
  label = (_r_box(402, 35.5, 88, 35, W_THIN, "none", dash=LOGO_DASH) + _r_text(402, 38, "GX-100", 13) +
           _r_text(402, 30, "logo area"))
  out.append(_part("gx-rear-logo", label))
  return "".join(out)


def _rear_connectors():
  """Return every rear connector, switch and terminal, pedal end first."""
  out = [_jack("gx-input", 331, "INPUT", 0), _jack("gx-output-r", 315, "R", 1),
         _jack("gx-output-l", 299, "L/MONO", 0), _jack("gx-phones", 283, "PHONES", 1),
         _jack("gx-send", 268, "SEND", 0), _jack("gx-return", 234, "RETURN", 0),
         _jack("gx-amp-ctl", 216, "AMP CTL 1, 2", 1), _jack("gx-ctl-exp2", 201, "CTL 3, 4/EXP 2", 0)]
  out.append(_r_text(307, 52.5, "OUTPUT"))
  out.append(line(*_r(318, 50.5), *_r(296, 50.5)))
  lift = _r_box(250, 31, 9, 5, rx=1) + _r_box(252, 31, 3.5, 3.5, W_THIN, INK) + _r_text(250, 46, "GND LIFT")
  out.append(_part("gx-gnd-lift", lift))
  out.append(_midi("gx-midi-out", 176, "OUT"))
  out.append(_midi("gx-midi-in", 151, "IN"))
  out.append(_r_text(163.5, 52.5, "MIDI"))
  bt = _r_box(116, 35, 26, 14, rx=4) + _r_box(116, 35, 22, 10, W_THIN, rx=3)
  bt += circle(*_r(122, 50), 1.8 * MM, W_THIN, "#fff") + _r_text(122, 22.5, "BT-DUAL bay", 9)
  bt += _r_box(116, 35, 31, 19, 2.6, "none", rx=6)
  out.append(_part("gx-bt", bt))
  usb = _r_box(82, 34, 12, 11, rx=1)
  ux, uy = _r(82, 34)
  usb += polygon([(ux - 8, uy + 7), (ux + 8, uy + 7), (ux + 8, uy - 4), (ux + 4, uy - 8), (ux - 4, uy - 8),
                  (ux - 8, uy - 4)], W_THIN, "#fff")
  usb += _r_text(82, 43, "USB") + _r_box(82, 34, 17, 16, 2.6, "none", rx=3)
  out.append(_part("gx-usb", usb))
  power = _r_box(57, 33.5, 13, 23, rx=1) + _r_box(57, 33.5, 9, 18, W_THIN) + line(*_r(61.5, 33.5), *_r(52.5, 33.5))
  out.append(_part("gx-power", power + _r_text(57, 48, "POWER")))
  dc = (_r_box(38, 32.5, 10, 10, rx=1) + circle(*_r(38, 32.5), 3 * MM, W_THIN, "#fff") +
        circle(*_r(38, 32.5), 1 * MM, W_THIN, INK))
  out.append(_part("gx-dc-in", dc + _r_text(38, 41, "DC IN")))
  hook = [_r(28, 31), _r(4, 31), _r(4, 40), _r(10, 40), _r(10, 35), _r(22, 35), _r(22, 40), _r(28, 40)]
  out.append(_part("gx-cord-hook", polygon(hook, W_DET, "#fff")))
  out.append(_part("gx-security", _r_box(16, 19, 7, 3, rx=2)))
  gx, gy = _r(345, 20)
  ground = circle(gx, gy, 3.5 * MM, W_DET, "#fff") + line(gx - 5, gy - 5, gx + 5, gy + 5, W_DET)
  ground += line(gx, gy + 7, gx, gy + 12) + line(gx - 7, gy + 12, gx + 7, gy + 12)
  ground += line(gx - 4.5, gy + 14.5, gx + 4.5, gy + 14.5) + line(gx - 2, gy + 17, gx + 2, gy + 17)
  out.append(_part("gx-ground", ground))
  return "".join(out)


def _rear_annotations():
  """Return the callouts (one balloon row under the view) and dimensions of the rear view."""
  row = REAR_FLOOR + 30
  calls = [
    ("gx-feet", 437, 2), ("gx-rear-logo", 402, 18), ("gx-ground", 345, 16.5, 349), ("gx-input", 331, 24.5),
    ("gx-output-r", 315, 24.5), ("gx-output-l", 299, 24.5), ("gx-phones", 283, 24.5), ("gx-send", 268, 24.5),
    ("gx-gnd-lift", 250, 28.5), ("gx-return", 234, 24.5), ("gx-amp-ctl", 216, 24.5),
    ("gx-ctl-exp2", 201, 24.5), ("gx-midi-out", 176, 18), ("gx-midi-in", 151, 18), ("gx-bt", 103.2, 31),
    ("gx-usb", 82, 28.5), ("gx-power", 57, 22), ("gx-dc-in", 38, 27.5), ("gx-cord-hook", 25, 31),
    ("gx-security", 16, 19, 4),
  ]
  out = []
  for pid, x, h, *ball in calls:
    px, py = _r(x, h)
    out.append(_callout(pid, px, py, _r(ball[0] if ball else x, 0)[0], row))
  x0, floor = _r(WIDTH, 0)
  out.append(kit.dim(x0, floor, x0, _r(0, BODY_H)[1], "57 approx.", offset=18))
  out.append(kit.dim(x0, floor, x0, _r(0, HEIGHT)[1], "73 (spec)", offset=40))
  _, jack_y = _r(0, 31)
  out.append(kit.dim(*_r(-6, 0), _r(-6, 0)[0], jack_y, "31 approx.", offset=-14))
  return "".join(out)


def _rear_view():
  """Return the rear view (1:2)."""
  return (kit.view_label(REAR_X + WIDTH, 575, "REAR VIEW (seen from behind, pedal end on the left)", "1:2") +
          _rear_body() + _rear_connectors() + _rear_annotations())


# Right side view: front (player) on the left, rear on the right -----------------------------

def _s(f, h):
  """Return the side view point in drawing units; f in mm from the front edge, h above the floor."""
  return SIDE_X + f * MM, SIDE_FLOOR - h * MM


def _treadle(angle):
  """Return the corner points (mm) of the treadle side outline at ``angle`` degrees, rear end raised."""
  a = radians(angle)
  corners = ((TREADLE_FRONT, 0), (TREADLE_BACK, 0), (TREADLE_BACK, TREADLE_T), (TREADLE_FRONT, TREADLE_T))
  return [(PIVOT_F + u * cos(a) - v * sin(a), PIVOT_H + u * sin(a) + v * cos(a)) for u, v in corners]


def _side_view():
  """Return the right side view: approx. profile, treadle in both end positions, travel."""
  out = [kit.view_label(SIDE_X + DEPTH, 830, "RIGHT SIDE VIEW (approx. profile)", "1:2")]
  body = [(2, FOOT_H), (2, 26), (66, 36), (66, 52), (DEPTH, BODY_H), (DEPTH, FOOT_H)]
  out.append(polygon([_s(*p) for p in body], W_DET, "#fff"))
  out.append(rect(*_s(145, 65.5), 16 * MM, 9 * MM, W_DET, "#fff", 4))
  for f in (6, 163):
    out.append(rect(*_s(f, FOOT_H), 24 * MM, FOOT_H * MM, W_DET, "#fff"))
  out.append(polygon([_s(*p) for p in [(1, FOOT_H), (1, 14), (DEPTH, 52), (DEPTH, FOOT_H)]], W_OUT, "#fff"))
  down = polygon([_s(*p) for p in _treadle(TOE_DOWN)], W_OUT, "#fff")
  up = polygon([_s(*p) for p in _treadle(TOE_UP)], W_DET, dash=PHANTOM)
  px, py = _s(PIVOT_F, PIVOT_H)
  pivot = circle(px, py, 2.5 * MM, W_DET, "#fff") + circle(px, py, 0.8 * MM, W_THIN, INK)
  out.append(_part("gx-exp1", down + up + pivot))
  # Travel arc of the rear end between the two positions.
  r = (TREADLE_BACK ** 2 + TREADLE_T ** 2) ** 0.5 * MM
  start, end = _s(*_treadle(TOE_DOWN)[2]), _s(*_treadle(TOE_UP)[2])
  out.append(path(f"M{start[0]:.1f} {start[1]:.1f} A{r:.1f} {r:.1f} 0 0 0 {end[0]:.1f} {end[1]:.1f}",
                  W_THIN, ends="arrows"))
  out.append(text(*_s(168, 97), "travel approx. 11 deg", 9, "end"))
  out.append(text(*_s(0, -6.5), "front (player)", 9, "start"))
  out.append(text(*_s(DEPTH - 3, -6.5), "rear", 9, "end"))
  # Callouts and dimensions.
  out.append(_callout("gx-exp1", *_s(20, 33), *_s(-14, 60)))
  out.append(_callout("gx-feet", *_s(12, 3), *_s(-14, 12)))
  x0, floor = _s(0, 0)
  x1, _ = _s(DEPTH, 0)
  out.append(kit.dim(x0, floor, x1, floor, "193 (spec)", offset=-30))
  for label, h, off in (("57 approx.", BODY_H, -16), ("73 (spec)", HEIGHT, -34), ("94 max. (spec)", MAX_HEIGHT, -52)):
    out.append(kit.dim(x1, floor, x1, _s(0, h)[1], label, offset=off))
  return "".join(out)


# Tables and notes ----------------------------------------------------------------------------

def _tables():
  """Return the parts and jacks tables and the key positions."""
  rows = [(str(NUM[p[0]]), p[1], p[3], p[4]) for p in PARTS]
  parts, h = kit.table(TABLE_X, 40, "PARTS (top view 1-27, rear 28-47)", ("No.", "Name (as printed)", "Type", "Function"),
                       rows, (26, 128, 124, 310), row_h=14)
  jacks, h2 = kit.table(TABLE_X, 40 + h + 14, "JACKS (BOSS spec unless noted)",
                        ("Jack", "Connector", "Level / impedance"), JACKS, (116, 162, 316), row_h=14)
  positions, _ = kit.notes(TABLE_X, 40 + h + h2 + 40, "KEY POSITIONS (mm, approx., from photos)", KEY_POSITIONS)
  return parts + jacks + positions


def _notes():
  """Return the rig notes and the drawing notes."""
  rig, h = kit.notes(610, 862, "IN THIS RIG (double balloon + bold ring = connected)", RIG_NOTES)
  notes, _ = kit.notes(610, 862 + h + 12, "NOTES", NOTES)
  return rig + notes


def _description():
  parts = "; ".join(f"{NUM[p[0]]} {p[1]} ({p[3]}): {p[4]}" for p in PARTS)
  return ("BOSS GX-100 guitar effects processor blueprint, scale 1:2, sizes in mm. Views: top view of the "
          "panel (display, knobs, buttons, footswitches with indicators, EXP 1 pedal); rear view seen from "
          "behind with every connector in order from the pedal end: INPUT, OUTPUT R, OUTPUT L/MONO, PHONES, "
          "SEND, GND LIFT, RETURN, AMP CTL 1, 2, CTL 3, 4/EXP 2, MIDI OUT, MIDI IN, Bluetooth ADAPTOR bay, "
          "USB, POWER, DC IN, cord hook, security slot, ground terminal by INPUT; right side view with the treadle travel. "
          f"Parts: {parts}. In this rig: INPUT from the guitar via a Vox wah, OUTPUT L/MONO to the "
          "Marshall MG100DFX FX RETURN, USB to a Windows PC, BT-DUAL to the phone app.")


def draw():
  """Return the GX-100 sheet as an SVG document."""
  body = _top_view() + _rear_view() + _side_view() + _tables() + _notes()
  block = dict(name="BOSS GX-100", model="GX-100, System Program 2.05 (0198), BT-DUAL",
               sheet="1/4", scale="1:2 (approx.)", date="2026-12-06",
               sources="BOSS manuals, spec, Roland support; photos")
  return kit.sheet("BOSS GX-100 blueprint", _description(), body, block)
