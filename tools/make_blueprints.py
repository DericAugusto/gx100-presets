"""Draw the technical blueprints of the rig's equipment into ``knowledge/blueprints/``.

Run ``python tools/make_blueprints.py``. Each device module in ``tools/blueprints/`` has a
``FILE`` name and a ``draw()`` function returning a complete SVG document.
"""
from pathlib import Path

from blueprints import gx100, marshall, stratocaster, vox_wah

OUT = Path(__file__).resolve().parent.parent / "knowledge" / "blueprints"
DEVICES = (gx100, marshall, stratocaster, vox_wah)   # sheet order: 1/4 to 4/4


def main():
  OUT.mkdir(parents=True, exist_ok=True)
  for device in DEVICES:
    (OUT / device.FILE).write_text(device.draw(), encoding="utf-8")
    print(OUT / device.FILE)


if __name__ == "__main__":
  main()
