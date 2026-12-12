"""'You Spin Me Round x Big and Chunky' - vertical words on Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/spin_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out SEQ

Hook words, one bold letter per row, split across the columns: WANT / LOVE, SPIN / ROUND, WALK / TALK, BIG / CHUNKY
(on 'chunky'), PLUMPY on both, SAY / NAME. Long words scroll up the column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from spin_common import CYAN, DEEP, GOLD, PINK, PURPLE, RED, WHITE  # noqa: E402

PREFIX = "spin_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def times(prefix):
        return [t for w, t, _ in c.words if w.startswith(prefix)]

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    pairs = (("want", "love", "WANT", "LOVE", GOLD, RED), ("spin", "round", "SPIN", "ROUND", CYAN, PINK),
             ("walk", "talk", "WALK", "TALK", GOLD, PINK), ("say", "name", "SAY", "NAME", GOLD, RED))
    for lw, rw, lt, rt, lc, rc in pairs:
        for t in times(lw):
            try:
                t2 = c.w(rw, t + 0.05)
            except KeyError:
                continue
            if t2 - t > 2.0:
                continue
            t1 = max(t + 1.0, t2 + 0.8)
            if not free(t, t1):
                continue
            used.append((t, t1))
            word_on(cl, s, lt, t, t1, lc, DEEP)
            word_on(cr, s, rt, t2, t1, rc, DEEP)
    for prefix, lt, rt, lc, rc in (("chunky", "BIG", "CHUNKY", PURPLE, GOLD), ("plumpy", "PLUMPY", "PLUMPY", PINK, PINK)):
        for t in times(prefix):
            t1 = t + 0.6
            if not free(t, t1):
                continue
            used.append((t, t1))
            word_on(cl, s, lt, t, t1, lc, DEEP)
            word_on(cr, s, rt, t, t1, rc, DEEP)
    s.windows = [(0.0, c.duration)]
