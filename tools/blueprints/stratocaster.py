"""Blueprint of the Fender Player Stratocaster HSS (MIM 2018, model to confirm): front, side and
back views, neck sections, wiring schematic, parts, fret and pickup selector tables.

The outlines are the approved Strat outline of ``strat_outline.py`` (also drawn in the README
picture), redrawn as line art: front and side views at 1:4 (1 drawing unit = 1 mm), back view
at 1:8, neck sections at 1:2. Outline coordinates are used here with y from the saddle line.
Sources: Fender service manual 014-4522/4523 (Rev. B, 2018) for parts, wiring, switching,
pickups, neck profile and fret wire; Fender spec sheet (retailer copies) for tuners and strings;
unofficial spec sites for body thickness and overall length.
"""
from blueprints import kit
from blueprints.kit import GREY, HIDDEN, INK, W_DET, W_OUT, W_THIN, circle, ellipse, line, path, rect
from blueprints.strat_outline import (BODY, GUARD, GUARD_SCREWS, HEADSTOCK, HEEL_Y, JACK, KNOBS, NUT_STRING_X, NUT_Y,
                           SADDLE_STRING_X, SADDLE_Y, SCALE, TUNER_POSTS, UNIT_MM, fret_y, headstock_edge,
                           neck_half, spline)

FILE = "stratocaster-hss.svg"

# Sheet layout (drawing units) and sizes in mm.
SCALE_MM = 647.7                # 25.5 in exactly (Fender rounds it to 648)
FX, FY = 232, 262               # front view: saddle line x, centre line y (1 unit = 1 mm)
BX, BY = 165, 742               # back view: saddle line x, centre line y (1:8)
SIDE_TOP = 548                  # side view: y of the body top (1:4)
BODY_T = 44.5                   # 1.75 in (unofficial spec sites)
BOARD_H = 8.0                   # fingerboard surface above the body top (approx.)
NECK_T1, NECK_T12 = 20.8, 22.1  # neck thickness at frets 1 and 12 (Fender: .820 and .870 in)
RADIUS = 241.3                  # fingerboard radius, 9.5 in

# Outline positions with y from the saddle line (outline units).
NUT_REL = -SCALE
HEEL_REL = HEEL_Y - SADDLE_Y
POSTS = [(x, y - SADDLE_Y) for x, y in TUNER_POSTS]   # low E first
TREE = (3.6, NUT_Y - 56 - SADDLE_Y)
DOTS = (3, 5, 7, 9, 15, 17, 19, 21)

# No., name, type, function: the PARTS table, numbered like the callouts.
PARTS = [
  ("1", "Body", "Alder, 3-colour sunburst", "Holds every part"),
  ("2", "Neck", "Maple, Modern C, 4-bolt", "Bolt-on, 648 mm scale"),
  ("3", "Fingerboard, frets", "Maple, 9.5 in radius", "22 medium jumbo frets, black dots"),
  ("4", "Nut", "Synthetic bone, 42 mm", "Spaces the strings at fret 0"),
  ("5", "Headstock", "6-in-line, maple", "Carries the tuners"),
  ("6", "Truss rod nut", "3/16 in hex, headstock", "Adjusts neck relief"),
  ("7", "Tuners (6)", "Cast/sealed, dual pin", "Tune each string"),
  ("8", "String tree", "Vintage, nickel", "Down-pull for B and high E"),
  ("9", "Strings (6)", "NPS .009-.042 (factory)", "Vibrate over the pickups"),
  ("10", "Pickguard", "3-ply P/B/P, 11 screws", "Carries pickups, controls"),
  ("11", "Neck pickup", "Alnico 5 SC, 7.44 kOhm", "Positions 4, 5"),
  ("12", "Middle pickup", "Alnico 5 SC, 8.0 kOhm", "Positions 2, 3, 4"),
  ("13", "Bridge humbucker", "Alnico 2 HB, 7.6 kOhm", "Position 1; one coil in 2"),
  ("14", "Pickup selector", "5-way blade", "Picks pickups, tone pots"),
  ("15", "Master volume", "250k pot, split shaft", "Output level, all pickups"),
  ("16", "Tone 1 (T1)", "250k pot", "Neck, middle: positions 2-5"),
  ("17", "Tone 2 (T2)", "250k pot", "Bridge HB: positions 1, 2"),
  ("18", "Tone capacitor", ".022 uF", "Treble cut with T1, T2"),
  ("19", "Output jack", "1/4 in mono, chrome cup", "Guitar output (face)"),
  ("20", "Bridge", "2-point sync. tremolo", "Anchors strings, vibrato"),
  ("21", "Saddles (6)", "Bent steel", "Intonation, string height"),
  ("22", "Tremolo arm", "Vintage style", "Pitch bends"),
  ("23", "Strap button, horn", "Nickel", "Strap, upper horn"),
  ("24", "Strap button, end", "Nickel", "Strap, body end"),
  ("25", "Neck plate", "Chrome, F logo, 4 screws", "Bolts the neck to the body"),
  ("26", "Tremolo cover", "Back plate, P/B/P", "String holes, spring access"),
  ("27", "Tremolo springs", "3 springs on a claw", "Balance string tension"),
]

SELECTOR = [
  ("1 bridge", "Bridge humbucker", "both coils", "T2"),
  ("2", "Middle + one HB coil", "split (auto)", "T1 and T2"),
  ("3", "Middle", "off", "T1"),
  ("4", "Neck + middle", "off", "T1"),
  ("5 neck", "Neck", "off", "T1"),
]

SELECTOR_NOTE = [
  "Position 2 coil: inner coil per retailer listing; Fender's chart",
  "shows one coil without naming it (not confirmed).",
]

WIRING_NOTE = [
  "Functional diagram, not to scale; lug wiring:",
  "Fender service manual, wiring diagram (page 4).",
]

SPECS = [
  "Scale 648 mm (25.5 in); 22 medium jumbo, .103 x .046 in",
  "Nut 42 mm (1.650 in), synthetic bone",
  "Fingerboard radius 241 mm (9.5 in), maple, black dots",
  "Neck Modern C: 20.8 mm at fret 1, 22.1 mm at fret 12",
  "Body alder, approx. 325 x 463 mm (outline drawing)",
  "Thickness 44.5 mm (1.75 in), length approx. 985 mm",
  "  (38.75 to 39 in): unofficial spec sites",
  "Pickups: neck A5 7.44k north, middle A5 8.0k south,",
  "  bridge HB A2 7.6k; pots 250k; tone cap .022 uF",
  "approx. = estimated from drawings, not measured",
]

RIG = [
  "Output jack -> Vox V847-A wah INSTRUMENT,",
  "wah AMPLIFIER -> BOSS GX-100 INPUT",
  "Model still to confirm (rig gear.md): Player HSS has",
  "22 frets and a 2-point bridge; Standard HSS: 21 frets,",
  "6-screw bridge. Position 1: on a Player, T2 acts.",
]


# Drawing helpers -----------------------------------------------------------------------------

def _screw(x, y, r=2.2):
  """Return a screw head with a slot."""
  return circle(x, y, r, W_THIN, fill="#fff") + line(x - r * 0.7, y, x + r * 0.7, y, W_THIN)


def _hdim(x1, y1, x2, y2, at, label, size=10):
  """Return a horizontal dimension on the line y = ``at`` between two points at their own heights."""
  ext = "".join(line(x, y + (3 if at > y else -3), x, at + (4 if at > y else -4), W_THIN)
                for x, y in ((x1, y1), (x2, y2)))
  return (f'<g class="dimension">{ext}{line(x1, at, x2, at, ends="arrows")}'
          f'{kit.text((x1 + x2) / 2, at - 3, label, size, "middle")}</g>')


def _vdim(x1, y1, x2, y2, at, label, size=10):
  """Return a vertical dimension on the line x = ``at``, label turned along it on its left."""
  ext = "".join(line(x + (3 if at > x else -3), y, at + (4 if at > x else -4), y, W_THIN)
                for x, y in ((x1, y1), (x2, y2)) if abs(at - x) > 4)
  return (f'<g class="dimension">{ext}{line(at, y1, at, y2, ends="arrows")}'
          f'{kit.text(at - 4, (y1 + y2) / 2, label, size, "middle", rotate=-90)}</g>')


def _ground(x, y):
  """Return a ground symbol hanging from (x, y)."""
  return (line(x, y, x, y + 7, W_DET) + line(x - 7, y + 7, x + 7, y + 7, W_DET) +
          line(x - 4.5, y + 10, x + 4.5, y + 10, W_DET) + line(x - 2, y + 13, x + 2, y + 13, W_DET))


def _zigzag(x1, x2, y):
  """Return a horizontal resistor between x1 and x2."""
  step = (x2 - x1) / 8
  pts = [(x1, y)] + [(x1 + step * (i + 0.5), y + (-5 if i % 2 == 0 else 5)) for i in range(8)] + [(x2, y)]
  return path("M" + " L".join(f"{x:.1f},{yy:.1f}" for x, yy in pts), W_DET)


def _coil(x1, x2, y):
  """Return a pickup coil: four loops between x1 and x2."""
  r = (x2 - x1) / 8
  return path(f"M{x1:.1f},{y:.1f} " + " ".join(f"a{r:.1f},{r:.1f} 0 0 1 {2 * r:.1f},0" for _ in range(4)), W_DET)


class _View:
  """Map outline coordinates (x across, y from the saddle line) to the sheet.

  The neck points right; ``mirror`` draws the back of the guitar (bass side at the bottom).
  """

  def __init__(self, ox, oy, scale, mirror=False):
    self.ox, self.oy, self.k, self.sign = ox, oy, UNIT_MM * scale, -1 if mirror else 1

  def p(self, x, y):
    """Return the sheet point of an outline point."""
    return self.ox - y * self.k, self.oy + self.sign * x * self.k

  def pts(self, points):
    """Return the sheet points of a list of outline points."""
    return [self.p(x, y) for x, y in points]

  def box(self, x1, y1, x2, y2):
    """Return the closed path data of a rectangle given by two opposite corners."""
    pts = self.pts([(x1, y1), (x2, y1), (x2, y2), (x1, y2)])
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def _body_path(v):
  """Return the path data of the body outline, closed across the neck pocket."""
  heel = v.pts([(16.9, HEEL_REL), (-16.5, HEEL_REL)])
  return spline(v.pts(BODY)) + " " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in heel) + " Z"


def _neck_path(v):
  """Return the path data of the neck from the nut to the rounded heel."""
  pts = [(-11.5, NUT_REL - 1), (11.5, NUT_REL - 1), (16, HEEL_REL), (14, HEEL_REL + 3), (8, HEEL_REL + 3.7),
         (0, HEEL_REL + 3.7), (-8, HEEL_REL + 3.7), (-14, HEEL_REL + 3), (-16, HEEL_REL)]
  a, b, c, d1, d2, d3, e1, e2, e3 = [f"{x:.1f},{y:.1f}" for x, y in v.pts(pts)]
  return f"M{a} L{b} L{c} C{d1} {d2} {d3} C{e1} {e2} {e3} Z"


def _headstock_path(v):
  """Return the path data of the headstock outline."""
  return spline(v.pts([(x, y + NUT_REL) for x, y in HEADSTOCK])) + " Z"


def _key_edge(y_rel):
  """Return the bass edge of the headstock at ``y_rel`` from the saddle line."""
  return headstock_edge(y_rel + SADDLE_Y)


def _fret_rel(n):
  """Return the position of fret ``n`` from the saddle line."""
  return fret_y(n) - SADDLE_Y


# Views ---------------------------------------------------------------------------------------

def _single_coil(v, pid, name, y, info):
  """Return a single coil pickup centred on ``y`` with its pole pieces and two screws."""
  x0, y0 = v.p(-19.5, y + 5)
  body = rect(x0, y0, 10 * UNIT_MM, 39 * UNIT_MM, W_DET, "#fff", round(5 * UNIT_MM, 1))
  body += "".join(circle(*v.p(-13.5 + i * 5.4, y), 2.2, W_THIN, fill="#fff") for i in range(6))
  body += _screw(*v.p(-21.8, y), 1.8) + _screw(*v.p(21.8, y), 1.8)
  return kit.part(pid, name, "pickup", body, info)


def _front_view():
  """Return the front view, neck to the right, bass side on top (1:4).

  :returns: (svg, view mapper), the mapper for the callouts.
  """
  v = _View(FX, FY, 1.0)
  out = [kit.part("strat-body", "Body", "body", path(_body_path(v), W_OUT),
                  "alder, 3-colour sunburst, Stratocaster contour")]
  guard = path(spline(v.pts(GUARD), closed=True), W_DET)
  guard += path(spline(v.pts([(x * 0.985, y * 0.985 - 0.6) for x, y in GUARD]), closed=True), W_THIN, dash="2 2")
  guard += "".join(_screw(*v.p(x, y), 1.8) for x, y in GUARD_SCREWS)
  out.append(kit.part("strat-pickguard", "Pickguard", "plate", guard,
                      "3-ply parchment/black/parchment, 11 screws"))
  # headstock and tuners
  keys = []
  for _, y in POSTS:
    e = _key_edge(y)
    keys.append(path(v.box(e + 1, y - 1.4, e - 5, y + 1.4), W_THIN))
    keys.append(path(v.box(e - 5, y - 3, e - 12, y + 3), W_DET, "#fff"))
  posts = "".join(circle(*v.p(x, y), 4.6, W_DET, fill="#fff") + circle(*v.p(x, y), 1.8, W_THIN, fill="#fff")
                  for x, y in POSTS)
  out.append(kit.part("strat-tuners", "Tuners (6)", "tuner", "".join(keys) + posts,
                      "6 in line on the bass side, cast/sealed, dual pin mount"))
  out.append(kit.part("strat-headstock", "Headstock", "neck", path(_headstock_path(v), W_OUT),
                      "Fender 6-in-line headstock, maple"))
  tx, ty = v.p(*TREE)
  out.append(kit.part("strat-string-tree", "String tree", "hardware",
                      rect(tx - 4, ty - 6, 8, 12, W_DET, "#fff", 2) + _screw(tx, ty, 1.6),
                      "vintage string tree for the B and high E strings"))
  rx, ry = v.p(0, NUT_REL - 5)
  out.append(kit.part("strat-truss-rod", "Truss rod nut", "hardware",
                      f'<ellipse cx="{rx:.1f}" cy="{ry:.1f}" rx="5" ry="3.2" fill="#fff" stroke="{INK}" '
                      f'stroke-width="{W_THIN}"/>', "3/16 in hex, adjusts at the headstock end"))
  # neck, fingerboard, frets, dots, nut
  board = [path(_neck_path(v), W_OUT)]
  for n in range(1, 23):
    h = neck_half(fret_y(n))
    board.append(line(*v.p(-h, _fret_rel(n)), *v.p(h, _fret_rel(n)), W_DET))
  mid = lambda n: (_fret_rel(n - 1) + _fret_rel(n)) / 2
  board += [circle(*v.p(0, mid(n)), 3, W_THIN, INK) for n in DOTS]
  board += [circle(*v.p(side, mid(12)), 3, W_THIN, INK) for side in (-4.5, 4.5)]
  out.append(kit.part("strat-neck", "Neck and fingerboard", "neck", "".join(board),
                      "maple, Modern C, 9.5 in radius, 22 medium jumbo frets, black dots"))
  out.append(kit.part("strat-nut", "Nut", "nut", path(v.box(-11.5, NUT_REL - 1.6, 11.5, NUT_REL), W_DET, "#fff"),
                      "synthetic bone, 42 mm"))
  # section marks at frets 1 and 12
  for n, letter in ((1, "A"), (12, "B")):
    x = v.p(0, _fret_rel(n))[0]
    h = neck_half(fret_y(n)) * UNIT_MM
    for sgn in (-1, 1):
      out.append(line(x, FY + sgn * (h + 4), x, FY + sgn * (h + 14), 1.6))
    out.append(kit.text(x + 4, FY - h - 8, letter, 10, weight=700) +
               kit.text(x + 4, FY + h + 16, letter, 10, weight=700))
  # pickups
  out.append(_single_coil(v, "strat-neck-pickup", "Neck pickup", -88, "single coil, Alnico 5, 7.44 kOhm"))
  out.append(_single_coil(v, "strat-middle-pickup", "Middle pickup", -54.4, "single coil, Alnico 5, 8.0 kOhm"))
  hb = path(v.box(-19.5, -33, 19.5, -12), W_DET, "#fff") + line(*v.p(-19.5, -22.5), *v.p(19.5, -22.5), W_THIN)
  hb += "".join(_screw(*v.p(-13.5 + i * 5.4, -17.3), 1.8) +
                circle(*v.p(-13.5 + i * 5.4, -27.7), 2, W_THIN, fill="#fff") for i in range(6))
  hb += _screw(*v.p(-21.8, -22.5), 1.8) + _screw(*v.p(21.8, -22.5), 1.8)
  out.append(kit.part("strat-bridge-humbucker", "Bridge humbucker", "pickup", hb,
                      "Alnico 2 humbucker, 7.6 kOhm, one coil in position 2"))
  # bridge, saddles, arm
  bridge = path(v.box(-20.7, -5, 20.7, 17), W_OUT, "#fff")
  bridge += _screw(*v.p(-21.8, -2), 3) + _screw(*v.p(21.8, -2), 3)
  out.append(kit.part("strat-bridge", "Bridge", "bridge", bridge, "2-point synchronized tremolo"))
  saddles = "".join(path(v.box(x - 2.4, -1.5, x + 2.4, 10.5), W_DET, "#fff") +
                    circle(*v.p(x - 1, 3), 0.9, W_THIN, fill="#fff") + circle(*v.p(x + 1, 3), 0.9, W_THIN, fill="#fff")
                    for x in SADDLE_STRING_X)
  out.append(kit.part("strat-saddles", "Saddles (6)", "bridge", saddles, "bent steel, intonation and height"))
  arm = [(14, 9), (18.5, 11), (20, 16), (20.5, 22), (23, 44)]
  out.append(kit.part("strat-trem-arm", "Tremolo arm", "bridge",
                      path(spline(v.pts(arm)), 2.2) + circle(*v.p(23.1, 45), 3.5, W_DET, fill="#fff"), "vibrato arm"))
  # strings
  strings = []
  for i in range(6):
    route = [POSTS[i]] + ([TREE] if i >= 4 else []) + [(NUT_STRING_X[i], NUT_REL), (SADDLE_STRING_X[i], 4)]
    strings.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in v.pts(route))}" '
                   f'fill="none" stroke="{GREY}" stroke-width="{0.5 + (5 - i) * 0.1:.2f}"/>')
  out.append(kit.part("strat-strings", "Strings (6)", "string", "".join(strings),
                      "low E on top, factory NPS .009-.042"))
  # controls, jack, strap buttons
  knobs = [("strat-volume", "Master volume", "250k, all pickups"),
           ("strat-tone-1", "Tone 1", "250k, neck and middle (positions 2 to 5)"),
           ("strat-tone-2", "Tone 2", "250k, bridge humbucker (positions 1 and 2)")]
  for (pid, name, info), (x, y) in zip(knobs, KNOBS):
    kx, ky = v.p(x, y)
    knob = circle(kx, ky, 7 * UNIT_MM, W_DET, fill="#fff") + circle(kx, ky, 4.6 * UNIT_MM, W_THIN, fill="#fff")
    out.append(kit.part(pid, name, "knob", knob, info))
  ends = (*v.p(49.4, -33.9), *v.p(56.6, -25.7))
  sw = (line(*ends, 3.4) + line(*ends, 1.6, color="#fff") + _screw(*v.p(45.5, -38.1), 1.8) +
        _screw(*v.p(60.4, -21.2), 1.8) + circle(*v.p(51.5, -31.5), 4.5, W_DET, fill="#fff"))
  out.append(kit.part("strat-selector", "5-way selector", "switch", sw, "blade switch, position 1 = bridge"))
  jx, jy = v.p(*JACK)
  jack = (f'<g transform="rotate(127 {jx:.1f} {jy:.1f})">'
          f'{ellipse(jx, jy, 17 * UNIT_MM, 7.5 * UNIT_MM, W_DET, "#fff")}'
          f'{ellipse(jx, jy, 9 * UNIT_MM, 4.4 * UNIT_MM, W_THIN)}'
          f'{_screw(jx - 13.5 * UNIT_MM, jy, 1.8)}{_screw(jx + 13.5 * UNIT_MM, jy, 1.8)}</g>'
          f'{circle(jx, jy, 4, W_DET, INK)}')
  out.append(kit.part("strat-output-jack", "Output jack", "jack", jack, "1/4 in mono, jack cup on the body face"))
  hx, hy = v.p(-59, -175.6)
  out.append(kit.part("strat-strap-horn", "Strap button, horn", "hardware",
                      rect(hx, hy - 4, 6, 8, W_DET, "#fff", 1.5) + rect(hx + 6, hy - 2, 4, 4, W_THIN, "#fff"),
                      "nickel strap button"))
  ex, ey = v.p(0, 79)
  out.append(kit.part("strat-strap-end", "Strap button, end", "hardware",
                      rect(ex - 6, ey - 4, 6, 8, W_DET, "#fff", 1.5) + rect(ex - 10, ey - 2, 4, 4, W_THIN, "#fff"),
                      "nickel strap button"))
  out.append(kit.centre_line(ex - 18, FY, v.p(0, NUT_REL - 106)[0] + 12, FY))
  # dimensions
  sx = v.p(0, 0)[0]
  nx, ny = v.p(-11.5, NUT_REL)
  out.append(_hdim(sx, 96, nx, ny, 58, "648 scale length (25.5 in)"))
  top, bottom = v.p(-89.3, 24), v.p(88.7, 24)
  out.append(_vdim(*top, *bottom, 48, "325 body width (approx.)"))
  return "".join(out), v


def _side_view():
  """Return the profile seen from the treble side, top face up, under the front view (1:4)."""
  v = _View(FX, 0, 1.0)
  top, back = SIDE_TOP, SIDE_TOP + BODY_T
  board = top - BOARD_H
  xs = lambda y: v.p(0, y)[0]
  x_end, x_horn, x_treble = xs(79), xs(-175.6), xs(-140.6)
  x_heel, x_nut, x_tip = xs(HEEL_REL), xs(NUT_REL), xs(NUT_REL - 103.9)
  out = []

  def neck_t(x):
    """Return the neck thickness (mm) at sheet x, through the Fender values at frets 1 and 12."""
    d1, d12 = xs(_fret_rel(1)), xs(_fret_rel(12))
    return NECK_T12 + (NECK_T1 - NECK_T12) * (x - d12) / (d1 - d12)

  r = 6
  body = path(f"M{x_end + r:.1f},{top} L{x_horn - r:.1f},{top} Q{x_horn:.1f},{top} {x_horn:.1f},{top + r} "
              f"L{x_horn:.1f},{back - r} Q{x_horn:.1f},{back} {x_horn - r:.1f},{back} L{x_end + r:.1f},{back} "
              f"Q{x_end:.1f},{back} {x_end:.1f},{back - r} L{x_end:.1f},{top + r} Q{x_end:.1f},{top} {x_end + r:.1f},{top} Z",
              W_OUT, "#fff")
  body += line(x_treble, top + 3, x_treble, back - 3, W_THIN, HIDDEN)
  # hidden: tremolo cavity and block, neck pocket
  blk = xs(4)
  body += rect(xs(-68), back - 16, xs(12) - xs(-68), 16, W_THIN, dash=HIDDEN)
  body += rect(blk - 9, top + 2, 18, BODY_T - 6, W_THIN, dash=HIDDEN)
  pocket = top + 15.9
  body += line(x_heel, top, x_heel, pocket, W_THIN, HIDDEN) + line(x_heel, pocket, x_treble, pocket, W_THIN, HIDDEN)
  out.append(kit.part("strat-side-body", "Body, side", "body", body,
                      "alder, 44.5 mm thick (unofficial), hidden lines: cavities"))
  # pickguard, pickups, knobs
  out.append(rect(xs(25.7), top - 2.5, xs(-133.3) - xs(25.7), 2.5, W_THIN, "#fff"))
  for y in (-88, -54.4):
    out.append(rect(xs(y) - 9, top - 9, 18, 6.5, W_DET, "#fff", 3))
  out.append(rect(xs(-12), top - 9, xs(-33) - xs(-12), 6.5, W_DET, "#fff", 2))
  for _, y in KNOBS:
    kx = xs(y)
    out.append(path(f"M{kx - 12:.1f},{top - 2.5} L{kx - 9:.1f},{top - 18} Q{kx:.1f},{top - 21} {kx + 9:.1f},{top - 18} "
                    f"L{kx + 12:.1f},{top - 2.5}", W_DET, "#fff"))
  # bridge: plate and saddles
  b0, b1 = xs(17), xs(-5)
  sad = top - 12
  out.append(kit.part("strat-side-bridge", "Bridge, side", "bridge",
                      rect(b0, top - 2.5, b1 - b0, 2.5, W_DET, "#fff") +
                      path(f"M{b0 + 4:.1f},{top - 2.5} L{b0 + 4:.1f},{sad + 4} Q{b0 + 6:.1f},{sad} {b0 + 12:.1f},{sad} "
                           f"L{b1 - 10:.1f},{sad} L{b1 - 10:.1f},{top - 2.5}", W_DET, "#fff"),
                      "string height at the saddles approx. 12 mm over the body"))
  # neck and headstock
  t_nut = neck_t(x_nut)
  neck = path(f"M{x_heel:.1f},{top} L{x_heel:.1f},{board} L{x_nut:.1f},{board} L{x_nut:.1f},{board + t_nut:.1f} "
              f"L{x_treble:.1f},{board + neck_t(x_treble):.1f}", W_OUT)
  face, head_back = board + 3, board + 17
  neck += path(f"M{x_nut + 4:.1f},{board} Q{x_nut + 14:.1f},{board} {x_nut + 18:.1f},{face} "
               f"L{x_tip:.1f},{face} L{x_tip:.1f},{head_back} L{x_nut + 30:.1f},{head_back} "
               f"Q{x_nut + 12:.1f},{head_back} {x_nut:.1f},{board + t_nut:.1f}", W_OUT)
  neck += "".join(line(xs(_fret_rel(n)), board, xs(_fret_rel(n)), board - 1.2, W_THIN) for n in range(1, 23))
  neck += rect(x_nut - 3, board - 3.5, 4.5, 3.5, W_DET, "#fff")
  out.append(kit.part("strat-side-neck", "Neck, side", "neck", neck,
                      "bolt-on, no neck angle, 20.8 mm thick at fret 1, 22.1 mm at fret 12"))
  posts = ""
  for _, y in POSTS:
    px = xs(y)
    posts += rect(px - 3, face - 14, 6, 14, W_DET, "#fff") + rect(px - 6, head_back, 12, 11, W_DET, "#fff", 2)
  posts += rect(xs(TREE[1]) - 4, face - 5, 8, 5, W_THIN, "#fff")
  out.append(kit.part("strat-side-tuners", "Tuner posts, side", "tuner", posts,
                      "posts approx. 14 mm above the headstock face, housings behind"))
  out.append(path(f"M{xs(4):.1f},{sad} L{x_nut - 1:.1f},{board - 3.5} L{xs(POSTS[5][1]):.1f},{face - 9}", W_THIN))
  out.append(rect(x_end - 8, top + 18, 8, 8, W_DET, "#fff", 1.5) + rect(x_horn, top + 18, 8, 8, W_DET, "#fff", 1.5))
  # dimensions
  f1, f12 = xs(_fret_rel(1)), xs(_fret_rel(12))
  p0 = xs(POSTS[0][1]) + 3
  out.append("".join([
    _vdim(x_end, top, x_end, back, x_end - 16, "44.5"),
    f'<g class="dimension">{line(f1, board, f1, board + NECK_T1, ends="arrows")}'
    f'{kit.text(f1 + 4, board + NECK_T1 + 16, "20.8 at fret 1", 9.5)}</g>',
    f'<g class="dimension">{line(f12, board, f12, board + NECK_T12, ends="arrows")}'
    f'{kit.text(f12 + 12, board + NECK_T12 + 16, "22.1 at fret 12", 9.5)}</g>',
    f'<g class="dimension">{line(b0 - 22, sad, b0 - 2, sad, W_THIN)}{line(b0 - 16, sad, b0 - 16, top, ends="arrows")}'
    f'{kit.text(b0 - 20, sad - 6, "approx. 12", 9.5, "end")}</g>',
    f'<g class="dimension">{line(p0, face - 14, p0 + 18, face - 14, W_THIN)}'
    f'{line(p0 + 12, face - 14, p0 + 12, face, ends="arrows")}'
    f'{kit.text(p0 - 30, face - 20, "posts approx. 14", 9.5, "end")}</g>',
    _hdim(x_end, back, x_tip, head_back, back + 26, "approx. 985 overall (38.75 to 39 in)"),
  ]))
  out.append(kit.text(x_heel + 10, board - 12, "neck angle 0 deg (flat pocket), fingerboard approx. 8 above body",
                      9.5))
  return "".join(out)


def _back_view():
  """Return the back view, neck to the right, bass side at the bottom (1:8).

  :returns: (svg, view mapper), the mapper for the callouts.
  """
  v = _View(BX, BY, 0.5, mirror=True)
  out = [kit.part("strat-back-body", "Body, back", "body", path(_body_path(v), W_OUT, "#fff"),
                  "alder, back face"),
         kit.part("strat-back-neck", "Neck, back", "neck",
                  path(_neck_path(v), W_OUT, "#fff") + path(_headstock_path(v), W_OUT, "#fff") +
                  line(*v.p(0, HEEL_REL), *v.p(0, NUT_REL - 4), W_THIN, "4 3"),
                  "back of the neck, truss rod channel (dashed)")]
  housings = "".join(path(v.box(x - 3, y - 4, x + 3.5, y + 4), W_THIN, "#fff") +
                     path(v.box(_key_edge(y) - 1, y - 1.2, x - 3, y + 1.2), W_THIN) +
                     path(v.box(_key_edge(y) - 1, y - 3, _key_edge(y) - 8, y + 3), W_THIN, "#fff")
                     for x, y in POSTS)
  out.append(kit.part("strat-back-tuners", "Tuners, back", "tuner", housings, "tuner housings and keys"))
  plate = path(v.box(-14, -136, 14, -101), W_DET, "#fff")
  plate += "".join(_screw(*v.p(x, y), 1.8) for x, y in ((-10, -132), (10, -132), (-10, -105), (10, -105)))
  out.append(kit.part("strat-neck-plate", "Neck plate", "plate", plate, "chrome plate with F logo, 4 neck screws"))
  ox, oy = v.p(0, -44)
  cover = path(v.box(-23, -68, 23, 12), W_DET, "#fff")
  cover += ellipse(ox, oy, 9 * UNIT_MM, 4.5 * UNIT_MM, W_DET, "#fff")
  cover += "".join(circle(*v.p(x, 4), 1.4, W_THIN, fill="#fff") for x in SADDLE_STRING_X)
  cover += "".join(_screw(*v.p(x, y), 1.3) for x in (-20, 20) for y in (-64, -28, 8))
  out.append(kit.part("strat-trem-cover", "Tremolo cover", "plate", cover,
                      "back plate with string holes and spring access"))
  springs = "".join(line(*v.p(x, -52), *v.p(x, -36), W_DET) for x in (-4, 0, 4))
  springs += line(*v.p(-6, -52), *v.p(6, -52), 1.8)
  out.append(kit.part("strat-trem-springs", "Tremolo springs", "spring", springs, "3 springs on the claw"))
  out.append(circle(*v.p(-59, -175.6), 3, W_DET, fill="#fff") + circle(*v.p(0, 79), 3, W_DET, fill="#fff"))
  return "".join(out), v


# Sections, schematic, callouts, tables --------------------------------------------------------

def _section(cx, top, n, letter, thick):
  """Return the neck section at fret ``n`` (1:2), fingerboard face up at y = ``top``.

  :param thick: neck thickness at that fret, mm.
  """
  s = 2
  half = neck_half(fret_y(n)) * UNIT_MM * s
  rr = RADIUS * s
  sag = rr - (rr * rr - half * half) ** 0.5
  depth = thick * s - sag
  d = (f"M{cx - half:.1f},{top + sag:.1f} A{rr:.1f},{rr:.1f} 0 0 1 {cx + half:.1f},{top + sag:.1f} "
       f"A{half:.1f},{depth:.1f} 0 0 1 {cx - half:.1f},{top + sag:.1f} Z")
  bottom = top + thick * s
  out = [path(d, W_OUT, "url(#hatch)"),
         rect(cx - 4, top + 12, 8, 6, W_THIN, INK),
         rect(cx - 5, top + 18, 10, bottom - top - 18.5, W_THIN, "#fff"),
         _hdim(cx - half, top + sag, cx + half, top + sag, top - 14, f"approx. {2 * half / s:.0f}", 9.5),
         _vdim(cx + half, top, cx + half, bottom, cx + half + 20, f"{thick}", 9.5),
         kit.text(cx, bottom + 16, f"SECTION {letter}-{letter} (fret {n})", 9.5, "middle", 700)]
  return "".join(out)


def _wiring(x0, y0):
  """Return the functional wiring schematic, not to scale, top-left at (x0, y0)."""
  out = []
  t = lambda x, y, s, a="start", w=400: kit.text(x0 + x, y0 + y, s, 9.5, a, w)
  L = lambda x1, y1, x2, y2, w=W_DET: line(x0 + x1, y0 + y1, x0 + x2, y0 + y2, w)
  dot = lambda x, y: circle(x0 + x, y0 + y, 2.2, W_THIN, INK)
  # pickups
  pickups = []
  for y, name in ((40, "NECK 7.44k"), (95, "MIDDLE 8.0k")):
    pickups.append(t(30, y - 14, name) + _coil(x0 + 30, x0 + 70, y0 + y) + L(30, y, 18, y) + _ground(x0 + 18, y0 + y) +
                   L(70, y, 140, y))
  pickups.append(t(30, 146, "BRIDGE HB 7.6k") + _coil(x0 + 30, x0 + 70, y0 + 160) + _coil(x0 + 30, x0 + 70, y0 + 210) +
                 L(70, 160, 140, 160) + L(30, 160, 30, 210) + L(30, 185, 140, 185) + dot(30, 185) +
                 L(70, 210, 82, 210) + _ground(x0 + 82, y0 + 210) + t(84, 181, "tap"))
  out.append(kit.part("strat-wiring-pickups", "Pickups (schematic)", "pickup", "".join(pickups),
                    "neck and middle single coils, bridge humbucker with a coil tap for position 2"))
  # switch
  sw = rect(x0 + 140, y0 + 20, 90, 205, W_OUT, fill="#fff")
  sw += t(185, 112, "5-WAY", "middle", 700) + t(185, 126, "SWITCH", "middle", 700)
  sw += t(144, 36, "N") + t(144, 91, "M") + t(144, 156, "B") + t(144, 181, "B tap")
  sw += t(226, 36, "OUT", "end") + t(226, 141, "T1", "end") + t(226, 191, "T2", "end")
  out.append(kit.part("strat-wiring-switch", "5-way switch (schematic)", "switch", sw,
                    "selects the pickups, the humbucker split and the tone pot"))
  # volume and jack
  vol = L(230, 40, 270, 40) + _zigzag(x0 + 270, x0 + 330, y0 + 40) + L(330, 40, 352, 40) + _ground(x0 + 352, y0 + 40)
  vol += line(x0 + 300, y0 + 16, x0 + 300, y0 + 33, W_DET, ends="arrow")
  vol += L(300, 16, 400, 16) + t(300, 72, "VOLUME 250k", "middle")
  out.append(kit.part("strat-wiring-volume", "Master volume (schematic)", "knob", vol, "250k, wiper to the jack tip"))
  jack = (L(400, 16, 412, 16) + rect(x0 + 412, y0 + 6, 30, 40, W_DET, fill="#fff") + t(427, 22, "T", "middle") +
          t(427, 42, "S", "middle") + L(412, 36, 395, 36) + L(395, 36, 395, 46) + _ground(x0 + 395, y0 + 46) +
          t(427, 74, "JACK", "middle"))
  out.append(kit.part("strat-wiring-jack", "Output jack (schematic)", "jack", jack, "tip: signal, sleeve: ground"))
  # tone pots and capacitor
  tone = ""
  for y, name in ((135, "TONE 1 250k"), (185, "TONE 2 250k")):
    tone += L(230, y, 260, y) + _zigzag(x0 + 260, x0 + 320, y0 + y) + L(320, y, 360, y) + t(290, y + 20, name, "middle")
    tone += line(x0 + 270, y0 + y + 9, x0 + 312, y0 + y - 11, ends="arrow")
  tone += L(360, 135, 360, 228) + dot(360, 185)
  out.append(kit.part("strat-wiring-tones", "Tone pots (schematic)", "knob", tone,
                    "T1 neck and middle, T2 bridge humbucker, both to the shared capacitor"))
  cap = L(348, 228, 372, 228, 2) + L(348, 236, 372, 236, 2) + L(360, 236, 360, 246) + _ground(x0 + 360, y0 + 246)
  cap += t(380, 236, ".022 uF")
  out.append(kit.part("strat-tone-capacitor", "Tone capacitor", "capacitor", cap, ".022 uF, shared by T1 and T2"))
  out.append(kit.callout(18, x0 + 372, y0 + 232, x0 + 420, y0 + 215))
  return "".join(out)


def _callouts(fv, bv):
  """Return the numbered balloons on the front and back views (numbers as in ``PARTS``)."""
  items = [
    # top row, front view
    (20, fv.p(-20.7, 10), (150, 80)), (21, fv.p(SADDLE_STRING_X[1], 8), (205, 80)), (13, fv.p(-14, -30), (270, 80)),
    (12, fv.p(-16, -54.4), (330, 80)), (11, fv.p(-16, -88), (390, 80)), (1, fv.p(-82, -120), (450, 80)),
    (23, fv.p(-59, -178), (600, 110)),
    # neck
    (2, fv.p(-11.2, -260), (640, 170)), (3, fv.p(-6, (_fret_rel(6) + _fret_rel(7)) / 2), (710, 170)),
    (9, fv.p(-9.6 + 0.3, -320), (790, 170)), (7, fv.p(_key_edge(POSTS[3][1]) - 8, POSTS[3][1] - 3), (1000, 180)),
    # headstock, below
    (4, fv.p(8, NUT_REL - 0.8), (850, 340)), (6, fv.p(0, NUT_REL - 7), (900, 340)),
    (8, fv.p(TREE[0], TREE[1] + 2), (960, 340)), (5, fv.p(20, NUT_REL - 96), (1060, 340)),
    # bottom row, front view
    (22, fv.p(23.1, 47), (100, 462)), (19, fv.p(JACK[0] + 6, JACK[1] + 3), (150, 462)),
    (17, fv.p(KNOBS[2][0] + 5, KNOBS[2][1]), (200, 462)), (16, fv.p(KNOBS[1][0] + 5, KNOBS[1][1]), (250, 462)),
    (15, fv.p(KNOBS[0][0] + 5, KNOBS[0][1]), (300, 462)), (14, fv.p(53.5, -29), (350, 462)),
    (10, fv.p(63, -60), (420, 462)),
    # back view
    (24, bv.p(0, 81), (60, 850)), (26, bv.p(14, -10), (140, 850)), (27, bv.p(4, -46), (195, 850)),
    (25, bv.p(-8, -118), (290, 850)),
  ]
  return "".join(kit.callout(n, x, y, tx, ty) for n, (x, y), (tx, ty) in items)


def _fret_table(x, y):
  """Return the fret position table: distance from the nut, 647.7 mm scale, 12-TET rule.

  :returns: (svg, height).
  """
  dist = [SCALE_MM * (1 - 2 ** (-n / 12)) for n in range(1, 23)]
  rows = [(str(n), f"{dist[n - 1]:.1f}", str(n + 11), f"{dist[n + 10]:.1f}") for n in range(1, 12)]
  return kit.table(x, y, "FRET POSITIONS (mm, 647.7 scale)", ("Fret", "mm", "Fret", "mm"), rows, [46, 76, 46, 76], 14)


def _tables():
  """Return the parts, fret positions and pickup selector tables."""
  parts, _ = kit.table(1100, 40, "PARTS", ("No.", "Name", "Type", "Function"), PARTS, [30, 136, 168, 198], 14)
  frets, _ = _fret_table(1100, 470)
  selector, h = kit.table(48, 885, "PICKUP SELECTOR (Fender chart)", ("Pos.", "Pickups on", "Humbucker", "Tone"),
                          SELECTOR, [74, 200, 120, 120], 14)
  selector_note, _ = kit.notes(48, 885 + h + 2, "", SELECTOR_NOTE)
  return parts + frets + selector + selector_note


def _description():
  parts = "; ".join(f"{n} {name}" for n, name, _, _ in PARTS)
  return (
    "Technical blueprint of a Fender Player Stratocaster HSS (made in Mexico, 2018, 3-colour sunburst, "
    "maple neck; model to confirm). Views: front view 1:4 (neck right, bass side on top), side view "
    "from the treble side 1:4 with body thickness, neck thickness, string and tuner post heights, back "
    "view 1:8, neck sections A-A (fret 1) and B-B (fret 12) at 1:2, functional wiring schematic. "
    "Tables: parts (27 numbered callouts), fret positions for a 647.7 mm (25.5 in) scale, pickup selector. "
    f"Parts: {parts}. "
    "Wiring: neck, middle and bridge humbucker to a 5-way switch; master volume 250k to the output jack; "
    "tone 1 (neck, middle) and tone 2 (bridge humbucker) 250k with a shared .022 uF capacitor. "
    "In this rig: output jack to the Vox V847-A wah INSTRUMENT, the wah AMPLIFIER to the BOSS GX-100 INPUT.")


def draw():
  """Return the Stratocaster sheet as an SVG document."""
  front, fv = _front_view()
  back, bv = _back_view()
  wiring_note, _ = kit.notes(620, 945, "", WIRING_NOTE)
  specs, _ = kit.notes(1100, 710, "SPECIFICATIONS (Fender service manual unless marked)", SPECS)
  rig, _ = kit.notes(1100, 880, "IN THIS RIG", RIG)
  body = [kit.view_label(130, 46, "FRONT VIEW", "1:4"), front, _side_view(), back, _callouts(fv, bv),
          kit.view_label(560, 646, "SIDE VIEW, TREBLE SIDE", "1:4"),
          kit.view_label(470, 690, "BACK VIEW", "1:8"),
          kit.view_label(850, 690, "WIRING SCHEMATIC", "n.t.s."), _wiring(625, 705), wiring_note,
          _tables(), specs, rig,
          kit.view_label(1510, 478, "NECK SECTIONS", "1:2"),
          _section(1500, 520, 1, "A", NECK_T1), _section(1500, 610, 12, "B", NECK_T12)]
  block = dict(name="FENDER STRATOCASTER HSS", model="Player Stratocaster HSS, MIM 2018 (to confirm)",
               sheet="3/4", scale="1:4 front, side; 1:8 back; 1:2 sections (approx.)", date="2026-12-06",
               sources="Fender service manual 014-4522 (2018); spec sites")
  return kit.sheet("Fender Stratocaster HSS blueprint", _description(), "".join(body), block)
