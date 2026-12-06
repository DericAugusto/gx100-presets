"""Draw the technical blueprints: the GX-100 into ``knowledge/gx100/blueprints/`` (any fork keeps it),
the devices of one rig (guitar, amp, wah) into that rig's ``blueprints/`` folder.

Run ``python tools/make_blueprints.py``. Each device module in ``tools/blueprints/`` has a
``FILE`` name and a ``draw()`` function returning a complete SVG document.
"""
from pathlib import Path

from blueprints import gx100, marshall, stratocaster, vox_wah

ROOT = Path(__file__).resolve().parent.parent
PEDAL_OUT = ROOT / "knowledge" / "gx100" / "blueprints"
RIG_OUT = ROOT / "rigs" / "2026-12-06-deric-augusto" / "blueprints"  # the rig these devices belong to
DEVICES = ((gx100, PEDAL_OUT), (marshall, RIG_OUT), (stratocaster, RIG_OUT), (vox_wah, RIG_OUT))  # sheets 1/4-4/4


def main():
  for device, folder in DEVICES:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / device.FILE).write_text(device.draw(), encoding="utf-8")
    print(folder / device.FILE)


if __name__ == "__main__":
  main()
