"""Pitbull 'Fireball' - vertical words on the column matrices Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/fireball_columns.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Matrix - ColL,Matrix - ColR" --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out ...

The hook words, one bold letter per row, pairs split across the columns: FIRE / BALL on 'fireball', ON / FIRE,
WALK / THIS WAY, DOWN and BACK on both in the bridge, FLAME / NAME / BABY on both. Long words scroll up the column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from fireball_common import DEEP, EMBER, GOLD, GREEN, RED, WHITE  # noqa: E402

PREFIX = "fb_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    words = c.words
    cl, cr = s.on(L), s.on(R)
    used = []

    def times(prefix, exact=False):
        return [t for w, t, _ in words if (w == prefix if exact else w.startswith(prefix))]

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    for t in times("fireball"):
        t1 = t + 1.6
        used.append((t, t1))
        word_on(cl, s, "FIRE", t, t1, GOLD, DEEP)
        word_on(cr, s, "BALL", t + 0.3, t1, RED, (80, 0, 0))
    pairs = (("on", "fire", "ON", "FIRE", WHITE, RED, RED, DEEP),
             ("walk", "way", "WALK", "THIS WAY", GOLD, DEEP, WHITE, RED))
    for lw, rw, lt, rt, lc, ls, rc, rs in pairs:
        for t in times(lw, exact=True):
            try:
                t2 = c.w(rw, t + 0.05)
            except KeyError:
                continue
            if t2 - t > 1.2:
                continue
            t1 = max(t + 1.2, t2 + 1.2)
            if not free(t, t1):
                continue
            used.append((t, t1))
            word_on(cl, s, lt, t, t1, lc, ls)
            word_on(cr, s, rt, t2, t1, rc, rs)
    for prefix, text, col, sh in (("flame", "FLAME", GOLD, DEEP), ("name", "NAME", WHITE, RED),
                                  ("down", "DOWN", EMBER, DEEP), ("back", "BACK", GREEN, (0, 80, 20)),
                                  ("baby", "BABY", RED, (90, 0, 0)), ("roof", "ROOF", EMBER, DEEP)):
        for t in times(prefix):
            t1 = t + 0.9
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
    s.windows = [(0.0, c.duration)]
