"""Boney M. 'Rivers of Babylon' - Eaves - Icicles (172x16, --overlay): the river along the roofline.

    python matrix_scenes.py stories/scenes/rob_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ

  each 'river'      a band of rolling water runs the length of the eaves for two bars, the schooner sailing along it
  each 'wept'       rain falls from the eaves (drops sliding down the icicles)
  the last hook     the schooner sails the eaves once more on its last 'river', gold sparks trailing
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_common import SUN, art, times, water  # noqa: E402

PREFIX = "rob_icicles"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    end = c.duration - 0.3
    bt = art(s, "boat", 1)
    bw, bh = s.size(bt)
    rivers = times(s, "river")
    for k, t in enumerate(rivers):
        bars = c.bars_in(t + 0.5, t + 6)
        q = min(end, bars[1] if len(bars) > 1 else t + 4)
        a = t - 0.1
        if any(not (q <= p or a >= r) for p, r in wins):
            continue
        tt, j = a, 0
        while tt < q - 0.05:
            qq = min(q, tt + 0.15)
            s.pic(water(s, W, 5, (j % 12) / 12, key="iw"), tt, qq, W / 2, 2.5, fade_in=0.3 if j == 0 else 0,
                  fade_out=0.3 if qq >= q else 0, z=18)
            tt, j = qq, j + 1
        flip = bool(k % 2)
        boat = art(s, "boat", 1, flip=flip)
        x0, x1 = (-bw / 2, W + bw / 2) if not flip else (W + bw / 2, -bw / 2)
        s.pic(boat, a, q, x0, 5 + bh / 2 - 4, to=(x1, 5 + bh / 2 - 4), z=20)
        if k == len(rivers) - 1:
            dot = s.drawn("rob_ispark", 1, 1, lambda d, im: d.point((0, 0), fill=SUN + (255,)))
            for i in range(18):
                f = (i + 0.5) / 18
                ti = a + (q - a) * f
                x = x0 + (x1 - x0) * f
                s.glide(dot, [(ti, x, 6), (ti + 0.8, x + (1 if i % 2 else -1), H)], z=19)
        wins.append((a, q))
    dr = art(s, "drop", 1)
    for t in times(s, "wept"):
        a, q = t - 0.05, min(end, t + 2.2)
        if any(not (q <= p or a >= r) for p, r in wins):
            continue
        for i in range(24):
            ti = a + 0.08 * i
            x = 3 + (i * 37) % (W - 6)
            s.glide(dr, [(ti, x, -2), (ti + 0.9, x, H + 2)], z=18)
        wins.append((a, q))
    s.windows = wins
