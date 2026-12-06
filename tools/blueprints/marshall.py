"""Blueprint of the Marshall MG100DFX combo: front, side and rear views, panel details, signal
flow, parts and jacks tables, rig notes.

Sources: sizes and part functions from the owner's manual, signal order from the MG-100DFX
schematic (2002), panel and rear layout measured on product photos (positions approx.),
retailer data (zZounds) where noted.
"""
from math import cos, radians, sin

from blueprints import kit
from blueprints.kit import INK, W_DET, W_OUT, W_THIN, circle, line, path, rect, text

FILE = "marshall-mg100dfx.svg"

# Cabinet (mm). Width, overall height and depth from the manual; split of the height approx.
CAB_W, CAB_H, CAB_D = 590, 526, 277
HANDLE_H, FEET_H = 25, 10
BODY_H = CAB_H - HANDLE_H - FEET_H
MM_PER_PX = CAB_W / 1024  # straight-on product photo, 1024 px wide

# Sheet layout (drawing units). Front, side and rear views at 1:8 (0.5 units per mm).
S8 = 0.5
FV_X, FV_TOP = 92, 80
SV_X = 470
RV_X = 700
BODY_TOP = FV_TOP + HANDLE_H * S8
BODY_BOT = BODY_TOP + BODY_H * S8
# Control panel detail (approx. 1:2: 1.15 drawing units per photo px).
CP_K, CP_X, CP_TOP = 1.15, 55, 455
# Rear panel detail (approx. 1:1.6: 2.5 drawing units per mm), cabinet x 221-478 mm.
RD_K, RD_X0, RD_MM0, RD_TOP, RD_H = 2.5, 60, 221, 655, 62

# Front panel controls, left to right: number (manual), id, printed label lines, kind,
# x on the photo (px), function. The photo panel spans x 62-968 px, y 35-143 px.
PANEL = [
  (1, "mg-input", ("INPUT",), "jack", 104, "guitar input, 1 MOhm"),
  (2, "mg-clean-gain", ("GAIN",), "knob", 147.5, "Clean channel gain, 0-10"),
  (3, "mg-clean-crunch", ("CLEAN/", "CRUNCH"), "switch", 174.5, "out = Clean, in = Crunch"),
  (4, "mg-clean-bass", ("BASS",), "knob", 199.5, "Clean bass, 0-10"),
  (5, "mg-clean-middle", ("MIDDLE",), "knob", 240.5, "Clean middle, 0-10"),
  (6, "mg-clean-treble", ("TREBLE",), "knob", 282, "Clean treble, 0-10"),
  (7, "mg-channel-select", ("CHANNEL", "SELECT"), "switch", 308,
   "out = Clean, in = Overdrive; off while the footswitch is plugged in"),
  (8, "mg-od-led", (), "led", 324, "red = Overdrive channel on"),
  (9, "mg-od-gain", ("GAIN",), "knob", 344, "Overdrive channel gain, 0-10"),
  (10, "mg-od-select", ("OD1/OD2", "SELECT"), "switch", 370, "out = OD1, in = OD2 (more gain)"),
  (11, "mg-od-bass", ("BASS",), "knob", 395, "Overdrive bass, 0-10"),
  (12, "mg-od-middle", ("MIDDLE",), "knob", 436, "Overdrive middle, 0-10"),
  (13, "mg-od-treble", ("TREBLE",), "knob", 477.5, "Overdrive treble, 0-10"),
  (14, "mg-od-contour", ("CONTOUR",), "knob", 518, "mids: 0 traditional, 10 scooped"),
  (15, "mg-od-volume", ("VOLUME",), "knob", 559.5, "Overdrive channel level, 0-10"),
  (16, "mg-dfx-preset", ("PRESET/", "ADJUST"), "knob", 609,
   "4 segments CHR/DLY, DLY, CHR, FLG; sweeps a parameter in each"),
  (17, "mg-dfx-level", ("FX LEVEL",), "knob", 651, "DFX wet level, 0-10; acts after the loop"),
  (18, "mg-reverb", ("REVERB", "LEVEL"), "knob", 692.5, "reverb wet level, 0-10, after the loop; not footswitchable"),
  (19, "mg-loop-mix", ("EFFECTS", "LOOP MIX"), "knob", 734, "parallel loop blend: CCW dry, CW all RETURN"),
  (20, "mg-master", ("MASTER", "VOLUME"), "knob", 775.5, "power amp level, 0-10; after the line-out tap"),
  (21, "mg-fdd", ("FDD",), "switch", 806, "in = Frequency Dependent Damping on (power amp)"),
  (22, "mg-cd-in", ("CD IN",), "jack", 832, "player headphone output, stereo summed to mono, 5.6 kOhm"),
  (23, "mg-line-out", ("EMULATED", "LINE OUT &", "HEADPHONES"), "jack", 869.5,
   "speaker-emulated out, +4 dBV; pre-MASTER"),
  (24, "mg-power", ("POWER",), "switch", 923, "mains on/off, LED left of it"),
]
POWER_LED_PX = 900.5
USED = {17, 18, 19, 20, 27, 29}  # set or used in this rig

# Rear panel (x in mm from the cabinet's left edge seen from the back, y in mm from the chassis
# panel top; positions from photos, approx.).
CHASSIS_X, CHASSIS_W, CHASSIS_TOP, CHASSIS_H = 26, 527, 15, 80
REAR_JACKS = [
  (27, "mg-fx-return", "FX RETURN", 381, "from the effects unit output; GX-100 here"),
  (28, "mg-fx-send", "FX SEND", 405, "to the effects unit input"),
  (30, "mg-footswitch", "FOOTSWITCH", 450, "PEDL-90004 2-button (reported): CHANNEL, DFX on/off"),
]
FAN_X, SPK_X, FXLEVEL_X, JACK_Y = 252, 312, 428, 34

PARTS = [
  ("1", "INPUT", "jack", "guitar input, 1 MOhm"),
  ("2", "GAIN (Clean)", "knob", "clean to bluesy; Crunch: '70s to JCM800 roar"),
  ("3", "CLEAN/CRUNCH", "push sw.", "out Clean, in Crunch"),
  ("4-6", "BASS, MIDDLE, TREBLE", "knobs", "Clean channel EQ, 0-10"),
  ("7", "CHANNEL SELECT", "push sw.", "out Clean, in Overdrive; off with footsw."),
  ("8", "(channel LED)", "LED", "red = Overdrive channel active"),
  ("9", "GAIN (Overdrive)", "knob", "low classic rock, high hard rock, 0-10"),
  ("10", "OD1/OD2 SELECT", "push sw.", "out OD1, in OD2 (more gain)"),
  ("11-13", "BASS, MIDDLE, TREBLE", "knobs", "Overdrive channel EQ, 0-10"),
  ("14", "CONTOUR", "knob", "0 traditional, mid heavier, 10 scooped"),
  ("15", "VOLUME", "knob", "Overdrive level (Clean has none)"),
  ("16", "PRESET/ADJUST", "knob", "CHR/DLY, DLY (time); CHR, FLG (speed)"),
  ("17", "FX LEVEL", "knob", "DFX wet level, 0-10, after loop"),
  ("18", "REVERB LEVEL", "knob", "reverb wet level, 0-10, after loop"),
  ("19", "EFFECTS LOOP MIX", "knob", "CCW dry only, CW RETURN only"),
  ("20", "MASTER VOLUME", "knob", "power amp level, after line-out tap"),
  ("21", "FDD", "push sw.", "in = valve-like damping (power amp)"),
  ("22", "CD IN", "jack", "play-along, L+R summed, 5.6 kOhm"),
  ("23", "EMULATED LINE OUT & HEADPHONES", "jack", "speaker-emulated, +4 dBV, pre-MASTER"),
  ("24", "POWER", "rocker+LED", "mains on/off, red LED"),
  ("25", "Mains Input", "IEC inlet", "voltage per region, printed below it"),
  ("26", "LOUDSPEAKER INTERNAL (4 ohm)", "jack (red)", "internal speaker; min total imp. 4 ohm"),
  ("27", "FX RETURN", "jack", "loop return; GX-100 OUTPUT L/MONO"),
  ("28", "FX SEND", "jack", "loop send (unused here)"),
  ("29", "FX LEVEL", "push sw.", "out +4dBV rack, in -10dBV pedals"),
  ("30", "FOOTSWITCH", "jack", "left CHANNEL, right DFX (PEDL-90004*)"),
  ("31", "(cooling fan)", "fan", "grille with 4 rubber mounts"),
  ("32", "(transformer cover)", "cover", "transformer inferred, not confirmed"),
  ("33", "(handle)", "strap", "on top, approx. 215 mm"),
  ("34", "(corner protectors)", "corner", "8 corners, black, screwed"),
  ("35", "(grille cloth)", "cloth", "black, over the speaker baffle"),
  ("36", "(logo)", "badge", "Marshall script, not drawn"),
  ("37", "(feet)", "foot", "4 feet, approx. 10 mm"),
  ("38", "(front panel)", "plate", "gold, controls 1-24"),
  ("39", "(back cover)", "panel", "closed back, screwed"),
  ("40", "(rear chassis panel)", "plate", "rear jacks, fan, labels"),
  ("41", "(loudspeaker)", "12in", "Celestion, reported G12-100MG 4 ohm"),
]

JACKS = [
  ("INPUT (1)", '1/4" jack', "1 MOhm", "guitar level"),
  ("CD IN (22)", '1/4" TRS', "5.6 kOhm per side", "L+R summed to mono"),
  ("EMUL. LINE OUT (23)", '1/4" TRS', "+4 dBV, 470 ohm", "mono on L and R"),
  ("FX SEND (28)", '1/4" jack', "+4 / -10 dBV (29)", "parallel loop send"),
  ("FX RETURN (27)", '1/4" jack', "+4 / -10 dBV (29)", "parallel loop return"),
  ("FOOTSWITCH (30)", '1/4" TRS *', "-", "PEDL-90004 2-button"),
  ("LOUDSPEAKER (26)", '1/4" jack', "100 W RMS, 4 ohm", "internal speaker"),
  ("Mains Input (25)", "IEC C14", "120 V 60 Hz 175 W", "US unit (photo)"),
]


NOTES = [
  "1. Manual: 590 W x 526 H x 277 D mm, 22.4 kg. zZounds:",
  "   590 x 556 x 275 mm, 23.6 kg (sources disagree). The",
  "   manual's 590 x 253 x 270 mm, 12.8 kg is the MG100HDFX head.",
  "2. Handle, corners, feet, body/handle split: photos, approx.",
  "3. Closed back: screwed cover under the recessed chassis.",
  "4. Mains rating printed under the inlet: 120V ~ 60Hz",
  "   175 Watts (US unit). Fuse (schematic): T3.15AL 100/117 V,",
  "   T1.6AL 230 V. Rear label: Made in Korea.",
  "5. Speaker: 12in Celestion (manual), G12-100MG reported.",
  "6. CD IN, line out: TRS (schematic). * Footswitch PEDL-90004",
  "   and its TRS plug: retailer listings, not confirmed.",
  "7. Signal order: MG-100DFX schematic dated 31 May 2002.",
]

RIG_NOTES = [
  "BOSS GX-100 OUTPUT L/MONO -> FX RETURN (27); INPUT (1) stays empty.",
  "FX LEVEL switch (29) pressed in: -10dBV (GX-100 OUTPUT SETTING -10 dBu).",
  "EFFECTS LOOP MIX (19) fully clockwise: RETURN only, no dry (manual).",
  "Preamp controls 2-15 are bypassed: they sit before the loop.",
  "Per the schematic, DFX (16, 17), REVERB (18), MASTER (20) and FDD (21)",
  "act on the RETURN signal: FX LEVEL (17) and REVERB LEVEL (18) at 0;",
  "set volume with MASTER VOLUME (20) and the GX-100 OUTPUT LEVEL.",
  "Marked in the details: heavy knob outlines and heavy dashed rings.",
]



# Drawing helpers -----------------------------------------------------------------------------

def _polyline(points, weight=W_DET, dash=None, arrow=True):
  """Return a polyline through ``points``, arrowed at the end unless ``arrow`` is false."""
  d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(points))
  return path(d, weight, dash=dash, ends="arrow" if arrow else None)


def _used(cx, cy, r):
  """Return the heavy dashed ring that marks a part used or set in this rig."""
  return circle(cx, cy, r, 2.6, dash="5 3")


def _polar(cx, cy, r, deg):
  """Return the point at radius ``r`` and ``deg`` degrees clockwise from 12 o'clock."""
  return cx + r * sin(radians(deg)), cy - r * cos(radians(deg))


def _jack(cx, cy, r, weight=W_OUT):
  """Return a jack socket: nut ring and dark hole."""
  return circle(cx, cy, r, weight) + circle(cx, cy, r * 0.45, W_DET, fill=INK)


def _handle(x0):
  """Return the handle seen from the front or back: end caps and strap, centred on the cabinet."""
  w, cap = 215 * S8, 41 * S8
  x = x0 + (CAB_W * S8 - w) / 2
  body = (rect(x, FV_TOP, cap, HANDLE_H * S8, W_DET, rx=2) +
          rect(x + w - cap, FV_TOP, cap, HANDLE_H * S8, W_DET, rx=2) +
          rect(x + cap, FV_TOP + 4, w - 2 * cap, HANDLE_H * S8 - 7, W_DET))
  return kit.part(f"mg-handle-{'front' if x0 == FV_X else 'rear'}", "handle", "handle", body,
                  "carry handle on top, approx. 215 mm")


def _corners(x0, w):
  """Return the corner protectors (approx. 30 mm) and feet of a cabinet face at 1:8."""
  c = 30 * S8
  out = []
  for cx, sx in ((x0, 1), (x0 + w, -1)):
    for cy, sy in ((BODY_TOP, 1), (BODY_BOT, -1)):
      x, y = (cx if sx > 0 else cx - c), (cy if sy > 0 else cy - c)
      out.append(rect(x, y, c, c, W_DET, rx=3) + circle(cx + sx * c * 0.55, cy + sy * c * 0.55, 1.2, W_THIN, INK))
  corners = kit.part(f"mg-corners-{x0}", "corner protectors", "hardware", "".join(out), "black corners, screwed")
  feet = "".join(rect(x0 + fx * S8, BODY_BOT, 20 * S8, FEET_H * S8, W_DET, rx=1)
                 for fx in (40, w / S8 - 60))
  return corners + kit.part(f"mg-feet-{x0}", "feet", "foot", feet, "4 feet, approx. 10 mm")


# Views ---------------------------------------------------------------------------------------

def _front_view():
  """Return the front view (1:8): handle, cabinet, panel outline, grille and logo."""
  w = CAB_W * S8
  px = lambda p: FV_X + p * MM_PER_PX * S8  # photo x (px) to drawing x
  py = lambda p: BODY_TOP + (p - 8) * MM_PER_PX * S8  # photo y (px), body top at 8 px
  out = [kit.view_label(FV_X + w / 2, 58, "FRONT VIEW", "1:8"), _handle(FV_X)]
  out.append(kit.part("mg-cabinet", "cabinet", "cabinet", rect(FV_X, BODY_TOP, w, BODY_H * S8, W_OUT, rx=4),
                      "tolex-covered wooden cabinet"))
  out.append(_corners(FV_X, w))
  panel = [rect(px(62), py(35), px(968) - px(62), py(143) - py(35), W_DET)]
  for _, _, _, kind, x, _ in PANEL:
    size = {"knob": 4.5, "jack": 3, "switch": 1.8, "led": 1}[kind]
    y = py(90) if kind in ("knob", "jack") else py(106)
    if kind == "switch" and x > 900:
      panel.append(rect(px(x) - 4, py(75), 8, 13, W_DET))
    elif kind == "switch":
      panel.append(rect(px(x) - size, y - size, 2 * size, 2 * size, W_THIN))
    else:
      panel.append(circle(px(x), y, size, W_THIN))
  panel.append(rect(px(802), py(52), px(895) - px(802), py(71) - py(52), W_THIN, dash="3 2"))
  out.append(kit.part("mg-front-panel", "front panel", "panel", "".join(panel), "gold control panel, items 1-24"))
  grille = (rect(px(55), py(145), px(970) - px(55), py(812) - py(145), W_DET, rx=2, fill="url(#mesh)") +
            kit.centre_line(FV_X + w / 2, py(150), FV_X + w / 2, py(805)))
  out.append(kit.part("mg-grille", "grille cloth", "grille", grille, "black cloth over the speaker"))
  logo = rect(px(318), py(160), px(708) - px(318), py(265) - py(160), W_DET, dash="5 3")
  logo += text(FV_X + w / 2, py(218), "logo", 10, "middle", color=kit.GREY)
  out.append(kit.part("mg-logo", "Marshall logo", "badge", logo, "script logo, not drawn"))
  out.append(kit.dim(FV_X, BODY_BOT + FEET_H * S8, FV_X + w, BODY_BOT + FEET_H * S8, "590", -22))
  out.append(kit.dim(FV_X, BODY_BOT + FEET_H * S8, FV_X, FV_TOP, "526 overall", 18))
  out.append(kit.dim(FV_X, BODY_BOT, FV_X, BODY_TOP, "approx. 491 body", 42))
  right = FV_X + w
  out += [kit.callout(33, px(640), FV_TOP + 6, right + 26, FV_TOP + 4),
          kit.callout(38, px(940), py(110), right + 26, py(110)),
          kit.callout(34, right - 6, BODY_BOT - 6, right + 26, BODY_BOT - 48),
          kit.callout(36, px(700), py(200), right + 26, py(200)),
          kit.callout(35, px(900), py(500), right + 26, py(500)),
          kit.callout(37, right - 25, BODY_BOT + 3, right + 26, BODY_BOT - 12)]
  return "".join(out)


def _side_view():
  """Return the right side view (1:8) with the hidden chassis and loudspeaker."""
  d = CAB_D * S8
  out = [kit.view_label(SV_X + d / 2, 58, "SIDE VIEW (right)", "1:8")]
  body = rect(SV_X, BODY_TOP, d, BODY_H * S8, W_OUT, rx=4)
  baffle = 18 * S8  # grille baffle behind the front edge (approx.)
  body += line(SV_X + baffle, BODY_TOP + 66 * S8, SV_X + baffle, BODY_BOT - 6, W_THIN, "6 3")
  body += line(SV_X, BODY_TOP + 83 * S8, SV_X + baffle, BODY_TOP + 83 * S8, W_THIN, "6 3")
  out.append(kit.part("mg-side", "cabinet side", "cabinet", body, "closed-back cabinet, side panel"))
  handle = rect(SV_X + d / 2 - 15 * S8, FV_TOP, 30 * S8, HANDLE_H * S8, W_DET, rx=3)
  out.append(kit.part("mg-handle-side", "handle", "handle", handle, "end cap seen from the side, approx."))
  c = 30 * S8
  corners = "".join(rect(x, y, c, c, W_DET, rx=3) for x in (SV_X, SV_X + d - c) for y in (BODY_TOP, BODY_BOT - c))
  corners += "".join(rect(x, BODY_BOT, 20 * S8, FEET_H * S8, W_DET, rx=1) for x in (SV_X + 8, SV_X + d - 18))
  out.append(kit.part("mg-corners-side", "corner protectors and feet", "hardware", corners))
  # Hidden: chassis behind the recessed rear panel, loudspeaker on the baffle (approx.).
  chassis = rect(SV_X + d - 12 - 150 * S8, BODY_TOP + CHASSIS_TOP * S8, 150 * S8, CHASSIS_H * S8, W_THIN, dash="6 3")
  out.append(kit.part("mg-chassis-hidden", "amplifier chassis", "chassis", chassis,
                      "hidden, depth approx.; rear panel recessed"))
  cy = BODY_TOP + 300 * S8
  spk = _polyline([(SV_X + baffle, cy - 150 * S8), (SV_X + baffle + 120 * S8, cy - 45 * S8),
               (SV_X + baffle + 120 * S8, cy + 45 * S8), (SV_X + baffle, cy + 150 * S8)], W_THIN, "6 3", False)
  spk += rect(SV_X + baffle + 120 * S8, cy - 30 * S8, 45 * S8, 60 * S8, W_THIN, dash="6 3")
  out.append(kit.part("mg-speaker", "loudspeaker", "speaker", spk,
                      "12in Celestion, reported G12-100MG 4 ohm (not confirmed), hidden"))
  back = line(SV_X + d - 4, BODY_TOP + 105 * S8, SV_X + d - 4, BODY_BOT - 8, W_THIN, "6 3")
  out.append(kit.part("mg-back-cover-side", "back cover", "panel", back, "closed back, screwed"))
  out.append(text(SV_X + 4, BODY_BOT + 22, "FRONT", 9))
  out.append(text(SV_X + d - 4, BODY_BOT + 22, "REAR", 9, "end"))
  out.append(kit.dim(SV_X, BODY_BOT + FEET_H * S8, SV_X + d, BODY_BOT + FEET_H * S8, "277", -30))
  out.append(text(SV_X + d / 2, BODY_TOP + 230, "closed back", 9, "middle", color=kit.GREY))
  out += [kit.callout(41, SV_X + baffle + 100 * S8, cy, SV_X + d / 2 + 40, cy + 70),
          kit.callout(39, SV_X + d - 4, BODY_TOP + 380 * S8, SV_X + d + 24, BODY_TOP + 380 * S8)]
  return "".join(out)


def _rear_view():
  """Return the rear view (1:8): chassis panel, transformer cover, inlet, back cover."""
  w = CAB_W * S8
  rx = lambda mm: RV_X + mm * S8
  ry = lambda mm: BODY_TOP + mm * S8
  out = [kit.view_label(RV_X + w / 2, 58, "REAR VIEW", "1:8"), _handle(RV_X)]
  out.append(kit.part("mg-cabinet-rear", "cabinet rear", "cabinet", rect(RV_X, BODY_TOP, w, BODY_H * S8, W_OUT, rx=4)))
  out.append(_corners(RV_X, w))
  chassis = rect(rx(CHASSIS_X), ry(CHASSIS_TOP), CHASSIS_W * S8, CHASSIS_H * S8, W_DET)
  chassis += line(rx(CHASSIS_X), ry(100), rx(CHASSIS_X + CHASSIS_W), ry(100), W_THIN)
  out.append(kit.part("mg-chassis", "rear chassis panel", "panel", chassis, "recessed metal panel"))
  out.append(kit.part("mg-transformer", "transformer cover", "cover",
                      rect(rx(68), ry(22), 69 * S8, 58 * S8, W_DET, rx=3), "black box, transformer inferred"))
  out.append(kit.part("mg-mains", "Mains Input", "inlet",
                      rect(rx(166), ry(60), 44 * S8, 18 * S8, W_DET, rx=2) +
                      rect(rx(178), ry(63), 20 * S8, 12 * S8, W_THIN),
                      "IEC inlet; voltage printed below"))
  out.append(rect(rx(162), ry(22), 48 * S8, 12 * S8, W_THIN, dash="3 2"))
  fan = (rect(rx(FAN_X - 25), ry(CHASSIS_TOP + JACK_Y - 25), 50 * S8, 50 * S8, W_THIN) +
         circle(rx(FAN_X), ry(CHASSIS_TOP + JACK_Y), 20 * S8, W_THIN))
  out.append(kit.part("mg-fan-rear", "cooling fan", "fan", fan))
  small = _jack(rx(SPK_X), ry(CHASSIS_TOP + JACK_Y), 4, W_DET) + "".join(
    _jack(rx(x), ry(CHASSIS_TOP + JACK_Y), 3.5, W_DET) for _, _, _, x, _ in REAR_JACKS)
  small += rect(rx(FXLEVEL_X) - 2, ry(CHASSIS_TOP + JACK_Y + 4) - 2, 4, 5, W_THIN)
  out.append(kit.part("mg-rear-jacks", "rear jacks", "jack", small, "see the rear panel detail"))
  cover = rect(rx(30), ry(105), 530 * S8, (BODY_H - 120) * S8, W_DET)
  cover += "".join(circle(rx(x), ry(y), 1.3, W_THIN, INK) for x in (45, 300, 545) for y in (115, 470))
  out.append(kit.part("mg-back-cover", "back cover", "panel", cover, "closed back: screwed panel"))
  out.append(kit.dim(RV_X, BODY_BOT + FEET_H * S8, RV_X + w, BODY_BOT + FEET_H * S8, "590", -22))
  out.append(text(RV_X + w / 2, ry(300), "closed back cover", 9, "middle", color=kit.GREY))
  base = ry(170)
  out += [kit.callout(32, rx(100), ry(70), rx(70), base),
          kit.callout(25, rx(188), ry(72), rx(140), base),
          kit.callout(40, rx(250), ry(88), rx(210), base),
          kit.callout(39, rx(330), ry(250), rx(280), ry(250))]
  out.append(text(rx(400), ry(150), "see REAR PANEL DETAIL", 9, "middle", color=kit.GREY))
  out.append(line(rx(400), ry(140), rx(400), ry(98), W_THIN, "3 2"))
  return "".join(out)


# Details and signal flow ---------------------------------------------------------------------

def _cx(p):
  """Return the panel detail x of a photo x (px)."""
  return CP_X + (p - 62) * CP_K


def _cy(p):
  """Return the panel detail y of a photo y (px)."""
  return CP_TOP + (p - 35) * CP_K


def _knob(x, y, pid, name, info, legend):
  """Return a knob with an 11-tick scale (0-10, 300 degree sweep) and its scale legends."""
  r, ring = 14, 20
  ticks = "".join(line(*_polar(x, y, r + 2, a), *_polar(x, y, ring, a), W_THIN) for a in range(-150, 151, 30))
  body = ticks + circle(x, y, r, W_OUT, "#fff") + circle(x, y, r - 4, W_THIN) + line(x, y - r + 2, x, y - 5, W_DET)
  if legend:
    body += text(x - 12, y + 27, legend[0], 9, "middle") + text(x + 12, y + 27, legend[1], 9, "middle")
  return kit.part(pid, name, "knob", body, info)


def _preset_knob(x, y, pid, name, info):
  """Return the PRESET/ADJUST knob: four arc segments with the effect names printed around it."""
  r = 14
  body = circle(x, y, r, W_OUT, "#fff") + circle(x, y, r - 4, W_THIN) + line(x, y - r + 2, x, y - 5, W_DET)
  for start in (-150, -75, 0, 75):
    (ax, ay), (bx, by) = _polar(x, y, 19, start + 5), _polar(x, y, 19, start + 70)
    body += path(f"M{ax:.1f} {ay:.1f} A19 19 0 0 1 {bx:.1f} {by:.1f}")
  body += (text(x - 19, y - 22, "DLY", 9, "middle") + text(x + 19, y - 22, "CHR", 9, "middle") +
           text(x - 12, y + 28, "CHR/DLY", 9, "middle") + text(x + 20, y + 28, "FLG", 9, "middle"))
  return kit.part(pid, name, "knob", body, info)


def _panel_control(num, pid, label, kind, x, info):
  """Return one control of the panel detail with its printed label and the rig mark."""
  ky, sy, ly = _cy(90), _cy(106), _cy(119)   # knob and jack row, switch row, label row
  name = " ".join(label) or "channel LED"
  out = []
  if kind == "knob" and num == 16:
    out.append(_preset_knob(x, ky, pid, name, info))
  elif kind == "knob":
    legend = ("DRY", "WET*") if num == 19 else ("0", "10")
    out.append(_knob(x, ky, pid, name, info, legend))
  elif kind == "jack":
    out.append(kit.part(pid, name, "jack", _jack(x, ky + 3, 10), info))
  elif kind == "led":
    out.append(kit.part(pid, "channel LED", "led", circle(x, sy - 1, 4, W_DET, INK), info))
  elif num == 24:
    body = rect(x - 11, _cy(70), 22, 32, W_OUT, rx=2) + line(x - 8, _cy(85), x + 8, _cy(85), W_THIN)
    out.append(kit.part(pid, name, "switch", body, info))
    led = circle(_cx(POWER_LED_PX), _cy(106), 4, W_DET, INK)
    out.append(kit.part("mg-power-led", "power LED", "led", led, "red, lit when on"))
  else:
    body = rect(x - 7, sy - 7, 14, 14, W_OUT, rx=1) + line(x, sy + 7, x, ly + 3, W_THIN)
    out.append(kit.part(pid, name, "switch", body, info))
  label_y = ly + (2 if kind in ("knob", "jack") else 12) + (10 if num == 16 else 0)
  out += [text(x, label_y + i * 10, s, 9, "middle", 700) for i, s in enumerate(label)]
  if num in USED:
    out.append(circle(x, ky, 14, 3.6))
  return "".join(out)


def _panel_detail():
  """Return the enlarged control panel with every control in printed order and its callouts."""
  top, bot = _cy(35), _cy(143)
  out = [kit.view_label(300, 418, "CONTROL PANEL DETAIL", "approx. 1:2"),
         rect(_cx(62), top, _cx(968) - _cx(62), bot - top, W_OUT, rx=3)]
  for (a, b, name) in ((130, 300, "Clean Channel"), (325, 586, "Overdrive Channel"), (590, 714, "Digital FX")):
    mid, gy, half = (_cx(a) + _cx(b)) / 2, _cy(57), len(name) * 3.3 + 6
    out.append(line(_cx(a), gy, mid - half, gy, W_DET) + line(mid + half, gy, _cx(b) - 10, gy, W_DET))
    out.append(path(f"M{_cx(b) - 10:.1f} {gy:.1f} Q{_cx(b):.1f} {gy:.1f} {_cx(b) + 2:.1f} {gy + 10:.1f}"))
    out.append(text(mid, gy + 3.5, name, 10, "middle", 700, mono=False))
  above, below = [], []   # callouts in a row above the panel, staggered row below it
  for num, pid, label, kind, p, info in PANEL:
    x = _cx(p)
    out.append(_panel_control(num, pid, label, kind, x, info))
    (above if kind in ("knob", "jack") or num == 24 else below).append((num, x))
  fdd_x = _cx(806)
  out.append(rect(fdd_x - 10, _cy(119) + 3, 20, 11, W_THIN) + text(fdd_x, _cy(119) + 12, "FDD", 9, "middle", 700))
  out.append(rect(_cx(802), _cy(52), _cx(895) - _cx(802), _cy(71) - _cy(52), W_THIN, dash="4 3") +
             text((_cx(802) + _cx(895)) / 2, _cy(64), "MG SERIES 100DFX", 9, "middle", color=kit.GREY))
  for num, x in above:
    out.append(kit.callout(num, x, top + 2 if num != 24 else _cy(70), x, top - 20))
  last = 0
  for num, x in below:
    last = max(x, last + 24)
    out.append(kit.callout(num, x, bot - 2, last, bot + 20))
  out.append(text(430, bot + 24, "* LOOP MIX right legend not legible on photos; manual: CW = fully effected",
                  9, color=kit.GREY))
  return "".join(out)


def _rear_detail():
  """Return the partial rear panel detail: fan, LOUDSPEAKER, FX jacks, FX LEVEL, FOOTSWITCH."""
  rx = lambda mm: RD_X0 + (mm - RD_MM0) * RD_K
  ry = lambda mm: RD_TOP + (mm - CHASSIS_TOP) * RD_K
  left, right, top, bot = rx(RD_MM0), rx(RD_MM0 + 257), ry(CHASSIS_TOP), ry(CHASSIS_TOP + RD_H)
  out = [kit.view_label((left + right) / 2, top - 18, "REAR PANEL DETAIL (partial)", "approx. 1:1.6"),
         _polyline([(left, top), (right, top), (right, bot), (left, bot)], W_OUT, "14 4 3 4", arrow=False)]
  jy = ry(JACK_Y + CHASSIS_TOP)
  fan = rect(rx(FAN_X - 25), jy - 25 * RD_K, 50 * RD_K, 50 * RD_K, W_DET, rx=4)
  fan += "".join(circle(rx(FAN_X + dx), jy + dy * RD_K, 6, W_DET) for dx in (-19, 19) for dy in (-19, 19))
  fan += "".join(circle(rx(FAN_X), jy, r * RD_K, W_THIN) for r in (8, 15))
  fan += (line(rx(FAN_X - 19), jy, rx(FAN_X + 19), jy, W_THIN) +
          line(rx(FAN_X), jy - 19 * RD_K, rx(FAN_X), jy + 19 * RD_K, W_THIN))
  out.append(kit.part("mg-fan", "cooling fan", "fan", fan, "forced-air cooling; keep the grille clear"))
  sx = rx(SPK_X)
  spk = circle(sx, jy, 13, W_OUT) + circle(sx, jy, 9, W_DET, "url(#hatch)") + circle(sx, jy, 4, W_DET, INK)
  spk += (text(sx, top + 16, "LOUDSPEAKER", 9, "middle", 700) +
          text(sx, top + 26, "(Minimum Total Imp. 4 ohm)", 9, "middle"))
  spk += text(sx, jy + 28, "INTERNAL", 9, "middle", 700) + text(sx, jy + 38, "(4 ohm)", 9, "middle")
  spk += text(sx + 20, bot - 6, "OUTPUT: 100 WATTS RMS INTO 4 ohm", 9, "start")
  out.append(kit.part("mg-loudspeaker-out", "LOUDSPEAKER INTERNAL (4 ohm)", "jack", spk,
                      "red jack wired to the internal speaker; minimum total impedance 4 ohm"))
  out.append(text(sx + 17, jy + 2, "red", 9, color=kit.GREY))
  for num, pid, name, mm, info in REAR_JACKS:
    x = rx(mm)
    body = _jack(x, jy, 11) + text(x, jy + 28, name, 9, "middle", 700)
    out.append(kit.part(pid, name, "jack", body, info))
    if num in USED:
      out.append(_used(x, jy, 17))
  lx = rx(FXLEVEL_X)
  sw = rect(lx - 6, jy + 2, 12, 14, W_OUT, rx=1) + text(lx, jy + 28, "FX LEVEL", 9, "middle", 700)
  sw += text(lx + 4, jy - 26, "+4dBV", 9, "end") + text(lx + 4, jy - 14, "-10dBV", 9, "end")
  sw += _polyline([(lx + 8, jy - 27), (lx + 11, jy - 27), (lx + 11, jy - 34), (lx + 17, jy - 34), (lx + 17, jy - 27),
               (lx + 20, jy - 27)], W_DET, arrow=False)
  sw += _polyline([(lx + 8, jy - 15), (lx + 11, jy - 15), (lx + 11, jy - 17), (lx + 17, jy - 17), (lx + 17, jy - 15),
               (lx + 20, jy - 15)], W_DET, arrow=False)
  out.append(kit.part("mg-fx-level", "FX LEVEL", "switch", sw, "+4dBV for rack units, -10dBV for pedals"))
  out.append(_used(lx, jy + 9, 12))
  for num, x in ((31, rx(FAN_X)), (26, sx), (27, rx(381)), (28, rx(405)), (29, lx), (30, rx(450))):
    out.append(kit.callout(num, x, bot - 2 if num != 31 else jy + 25 * RD_K, x, bot + 22))
  return "".join(out)


def _block(x, y, w, h, lines, dash=None, heavy=False):
  """Return a signal flow block with centred text lines, the first one bold.

  :param heavy: draw the outline heavy (path used in this rig).
  """
  out = rect(x, y, w, h, 2.6 if heavy else W_DET, rx=2, fill="#fff", dash=dash)
  top = y + h / 2 - (len(lines) - 1) * 5.5 + 3.5
  return out + "".join(text(x + w / 2, top + i * 11, s, 9, "middle", 700 if i == 0 else 400)
                       for i, s in enumerate(lines))


def _signal_flow():
  """Return the block diagram in the order of the MG-100DFX schematic (2002): loop before DFX and reverb."""
  y0, mid = 905, 975
  out = [kit.view_label(565, 880, "SIGNAL FLOW", "block diagram, not a schematic")]
  out.append(_block(45, mid - 20, 60, 40, ("INPUT", "(1)")))
  out.append(_block(125, y0, 140, 48, ("CLEAN CHANNEL", "GAIN, CLEAN/CRUNCH,", "BASS MIDDLE TREBLE")))
  out.append(_block(125, mid + 22, 140, 48, ("OVERDRIVE CHANNEL", "GAIN, OD1/OD2, B M T,", "CONTOUR, VOLUME")))
  out.append(_polyline([(105, mid), (113, mid), (113, y0 + 24), (125, y0 + 24)]))
  out.append(_polyline([(113, mid), (113, mid + 46), (125, mid + 46)]))
  out.append(_block(285, mid - 20, 70, 40, ("CHANNEL", "SELECT (7)")))
  out.append(_polyline([(265, y0 + 24), (275, y0 + 24), (275, mid - 8), (285, mid - 8)]))
  out.append(_polyline([(265, mid + 46), (275, mid + 46), (275, mid + 8), (285, mid + 8)]))
  # Parallel loop: SEND taken after the preamp; MIX crossfades dry and RETURN.
  out.append(_polyline([(355, mid), (390, mid)]) + circle(370, mid, 2.5, W_DET, INK) +
             text(366, mid + 14, "dry", 9, "end"))
  out.append(_block(390, mid - 20, 80, 40, ("EFFECTS LOOP", "MIX (19)"), heavy=True))
  out.append(_block(325, mid + 75, 90, 34, ("FX SEND (28)", "to FX unit")))
  out.append(_block(425, mid + 75, 90, 34, ("FX RETURN (27)", "GX-100 here"), heavy=True))
  out.append(_polyline([(370, mid), (370, mid + 75)]) + _polyline([(450, mid + 75), (450, mid + 20)], 2.6))
  out.append(text(420, mid + 124, "parallel loop, level by FX LEVEL (29) +4 / -10 dBV", 9, "middle"))
  # Digital FX and reverb: wet branches fed after the loop, summed with the dry signal.
  out.append(_block(515, y0, 100, 34, ("DIGITAL FX", "(16) (17)")))
  out.append(_block(515, mid + 25, 100, 34, ("REVERB", "(18)")))
  out.append(circle(495, mid, 2.5, W_DET, INK))
  out.append(_polyline([(495, mid), (495, y0 + 25), (515, y0 + 25)]) +
             _polyline([(495, mid), (495, mid + 42), (515, mid + 42)]))
  out.append(_polyline([(615, y0 + 17), (650, y0 + 17), (650, mid - 20)]) +
             _polyline([(615, mid + 42), (650, mid + 42), (650, mid + 20)]))
  out.append(_block(287, y0 - 5, 98, 34, ("FOOTSWITCH (30)", "CH / DFX on/off"), "5 3"))
  out.append(_polyline([(320, y0 + 29), (320, mid - 20)], W_THIN, "4 3"))
  out.append(_polyline([(385, y0 + 8), (515, y0 + 8)], W_THIN, "4 3"))
  out.append(_block(640, mid - 20, 80, 40, ("MIXER", "dry+FX+rev+CD"), heavy=True))
  out.append(_polyline([(470, mid), (640, mid)], 2.6))
  out.append(_block(665, y0 - 5, 70, 34, ("CD IN (22)", "L+R, 5.6k")))
  out.append(_polyline([(700, y0 + 29), (700, mid - 20)], W_DET))
  out.append(_block(765, y0 - 5, 175, 34, ("EMULATED LINE OUT &", "HEADPHONES (23) +4 dBV")))
  out.append(circle(750, mid, 2.5, W_DET, INK))
  out.append(_polyline([(750, mid), (750, y0 + 12), (765, y0 + 12)], W_DET))
  for i, s in enumerate(("tap: mixer out,", "pre-MASTER", "(schematic)")):
    out.append(text(945, y0 + 3 + i * 11, s, 9, color=kit.GREY))
  out.append(_polyline([(720, mid), (765, mid)], 2.6))
  out.append(_block(765, mid - 20, 75, 40, ("MASTER", "VOLUME (20)"), heavy=True))
  out.append(_block(860, mid - 20, 95, 40, ("POWER AMP", "100 W, FDD (21)"), heavy=True))
  out.append(_block(975, mid - 20, 110, 40, ("LOUDSPEAKER (26)", "12in, 4 ohm"), heavy=True))
  out.append(_polyline([(840, mid), (860, mid)], 2.6) + _polyline([(955, mid), (975, mid)], 2.6))
  out.append(text(1085, mid + 92, "Heavy: path used in this rig.", 9, "end"))
  out.append(text(1085, mid + 103, "Dashed: footswitch control link.", 9, "end"))
  out.append(text(1085, mid + 114, "Order: MG-100DFX schematic (2002).", 9, "end"))
  return f'<g id="signal-flow">{"".join(out)}</g>'


# Tables and notes ----------------------------------------------------------------------------

def _tables():
  """Return the parts and jacks tables and the rig notes."""
  x = 1116
  parts, h = kit.table(x, 40, "PARTS", ("No.", "Name (as printed)", "Type", "Function / range"),
                       PARTS, (36, 174, 70, 254), 14, 9)
  jacks, h2 = kit.table(x, 50 + h, "JACKS", ("Jack", "Connector", "Level / impedance", "Use"),
                        JACKS, (126, 92, 140, 176), 14, 9)
  rig, _ = kit.notes(x, 76 + h + h2, "IN THIS RIG", RIG_NOTES, 9.5, 13)
  return parts + jacks + rig


def _description():
  names = "; ".join(f"{n} {name}" for n, name, _, _ in PARTS)
  return (
    "Marshall MG100DFX 100 W solid-state 1x12 combo. Views: front view, right side view and rear "
    "view at 1:8 with overall dimensions (590 x 526 x 277 mm, 22.4 kg per the manual); enlarged "
    "control panel detail with every knob, switch and jack in printed order; partial rear panel "
    "detail (fan, LOUDSPEAKER, FX RETURN, FX SEND, FX LEVEL, FOOTSWITCH); signal flow block "
    "diagram in schematic order (parallel loop, then digital FX and reverb, mixer, MASTER); "
    "parts and jacks tables; notes on this rig, where the "
    f"BOSS GX-100 feeds FX RETURN. Parts: {names}.")


def draw():
  """Return the MG100DFX sheet as an SVG document."""
  notes, _ = kit.notes(728, 652, "NOTES", NOTES, 9, 12)
  body = (_front_view() + _side_view() + _rear_view() + _panel_detail() + _rear_detail() +
          notes + _signal_flow() + _tables())
  block = dict(name="MARSHALL MG100DFX", model="MG100DFX 100 W 1x12 combo", sheet="2/4",
               scale="approx. 1:8, details approx. 1:2 and 1:1.6", date="2026-12-06",
               sources="owner's manual, schematic, photos, zZounds")
  return kit.sheet("Marshall MG100DFX blueprint", _description(), body, block)
