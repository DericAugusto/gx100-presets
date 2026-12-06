"""Drawing kit shared by the equipment blueprints: SVG primitives, sheet, dimensions, callouts.

Every sheet is A3 landscape (420 x 297 mm on paper, 4 units per mm), black lines on white.
Each drawn part is an SVG group with an ``id``, ``data-*`` attributes and a ``<title>``, and
the sheet carries a parts table as plain text, so the file reads well for people and for tools
that parse the SVG source.
"""
from html import escape

SHEET_W, SHEET_H = 1680, 1188
MARGIN = 24
INK = "#111"
GREY = "#666"
SANS = "font-family=\"DejaVu Sans, Helvetica, Arial, sans-serif\""
MONO = "font-family=\"DejaVu Sans Mono, Consolas, monospace\""

# Line weights (drawing units): outline, detail, thin (dimensions, leaders, hatching).
W_OUT, W_DET, W_THIN = 1.8, 1.0, 0.6

# Dash arrays: hidden edges, phantom (alternate position) lines.
HIDDEN = "6 3"
PHANTOM = "16 3 3 3 3 3"

DEFS = f"""
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9"
    markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1.5 L10 5 L0 8.5 z" fill="{INK}"/></marker>
  <marker id="dot" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5"
    markerUnits="userSpaceOnUse"><circle cx="5" cy="5" r="5" fill="{INK}"/></marker>
  <pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="{W_THIN}"/></pattern>
  <pattern id="mesh" width="6" height="6" patternUnits="userSpaceOnUse">
    <path d="M0 0 L6 6 M6 0 L0 6" stroke="#999" stroke-width="0.4"/></pattern>
</defs>"""

# Line end markers by name.
ENDS = {
  None: "",
  "arrow": ' marker-end="url(#arrow)"',
  "arrows": ' marker-start="url(#arrow)" marker-end="url(#arrow)"',
  "dot": ' marker-end="url(#dot)"',
}


# SVG primitives (coordinates in drawing units, written with one decimal) ----------------------

def _stroke(weight, dash, color=INK):
  dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
  return f'stroke="{color}" stroke-width="{weight}"{dash_attr}'


def line(x1, y1, x2, y2, weight=W_THIN, dash=None, color=INK, ends=None):
  """Return a straight line.

  :param dash: SVG dash array, for example :data:`HIDDEN`.
  :param ends: end markers, a key of :data:`ENDS`.
  """
  return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
          f'{_stroke(weight, dash, color)}{ENDS[ends]}/>')


def rect(x, y, w, h, weight=W_DET, fill="none", rx=0, dash=None):
  """Return a rectangle, top-left corner at (x, y)."""
  return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
          f'{_stroke(weight, dash)}/>')


def circle(cx, cy, r, weight=W_DET, fill="none", dash=None):
  """Return a circle."""
  return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {_stroke(weight, dash)}/>'


def ellipse(cx, cy, rx, ry, weight=W_DET, fill="none"):
  """Return an ellipse with horizontal and vertical radii ``rx``, ``ry``."""
  return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" '
          f'{_stroke(weight, None)}/>')


def polygon(points, weight=W_OUT, fill="none", dash=None):
  """Return a closed polygon through ``points`` ((x, y) pairs)."""
  pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
  return f'<polygon points="{pts}" fill="{fill}" {_stroke(weight, dash)}/>'


def path(d, weight=W_DET, fill="none", dash=None, ends=None):
  """Return a path from SVG path data ``d``.

  :param ends: end markers, a key of :data:`ENDS`.
  """
  return f'<path d="{d}" fill="{fill}" {_stroke(weight, dash)}{ENDS[ends]}/>'


def text(x, y, s, size=11, anchor="start", weight=400, mono=True, color=INK, rotate=None):
  """Return a text element; ``s`` is XML-escaped.

  :param rotate: angle in degrees around (x, y), if any.
  """
  font = MONO if mono else SANS
  turn = f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate is not None else ""
  return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" '
          f'text-anchor="{anchor}" {font}{turn}>{escape(str(s))}</text>')


# Sheet elements ------------------------------------------------------------------------------

def part(pid, name, kind, body, info=""):
  """Wrap the drawing of one physical part in a group that names it.

  :param pid: unique SVG id, lowercase with dashes (for example ``gx-input``).
  :param name: name as printed on the device (for example ``INPUT``).
  :param kind: part family: jack, knob, switch, footswitch, button, led, screen, pedal, pickup...
  :param body: SVG of the part.
  :param info: one line on what it does, kept in the ``<title>`` tooltip.
  """
  tip = f"{name}: {info}" if info else name
  return (f'<g id="{pid}" data-name="{escape(name)}" data-kind="{kind}">'
          f'<title>{escape(tip)}</title>{body}</g>')


def view_label(x, y, name, scale=None):
  """Return the underlined view name centred on x, for example ``FRONT VIEW (1:5)``."""
  label = f"{name} ({scale})" if scale else name
  half = len(label) * 7.6 / 2
  return text(x, y, label, 13, "middle", 700) + line(x - half, y + 4, x + half, y + 4)


def dim(x1, y1, x2, y2, label, offset=20, size=10):
  """Return a dimension between two points: extension lines, arrowed line and label.

  :param offset: distance of the arrowed line from the segment, perpendicular to it: for a
    segment drawn left to right a positive offset is above it, for one drawn top to bottom a
    positive offset is to its right.
  """
  dx, dy = x2 - x1, y2 - y1
  length = (dx * dx + dy * dy) ** 0.5 or 1
  nx, ny = dy / length, -dx / length
  ax, ay, bx, by = x1 + nx * offset, y1 + ny * offset, x2 + nx * offset, y2 + ny * offset
  sign = 1 if offset >= 0 else -1
  extensions = "".join(line(px + nx * 3 * sign, py + ny * 3 * sign, qx + nx * 4 * sign, qy + ny * 4 * sign)
                       for px, py, qx, qy in ((x1, y1, ax, ay), (x2, y2, bx, by)))
  mx, my = (ax + bx) / 2, (ay + by) / 2
  if abs(dx) < abs(dy):
    label_el = text(mx - 3, my, label, size, "middle", rotate=-90)
  else:
    label_el = text(mx, my - 3, label, size, "middle")
  return f'<g class="dimension">{extensions}{line(ax, ay, bx, by, ends="arrows")}{label_el}</g>'


def callout(n, x, y, tx, ty, r=10):
  """Return a numbered balloon at (tx, ty) with a leader ending in a dot on the part at (x, y)."""
  dx, dy = x - tx, y - ty
  length = (dx * dx + dy * dy) ** 0.5 or 1
  sx, sy = tx + dx / length * r, ty + dy / length * r
  return (f'<g class="callout" data-ref="{n}">{line(sx, sy, x, y, ends="dot")}'
          f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{W_DET}"/>'
          f'{text(tx, ty + 4, n, 11 if len(str(n)) < 3 else 9, "middle", 700)}</g>')


def centre_line(x1, y1, x2, y2):
  """Return a dash-dot centre line."""
  return line(x1, y1, x2, y2, dash="18 4 3 4")


def table(x, y, title, header, rows, widths, row_h=15, size=9.5):
  """Return a ruled table with its top-left corner at (x, y).

  :param header: column titles.
  :param rows: row tuples of strings; a cell too long for its column is not wrapped, so keep
    the text short or widen the column.
  :param widths: column widths in drawing units.
  :returns: (svg, height).
  """
  total = sum(widths)
  out = [f'<g class="table" data-title="{escape(title)}">',
         f'<rect x="{x}" y="{y}" width="{total}" height="{row_h + 4}" fill="#e9e9e9" stroke="{INK}" stroke-width="{W_DET}"/>',
         text(x + total / 2, y + row_h - 1, title, 11, "middle", 700)]
  top = y + row_h + 4
  for i, row in enumerate([header] + list(rows)):
    ry = top + i * row_h
    weight = 700 if i == 0 else 400
    out.append(f'<rect x="{x}" y="{ry}" width="{total}" height="{row_h}" fill="{"#f4f4f4" if i == 0 else "#fff"}" '
               f'stroke="{INK}" stroke-width="{W_THIN}"/>')
    cx = x
    for cell, w in zip(row, widths):
      out.append(text(cx + 4, ry + row_h - 4, cell, size, "start", weight))
      cx += w
  cx = x
  for w in widths[:-1]:
    cx += w
    out.append(f'<line x1="{cx}" y1="{top}" x2="{cx}" y2="{top + (len(rows) + 1) * row_h}" stroke="{INK}" stroke-width="{W_THIN}"/>')
  out.append("</g>")
  return "".join(out), row_h + 4 + (len(rows) + 1) * row_h


def notes(x, y, title, lines, size=9.5, line_h=13):
  """Return a title and a list of note lines, top-left at (x, y).

  :returns: (svg, height).
  """
  out = [text(x, y, title, 11, "start", 700)]
  out += [text(x, y + (i + 1) * line_h + 2, note, size) for i, note in enumerate(lines)]
  return "".join(out), (len(lines) + 1) * line_h + 2


def title_block(name, model, sheet, scale, date, sources):
  """Return the title block (380 x 96) in the bottom right corner of the sheet.

  :param sheet: sheet number, for example ``1/4``.
  """
  w, h = 380, 96
  x, y = SHEET_W - MARGIN - w, SHEET_H - MARGIN - h
  rows = [("TITLE", name), ("MODEL", model), ("SCALE", scale), ("DATE", date), ("SOURCES", sources)]
  out = [f'<g id="title-block"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="{W_OUT}"/>']
  for i, (k, v) in enumerate(rows):
    ry = y + i * (h - 16) / len(rows)
    out.append(f'<line x1="{x}" y1="{ry:.1f}" x2="{x + w}" y2="{ry:.1f}" stroke="{INK}" stroke-width="{W_THIN}"/>')
    out.append(text(x + 6, ry + 12, k, 8, weight=700))
    out.append(text(x + 70, ry + 12, v, 9.5 if i else 11, weight=700 if i == 0 else 400))
  out.append(f'<line x1="{x + 64}" y1="{y}" x2="{x + 64}" y2="{y + h - 16}" stroke="{INK}" stroke-width="{W_THIN}"/>')
  out.append(f'<line x1="{x}" y1="{y + h - 16}" x2="{x + w}" y2="{y + h - 16}" stroke="{INK}" stroke-width="{W_THIN}"/>')
  out.append(text(x + w / 2, y + h - 4, f"gx100-presets  |  sheet {sheet}  |  original drawing", 8, "middle"))
  out.append("</g>")
  return "".join(out)


def sheet(title, description, body, block):
  """Return the complete SVG document: white A3 sheet with border, drawing body and title block.

  :param title: document title (``<title>``).
  :param description: plain-text summary of what the sheet shows (``<desc>``), written for
    readers of the SVG source: list the views and the main parts.
  :param body: SVG of the views, tables and notes.
  :param block: :func:`title_block` arguments.
  """
  return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SHEET_W} {SHEET_H}" '
          f'width="{SHEET_W}" height="{SHEET_H}" stroke-linecap="round" stroke-linejoin="round">'
          f'<title>{escape(title)}</title><desc>{escape(description)}</desc>{DEFS}'
          f'<rect width="{SHEET_W}" height="{SHEET_H}" fill="#fff"/>'
          f'<rect x="{MARGIN}" y="{MARGIN}" width="{SHEET_W - 2 * MARGIN}" height="{SHEET_H - 2 * MARGIN}" '
          f'fill="none" stroke="{INK}" stroke-width="{W_OUT}"/>'
          f'{body}{title_block(**block)}</svg>\n')
