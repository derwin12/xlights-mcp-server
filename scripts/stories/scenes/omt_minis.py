"""One More Time - Matrix-mini-left / right (25x24 each, one stage): two workers dance as mirror twins and toss a
vest back and forth across the wall on every sung 'one more time'.

    python matrix_scenes.py stories/scenes/omt_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Intro: dark, a work lamp each. Groove on: they dance the shared plan, the right one mirrored and a half step behind.
Breakdown: snow, slow sway. Final: both in gold; a bow at the end.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import (BREAKDOWN, END, FILTERED, GOLD, GROOVE, HIVIS, HOOKS, PINK, STAGE, WHITE, dance,  # noqa: E402
                        omt, vest_at, vest_key, worker_key)

PREFIX = "omt_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    h = 20
    st_l, st_r = s.on(L), s.on(R)
    for st in (st_l, st_r):
        st.wash(0, end, STAGE, z=0, fade_in=1.5, fade_out=1.5)
    yl = ly + 12 - h / 2 - 1
    yr = ry + 12 - h / 2 - 1
    final = HOOKS[-1][0]
    dance(s, s, GROOVE[0], final, lx, yl, h, vest="orange", z=20)
    dance(s, s, GROOVE[0], final, rx, yr, h, vest="lime", flip=True, offset=1, z=20)
    dance(s, s, final, END[0], lx, yl, h, vest="gold", z=20)
    dance(s, s, final, END[0], rx, yr, h, vest="gold", flip=True, offset=1, z=20)
    s.pic(worker_key(s, "bow", h, "gold"), END[0], end, lx, yl, fade_out=1.0, z=20)
    s.pic(worker_key(s, "bow", h, "gold", flip=True), END[0], end, rx, yr, fade_out=1.0, z=20)
    # the tossed vest: left -> right, right -> left in turn
    for n, t in enumerate(omt(s, GROOVE[0], END[0])):
        v = vest_at(s, t)
        x0, x1 = (lx + 5, rx - 5) if n % 2 == 0 else (rx - 5, lx + 5)
        top = min(ly, ry) - 14
        s.glide(vest_key(s, v, 5, n), [(t, x0, yl - 4), (t + 0.4, (x0 + x1) / 2, top), (t + 0.8, x1, yl - 4)], z=30)
    for st in (st_l, st_r):
        st.snow(BREAKDOWN[0], FILTERED[0], count=3, speed=6, z=4)
        st.twinkle(final, END[1] - 0.3, (GOLD, WHITE, PINK, HIVIS), count=4, z=3)
    s.windows = [(0.0, end)]
