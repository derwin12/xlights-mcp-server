"""KISS 'Rock And Roll All Nite' - our own car on the mega trees (user 2026-12-14: "create a new car to drive thru the
tree ... make it big enough you can see it .. and keep it higher up on the tree"). Replaces the clip-art car in
kiss_tree_extras (which keeps the dark wash under it). --overlay, cuts nothing:

    python matrix_scenes.py stories/scenes/kiss_tree_car.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_car.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  a red hot rod with a Christmas tree tied on the roof (kiss_common.car) drives left to right across the tree, up high,
  on 'drive' .. 'wild' (verse 1 and 1:37), then back right to left lower down on 'drive' .. 'crazy'; wheels turning, a hop on
  each beat, exhaust puffs behind it
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image  # noqa: E402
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
    p2 = part("pre2")[0] + 6.8 - 0.05                 # guitar Santa comes up at pre2 + 6.8 (kiss_tree_extras)
    passes = []
    # verse 1 and pre-chorus 2 (user: "also around 1:37"): 'drive' .. 'wild' left to right up high, then
    # 'drive' .. 'crazy' back right to left, lower (user 2026-12-14)
    for w0, w1, limit in ((30.0, b, b + 1.5), (96.0, p2, p2)):
        dv = times(s, "drive", w0, w1)
        if len(dv) < 2:
            continue
        wild_end = (times(s, "wild", dv[0], dv[1]) or [dv[1] - 0.3])[0] + 0.6
        crazy_end = min(limit, (times(s, "crazy", dv[1], dv[1] + 3) or [dv[1] + 0.8])[0] + 1.0)
        passes += [(dv[0] - 0.1, min(wild_end, dv[1] - 0.15), H * 0.4, 1), (dv[1] - 0.1, crazy_end, H * 0.62, -1)]
    beats = c.beats
    for t0, t1, y, way in passes:
        n = max(1, int((t1 - t0) / 0.1))
        for i in range(n):
            p, q = t0 + i * 0.1, t0 + (i + 1) * 0.1
            f = i / max(1, n - 1)
            hop = -1 if any(0 <= p - t < 0.1 for t in beats) else 0
            x = -cw / 2 + f * (W + cw) if way > 0 else W + cw / 2 - f * (W + cw)
            key = C.car(s, cw, FY, i)
            if way < 0:
                key = s.image(f"kiss_carL{cw}_{i % 4}", s.images[key].transpose(Image.FLIP_LEFT_RIGHT))
            s.pic(key, p, q, x, y + hop, z=20)
            if i % 3 == 0:
                s.ring(p, x - way * (cw / 2 + 1), y + cw * 0.25 * FY, (150, 150, 160), r=2, width=1, dur=0.3, z=19)
