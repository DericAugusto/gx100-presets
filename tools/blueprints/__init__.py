"""Technical blueprints of the rig's equipment: ``kit`` (shared drawing kit) and one module per device.

Each device module has a ``FILE`` name and a ``draw()`` function returning the SVG document;
``make_blueprints.py`` writes the GX-100 to ``knowledge/gx100/blueprints/`` and the others to
the rig's ``rigs/<date>-<owner>/blueprints/``.
"""
