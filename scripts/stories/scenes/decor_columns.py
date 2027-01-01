"""Bob Rivers 'Decorations' - vertical hook words on Matrix - ColL / Matrix - ColR (single words from the timing
data, never lyric lines).

    python matrix_scenes.py stories/scenes/decor_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
    (production ColL is 16x20: add --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml)

LIGHTS on 'lights', SANTA, the candy CANES in red / white, DECOR / ATION split across both on every 'decorations',
POWER / ZAP on 'power', FIRE in red, GLOW in green on 'radiation', HEY! on the shout, EASTER in pink, AMEN in gold
on both, WISE / MEN, DRUM, FA / LA trading sides on every 'fa'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from decor_common import BULB, DEEP, EASTER, FIRE, HOLLY, NIGHTB, SURF, TINSEL, WHITE, times  # noqa: E402

PREFIX = "decor_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    def pair(t, t2, t1, lt, rt, lc, rc):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on(cl, s, lt, t, t1, lc, DEEP)
        word_on(cr, s, rt, t2, t1, rc, DEEP)

    def one(t, t1, side, text, col):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on((cl, cr)[side], s, text, t, t1, col, DEEP)

    for n, t in enumerate(times(s, "decorat")):
        pair(t, t + 0.4, t + 1.6, "DECOR", "ATION", (FIRE, HOLLY)[n % 2], (HOLLY, FIRE)[n % 2])
    for t in times(s, "amen"):
        pair(t, t, t + 2.2, "AMEN", "AMEN", TINSEL, TINSEL)
    for t in times(s, "power"):
        pair(t, t + 0.4, t + 1.4, "POWER", "ZAP", WHITE, TINSEL)
    for n, t in enumerate(times(s, "fa")):
        one(t, t + 0.6, n % 2, ("FA", "LA")[n % 2], (SURF, FIRE)[n % 2])
    for t in times(s, "lights"):
        one(t, t + 1.2, 0, "LIGHTS", BULB)
    for t in times(s, "santa"):
        one(t, t + 1.2, 1, "SANTA", FIRE)
    for t in times(s, "canes"):
        pair(t, t, t + 1.2, "CANES", "CANES", FIRE, WHITE)
    for t in times(s, "fire"):
        one(t, t + 1.2, 0, "FIRE", FIRE)
    for t in times(s, "radiat"):
        one(t, t + 1.5, 1, "GLOW", (120, 255, 80))
    for t in times(s, "hey"):
        one(t, t + 1.2, 1, "HEY", WHITE)
    for t in times(s, "easter"):
        one(t, t + 1.2, 0, "EASTER", EASTER)
    for t in times(s, "wise"):
        pair(t, t + 0.3, t + 1.5, "WISE", "MEN", TINSEL, NIGHTB)
    for t in times(s, "drummer"):
        one(t, t + 1.2, 1, "DRUM", FIRE)
    s.windows = [(0.0, c.duration)]
