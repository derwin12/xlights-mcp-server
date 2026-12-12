"""'This Is Halloween' - a witch on her broom flies along the eaves (--overlay on Eaves - Icicles, 172x16): on the
first 'this' of each hook run she crosses the whole house, left to right then right to left on the next run, a
toxic-green glitter trail falling behind her (the broom's bristles trail behind).

    python matrix_scenes.py stories/scenes/hlw_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import TOXIC, WHITE, art, choruses  # noqa: E402

PREFIX = "hlw_icicles"


def build(s):
    W, H = s.W, s.H
    wins = []
    dot = s.drawn("hlw_glit", 1, 1, lambda d, im: d.point((0, 0), fill=WHITE + (255,)))
    dot2 = s.drawn("hlw_glit2", 1, 1, lambda d, im: d.point((0, 0), fill=TOXIC + (255,)))
    for k, h in enumerate(choruses(s)):
        if not h["santa"]:
            continue
        t = h["santa"][0] - 0.3
        flip = bool(k % 2)
        team = art(s, "witch", 1, flip=not flip)     # the sprite faces left
        tw, th = s.size(team)
        dur = 3.0
        x0, x1 = (-tw / 2, W + tw / 2) if not flip else (W + tw / 2, -tw / 2)
        s.glide(team, [(t, x0, 6), (t + dur * 0.5, (x0 + x1) / 2, 5), (t + dur, x1, 7)], z=20)
        for j in range(14):                                  # glitter falling from the broom's path
            f = (j + 0.5) / 14
            tj = t + dur * f
            x = x0 + (x1 - x0) * f + (-tw / 2 + 4 if not flip else tw / 2 - 4)
            s.glide((dot, dot2)[j % 2], [(tj, x, 9), (tj + 0.9, x + (1 if j % 2 else -1), H)], z=18)
        wins.append((t, t + dur + 0.9))
    s.windows = wins
