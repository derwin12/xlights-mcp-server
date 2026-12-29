"""Chicken Techno - Matrix - ColL / Matrix - ColR (ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/chicken_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml --out SEQ

Drops: on each cluck an egg (every 3rd a feather) shoots up a column, left / right in turn; BAWK on the left and
BAWK on the right every 4 bars. Groove: chicks climb the columns on the beats. Breaks: feathers drift down.
Outro: a string of Christmas lights down each column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from chicken_common import BREAKS, BUILDS, CHICK, CYAN, DEEP, DROPS, MAGENTA, OUTRO, art, clucks, piece  # noqa: E402

PREFIX = "chicken_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    cl, cr = s.on(L), s.on(R)
    for a, b in DROPS:
        for n, t in enumerate(clucks(s, a, b)):
            st = (cl, cr)[n % 2]
            st.glide(piece(s, n), [(t, st.W / 2, st.H + 3), (t + 0.8, st.W / 2, -3)], z=20)
        for k, t in enumerate(c.bars_in(a, b)[::4]):
            word_on(cl, s, "BAWK", t, t + 1.4, (CHICK, MAGENTA)[k % 2], DEEP)
            word_on(cr, s, "BAWK", t + 0.3, t + 1.6, (CYAN, CHICK)[k % 2], DEEP)
    for a, b in BUILDS:
        for n, t in enumerate(c.beats_in(a, b)):
            st = (cl, cr)[n % 2]
            st.glide(art(s, "chick"), [(t, st.W / 2, st.H + 3), (t + 1.0, st.W / 2, st.H / 2)], z=20)
    for a, b in BREAKS:
        for n, t in enumerate(c.beats_in(a, b)):
            st = (cl, cr)[n % 2]
            x = st.W / 2 + (-3, 3)[n // 2 % 2]
            st.glide(art(s, "feather"), [(t, x, -2), (t + 0.6, x + 2, st.H / 2), (t + 1.2, x - 1, st.H + 2)], z=20)
    a = OUTRO[0]
    cols = ((230, 20, 30), (20, 200, 60), (255, 190, 30))
    for st in (cl, cr):
        for i in range(int(st.H // 3)):
            col = cols[i % 3]
            bulb = s.drawn(f"ck_bulb{i % 3}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1], fill=col + (255,)))
            st.pic(bulb, a + i * 0.15, end, st.W / 2 + (-1, 1)[i % 2], 2 + i * 3, fade_in=0.2, fade_out=1.0, z=20)
    s.windows = [(0.0, c.duration)]
