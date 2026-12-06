# Test fixtures

A sample rig and library with the layout of the real ones, so the tests of library code (bank map,
settings, rig rules, context, calibration, corrections, protected memories, sources) do not depend on
the folders of `rigs/` and `presets/`:
- [`rigs/2026-01-01-sample/`](rigs/2026-01-01-sample/rig.json): [`rig.json`](rigs/2026-01-01-sample/rig.json) and
  [`calibration.md`](rigs/2026-01-01-sample/calibration.md).
- [`presets/2026-01-01-sample/`](presets/2026-01-01-sample/bank-map.md): bank map (naming the sample
  rig), corrections, one presets file and its tone research
  [`tones/sample.md`](presets/2026-01-01-sample/tones/sample.md).
