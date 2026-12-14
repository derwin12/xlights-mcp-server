"""KISS 'Rock And Roll All Nite' - our own car on the mega trees (user 2026-12-14: "create a new car to drive thru the
tree ... make it big enough you can see it .. and keep it higher up on the tree"). Replaces the clip-art car in
kiss_tree_extras (which keeps the dark wash under it). --overlay, cuts nothing:

    python matrix_scenes.py stories/scenes/kiss_tree_car.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_car.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  a red hot rod with a Christmas tree tied on the roof (kiss_common.car) drives left to right across the tree on the
  verse's last two 'drive's, wheels turning, a hop on each beat, exhaust puffs behind it
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import part, times  # noqa: E402

PREFIX = "kiss_tree_car"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    FY = round(0.7 * H / W, 2)
    cw = round(W * 0.6)
    s.windows = [(0.0, 0.0)]
    a, b = part("v1")
    dv = times(s, "drive", 30.0, b)
    t0, t1 = (dv[0] - 0.1, min(b - 0.05, dv[-1] + 0.6)) if dv else (31.0, 35.2)
    y = H * 0.4
    beats = c.beats_in(t0, t1)
    n = max(1, int((t1 - t0) / 0.1))
    for i in range(n):
        p, q = t0 + i * 0.1, t0 + (i + 1) * 0.1
        f = i / max(1, n - 1)
        hop = -1 if any(0 <= p - t < 0.1 for t in beats) else 0
        x = -cw / 2 + f * (W + cw)
        s.pic(C.car(s, cw, FY, i), p, q, x, y + hop, z=20)
        if i % 3 == 0:
            s.ring(p, x - cw / 2 - 1, y + cw * 0.25 * FY, (150, 150, 160), r=2, width=1, dur=0.3, z=19)
