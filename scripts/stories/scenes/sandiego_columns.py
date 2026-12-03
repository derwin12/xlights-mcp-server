"""Jason Mraz 'Snow in San Diego' - vertical words on Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/sandiego_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out SEQ

Hook words, one bold letter per row, split across the columns: SNOW / DIEGO on the hook, LOVE / YOU, BRR / BRR,
JACK / FROST, DARK, 619 / 760, ACAPULCO ping-pong on the outro (long words scroll).
Long words scroll up the column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from sandiego_common import DEEP, GOLD, GREEN, ICE, RED, WHITE, times  # noqa: E402

PREFIX = "sandiego_columns"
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

    for n, t in enumerate(times(s, "snow")):
        d = [u for u in times(s, "diego", t, t + 2.5)]
        t2 = d[0] if d else t + 0.6
        pair(t, t2, max(t + 0.9, t2 + 0.6), "SNOW", "DIEGO", (WHITE, ICE, GOLD)[n % 3], (GOLD, RED, GREEN)[n % 3])
    for n, t in enumerate(times(s, "love")):
        pair(t, t + 0.25, t + 0.9, "LOVE", "YOU", RED, (WHITE, GOLD)[n % 2])
    for t in times(s, "brr"):
        pair(t, t + 0.3, t + 1.2, "BRR", "BRR", ICE, WHITE)
    for t in times(s, "frost"):
        pair(t, t + 0.3, t + 1.2, "JACK", "FROST", ICE, WHITE)
    for t in times(s, "dark"):
        pair(t, t + 0.3, t + 1.0, "DARK", "DARK", (90, 90, 120), (90, 90, 120))
    for t in times(s, "six"):
        sv = times(s, "seven", t, t + 4)
        pair(t, sv[0] if sv else t + 1.5, (sv[0] if sv else t + 1.5) + 1.2, "619", "760", GOLD, ICE)
    for n, t in enumerate(times(s, "acapulco")):
        st = (cl, cr)[n % 2]
        word_on(st, s, "ACAPULCO", t, t + 1.3, (GOLD, RED, GREEN, WHITE)[n % 4], DEEP)
    s.windows = [(0.0, c.duration)]
