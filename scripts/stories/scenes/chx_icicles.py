"""Jonas Brothers 'Coming Home This Christmas' - the blue train runs along the eaves (--overlay on Eaves - Icicles,
172x16): on every title line ('coming ... home') a train crosses the whole house, left to right then right to left
on the next line, brass sparks dropping from the wheels; on the last 'coming' it climbs up off the eaves into the
sky (the video's flying train). The native icicle looks show between trains.

    python matrix_scenes.py stories/scenes/chx_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import BRASS, WARM, lines, times, train  # noqa: E402

PREFIX = "chx_icicles"


def build(s):
    W, H = s.W, s.H
    wins = []
    dot = s.drawn("chx_ispark", 1, 1, lambda d, im: d.point((0, 0), fill=BRASS + (255,)))
    dot2 = s.drawn("chx_ispark2", 1, 1, lambda d, im: d.point((0, 0), fill=WARM + (255,)))
    last = (times(s, "coming") or [1e9])[-1]
    for k, (a, b, th) in enumerate(lines(s)):
        if a > last - 1:
            break
        flip = bool(k % 2)
        tr = train(s, cars=3, flip=flip)
        tw, tht = s.size(tr)
        t, dur = a, 3.2
        x0, x1 = (-tw / 2, W + tw / 2) if not flip else (W + tw / 2, -tw / 2)
        s.glide(tr, [(t, x0, 4), (t + dur, x1, 4)], z=20)
        for j in range(16):
            f = (j + 0.5) / 16
            tj = t + dur * f
            x = x0 + (x1 - x0) * f + (-tw / 2 + 3 if not flip else tw / 2 - 3)
            s.glide((dot, dot2)[j % 2], [(tj, x, 9), (tj + 0.8, x + (1 if j % 2 else -1), H)], z=18)
        wins.append((t, t + dur + 0.8))
    if last < 1e9:
        t = last - 0.4
        tr = train(s, cars=3)
        tw, tht = s.size(tr)
        s.glide(tr, [(t, -tw / 2, 10), (t + 1.6, W * 0.45, 6), (t + 3.0, W * 0.8, -tht)], z=20)
        for j in range(22):
            tj = t + 0.1 * j
            x = (-tw / 2 + (W * 0.8 + tw / 2) * (tj - t) / 3.0) - tw / 2
            s.glide((dot, dot2)[j % 2], [(tj, x, 8), (tj + 0.9, x - 2, H)], z=18)
        wins.append((t, t + 3.6))
    s.windows = wins
