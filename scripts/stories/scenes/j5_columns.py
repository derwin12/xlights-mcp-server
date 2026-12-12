"""Jackson 5 'Santa Claus Is Coming To Town' - two-tone vertical words on the columns (Matrix - ColL / ColR, 8x40 QA).

    python matrix_scenes.py stories/scenes/j5_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

The title line splits across the pair - SANTA on one column on 'santa', TOWN on the other on 'town' (sides swap
each line); the verse's warnings and the list one word each (WATCH, CRY, POUT, LIST, NICE, SLEEP, AWAKE, GOOD) and
the toys (HORN, DRUM, DOLL, BOAT, CARS). Between words: snow falling in the verses, an ice / white glitter twinkle in
the hooks, violet / white stripes climbing in the break.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from j5_common import BREAK, ICEP, MAGEN, SANTA, VIOL, WHITE, WINTER, lines, runs, times  # noqa: E402

PREFIX = "j5_columns"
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

    for n, (a, b, t) in enumerate(lines(s)):                 # the title line across the pair
        side = n % 2
        if not free(a, b):
            continue
        used.append((a, b))
        word_on((cl, cr)[side], s, "SANTA", a, b, (WHITE, SANTA)[n % 2], (SANTA, WHITE)[n % 2])
        word_on((cl, cr)[1 - side], s, "TOWN", t - 0.05, b, (ICEP, WHITE)[n % 2], (WINTER, VIOL)[n % 2])

    for k, (pre, text, face, shade) in enumerate((
            ("watch", "WATCH", WHITE, WINTER), ("cry", "CRY", ICEP, WINTER), ("pout", "POUT", WHITE, VIOL),
            ("list", "LIST", WHITE, SANTA), ("twice", "TWICE", ICEP, SANTA), ("naughty", "BAD", SANTA, WHITE),
            ("nice", "NICE", WHITE, MAGEN), ("sleeping", "SLEEP", ICEP, VIOL), ("awake", "AWAKE", WHITE, WINTER),
            ("good", "GOOD", WHITE, SANTA), ("horn", "HORN", WHITE, SANTA), ("drum", "DRUM", SANTA, WHITE),
            ("doll", "DOLL", MAGEN, WHITE), ("boat", "BOAT", WHITE, WINTER), ("car", "CARS", WINTER, WHITE))):
        for j, t in enumerate(times(s, pre)[:2]):
            put((k + j) % 2, text, t - 0.05, t + 1.3, face, shade)

    hooks = runs(s)
    end = c.duration - 0.3
    marks = [0.3] + [x for h in hooks for x in h] + [end]
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 1.0 or (BREAK[0] - 0.1 <= a and b <= BREAK[1] + 0.1):
            continue
        for st in (cl, cr):
            if any(abs(a - h[0]) < 0.01 for h in hooks):
                st.twinkle(a, b, (ICEP, WHITE), count=4, steps=40, z=1)
            else:
                st.snow(a, b, count=2, speed=5, z=1)
    a, b = BREAK
    marks = sorted(x for u in used for x in u if a < x < b)
    edges = [a + 0.3] + marks + [b - 0.3]
    for t0, t1 in zip(edges[::2], edges[1::2]):
        if t1 - t0 > 1.0 and free(t0 + 0.01, t1 - 0.01):
            for st in (cl, cr):
                st.stripes(t0, t1, (VIOL, WHITE), n=6, side="bottom", z=2)
    s.windows = [(0.0, c.duration)]
