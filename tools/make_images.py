"""Draw the README images: the rig diagram and one picture per device.

All drawings are original SVG art (no product photos). Run ``python tools/make_images.py``;
the files are written to ``docs/images/``. The guitar uses the approved outline of
``strat_outline.py``, shared with the Stratocaster blueprint.
"""
from pathlib import Path

from blueprints.strat_outline import (BODY, GUARD, GUARD_SCREWS, HEADSTOCK, HEEL_Y, JACK, KNOBS, NUT_STRING_X, NUT_Y,
                           SADDLE_STRING_X, SADDLE_Y, TUNER_POSTS, fret_y, headstock_edge, neck_half, spline)

OUT = Path(__file__).resolve().parent.parent / "docs" / "images"
FONT = "font-family=\"Segoe UI, Helvetica, Arial, sans-serif\""

DEFS = """
<defs>
  <radialGradient id="burst" cx="0.5" cy="0.6" r="0.6">
    <stop offset="0" stop-color="#f3c556"/><stop offset="0.36" stop-color="#e3922c"/>
    <stop offset="0.56" stop-color="#a6401a"/><stop offset="0.72" stop-color="#4a190a"/>
    <stop offset="0.86" stop-color="#1f0b05"/><stop offset="1" stop-color="#140603"/>
  </radialGradient>
  <linearGradient id="maple" x1="0" x2="1"><stop offset="0" stop-color="#e2b877"/>
    <stop offset="0.5" stop-color="#f0cf95"/><stop offset="1" stop-color="#d9ab68"/></linearGradient>
  <linearGradient id="gxbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f47"/>
    <stop offset="1" stop-color="#1f2227"/></linearGradient>
  <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1730"/>
    <stop offset="1" stop-color="#152a52"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6c983"/>
    <stop offset="1" stop-color="#b8924a"/></linearGradient>
  <linearGradient id="chrome" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6f8"/>
    <stop offset="0.5" stop-color="#a9b0b8"/><stop offset="1" stop-color="#e2e6ea"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f172a"/>
    <stop offset="1" stop-color="#1e293b"/></linearGradient>
  <pattern id="grille" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="8" height="8" fill="#2b2b2b"/><rect width="4" height="8" fill="#232323"/></pattern>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.45"/></filter>
</defs>"""


# Device sizes in drawing units.
CENTER_X = 90                  # Strat neck centre line (outline in strat_outline.py)
GX_W, GX_D = 460, 193          # GX-100 top view, 1 unit = 1 mm
GX_INPUT_X = 336               # rear jacks seen from the top (BOSS connection figure): INPUT rightmost
GX_OUTPUT_X = 300              # OUTPUT L/MONO, left of OUTPUT R and INPUT
GX_USB_X = 78                  # USB COMPUTER port, left part of the rear
MG_W, MG_H = 295, 263          # Marshall MG100DFX front, 1 unit = 2 mm (590 x 526 mm)
WAH_W, WAH_L = 100, 250        # Vox V847-A top view, toe up, 1 unit = 1.1 mm

PARCHMENT = "#efe6cf"

# Rig diagram: GX-100 position and scale, info cards (x, width, title, lines), cable legend.
RIG_W, RIG_H = 1540, 990
GX_X, GX_Y, GX_SCALE = 300, 520, 1.3
CARDS = [
  (40, 450, "Signal path", ["1  Guitar output jack  to  wah INSTRUMENT (right side)",
                            "2  Wah AMPLIFIER (left side)  to  GX-100 INPUT",
                            "3  GX-100 OUTPUT L/MONO  to  Marshall FX RETURN",
                            "Wah bypass is buffered: no tone loss when off"]),
  (510, 450, "GX-100 settings", ["OUTPUT SELECT: TUBE COMBO 112 RETURN", "OUTPUT SETTING: -10 dBu",
                                 "Every preset: AIRD PREAMP SP TYPE OFF", "Power on first, off last"]),
  (980, 520, "Marshall settings", ["EFFECTS LOOP MIX: fully clockwise", "FX LEVEL switch (rear): -10dBV",
                                   "FX LEVEL knob and REVERB: 0", "Volume: MASTER VOLUME"]),
]
LEGEND = [("#e2e8f0", None, "Instrument cable (signal)"), ("#4ea1ff", None, "USB cable (editing, audio)"),
          ("#b48cff", "3 9", "Bluetooth (BT-DUAL adaptor)")]


# Small parts -----------------------------------------------------------------------------------

def _label(x, y, text, size=7, color="#c9ced6", weight=600, anchor="middle", rotate=None):
  """Return a text label; ``rotate`` turns it around (x, y) by that many degrees."""
  turn = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
  return (f'<text{turn} x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
          f'text-anchor="{anchor}" {FONT}>{text}</text>')


def _knob(x, y, r, fill="#111"):
  """Return a knob with a pointer at 12 o'clock."""
  return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#666" stroke-width="1"/>'
          f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - r + 2}" stroke="#ddd" stroke-width="1.6"/>')


def _footswitch(x, y, r=11):
  """Return a chrome footswitch cap."""
  return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#chrome)" stroke="#4b5058" stroke-width="1"/>'
          f'<circle cx="{x}" cy="{y}" r="{r - 4}" fill="none" stroke="#8a9098" stroke-width="0.8"/>')


def _screw(x, y, r=1.3):
  """Return a chrome screw head."""
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#chrome)" stroke="#6d737a" stroke-width="0.4"/>'


def _pole_pieces(y, fill="#8a8f96"):
  """Return the 6 pickup pole pieces on the line ``y``."""
  return "".join(f'<circle cx="{-13.5 + i * 5.4:.1f}" cy="{y}" r="1.3" fill="{fill}"/>' for i in range(6))


def _single_coil(y):
  """Return a parchment single coil pickup centred on ``y``, with its two screws."""
  return (_screw(-21.8, y) + _screw(21.8, y)
          + f'<rect x="-19.5" y="{y - 5}" width="39" height="10" rx="5" fill="{PARCHMENT}" '
            f'stroke="#a99f86" stroke-width="0.7"/>' + _pole_pieces(y))


def _fret_dot(n, x=0):
  """Return the inlay dot between frets ``n - 1`` and ``n``."""
  return f'<circle cx="{x}" cy="{(fret_y(n - 1) + fret_y(n)) / 2:.1f}" r="2" fill="#2a1d10"/>'


# Devices ---------------------------------------------------------------------------------------

def guitar():
  """Fender Player Stratocaster HSS, 3-colour sunburst, maple neck, parchment pickguard.

  Front view, neck up, 179 x 539 units, bass side on the left. Real proportions: 25.5 in scale,
  22 frets, 325 x 465 mm body, pickups 160, 99 and 41 mm from the saddles.
  """
  body = spline([(x, SADDLE_Y + y) for x, y in BODY]) + f" L16,{HEEL_Y} L-16,{HEEL_Y} Z"
  guard = spline([(x, SADDLE_Y + y) for x, y in GUARD], closed=True)
  neck = (f"M-11.5,{NUT_Y - 1} L11.5,{NUT_Y - 1} L16,{HEEL_Y} C14,{HEEL_Y + 3} 8,{HEEL_Y + 3.7} 0,{HEEL_Y + 3.7} "
          f"C-8,{HEEL_Y + 3.7} -14,{HEEL_Y + 3} -16,{HEEL_Y} Z")
  frets = "".join(f'<line x1="{-neck_half(fret_y(n)):.1f}" x2="{neck_half(fret_y(n)):.1f}" y1="{fret_y(n):.1f}" '
                  f'y2="{fret_y(n):.1f}" stroke="#a08458" stroke-width="1.1"/>' for n in range(1, 23))
  dots = "".join(_fret_dot(n) for n in (3, 5, 7, 9, 15, 17, 19, 21)) + _fret_dot(12, -4) + _fret_dot(12, 4)
  posts = TUNER_POSTS
  keys = "".join(f'<rect x="{headstock_edge(y) - 5:.1f}" y="{y - 1.2:.1f}" width="6" height="2.4" fill="#8d949b"/>'
                 f'<rect x="{headstock_edge(y) - 12:.1f}" y="{y - 2.8:.1f}" width="7" height="5.6" rx="2" '
                 f'fill="url(#chrome)" stroke="#666" stroke-width="0.6"/>' for _, y in posts)
  bushings = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="url(#chrome)" stroke="#6d737a" stroke-width="0.6"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.2" fill="#5b6168"/>' for x, y in posts)
  strings = "".join(f'<polyline points="{posts[i][0] + 2:.1f},{posts[i][1]:.1f} {NUT_STRING_X[i]:.1f},{NUT_Y} '
                    f'{SADDLE_STRING_X[i]:.1f},{SADDLE_Y + 9}" fill="none" stroke="#e9e9e9" '
                    f'stroke-width="{0.5 + (5 - i) * 0.12:.2f}" opacity="0.9"/>' for i in range(6))
  saddles = "".join(f'<rect x="{x - 2.4:.1f}" y="-1.5" width="4.8" height="12" rx="1" fill="#c9ced3" stroke="#6d737a" '
                    f'stroke-width="0.5"/><circle cx="{x - 1:.1f}" cy="3" r="0.6" fill="#555"/>'
                    f'<circle cx="{x + 1:.1f}" cy="3" r="0.6" fill="#555"/>' for x in SADDLE_STRING_X)
  knobs = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{PARCHMENT}" stroke="#9c927a" stroke-width="0.8"/>'
                  f'<circle cx="{x}" cy="{y}" r="4.6" fill="#f6f0e0" stroke="#c9bfa6" stroke-width="0.5"/>'
                  for x, y in KNOBS)
  jx, jy = JACK
  return f"""
<g filter="url(#shadow)" transform="translate({CENTER_X},0)">
  <defs>
    <clipPath id="strat-body"><path d="{body}"/></clipPath>
    <radialGradient id="strat-sheen"><stop offset="0" stop-color="#ffe7b0" stop-opacity="0.32"/>
      <stop offset="1" stop-color="#ffe7b0" stop-opacity="0"/></radialGradient>
  </defs>
  {keys}
  <path d="{spline(HEADSTOCK)} Z" transform="translate(0,{NUT_Y})" fill="url(#maple)" stroke="#8a6a3a" stroke-width="1"/>
  <path d="{body}" fill="url(#burst)"/>
  <g clip-path="url(#strat-body)">
    <ellipse cx="-74" cy="{SADDLE_Y - 12}" rx="18" ry="58" transform="rotate(-18 -74 {SADDLE_Y - 12})" fill="url(#strat-sheen)"/>
    <path d="{body}" fill="none" stroke="#ffd9a0" stroke-opacity="0.35" stroke-width="3"/>
  </g>
  <path d="{body}" fill="none" stroke="#120602" stroke-width="1.4"/>
  <path d="{guard}" fill="{PARCHMENT}" stroke="#2a2622" stroke-width="1"/>
  <path d="{guard}" fill="none" stroke="#fbf6ea" stroke-width="0.6" transform="translate(0.4,0.4)" opacity="0.7"/>
  <path d="{neck}" fill="url(#maple)" stroke="#7a5a2e" stroke-width="1"/>
  <rect x="-11.5" y="{NUT_Y - 2}" width="23" height="3" fill="#f4f1e8"/>
  {frets}{dots}
  <g transform="translate(0,{SADDLE_Y})">
    {_single_coil(-88)}{_single_coil(-54.4)}
    {_screw(-21.8, -22.5)}{_screw(21.8, -22.5)}
    <rect x="-19.5" y="-33" width="39" height="21" rx="2.5" fill="#141414"/>
    <line x1="-19.5" x2="19.5" y1="-22.5" y2="-22.5" stroke="#3a3a3a" stroke-width="0.8"/>
    {_pole_pieces(-27.7, "#6a6f75")}{_pole_pieces(-17.3, "#9aa0a6")}
    <rect x="-20.7" y="-5" width="41.4" height="22" rx="1.5" fill="url(#chrome)" stroke="#6d737a" stroke-width="0.8"/>
    {_screw(-21.8, -2, 2)}{_screw(21.8, -2, 2)}
    {saddles}
  </g>
  {strings}{bushings}
  <g transform="translate(0,{SADDLE_Y})">
    {"".join(_screw(x, y) for x, y in GUARD_SCREWS)}
    <path d="M14,9 C19,11 20,16 20.5,22 L23,44" fill="none" stroke="url(#chrome)" stroke-width="1.8" stroke-linecap="round"/>
    <line x1="22.4" y1="40" x2="23.4" y2="50" stroke="{PARCHMENT}" stroke-width="3.2" stroke-linecap="round"/>
    {knobs}
    {_screw(45.5, -38.1)}{_screw(60.4, -21.2)}
    <line x1="49.4" y1="-33.9" x2="56.6" y2="-25.7" stroke="#2a2622" stroke-width="1.6" stroke-linecap="round"/>
    <rect x="50" y="-32.8" width="6" height="4" rx="1.5" fill="{PARCHMENT}" stroke="#9c927a" stroke-width="0.6"
      transform="rotate(48.6 53 -30.8)"/>
    <g transform="rotate(37 {jx} {jy})">
      <ellipse cx="{jx}" cy="{jy}" rx="17" ry="7.5" fill="url(#chrome)" stroke="#555" stroke-width="0.8"/>
      <ellipse cx="{jx}" cy="{jy}" rx="9" ry="4.4" fill="#5b6168"/>
      {_screw(jx - 13.5, jy)}{_screw(jx + 13.5, jy)}
    </g>
    <circle cx="{jx}" cy="{jy}" r="2.2" fill="#111"/>
    {_screw(-59, -175.6, 2.5)}{_screw(0, 79, 2.5)}
  </g>
</g>"""


def gx100():
  """BOSS GX-100, top view (460 x 193): layout of the Reference Manual panel figure."""
  chain = "".join(f'<rect x="{26 + i * 17}" y="38" width="13" height="13" rx="2.5" fill="{c}"/>'
                  for i, c in enumerate(["#ffcc33", "#ff5a5a", "#ff8a1f", "#9b6bff", "#38c6ff", "#3ee08f"]))
  knob_row = "".join(_knob(x, 104, 7) for x in (36, 66, 96, 126))
  knob_nums = "".join(_label(x, 92, str(i + 1), 6) for i, x in enumerate((36, 66, 96, 126)))
  buttons = "".join(f'<rect x="{x}" y="{y}" width="17" height="8" rx="2" fill="#3a3f47" stroke="#555"/>'
                    + _label(x + 8.5, y - 3, t, 4.6) for x, y, t in
                    [(200, 32, "EFFECTS"), (226, 32, "CTL/EXP"), (252, 32, "MENU"),
                     (200, 54, "EXIT"), (226, 54, "WRITE"), (252, 54, "IN/OUT")])
  return f"""
<g filter="url(#shadow)">
  <rect x="0" y="0" width="{GX_W}" height="{GX_D}" rx="10" fill="url(#gxbody)" stroke="#5a606a" stroke-width="1.5"/>
  <rect x="{GX_USB_X - 7}" y="-5" width="14" height="6" rx="1.5" fill="#2b2f35" stroke="#666"/>
  {"".join(f'<rect x="{x - 4}" y="-6" width="8" height="7" rx="1.5" fill="url(#chrome)" stroke="#555"/>' for x in (182, 196, 212, 226, 254, 268, GX_OUTPUT_X, 318, GX_INPUT_X))}
  <rect x="14" y="14" width="126" height="68" rx="4" fill="url(#screen)" stroke="#000" stroke-width="2"/>
  {_label(22, 28, "U01-1  CLEAN", 7, "#9fb6d8", 500, "start")}
  {chain}
  <rect x="24" y="62" width="104" height="3" rx="1.5" fill="#2d4a7a"/><rect x="24" y="62" width="58" height="3" rx="1.5" fill="#38c6ff"/>
  {knob_nums}{knob_row}
  {_label(170, 22, "GX-100", 11, "#e6e9ee", 800)}
  {_knob(176, 42, 9)}
  {_label(176, 60, "SELECT", 4.6)}
  <rect x="160" y="64" width="13" height="7" rx="2" fill="#3a3f47"/><rect x="179" y="64" width="13" height="7" rx="2" fill="#3a3f47"/>
  {buttons}
  {_knob(300, 40, 9)}
  {_label(300, 25, "OUTPUT LEVEL", 4.8)}
  <rect x="152" y="86" width="72" height="40" rx="5" fill="none" stroke="#5b616b" stroke-width="1"/>
  {_label(188, 98, "BANK", 7, "#e6e9ee", 800)}
  {_footswitch(166, 112)}{_footswitch(210, 112)}
  <rect x="232" y="86" width="98" height="40" rx="5" fill="none" stroke="#5b616b" stroke-width="1"/>
  {_label(262, 100, "C2 / TUNER", 8, "#e6e9ee", 800)}
  {_footswitch(300, 112)}
  <rect x="12" y="134" width="210" height="50" rx="5" fill="none" stroke="#5b616b" stroke-width="1"/>
  {"".join(_label(x - 22, 165, n, 16, "#e6e9ee", 800) + _footswitch(x, 162) for x, n in ((50, "1"), (101, "2"), (152, "3"), (203, "4")))}
  {_label(254, 165, "C1", 14, "#e6e9ee", 800)}{_footswitch(282, 162)}
  {"".join(f'<rect x="{x - 6}" y="140" width="12" height="2.5" rx="1" fill="{c}"/>' for x, c in ((50, "#3ee08f"), (101, "#3ee08f"), (152, "#3ee08f"), (203, "#3ee08f"), (282, "#ffcc33")))}
  <rect x="378" y="5" width="77" height="183" rx="7" fill="#2a2d32" stroke="#4b5058" stroke-width="1.2"/>
  <rect x="384" y="10" width="65" height="173" rx="6" fill="#151515" stroke="#3a3f47" stroke-width="1"/>
  {"".join(f'<line x1="391" x2="442" y1="{y}" y2="{y}" stroke="#262626" stroke-width="3"/>' for y in range(22, 176, 9))}
  {_label(360, 30, "EXP 1 SW", 4.6, "#9aa1ab")}
  <rect x="353" y="34" width="14" height="2.5" rx="1" fill="#3a3f47"/>
</g>"""


def marshall():
  """Marshall MG100DFX combo, front view (295 x 263): gold control panel with 15 knobs."""
  knob_x = [44, 58, 72, 86, 106, 120, 134, 148, 162, 176, 196, 210, 224, 238, 252]
  knobs = "".join(f'<circle cx="{x}" cy="34" r="5" fill="#d9b25c" stroke="#5a4316" stroke-width="0.8"/>'
                  f'<circle cx="{x}" cy="34" r="1.6" fill="#5a4316"/>' for x in knob_x)
  corners = "".join(f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="url(#chrome)" opacity="0.85"/>'
                    for x, y in ((0, 0), (MG_W - 16, 0), (0, MG_H - 16), (MG_W - 16, MG_H - 16)))
  return f"""
<g filter="url(#shadow)">
  <rect x="110" y="-9" width="75" height="11" rx="4" fill="#1b1b1b"/>
  <rect x="0" y="0" width="{MG_W}" height="{MG_H}" rx="8" fill="#161616" stroke="#000" stroke-width="2"/>
  <rect x="12" y="16" width="{MG_W - 24}" height="36" rx="3" fill="url(#gold)" stroke="#6d5526" stroke-width="1"/>
  <circle cx="24" cy="34" r="4.5" fill="#222" stroke="#777"/>
  {knobs}
  <rect x="264" y="29" width="9" height="10" rx="1.5" fill="#222"/>
  <rect x="12" y="58" width="{MG_W - 24}" height="{MG_H - 74}" rx="4" fill="url(#grille)" stroke="#2a2a2a" stroke-width="2"/>
  {_label(MG_W - 58, MG_H - 26, "MG100DFX", 9, "#d9b25c", 700)}
  {corners}
  <rect x="30" y="{MG_H}" width="20" height="6" rx="2" fill="#222"/><rect x="{MG_W - 50}" y="{MG_H}" width="20" height="6" rx="2" fill="#222"/>
</g>"""


def wah():
  """Vox V847-A wah, top view, toe up: AMPLIFIER jack on the left side, INSTRUMENT on the right."""
  ribs = "".join(f'<line x1="{x}" x2="{x}" y1="22" y2="226" stroke="#2c2c2c" stroke-width="2"/>' for x in range(22, 80, 6))
  return f"""
<g filter="url(#shadow)">
  <rect x="-6" y="14" width="{WAH_W + 12}" height="{WAH_L - 8}" rx="16" fill="#202326"/>
  <rect x="0" y="0" width="{WAH_W}" height="{WAH_L}" rx="14" fill="url(#chrome)" stroke="#6b7178" stroke-width="1.2"/>
  <rect x="9" y="10" width="{WAH_W - 18}" height="{WAH_L - 22}" rx="9" fill="#151515"/>
  {ribs}
  <rect x="28" y="78" width="44" height="92" rx="4" fill="#1b1b1b" stroke="#3a3a3a"/>
  {_label(-14, 120, "AMPLIFIER", 7, "#9aa1ab", rotate=-90)}
  {_label(WAH_W + 14, 120, "INSTRUMENT", 7, "#9aa1ab", rotate=90)}
  <rect x="-12" y="150" width="7" height="12" rx="2" fill="url(#chrome)" stroke="#555"/>
  <rect x="{WAH_W + 5}" y="150" width="7" height="12" rx="2" fill="url(#chrome)" stroke="#555"/>
</g>"""


def laptop():
  """Windows laptop running BOSS TONE STUDIO (220 x 150)."""
  rows = "".join(f'<rect x="{24 + i * 30}" y="44" width="24" height="18" rx="3" fill="{c}"/>'
                 for i, c in enumerate(["#ffcc33", "#ff5a5a", "#9b6bff", "#38c6ff", "#3ee08f", "#ff8a1f"]))
  return f"""
<g filter="url(#shadow)">
  <rect x="10" y="0" width="200" height="126" rx="8" fill="#20242b" stroke="#596170" stroke-width="2"/>
  <rect x="18" y="8" width="184" height="110" rx="3" fill="#0d1526"/>
  <rect x="18" y="8" width="184" height="16" fill="#1c2a44"/>
  <text x="26" y="20" fill="#cfe0ff" font-size="9" {FONT}>BOSS TONE STUDIO</text>
  {rows}
  <rect x="24" y="74" width="172" height="8" rx="3" fill="#1f3354"/><rect x="24" y="88" width="120" height="8" rx="3" fill="#1f3354"/>
  <rect x="24" y="102" width="150" height="8" rx="3" fill="#1f3354"/>
  <path d="M0,128 L220,128 L208,146 L12,146 Z" fill="#2c313a" stroke="#596170" stroke-width="1.5"/>
</g>"""


def phone():
  """Smartphone running the BTS for GX-100 app (70 x 140)."""
  return """
<g filter="url(#shadow)">
  <rect x="0" y="0" width="70" height="140" rx="12" fill="#1a1d23" stroke="#596170" stroke-width="2"/>
  <rect x="6" y="14" width="58" height="112" rx="4" fill="#0d1526"/>
  <rect x="12" y="24" width="46" height="8" rx="3" fill="#38c6ff"/>
  <rect x="12" y="40" width="20" height="20" rx="4" fill="#ffcc33"/><rect x="38" y="40" width="20" height="20" rx="4" fill="#ff5a5a"/>
  <rect x="12" y="66" width="20" height="20" rx="4" fill="#9b6bff"/><rect x="38" y="66" width="20" height="20" rx="4" fill="#3ee08f"/>
  <rect x="12" y="96" width="46" height="6" rx="3" fill="#1f3354"/><rect x="12" y="108" width="32" height="6" rx="3" fill="#1f3354"/>
</g>"""


# Rig diagram and pictures ---------------------------------------------------------------------

def _pill(x, y, text, color="#334155", fg="#e2e8f0", size=13):
  """Return a rounded label centred on (x, y)."""
  w = len(text) * size * 0.58 + 22
  x0 = x - w / 2
  return (f'<rect x="{x0:.0f}" y="{y - size}" width="{w:.0f}" height="{size * 2}" rx="{size}" fill="{color}"/>'
          f'<text x="{x0 + w / 2:.0f}" y="{y + size * 0.36:.0f}" fill="{fg}" font-size="{size}" font-weight="600" '
          f'text-anchor="middle" {FONT}>{text}</text>')


def _cable(d, color="#e2e8f0", dash=None, width=5):
  """Return a cable along the path data ``d``, with a dark outline."""
  dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
  return (f'<path d="{d}" fill="none" stroke="#0b0f17" stroke-width="{width + 4}" stroke-linecap="round"{dash_attr}/>'
          f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{dash_attr}/>')


def _caption(x, y, title, sub):
  """Return a device name with a grey subtitle, centred on ``x``."""
  return (f'<text x="{x}" y="{y}" fill="#f8fafc" font-size="17" font-weight="700" text-anchor="middle" {FONT}>{title}</text>'
          f'<text x="{x}" y="{y + 20}" fill="#94a3b8" font-size="13" text-anchor="middle" {FONT}>{sub}</text>')


def _badge(x, y, n):
  """Return the marker of signal step ``n``."""
  return (f'<circle cx="{x}" cy="{y}" r="14" fill="#f59e0b" stroke="#0b0f17" stroke-width="3"/>'
          f'<text x="{x}" y="{y + 5}" fill="#0b0f17" font-size="15" font-weight="800" text-anchor="middle" {FONT}>{n}</text>')


def _info_card(x, w, title, lines, y=848):
  """Return a dark card with a title and up to 4 text lines."""
  out = [f'<rect x="{x}" y="{y}" width="{w}" height="104" rx="12" fill="#0b1220" stroke="#334155"/>',
         f'<text x="{x + 18}" y="{y + 26}" fill="#f8fafc" font-size="14" font-weight="700" {FONT}>{title}</text>']
  out += [f'<text x="{x + 18}" y="{y + 48 + j * 16}" fill="#cbd5e1" font-size="12.5" {FONT}>{line}</text>'
          for j, line in enumerate(lines)]
  return "".join(out)


def _legend(x, y):
  """Return the cable legend, top line at (x, y)."""
  out = []
  for i, (color, dash, label) in enumerate(LEGEND):
    ly = y + i * 22
    out.append(_cable(f"M{x},{ly} L{x + 40},{ly}", color, dash, 4))
    out.append(f'<text x="{x + 52}" y="{ly + 4}" fill="#cbd5e1" font-size="12" {FONT}>{label}</text>')
  return "".join(out)


def _svg(width, height, body):
  """Return ``body`` as a complete SVG document on the dark rounded background."""
  return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
          f'viewBox="0 0 {width} {height}">{DEFS}'
          f'<rect width="{width}" height="{height}" rx="24" fill="url(#bg)"/>{body}</svg>\n')


def rig():
  """Return the rig diagram: devices, numbered signal cables, jack names and settings.

  Layout follows the BOSS connection figure: USB on the left of the GX-100 rear, OUTPUT L/R and INPUT on
  the right, so the guitar and the amp sit on the right and no cable crosses another.
  """
  rear = lambda x: GX_X + x * GX_SCALE   # x of a GX-100 rear jack on the diagram
  b = [f'<text x="48" y="64" fill="#f8fafc" font-size="30" font-weight="800" {FONT}>The rig</text>',
       f'<text x="48" y="92" fill="#94a3b8" font-size="15" {FONT}>The GX-100 makes the whole tone and feeds the Marshall through its FX RETURN.</text>']
  # devices
  b.append(f'<g transform="translate(60,190)">{laptop()}</g>')
  b.append(f'<g transform="translate(390,180)">{phone()}</g>')
  b.append(f'<g transform="translate(890,110) scale(1.1)">{marshall()}</g>')
  b.append(f'<g transform="translate({GX_X},{GX_Y}) scale({GX_SCALE})">{gx100()}</g>')
  b.append(f'<g transform="translate(1110,560)">{wah()}</g>')
  b.append(f'<g transform="translate(1320,250)">{guitar()}</g>')
  # signal: 1 guitar jack -> wah INSTRUMENT, 2 wah AMPLIFIER -> GX-100 INPUT, 3 OUTPUT L/MONO -> Marshall FX RETURN
  b.append(_cable("M1460,744 C1468,822 1330,832 1272,792 C1240,770 1242,716 1221,716"))
  b.append(_cable(f"M1099,716 C1060,716 1066,494 990,494 L780,494 C750,494 {rear(GX_INPUT_X):.0f},502 {rear(GX_INPUT_X):.0f},514"))
  b.append(_cable(f"M{rear(GX_OUTPUT_X):.0f},514 C{rear(GX_OUTPUT_X):.0f},300 760,70 900,70 C1000,70 1045,80 1052,98"))
  # control links
  b.append(_cable(f"M170,336 C170,440 {rear(GX_USB_X):.0f},430 {rear(GX_USB_X):.0f},512", color="#4ea1ff", width=4))
  b.append(_cable("M425,322 C425,420 500,440 500,516", color="#b48cff", dash="3 9", width=4))
  # badges and labels
  b.append(_badge(1302, 818, 1))
  b.append(_badge(1066, 600, 2))
  b.append(_badge(709, 324, 3))
  b.append(_pill(1272, 690, "INSTRUMENT", "#1e3a5f", "#bfdbfe", 11))
  b.append(_pill(1060, 752, "AMPLIFIER", "#1e3a5f", "#bfdbfe", 11))
  b.append(_pill(1160, 532, "Vox wah V847-A", "#3b2f12", "#fcd34d", 11))
  b.append(_pill(805, 470, "INPUT", "#1e3a5f", "#bfdbfe", 12))
  b.append(_pill(606, 492, "OUTPUT L/MONO", "#1e3a5f", "#bfdbfe", 12))
  b.append(_pill(318, 470, "USB", "#12324f", "#93c5fd", 12))
  b.append(_pill(520, 420, "Bluetooth", "#2e1f4f", "#d8b4fe", 12))
  b.append(_pill(1145, 86, "FX RETURN", "#1e3a5f", "#bfdbfe", 12))
  # captions, cards, footnote, legend
  b.append(_caption(170, 160, "Windows PC", "BOSS TONE STUDIO 2.0.3"))
  b.append(_caption(425, 140, "Phone", "BTS for GX-100 app"))
  b.append(_caption(1052, 436, "Marshall MG100DFX", "100 W solid-state 1x12 combo"))
  b.append(_caption(600, 806, "BOSS GX-100", "firmware 2.05, BT-DUAL adaptor"))
  b.append(_caption(1412, 206, "Fender Stratocaster HSS", "Player series, made in Mexico"))
  b += [_info_card(*card) for card in CARDS]
  b.append(f'<text x="48" y="976" fill="#64748b" font-size="11.5" {FONT}>Simplified drawing, not to scale. GX-100 rear jacks in the order of the BOSS manual figure (USB left; OUTPUT L/R and INPUT right); the BT-DUAL port position is not shown. Wah seen from the player, toe up.</text>')
  b.append(_legend(1270, 50))
  return _svg(RIG_W, RIG_H, "".join(b))


def _write_picture(name, drawing, w, h, scale, dx, dy):
  """Write one device picture, ``drawing`` scaled and moved by (dx, dy), to ``OUT``."""
  body = f'<g transform="translate({dx},{dy}) scale({scale})">{drawing}</g>'
  (OUT / f"{name}.svg").write_text(_svg(w, h, body), encoding="utf-8")


def main():
  OUT.mkdir(parents=True, exist_ok=True)
  (OUT / "rig.svg").write_text(rig(), encoding="utf-8")
  _write_picture("gx-100", gx100(), 520, 300, 1.0, 30, 60)
  _write_picture("marshall-mg100dfx", marshall(), 520, 300, 0.95, 120, 30)
  _write_picture("stratocaster-hss", f'<g transform="rotate(90 0 0)">{guitar()}</g>', 520, 300, 0.85, 491, 73)
  _write_picture("vox-v847a-wah", wah(), 520, 300, 1.0, 210, 25)


if __name__ == "__main__":
  main()
