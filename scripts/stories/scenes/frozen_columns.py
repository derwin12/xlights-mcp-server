"""'Do You Want to Build a Snowman?' - vertical words on Matrix - ColL / Matrix - ColR.

    python matrix_scenes.py stories/scenes/frozen_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
    (production ColL is 16x20: add --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml)

The two columns are the two sides of Elsa's door: KNOCK bounces left / right on each of Anna's knocks, SNOW / MAN
splits across them on every 'snowman', BUILD on 'build', the sisters' names in their own colours (Anna magenta,
Elsa ice), BYE on the door shutting, TICK / TOCK on the clock, BIKE in the halls. Long words scroll.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from frozen_common import (CROCUS, DAMASK, DEEP, ELSA, KNOCKS, MAGENTA, MINT, SAGE, WHITE,  # noqa: E402
                           times)

PREFIX = "frozen_columns"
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

    for n, t in enumerate(KNOCKS):                        # the knocks hop from one side of the door to the other
        one(t, t + 0.26, n % 2, "KNOCK", (WHITE, ELSA)[n % 2])
    for n, t in enumerate(times(s, "snowman")):
        pair(t, t + 0.35, t + 1.4, "SNOW", "MAN", (WHITE, ELSA)[n % 2], (MINT, WHITE)[n % 2])
    for n, t in enumerate(times(s, "build")):
        one(t, t + 0.9, n % 2, "BUILD", (SAGE, DAMASK)[n % 2])
    for t in times(s, "elsa"):
        one(t, t + 1.0, 1, "ELSA", ELSA)
    for t in times(s, "anna"):
        one(t, t + 1.0, 0, "ANNA", MAGENTA)
    for t in times(s, "bye"):
        pair(t, t, t + 1.2, "BYE", "BYE", MAGENTA, ELSA)
    for t in times(s, "tick"):
        pair(t, t + 0.4, t + 1.2, "TICK", "TOCK", WHITE, CROCUS)
    for t in times(s, "bike"):
        one(t, t + 1.0, 0, "BIKE", MINT)
    for t in times(s, "door"):
        one(t, t + 1.0, 1, "DOOR", CROCUS)
    s.windows = [(0.0, c.duration)]
