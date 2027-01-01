"""The Beat Farmers 'Happy Boy' - vertical words on Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/happy_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out SEQ

Hook words, one bold letter per row, split across the columns: HAPPY / BOY on the hook, HUBBA on the left answered
by HUBBA on the right on each fill, DOG / SPOT, HEY / HEY, HA / HA on 'laugh', RA / PA ping-pong on the outro.
Long words scroll up the column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from happy_common import DEEP, GOLD, GREEN, RED, SKY, WHITE, hubbas, times  # noqa: E402

PREFIX = "happy_columns"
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

    for n, t in enumerate(times(s, "happy")):
        boy = [u for u in times(s, "boy", t, t + 1.2)]
        t2 = boy[0] if boy else t + 0.4
        pair(t, t2, max(t + 0.8, t2 + 0.5), "HAPPY", "BOY", (GOLD, RED, GREEN)[n % 3], (SKY, WHITE)[n % 2])
    for t in hubbas(s):
        pair(t, t + 0.5, t + 1.3, "HUBBA", "HUBBA", GOLD, RED)
    for t in times(s, "dog"):
        pair(t, t + 0.3, t + 1.0, "DOG", "SPOT", WHITE, GOLD)
    for t in times(s, "hey")[::2]:
        pair(t, t + 0.3, t + 0.9, "HEY", "HEY", RED, GREEN)
    for t in times(s, "laugh"):
        pair(t, t + 0.35, t + 1.4, "HA", "HA", GOLD, RED)
    outro = sorted(times(s, "bum") + times(s, "ra", 74) + times(s, "pa", 74))
    for n, t in enumerate(outro):
        st = (cl, cr)[n % 2]
        word_on(st, s, ("RA", "PA")[n % 2], t, t + 0.3, (GOLD, WHITE)[n % 2], DEEP)
    s.windows = [(0.0, c.duration)]
