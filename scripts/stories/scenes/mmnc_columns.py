"""Pentatonix 'Meet Me Next Christmas' - two-tone vertical words on the columns (Matrix - ColL / ColR, 8x40 QA).

    python matrix_scenes.py stories/scenes/mmnc_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

The title line splits across the pair - MEET on one column, then NEXT on the other on 'christmas' (sides swap each
time); the lyric's objects one word each (WISH, TICK, SNOW, FLY, HAND, KISS, BELLS, NOTES, 25TH). Every word is
face + bright shade (two-tone). Long words scroll. Between words: a dim gold twinkle in the verses, candy-cane
stripes climbing in the groove.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from mmnc_common import BOKEH, COAT, GOLDB, GROOVE, PINEG, ROSE, SPOT, WHITE, times  # noqa: E402

PREFIX = "mmnc_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    def put(side, text, t0, t1, face, shade):
        if not free(t0, t1):
            return False
        used.append((t0, t1))
        word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        return True

    # the title line across the pair
    for n, t in enumerate(times(s, "christmas")):
        m = [x for x in times(s, "meet", t - 2.5, t) if t - x < 2.5]
        a = m[0] - 0.05 if m else t - 0.8
        side = n % 2
        if not free(a, t + 1.6):
            continue
        used.append((a, t + 1.6))
        word_on((cl, cr)[side], s, "MEET", a, t + 1.6, (WHITE, GOLDB)[n % 2], COAT)
        word_on((cl, cr)[1 - side], s, "NEXT", t - 0.05, t + 1.6, (PINEG, WHITE)[n % 2], (WHITE, PINEG)[n % 2])

    for k, (pre, text, face, shade) in enumerate((
            ("wish", "WISH", WHITE, GOLDB), ("tick", "TICK", PINEG, WHITE), ("snow", "SNOW", WHITE, SPOT),
            ("flight", "FLY", WHITE, SPOT), ("hand", "HAND", COAT, WHITE), ("kiss", "KISS", COAT, ROSE),
            ("mistletoe", "KISS", ROSE, WHITE), ("bells", "BELLS", GOLDB, COAT), ("notes", "NOTES", WHITE, BOKEH),
            ("falsetto", "HIGH", WHITE, BOKEH), ("holiday", "25TH", COAT, GOLDB), ("miss", "MISS", ROSE, WHITE),
            ("radio", "OFF", WHITE, COAT), ("thank", "THANX", GOLDB, COAT))):
        for j, t in enumerate(times(s, pre)):
            put((k + j) % 2, text, t - 0.05, t + 1.4, face, shade)

    # between words: a dim gold twinkle in the verses, candy-cane stripes climbing in the groove
    for a, b in ((0.3, 34.0), (54.8, 83.0)):
        for st in (cl, cr):
            st.twinkle(a, b, ((120, 90, 40), (60, 60, 90)), count=4, steps=50, z=1)
    a, b = GROOVE
    marks = sorted(x for u in used for x in u if a < x < b)
    edges = [a + 0.5] + marks + [b - 0.5]
    for t0, t1 in zip(edges[::2], edges[1::2]):             # only between the words
        if t1 - t0 > 1.5 and free(t0 + 0.01, t1 - 0.01):
            for st in (cl, cr):
                st.stripes(t0, t1, (COAT, WHITE), n=6, side="bottom", z=2)
    s.windows = [(0.0, c.duration)]
