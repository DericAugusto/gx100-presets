"""Write the preset sheet of PRESETS.json requests: matrix, each preset explained, rig and live use.

The sheet is generated from the same requests the build uses, so its values are always the built
ones. Optional request keys used only here: ``title``, ``setup`` (list of lines). Optional preset
keys: ``song``, ``guitar``, ``live`` (strings), with ``notes`` and ``source``.
"""
import os
import pathlib

import gx100
import knowledge

ROOT = pathlib.Path(__file__).resolve().parent.parent

RIG_SETUP = (
  "Strat -> Vox wah INSTRUMENT (`Vox #7`); wah AMPLIFIER (`Vox #6`) -> GX-100 INPUT (`GX-100 #28`); "
  "GX-100 OUTPUT L/MONO (`GX-100 #30`) -> Marshall FX RETURN (`MG100DFX #27`).",
  "GX-100: OUTPUT SELECT TUBE COMBO 112 RETURN, OUTPUT SETTING -10 dBu, INPUT SETTINGS GUITAR "
  "(SENS so the yellow peak just flashes).",
  "Marshall: FX LEVEL switch -10dBV (`MG100DFX #29`), EFFECTS LOOP MIX fully clockwise (`#19`), FX LEVEL "
  "knob and REVERB at 0 (`#17`, `#18`), FDD off (`#21`); loudness with MASTER (`#20`).",
  "The presets set the expression pedal per memory: in SYSTEM > CONTROL FUNCTION (or [CTL/EXP]) the "
  "PREF of EXP1, EXP1 SW and CTL1 must be MEMORY, otherwise the system functions apply.",
)

CONTROLS = (
  "BANK DOWN / BANK UP (`GX-100 #18`, `#19`) choose the bank (U01-U50); switches 1-4 (`#21-24`) choose "
  "the memory: a song with several sounds uses consecutive memories of one bank.",
  "CTL1 (`GX-100 #25`) switches the effect(s) named in the CTL1 column on or off within the memory "
  "(toggle). The LED shows the state; changing memory resets it.",
  "CTL2/TUNER (`#20`): tuner (long press: manual mode, kept from the template).",
  "EXP1 (`GX-100 #17`) is a volume pedal (FOOT VOLUME) in every memory: toe down = full volume. Keep it "
  "toe down when changing memory; use it for swells and fades. The toe switch is off, so pressing the "
  "pedal hard does nothing.",
  "Vox V847-A wah (real pedal, before the GX-100): rock it where a preset says so; park it fully "
  "back (or step it off) everywhere else. Memories with a fixed wah tone use the GX-100's own WAH "
  "block, so the Vox stays off for those.",
)

LOADING = (
  "Back up the pedal first: LIBRARIAN [Import] > [GX-100].",
  "LIBRARIAN [Import] > [FILE] > this `.tsl`: it appears as a liveset holding only these memories.",
  "A full library file (200 memories): [Export] > this liveset > [GX-100] writes all of them; memory "
  "200 and the TEST slots are copies of the backup, unchanged. A partial file: drag its memories onto "
  "their slots of the GX-100 list (red area = overwrite), never onto U50-4 (memory 200, the user's own).",
  "Play each preset at rehearsal volume and note corrections per slot (`knowledge/rig-calibration.md`).",
)

RARE_USE = 4  # effects used in at most this many presets are listed with their slots


def _unheard(presets):
  """Return the effects used that were verified only against Tone Studio, never on the pedal."""
  slots = {}
  for p in presets:
    for effect in p["effects"]:
      if gx100.EFFECTS[effect["type"]].get("source") != "hardware":
        slots.setdefault(effect["type"], []).append(knowledge.slot_label(p["slot"]))
  return [f"{name} ({', '.join(labels)})" if len(labels) <= RARE_USE else f"{name} ({len(labels)} presets)"
          for name, labels in sorted(slots.items())]


def _value(value):
  """Return a parameter value as sheet text (signed numbers keep their sign)."""
  return f"{value:+d}" if isinstance(value, int) and value < 0 else str(value)


def _chain(effects):
  """Return the chain as one line; effects that start off are in parentheses."""
  return " > ".join(e["type"] if e.get("on", True) else f"({e['type']})" for e in effects)


def _switches(controls, source):
  """Return what a footswitch toggles, or a dash."""
  toggled = [s["toggle"] for s in controls.get("switches", []) if s["source"] == source]
  return " + ".join(toggled) or "-"


def _link(source, out_dir):
  """Return a markdown link to a source file, relative to the sheet folder."""
  path = source.partition("#")[0]
  return f"[{path}]({os.path.relpath(ROOT / path, out_dir)})"


def _bank_overview(presets):
  """Return the bank table: what switches 1-4 select in each bank built."""
  banks = {}
  for p in presets:
    label = knowledge.slot_label(p["slot"])
    banks.setdefault(label[:3], {})[int(label[-1])] = p["name"]
  out = ["| Bank | 1 | 2 | 3 | 4 |", "|---|---|---|---|---|"]
  for bank, names in sorted(banks.items()):
    out.append(f"| {bank} | " + " | ".join(names.get(i, "-") for i in range(1, 5)) + " |")
  return out


def _preset_section(p, out_dir):
  """Return the section of one preset: explanation, controls and its effect table."""
  controls = p.get("controls", {})
  out = ["", f"## {knowledge.slot_label(p['slot'])} {p['name']}"]
  for label, key in (("Song and part", "song"), ("Guitar", "guitar"), ("Why", "notes"),
                     ("Live", "live")):
    if p.get(key):
      out.append(f"- **{label}:** {p[key]}")
  if p.get("source"):
    out.append(f"- **Research:** {_link(p['source'], out_dir)}")
  if controls:
    out.append(f"- **Controls:** CTL1 toggles {_switches(controls, 'CTL1')}; EXP1 "
               f"{controls.get('exp1', 'template')}; toe switch {controls.get('exp1_sw', 'template')}.")
  out += ["", "| # | Effect | At load | Settings |", "|---|---|---|---|"]
  for index, effect in enumerate(p["effects"], 1):
    settings = ", ".join(f"{k} {_value(v)}" for k, v in effect.get("params", {}).items())
    out.append(f"| {index} | {effect['type']} | {'on' if effect.get('on', True) else 'off'} | "
               f"{settings} |")
  return out


def render(requests, out_dir, title=None):
  """Return the preset sheet of one or several PRESETS.json requests as markdown.

  :param requests: parsed PRESETS.json, or a list of them (presets are listed in slot order).
  :param out_dir: folder of the sheet, for relative links.
  :param title: default the single request's ``title``, else a library title.
  """
  requests = [requests] if isinstance(requests, dict) else requests
  presets = sorted((p for r in requests for p in r["presets"]), key=lambda p: p["slot"])
  if title is None:
    title = requests[0].get("title", "GX-100 presets") if len(requests) == 1 else "GX-100 library"
  setup = []
  for request in requests:
    setup += [line for line in request.get("setup", []) if line not in setup]
  out = [f"# {title}", "", f"{len(presets)} presets. Banks and switches:", "", *_bank_overview(presets)]
  out += ["", "## Matrix", "| Slot | Name | Song and part | Guitar | Chain ((x) = off at load) | CTL1 | EXP1 |",
          "|---|---|---|---|---|---|---|"]
  for p in presets:
    controls = p.get("controls", {})
    out.append(f"| {knowledge.slot_label(p['slot'])} | {p['name']} | {p.get('song', '')} | "
               f"{p.get('guitar', '')} | {_chain(p['effects'])} | {_switches(controls, 'CTL1')} | "
               f"{controls.get('exp1', 'template')} |")
  out += ["", "## Loading into the GX-100", *[f"{i}. {line}" for i, line in enumerate(LOADING, 1)]]
  out += ["", "## Rig settings", *[f"- {line}" for line in RIG_SETUP + tuple(setup)]]
  out += ["", "## Footswitches and pedals", *[f"- {line}" for line in CONTROLS]]
  unheard = _unheard(presets)
  if unheard:
    out += ["", "## Effects to check first",
            "Parameters verified against BOSS TONE STUDIO but not yet heard on this pedal (`source` in "
            "`spec/effects.json`); if one sounds wrong, note the slot: " + "; ".join(unheard) + "."]
  for p in presets:
    out += _preset_section(p, out_dir)
  return "\n".join(out) + "\n"
