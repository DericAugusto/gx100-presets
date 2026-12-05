# GX-100 .tsl format (decoded)

- File = JSON: `name`, `formatRev` ("0000"), `device` ("GX-100"), `data` = [[up to 200 memories]].
- Memory = `{"memo": "...", "paramSet": {"User_patch%<block>": ["hex", ...]}}`; each value is a 7-bit byte as 2-digit hex.
- Blocks (43): `common` (129 B, bytes 0-15 = ASCII name), `led` (28), `assign(1..20)` (45, byte0 = enable), `efct` (62), `fxItem(1..20)` (179).
- fxItem: byte0 type id (0-82), byte1 on/off, byte2 duplication number, then 44 params x 4 bytes (one nibble per byte, MSB first). Stored value = signed value + 32768.
- efct: [0-1] memory level, [2-5] BPM x10, [6] key, [7-8] amp ctl, [9] carryover, [10] tempo hold, [11] input sens, [12] chain head (+1), [13..61] next-item links (+1, 0 ends).
- Limits: 15 effects, max 9 of same type, 2 AIRD PREAMP, one DIVIDER/PHRASE LOOP/SEND-RETURN. Parallel order: pre, DIVIDER, A, SPLITTER, B, MIXER, post.
- Param slot order per effect = Roland Parameter Guide TARGET list order. Verified only for: COMPRESSOR, X DISTORTION, AIRD PREAMP, NOISE SUPPRESSOR, PARAMETRIC EQ, ANALOG DELAY, REVERB.
- Observed (not documented) ranges: DELAY TIME up to 2010, ANALOG DELAY TIME up to 1210.
