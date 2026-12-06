"""Approved outline of the user's Stratocaster HSS, shared by the README picture and the blueprint.

Units: 1 unit = 1.82 mm. x runs across the neck from its centre line (bass side negative), y
along it from the headstock tip (y = 2) to the body end (y = 541).
Redrawn from front-view line drawings (a Strat outline, the Fender HSS parts layout, a
dimensioned HSS blueprint) calibrated on their fret positions: 325 mm wide, 463 mm from the
bottom to the bass horn, 400 mm to the treble horn.
"""

UNIT_MM = 1.82          # millimetres per unit
SCALE = 356             # 25.5 in scale length
NUT_Y = 106
SADDLE_Y = NUT_Y + SCALE
HEEL_Y = SADDLE_Y - 99  # end of the neck pocket (22nd fret is 100 units before the saddles)

# Body: y from the saddle line, from the bass cutaway at the neck around to the treble cutaway.
BODY = [(-16.5, -137.7), (-20.1, -133.7), (-24.4, -132.1), (-32.4, -132.3), (-37.6, -134.1),
        (-45.0, -139.8), (-49.7, -146.6), (-51.8, -154.0), (-53.2, -169.9), (-54.6, -173.3),
        (-58.9, -175.6), (-63.8, -175.4), (-68.4, -172.7), (-71.5, -168.4), (-76.8, -151.8),
        (-77.6, -137.7), (-72.8, -113.7), (-64.0, -83.6), (-62.8, -65.8), (-65.4, -55.3),
        (-85.4, -2.5), (-89.3, 18.7), (-89.3, 29.5), (-85.9, 43.0), (-79.1, 53.8), (-66.8, 64.2),
        (-51.5, 72.2), (-33.7, 76.3), (-5.7, 79.0), (26.9, 78.7), (44.1, 76.7), (59.2, 72.0),
        (70.2, 65.2), (79.0, 55.3), (85.9, 41.8), (88.7, 28.6), (88.7, 18.7), (86.0, 3.1),
        (80.3, -15.1), (65.9, -47.0), (63.2, -58.4), (63.9, -69.8), (72.6, -92.8), (76.1, -105.7),
        (77.0, -118.3), (74.1, -131.5), (68.4, -139.2), (65.3, -140.6), (60.7, -140.4), (55.7, -135.8),
        (50.0, -117.4), (43.8, -110.7), (36.1, -107.4), (28.7, -106.6), (20.4, -108.6), (16.9, -111.9)]
# 11-screw pickguard, y from the saddle line.
GUARD = [(65.0, -133.3), (62.8, -132.5), (59.4, -117.4), (54.9, -109.7), (47.2, -102.6), (37.6, -99.3),
         (28.1, -99.4), (16.6, -103.6), (15.7, -98.4), (11.5, -96.4), (-4.1, -95.3), (-12.8, -96.5),
         (-15.8, -99.0), (-16.1, -117.8), (-24.1, -121.3), (-29.1, -120.1), (-30.2, -116.2),
         (-26.3, -95.3), (-26.6, -78.1), (-28.5, -68.8), (-40.0, -36.9), (-41.9, -26.7), (-40.1, -12.3),
         (-37.3, -6.8), (-33.0, -2.2), (-23.2, 1.2), (-21.9, -4.9), (-19.5, -6.7), (18.6, -6.7),
         (20.6, -5.2), (21.2, 1.1), (32.4, 1.8), (44.1, 5.1), (52.7, 10.6), (69.9, 25.1), (74.5, 25.7),
         (79.0, 22.7), (81.0, 17.8), (79.3, 6.5), (72.3, -13.8), (59.8, -42.4), (56.1, -57.8),
         (57.2, -69.5), (67.1, -97.1), (69.6, -110.0), (69.4, -124.8)]
GUARD_SCREWS = [(65.0, -125.4), (-25.0, -116.3), (19.4, -98.3), (61.0, -92.2), (-27.7, -59.6), (56.9, -39.8),
                (-37.0, -31.3), (69.0, -12.0), (-28.1, -2.5), (23.5, -1.8), (74.8, 19.7)]
# Fender 6-in-line headstock, y from the nut, from the bass edge of the neck to the treble edge.
HEADSTOCK = [(-11.6, 0.0), (-12.0, -1.7), (-12.0, -5.9), (-12.5, -7.6), (-14.1, -10.1), (-18.2, -13.9),
             (-19.2, -16.9), (-19.0, -20.7), (-11.3, -45.7), (-3.6, -70.7), (4.1, -95.8), (6.0, -98.8),
             (9.9, -102.1), (15.0, -103.9), (18.8, -103.9), (23.9, -102.1), (27.2, -99.6),
             (28.2, -98.4), (30.4, -94.2), (31.0, -91.2), (31.0, -88.2), (29.7, -83.6), (27.7, -80.6),
             (24.7, -77.9), (20.5, -75.9), (18.9, -73.9), (18.8, -70.9), (22.0, -57.0), (25.1, -43.1),
             (26.4, -31.2), (25.5, -27.6), (21.7, -24.9), (18.8, -22.0), (15.5, -16.9), (13.1, -10.1),
             (12.0, -1.7), (11.6, 0.0)]
KNOBS = [(31.0, -16.4), (51.3, -4.9), (69.3, 11.4)]   # volume, tone, tone; y from the saddle line
JACK = (49.6, 32.3)                                   # output jack cup centre, y from the saddle line
TUNER_POSTS = [(8.7 - 3.98 * i, NUT_Y - 88.8 + 12.88 * i) for i in range(6)]   # low E first
NUT_STRING_X = [-9.6 + i * 3.84 for i in range(6)]
SADDLE_STRING_X = [-14.4 + i * 5.76 for i in range(6)]


def fret_y(n):
  """Return the y of fret ``n`` on the real 12-TET fret spacing."""
  return NUT_Y + SCALE * (1 - 2 ** (-n / 12))


def neck_half(y):
  """Return the half width of the neck at ``y``: 42 mm at the nut, 58 mm at the heel."""
  return 11.5 + 4.5 * (y - NUT_Y) / (HEEL_Y - NUT_Y)


def headstock_edge(y):
  """Return the x of the bass edge of the headstock at ``y``, where the tuner keys sit."""
  return -19 - (y - NUT_Y + 20.7) * 0.31


def spline(points, closed=False):
  """Return the SVG path data of a smooth Catmull-Rom curve through ``points``."""
  n = len(points)
  at = (lambda i: points[i % n]) if closed else (lambda i: points[min(max(i, 0), n - 1)])
  d = [f"M{points[0][0]:.1f},{points[0][1]:.1f}"]
  for i in range(n if closed else n - 1):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = at(i - 1), at(i), at(i + 1), at(i + 2)
    d.append(f"C{x1 + (x2 - x0) / 6:.1f},{y1 + (y2 - y0) / 6:.1f} {x2 - (x3 - x1) / 6:.1f},{y2 - (y3 - y1) / 6:.1f} "
             f"{x2:.1f},{y2:.1f}")
  return " ".join(d) + (" Z" if closed else "")
