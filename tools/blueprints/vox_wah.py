"""Blueprint of the Vox V847-A wah pedal: top, bottom and side views, signal path, parts and jacks
tables, specifications, rig notes.

Drawn at 1:2 (2 units per mm). Outer size and weight come from Vox; the housing profile, jack
heights, axle and internal part positions are estimates from photos and are marked approx.
Sources: Vox V845/V847 owner's manuals (EFGS1, EFGSJ3), Vox V847 product page, retailer
spec sheets. The DC 9V jack side is not stated by Vox: drawn on the left, not confirmed.
"""
from math import cos, radians, sin

from blueprints import kit
from blueprints.kit import (GREY, HIDDEN, INK, PHANTOM, W_DET, W_OUT, W_THIN, circle, line, path, polygon, rect,
                            text)

FILE = "vox-v847a-wah.svg"

MM = 2                      # drawing units per mm (1:2 on the A3 sheet)
WIDTH, LENGTH, HEIGHT = 102, 252, 75

# Sheet layout (drawing units). Top and bottom views: housing top-left corner, toe up.
TOP_X, TOP_Y = 170, 130
BOT_X, BOT_Y = 620, 130

# Side views: toe end of the housing and ground line; u is the distance from the toe in mm.
SIDE_X0, SIDE_X1 = 1060, 1060 + LENGTH * MM
LEFT_GROUND, RIGHT_GROUND = 330, 630

# Positions in mm from the toe (jacks approx., from photos) and heights above the ground.
JACK_U = {"amplifier": 106, "dc": 127, "instrument": 106}
JACK_H = 18
AXLE_U, AXLE_H = 157, 40
TREADLE_S = (-87, 150)      # treadle extent along its axis from the axle (heel, toe), mm
TREADLE_T = (3, 13)         # underside and top above the axle line, mm
HEEL_DOWN, TOE_DOWN = 8.5, -7.2   # treadle angles in degrees (approx.)
FOOT_U = (18, 234)          # rubber feet
# Housing side profile (u, h): toe nose, axle boss, heel; approx. from photos.
PROFILE = [(0, 6), (0, 19), (4, 21), (60, 28), (130, 34), (175, 34), (246, 22), (252, 18),
           (252, 6)]

PARTS = [
  ("1", "Treadle", "rocker plate", "chrome-edged; rocks on the axle, drives the rack gear"),
  ("2", "Rubber tread", "surface", "ribbed rubber, foot grip"),
  ("3", "Centre plate", "plate", "logo area (drawn as a plain box)"),
  ("4", "AMPLIFIER", "printed label", "marks the output side (left)"),
  ("5", "INSTRUMENT", "printed label", "marks the input side (right)"),
  ("6", "AMPLIFIER", "1/4 in jack", "output, left side: to GX-100 INPUT"),
  ("7", "INSTRUMENT", "1/4 in jack", "input, right side: from guitar; plug in = battery on"),
  ("8", "DC 9V", "DC jack", "9 V adaptor, centre negative; left side assumed (not conf.)"),
  ("9", "Housing", "die-cast base", "carries jacks, axle, circuit; profile approx."),
  ("10", "Axle", "pivot", "rocker pivot of the treadle; position approx."),
  ("11", "Toe switch", "click switch", "full toe down until click: wah on / off"),
  ("12", "Rack gear + pot", "potentiometer", "treadle angle sets the wah frequency (hidden)"),
  ("13", "Bottom cover", "plate", "opened by removing the 4 screws in the feet"),
  ("14", "Rubber feet (x4)", "foot + screw", "anti-slip; screws hold the bottom cover"),
  ("15", "9 V battery", "6F22 type", "inside, under the bottom cover (no door)"),
]

JACKS = [
  ("AMPLIFIER", "1/4 in phone, output", "AMPLIFIER -> GX-100 INPUT (1 MOhm)", "none"),
  ("INSTRUMENT", "1/4 in phone, input", "guitar cable", "plug in switches battery on"),
  ("DC 9V", "barrel, centre negative", "9 V adaptor (Vox: KA181/KA189)", "540 uA (retailers)"),
]

SPECS = [
  "102 x 252 x 75 mm (W x D x H), 1.673 kg: Vox V847 page;",
  "retailers: H with feet, toe down; weight with battery.",
  "Some shops: 102 x 253 x 80 mm, 1.3 kg (older data).",
  "Buffered input (Vox), not true bypass. DC plug size not conf.",
]

RIG_NOTES = [
  "Guitar output -> INSTRUMENT (7, right side).",
  "AMPLIFIER (6, left side) -> BOSS GX-100 INPUT (wah before every GX-100 block).",
  "Power: 9 V adaptor, centre negative, into DC 9V (8), or a 9 V battery (15).",
  "Unplug INSTRUMENT when not playing: the plug switches the battery on.",
  "Avoid the GX-100 internal wah at the same time: no WAH block in memories",
  "meant for this pedal; EXP1 to FOOT VOL or OFF (see knowledge/gear.md).",
]

DESCRIPTION = (
  "Vox V847-A wah pedal, in the rig between the guitar and the BOSS GX-100 INPUT. "
  "Views: top view (toe up) with treadle, ribbed rubber tread, centre plate with logo area and "
  "the printed AMPLIFIER (left) and INSTRUMENT (right) markings; left side view (AMPLIFIER "
  "side) with AMPLIFIER jack, DC 9V jack, axle, heel-down and toe-down treadle positions and "
  "travel; right side view (INSTRUMENT side) with INSTRUMENT jack; bottom view with bottom "
  "cover, 4 rubber feet with screws and the 9 V battery inside (no separate door); signal and "
  "bypass block diagram. Parts: 1 treadle, 2 rubber tread, 3 centre plate, 4 AMPLIFIER label, "
  "5 INSTRUMENT label, 6 AMPLIFIER output jack (left), 7 INSTRUMENT input jack (right, plug "
  "switches the battery on), 8 DC 9V jack (centre negative; left side assumed, not confirmed), "
  "9 housing, 10 axle, 11 toe switch, 12 rack gear and pot, 13 bottom cover, 14 rubber feet, "
  "15 9 V battery. Size 102 x 252 x 75 mm, 1.673 kg (Vox). Buffered bypass, not true bypass. "
  "Current draw 540 uA at 9 V (retailer spec), battery life approx. 100 h (Vox).")


# Drawing helpers -----------------------------------------------------------------------------

def _plan(x0, y0, mirror):
  """Return a mm-to-drawing mapper for a plan view (toe up); mirror for the bottom view."""
  def at(lat, u):
    return x0 + MM * ((WIDTH - lat) if mirror else lat), y0 + MM * u
  return at


def _jacks_plan(at, view):
  """Return the jack nuts sticking out of the housing sides in a plan view."""
  out = []
  for pid, name, lat0, lat1, half in (("wah-amplifier", "AMPLIFIER", -4, 0, 7),
                                      ("wah-dc-in", "DC 9V", -3, 0, 4),
                                      ("wah-instrument", "INSTRUMENT", WIDTH, WIDTH + 4, 7)):
    u = JACK_U[pid.split("-")[1]]
    (xa, ya), (xb, yb) = at(lat0, u - half), at(lat1, u + half)
    body = rect(min(xa, xb), ya, abs(xb - xa), yb - ya, W_OUT, "#fff")
    out.append(kit.part(f"{pid}-{view}", name, "jack", body, f"{name} jack ({view} view)"))
  return "".join(out)


# Views ---------------------------------------------------------------------------------------

def _top_view():
  """Return the top view, toe up (1:2), with its callouts and dimensions."""
  at = _plan(TOP_X, TOP_Y, False)
  out = [kit.view_label(TOP_X + WIDTH, 92, "TOP VIEW, TOE UP", "1:2")]
  x0, y0 = at(0, 0)
  out.append(kit.part("wah-housing", "Housing", "housing",
                      rect(x0, y0, WIDTH * MM, LENGTH * MM, W_OUT, rx=20),
                      "die-cast base, 102 x 252 mm"))
  out.append(_jacks_plan(at, "top"))
  tx, ty = at(7, 3)
  ix, iy = at(11, 9)
  treadle = (rect(tx, ty, 88 * MM, 232 * MM, W_OUT, "#fff", rx=8) +
             rect(ix, iy, 80 * MM, 214 * MM, W_DET, rx=4))
  out.append(kit.part("wah-treadle", "Treadle", "pedal", treadle,
                      "chrome-edged rocker plate, moves the rack gear"))
  ribs = []
  for i in range(20):
    lat = 14 + i * 4
    x, top = at(lat, 12)
    _, bottom = at(lat, 220)
    if 24 <= lat <= 78:
      _, p_top = at(lat, 58)
      _, p_bottom = at(lat, 172)
      ribs += [line(x, top, x, p_top, W_THIN), line(x, p_bottom, x, bottom, W_THIN)]
    else:
      ribs.append(line(x, top, x, bottom, W_THIN))
  out.append(kit.part("wah-tread", "Rubber tread", "pedal", "".join(ribs),
                      "ribbed rubber foot surface"))
  px, py = at(24, 60)
  qx, qy = at(26, 62)
  lx, ly = at(35, 78)
  plate = (rect(px, py, 54 * MM, 110 * MM, W_DET, "#fff") +
           rect(qx, qy, 50 * MM, 106 * MM, W_THIN) +
           rect(lx, ly, 32 * MM, 74 * MM, W_THIN, dash=HIDDEN) +
           text(TOP_X + WIDTH, ly + 37 * MM + 4, "logo", 10, "middle", color=GREY))
  out.append(kit.part("wah-logo-plate", "Centre plate", "plate", plate,
                      "plate with the VOX logo (drawn as a plain box)"))
  ax, ay = at(30.5, 115)
  bx, by = at(71.5, 115)
  out.append(kit.part("wah-label-amplifier", "AMPLIFIER", "label",
                      text(ax, ay, "AMPLIFIER", 9, "middle", rotate=90),
                      "printed output marking, left side of the plate"))
  out.append(kit.part("wah-label-instrument", "INSTRUMENT", "label",
                      text(bx, by, "INSTRUMENT", 9, "middle", rotate=90),
                      "printed input marking, right side of the plate"))
  cx = TOP_X + WIDTH
  out.append(kit.centre_line(cx, TOP_Y - 14, cx, TOP_Y + LENGTH * MM + 14))
  out.append(text(cx, TOP_Y - 18, "TOE", 10, "middle", 700))
  out.append(text(cx, TOP_Y + LENGTH * MM + 26, "HEEL (player side)", 10, "middle", 700))
  out.append(kit.dim(TOP_X, TOP_Y + LENGTH * MM, TOP_X + WIDTH * MM, TOP_Y + LENGTH * MM, "102", -52))
  out.append(kit.dim(TOP_X, TOP_Y + LENGTH * MM, TOP_X, TOP_Y, "252", 56))
  # Callouts: left column, then right column.
  _, amp_y = at(0, JACK_U["amplifier"])
  _, dc_y = at(0, JACK_U["dc"])
  _, inst_y = at(0, JACK_U["instrument"])
  out += [kit.callout(1, *at(9, 40), 72, 190),
          kit.callout(6, TOP_X - 8, amp_y, 72, 330),
          kit.callout(8, TOP_X - 6, dc_y, 72, 380),
          kit.callout(4, ax - 4, ay + 20, 72, 430),
          kit.callout(9, *at(2, 240), 72, 600),
          kit.callout(2, *at(84, 40), 430, 190),
          kit.callout(3, *at(76, 64), 430, 240),
          kit.callout(7, TOP_X + WIDTH * MM + 8, inst_y, 430, 330),
          kit.callout(5, bx + 4, by + 30, 430, 400)]
  return "".join(out)


def _bottom_view():
  """Return the bottom view, toe up and mirrored (1:2), with its callouts."""
  at = _plan(BOT_X, BOT_Y, True)
  out = [kit.view_label(BOT_X + WIDTH, 92, "BOTTOM VIEW, TOE UP", "1:2")]
  x0, y0 = at(WIDTH, 0)
  ix, iy = at(WIDTH - 4, 4)
  out.append(kit.part("wah-bottom-cover", "Bottom cover", "cover",
                      rect(x0, y0, WIDTH * MM, LENGTH * MM, W_OUT, rx=20) +
                      rect(ix, iy, (WIDTH - 8) * MM, (LENGTH - 8) * MM, W_DET, rx=14),
                      "base plate, held by the 4 screws through the rubber feet"))
  out.append(_jacks_plan(at, "bottom"))
  feet = []
  for u in FOOT_U:
    for lat in (16, WIDTH - 16):
      fx, fy = at(lat, u)
      feet += [circle(fx, fy, 9 * MM, W_DET, "url(#mesh)"), circle(fx, fy, 3 * MM, W_DET, "#fff"),
               line(fx - 4, fy, fx + 4, fy, weight=W_DET), line(fx, fy - 4, fx, fy + 4, weight=W_DET)]
  out.append(kit.part("wah-feet", "Rubber feet and screws (x4)", "foot", "".join(feet),
                      "feet hold the bottom cover; remove the 4 screws to reach the battery"))
  bx, by = at(WIDTH / 2 + 13, 150)
  battery = (rect(bx, by, 26 * MM, 48 * MM, W_DET, dash=HIDDEN) +
             text(bx + 26, by + 44, "9 V", 10, "middle", color=GREY) +
             text(bx + 26, by + 58, "approx.", 9, "middle", color=GREY))
  out.append(kit.part("wah-battery", "9 V battery (inside)", "battery", battery,
                      "6F22 / 6LF22 / 6FR61, under the bottom cover; position approx."))
  cx = BOT_X + WIDTH
  out.append(kit.centre_line(cx, BOT_Y - 14, cx, BOT_Y + LENGTH * MM + 14))
  out.append(text(cx, BOT_Y - 18, "TOE", 10, "middle", 700))
  out.append(text(cx, BOT_Y + LENGTH * MM + 28, "HEEL", 10, "middle", 700))
  out.append(text(BOT_X - 10, BOT_Y + 130, "INSTRUMENT side", 9.5, "middle", rotate=-90))
  out.append(text(BOT_X + WIDTH * MM + 12, BOT_Y + 130, "AMPLIFIER side", 9.5, "middle", rotate=90))
  out.append(text(cx, BOT_Y + LENGTH * MM + 46, "seen from below: sides are mirrored", 9.5, "middle"))
  out.append(text(cx, BOT_Y + LENGTH * MM + 60, "no battery door: 4 feet screws (manual)", 9.5, "middle"))
  fx, fy = at(WIDTH - 16, FOOT_U[0])
  gx, gy = at(16, FOOT_U[1])
  out += [kit.callout(13, *at(WIDTH - 22, 150), 540, 470),
          kit.callout(14, fx - 18, fy, 540, 240),
          kit.callout(7, BOT_X - 8, at(0, JACK_U["instrument"])[1], 540, 400),
          kit.callout(15, bx + 52, by + 30, 880, 420),
          kit.callout(6, BOT_X + WIDTH * MM + 8, at(0, JACK_U["amplifier"])[1], 880, 300),
          kit.callout(8, BOT_X + WIDTH * MM + 6, at(0, JACK_U["dc"])[1], 880, 350),
          kit.callout(14, gx + 18, gy, 880, 560)]
  return "".join(out)


def _side_mapper(ground, toe_left):
  """Return a mapper from (u from the toe, h above the ground) in mm to a side view point."""
  def at(u, h):
    x = SIDE_X0 + MM * (u if toe_left else LENGTH - u)
    return x, ground - MM * h
  return at


def _treadle_points(at, angle):
  """Return the treadle outline, the rubber line (top minus 4 mm) and the treadle point mapper.

  :param angle: treadle angle in degrees, toe up positive.
  :returns: (outline points, rubber line ends, mapper from (along, across the treadle) in mm).
  """
  a = radians(angle)

  def pt(s, t):
    return at(AXLE_U - (s * cos(a) - t * sin(a)), AXLE_H + s * sin(a) + t * cos(a))
  (s0, s1), (t0, t1) = TREADLE_S, TREADLE_T
  outline = [pt(s0, t0), pt(s1, t0), pt(s1, t1), pt(s0, t1)]
  return outline, (pt(s0 + 4, t1 - 4), pt(s1 - 4, t1 - 4)), pt


def _arc_point(r_units, angle):
  """Return the point (u, h) of the travel arc of radius ``r_units`` (drawing units) at ``angle``."""
  a = radians(angle)
  r = r_units / MM
  return AXLE_U - r * cos(a), AXLE_H + r * sin(a) + TREADLE_T[1] / 2


def _side_view(side):
  """Return a side view with its internals (hidden lines), jacks, dimensions and callouts.

  :param side: ``"left"`` (AMPLIFIER side, toe on the left) or ``"right"`` (INSTRUMENT side,
    toe on the right).
  """
  left = side == "left"
  ground = LEFT_GROUND if left else RIGHT_GROUND
  at = _side_mapper(ground, left)
  title = "LEFT SIDE VIEW (AMPLIFIER SIDE)" if left else "RIGHT SIDE VIEW (INSTRUMENT SIDE)"
  out = [kit.view_label((SIDE_X0 + SIDE_X1) / 2, ground - 2 * HEIGHT - 2 * 30 + 20, title, "1:2")]
  out.append(line(SIDE_X0 - 30, ground, SIDE_X1 + 30, ground, W_THIN))
  housing = polygon([at(u, h) for u, h in PROFILE], W_OUT, "#fff")
  feet = "".join(rect(min(at(u0, 4)[0], at(u0 + 20, 4)[0]), ground - 4 * MM, 20 * MM, 4 * MM,
                       W_DET, "url(#hatch)") for u0 in (FOOT_U[0] - 10, FOOT_U[1] - 10))
  out.append(kit.part(f"wah-housing-{side}", "Housing", "housing", housing,
                      "die-cast base; profile approx."))
  out.append(kit.part(f"wah-feet-{side}", "Rubber feet", "foot", feet, "4 mm approx."))
  # Treadle: toe down phantom, heel down solid with the side lug around the axle.
  toe_outline, _, _ = _treadle_points(at, TOE_DOWN)
  out.append(f'<g class="phantom">{polygon(toe_outline, W_THIN, dash=PHANTOM)}</g>')
  outline, rubber, pt = _treadle_points(at, HEEL_DOWN)
  ax, ay = at(AXLE_U, AXLE_H)
  lug = polygon([pt(-22, 3), pt(22, 3), at(AXLE_U - 10, AXLE_H - 7), at(AXLE_U + 10, AXLE_H - 7)],
              W_OUT, "#fff")
  out.append(kit.part(f"wah-treadle-{side}", "Treadle", "pedal",
                      polygon(outline, W_OUT, "#fff") + lug + line(*rubber[0], *rubber[1], W_DET),
                      "heel-down position (solid), side lug carries the axle"))
  out.append(kit.part(f"wah-axle-{side}", "Axle (pivot)", "axle",
                      circle(ax, ay, 3 * MM, W_DET, "#fff") +
                      line(ax - 20, ay, ax + 20, ay, W_THIN) + line(ax, ay - 20, ax, ay + 20, W_THIN),
                      "rocker pivot through the housing; position approx."))
  # Hidden internals: toe switch under the toe, rack gear and pot near the axle.
  sx, sy = at(28, 20)
  sw = (rect(min(sx, at(12, 6)[0]), sy, 16 * MM, 14 * MM, W_DET, dash=HIDDEN) +
        line(at(20, 20)[0], sy, at(20, 23)[0], at(20, 23)[1], W_DET, HIDDEN))
  out.append(kit.part(f"wah-toe-switch-{side}", "Toe switch", "switch", sw,
                      "click switch under the toe, toggles wah on/off; position approx."))
  rx, ry = at(196, 26)
  rack = (rect(min(rx, at(180, 10)[0]), ry, 16 * MM, 16 * MM, W_DET, dash=HIDDEN) +
          circle(*at(188, 30), 4 * MM, W_DET, dash=HIDDEN) +
          path(f"M{at(176, 42)[0]:.1f} {at(176, 42)[1]:.1f} Q {at(188, 30)[0]:.1f} "
               f"{at(188, 24)[1]:.1f} {at(200, 40)[0]:.1f} {at(200, 40)[1]:.1f}", dash=HIDDEN))
  out.append(kit.part(f"wah-rack-pot-{side}", "Rack gear and pot", "potentiometer", rack,
                      "rack on the treadle turns the pot pinion; position approx."))
  jacks = [("amplifier", "wah-amplifier", "AMPLIFIER"), ("dc", "wah-dc-in", "DC 9V")] if left \
    else [("instrument", "wah-instrument", "INSTRUMENT")]
  for key, pid, name in jacks:
    jx, jy = at(JACK_U[key], JACK_H)
    if key == "dc":
      body = (rect(jx - 5 * MM, jy - 5 * MM, 10 * MM, 10 * MM, W_DET, "#fff") +
              circle(jx, jy, 3 * MM, W_DET) + circle(jx, jy, 1, W_DET, INK))
    else:
      body = (circle(jx, jy, 7 * MM, W_DET, "#fff") + circle(jx, jy, 5 * MM, W_THIN) +
              circle(jx, jy, 3.2 * MM, W_DET, INK))
    out.append(kit.part(f"{pid}-{side}", name, "jack", body, f"{name} jack; position approx."))
  out.append(_dims_and_callouts(side, at, ground, pt))
  return "".join(out)


def _dims_and_callouts(side, at, ground, pt):
  """Return the dimensions, travel arc and callouts of a side view.

  :param at: side view mapper from :func:`_side_mapper`.
  :param pt: treadle point mapper from :func:`_treadle_points`.
  """
  out = []
  left = side == "left"
  toe_x = at(0, 0)[0]
  top_y = ground - HEIGHT * MM
  # Overall height at the toe end and the jack positions from the toe, below the ground line.
  out.append(line(toe_x, top_y, pt(TREADLE_S[1], TREADLE_T[1])[0], top_y, W_THIN))
  if left:
    out.append(kit.dim(toe_x, ground, toe_x, top_y, "75", 30))
  else:
    out.append(kit.dim(toe_x, top_y, toe_x, ground, "75", 30))
  jack_key = "amplifier" if left else "instrument"
  jx, jy = at(JACK_U[jack_key], JACK_H)
  out.append(kit.dim(*((toe_x, ground, jx, ground) if left else (jx, ground, toe_x, ground)),
                     f"{JACK_U[jack_key]} approx.", -24))
  out.append(kit.dim(*((jx, jy, jx, ground) if left else (jx, ground, jx, jy)),
                     "18", -14))
  if left:
    dx, _ = at(JACK_U["dc"], 0)
    out.append(kit.dim(toe_x, ground, dx, ground, "127 approx.", -48))
  # Travel arc at the toe, centred on the axle.
  ax, ay = at(AXLE_U, AXLE_H)
  r = 118 * MM
  p1, p2 = at(*_arc_point(r, TOE_DOWN)), at(*_arc_point(r, HEEL_DOWN))
  sweep = 1 if left else 0
  out.append(path(f"M{p1[0]:.1f} {p1[1]:.1f} A {r * MM:.1f} {r * MM:.1f} 0 0 {sweep} {p2[0]:.1f} {p2[1]:.1f}",
                  W_THIN, ends="arrows"))
  if left:
    lx, ly = toe_x - 4, ground + 72
    out.append(text(lx, ly, "travel approx. 16 deg: heel down +8.5, toe down -7.2 (estimate)",
                    9.5))
    out.append(text(lx, ly + 13, "solid: heel down (low freq.), phantom: toe down (high freq.); click = on/off",
                    9.5))
  # Callouts.
  if left:
    out += [kit.callout(1, *pt(60, 13), 1200, 162),
            kit.callout(10, ax + 10, ay - 10, 1380, 195),
            kit.callout(12, *at(188, 22), 1540, 205),
            kit.callout(9, *at(230, 12), 1600, 290),
            kit.callout(8, *at(JACK_U["dc"], JACK_H + 5), 1000, 230),
            kit.callout(6, *at(JACK_U["amplifier"] + 7, JACK_H), 1000, 270),
            kit.callout(11, *at(20, 14), 1000, 310),
            kit.callout(14, *at(FOOT_U[1], 2), 1610, 345)]
  else:
    out += [kit.callout(1, *pt(-40, 13), 1160, ground - 134),
            kit.callout(10, ax - 10, ay - 10, 1290, ground - 134),
            kit.callout(12, *at(188, 22), 1020, ground - 110),
            kit.callout(7, *at(JACK_U["instrument"], JACK_H + 7), 1260, ground - 50),
            kit.callout(11, *at(20, 14), 1615, ground - 50),
            kit.callout(9, *at(60, 18), 1615, ground - 110)]
  return "".join(out)


# Signal diagram ------------------------------------------------------------------------------

def _box(x, y, w, h, lines, dash=None):
  """Return a diagram block with centred text lines, the first one bold."""
  out = [rect(x, y, w, h, W_DET, "#fff", dash=dash)]
  top = y + h / 2 - (len(lines) - 1) * 6.5 + 4
  out += [text(x + w / 2, top + i * 13, s, 9.5, "middle", 700 if i == 0 else 400)
          for i, s in enumerate(lines)]
  return "".join(out)


def _signal_diagram():
  """Return the signal and bypass block diagram with the power supply."""
  x0, y0 = 40, 690
  out = [kit.view_label(450, y0 + 10, "SIGNAL / BYPASS")]
  mid = y0 + 90
  out.append(_box(x0, mid - 22, 74, 44, ["GUITAR", "output"]))
  out.append(line(x0 + 74, mid, x0 + 90, mid, weight=W_DET, ends="arrow"))
  out.append(_box(x0 + 90, mid - 22, 90, 44, ["INSTRUMENT", "jack (7)"]))
  out.append(line(x0 + 180, mid, x0 + 196, mid, weight=W_DET, ends="arrow"))
  out.append(_box(x0 + 196, mid - 22, 84, 44, ["BUFFER", "always on"]))
  # Toe switch drawn as a changeover contact.
  sx = x0 + 300
  out.append(line(x0 + 280, mid, sx, mid, weight=W_DET))
  out.append(circle(sx, mid, 3, W_DET, INK))
  out.append(line(sx, mid, sx + 34, mid - 34, W_OUT))
  out.append(circle(sx + 38, mid - 38, 3, W_DET, "#fff"))
  out.append(circle(sx + 38, mid + 38, 3, W_DET, "#fff"))
  out.append(text(sx - 38, mid + 46, "toe switch (11)", 9.5, "middle"))
  out.append(text(sx - 38, mid + 59, "click toggles", 9.5, "middle"))
  wx = sx + 60
  out.append(line(sx + 41, mid - 38, wx, mid - 38, weight=W_DET, ends="arrow"))
  out.append(_box(wx, mid - 64, 180, 52, ["WAH CIRCUIT (ON)", "inductor band-pass filter",
                                          "pot (12) set by rack gear"]))
  out.append(line(sx + 41, mid + 38, wx, mid + 38, weight=W_DET, ends="arrow"))
  out.append(_box(wx, mid + 18, 180, 40, ["BYPASS (OFF)", "buffered, not true bypass"]))
  jx = wx + 210
  out.append(line(wx + 180, mid - 38, jx - 14, mid - 38, weight=W_DET))
  out.append(line(wx + 180, mid + 38, jx - 14, mid + 38, weight=W_DET))
  out.append(line(jx - 14, mid - 38, jx - 14, mid + 38, weight=W_DET))
  out.append(line(jx - 14, mid, jx, mid, weight=W_DET, ends="arrow"))
  out.append(_box(jx, mid - 22, 90, 44, ["AMPLIFIER", "jack (6)"]))
  out.append(line(jx + 90, mid, jx + 106, mid, weight=W_DET, ends="arrow"))
  out.append(_box(jx + 106, mid - 22, 90, 44, ["GX-100", "INPUT"], dash=HIDDEN))
  # Power.
  py = mid + 116
  out.append(_box(x0 + 10, py - 20, 150, 40, ["9 V BATTERY (15)", "6F22 / 6LF22 / 6FR61"]))
  out.append(_box(x0 + 10, py + 30, 150, 40, ["DC 9V jack (8)", "centre negative"]))
  out.append(line(x0 + 160, py, x0 + 270, py, weight=W_DET))
  out.append(text(x0 + 212, py - 6, "connected only", 9, "middle"))
  out.append(text(x0 + 212, py + 14, "with plug in (7)", 9, "middle"))
  out.append(line(x0 + 160, py + 50, x0 + 270, py + 50, weight=W_DET))
  out.append(line(x0 + 270, py, x0 + 270, py + 50, weight=W_DET))
  out.append(line(x0 + 270, py + 25, x0 + 300, py + 25, weight=W_DET, ends="arrow"))
  out.append(text(x0 + 306, py + 22, "powers BUFFER and WAH CIRCUIT, 540 uA at 9 V (retailer spec)", 9.5))
  out.append(text(x0 + 306, py + 36, "(5.5 mA on one retailer page); battery life approx. 100 h (Vox)",
                  9.5))
  note, _ = kit.notes(x0 + 306, py - 34, "", [
    "Heel down = low frequencies, toe down = high (manual).",
    "Battery vs adaptor priority inside: not confirmed."], 9.5)
  out.append(note)
  return "".join(out)


# Tables and notes ----------------------------------------------------------------------------

def _tables():
  """Return the parts and jacks tables with the specifications below them."""
  x, y = 890, 690
  parts, h = kit.table(x, y, "PARTS", ("No.", "Name", "Type", "Function"), PARTS, (34, 126, 120, 480))
  jacks, jh = kit.table(x, y + h + 14, "JACKS", ("Jack", "Type", "Connection", "Power"), JACKS, (100, 170, 280, 210))
  specs, _ = kit.notes(890, y + h + 14 + jh + 22, "SPECIFICATIONS", SPECS)
  return parts + jacks + specs


def _rig_notes():
  """Return the notes on this rig."""
  notes, _ = kit.notes(40, 1000, "IN THIS RIG", RIG_NOTES, 10, 14)
  return notes


def draw():
  """Return the Vox V847-A sheet as an SVG document."""
  body = (_top_view() + _bottom_view() + _side_view("left") + _side_view("right") +
          _signal_diagram() + _tables() + _rig_notes())
  block = dict(name="VOX V847-A WAH", model="V847-A wah-wah pedal", sheet="4/4",
               scale="1:2 (approx.)", date="2026-12-06",
               sources="Vox manuals and V847 page, retailers, photos")
  return kit.sheet("Vox V847-A wah blueprint", DESCRIPTION, body, block)
