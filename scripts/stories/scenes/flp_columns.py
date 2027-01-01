"""'Friends In Low Places' - vertical words on Matrix - ColL / Matrix - ColR.

    python matrix_scenes.py stories/scenes/flp_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
    (production ColL is 16x20: add --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml)

The two columns are the two sides of the bar: FRIENDS / LOW on each 'friends in low places', WHISKEY / BEER,
OASIS lit like a neon sign on one side, OKAY on the other; the verse words (BOOTS, TIE, TOAST, DOOR...) on one side,
alternating. Long words scroll.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from flp_common import BEER, DENIM, NEON, STAGE, WHISKEY, WHITE, times  # noqa: E402

PREFIX = "flp_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
DEEP = (30, 10, 60)


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    def pair(t, t2, t1, lt, rt, lcs, rcs):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on(cl, s, lt, t, t1, lcs[0], lcs[1])
        word_on(cr, s, rt, t2, t1, rcs[0], rcs[1])

    def one(t, t1, side, text, col, shade=DEEP):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on((cl, cr)[side], s, text, t, t1, col, shade)

    for n, t in enumerate(times(s, "friend")):
        low = [x for x in times(s, "low") if t < x < t + 3]
        pair(t - 0.1, (low[0] if low else t + 0.8) - 0.1, (low[0] if low else t + 0.8) + 1.6, "FRIENDS", "LOW",
             ((WHITE, NEON), (BEER, STAGE))[n % 2], ((NEON, WHITE), (WHITE, NEON))[n % 2])
    for t in times(s, "whiskey"):
        beer = [x for x in times(s, "beer") if t < x < t + 4]
        pair(t - 0.1, (beer[0] if beer else t + 1.5) - 0.1, (beer[0] if beer else t + 1.5) + 1.6, "WHISKEY", "BEER",
             (BEER, WHISKEY), (WHITE, BEER))
    for k, t in enumerate(times(s, "oasis")):
        one(t - 0.1, t + 1.75, k % 2, "OASIS", NEON, WHITE)
    for k, t in enumerate(times(s, "okay")):
        one(t - 0.05, t + 2.7, (k + 1) % 2, "OKAY", BEER, STAGE)     # sung out ~2.7 s
    for n, (word, text, col) in enumerate((("blame", "ROOTS", WHISKEY), ("boot", "BOOTS", WHISKEY),
                                           ("tie", "TIE", WHITE), ("last", "LAST", DENIM),
                                           ("surprise", "WHOA", NEON), ("champagne", "TOAST", BEER),
                                           ("goodnight", "NIGHT", STAGE), ("door", "DOOR", WHISKEY),
                                           ("alright", "ALRIGHT", BEER), ("high", "HIGH", DENIM),
                                           ("blue", "BLUES", DENIM), ("social", "GRACES", STAGE))):
        for k, t in enumerate(times(s, word)):
            one(t - 0.05, t + 1.3, (n + k) % 2, text, col)
    s.windows = [(0.0, c.duration)]
