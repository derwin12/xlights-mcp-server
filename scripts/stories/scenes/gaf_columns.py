"""Gene Autry 'Frosty The Snowman' - vertical words on Matrix - ColL / Matrix - ColR.

    python matrix_scenes.py stories/scenes/gaf_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
    (production ColL is 16x20: add --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml)

FROSTY on one column and SNOW on the other on each 'frosty the snowman' (sides swap each time); THUMP alternates
sides on every 'thump' in the finale; the story words pop one at a time, alternating sides: NOSE / EYES (building
him), MAGIC, HAT, DANCE, ALIVE, PLAY, SUN, RUN, BROOM, COP, STOP, BYE, BACK, HILLS. Long words scroll.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from gaf_common import COAT, FROST, HOLLY, MUSTARD, NAVY, SCARF, SKY, TOWN, WHITE, times  # noqa: E402

PREFIX = "gaf_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
DEEP = (20, 30, 60)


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

    for n, t in enumerate(times(s, "frosty")):
        sm = [x for x in times(s, "snowman") if t < x < t + 3]
        t2 = sm[0] if sm else t + 1.0
        a, b = ((WHITE, SKY), (SCARF, WHITE)), ((SKY, WHITE), (WHITE, SCARF))
        if n % 2:
            pair(t - 0.1, t2 - 0.1, t2 + 1.6, "FROSTY", "SNOW", a[1], b[1])
        else:
            pair(t - 0.1, t2 - 0.1, t2 + 1.6, "FROSTY", "SNOW", a[0], b[0])
    for k, t in enumerate(times(s, "thump")):
        one(t - 0.05, t + 0.3, k % 2, "THUMP", (WHITE, MUSTARD)[k % 2], (SCARF, NAVY)[k % 2])
    for n, (word, text, col) in enumerate((("button", "NOSE", (240, 130, 40)), ("coal", "EYES", WHITE),
                                           ("play", "PLAY", HOLLY), ("magic", "MAGIC", MUSTARD),
                                           ("hat", "HAT", FROST), ("danc", "DANCE", TOWN),
                                           ("alive", "ALIVE", MUSTARD), ("sun", "SUN", MUSTARD),
                                           ("run", "RUN", SKY), ("broom", "BROOM", COAT),
                                           ("traffic", "COP", NAVY), ("stop", "STOP", SCARF),
                                           ("goodbye", "BYE", WHITE), ("back", "BACK", HOLLY),
                                           ("hill", "HILLS", SKY))):
        for k, t in enumerate(times(s, word)):
            one(t - 0.05, t + 1.3, (n + k) % 2, text, col)
    s.windows = [(0.0, c.duration)]
