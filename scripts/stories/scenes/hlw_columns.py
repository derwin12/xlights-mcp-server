"""'This Is Halloween' - two-tone vertical words on the columns (Matrix - ColL / ColR, 8x40 QA).

    python matrix_scenes.py stories/scenes/hlw_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

The title line splits across the pair - THIS IS on one column on 'this', HALLOWEEN (scrolls) on the other on
'halloween' (sides swap each line); single words: SCREAM, TRICK, TREAT, TOWN, MOON, NIGHT, DEAD, SHADOW, CLOWN,
FRIGHT, PUMPKIN, KING, JACK. Between words: drifting ghost-white ash in the verses, a purple / green glitter in the
hooks, orange / purple stripes climbing in the Pumpkin King part.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from hlw_common import GHOST, KING, MOONY, ORANGE, PURPLE, TOXIC, WHITE, lines, runs, times  # noqa: E402

PREFIX = "hlw_columns"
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

    for k, (pre, text, face, shade) in enumerate((          # single words first: they are rarer than the title
            ("scream", "SCREAM", WHITE, TOXIC), ("trick", "TRICK", ORANGE, PURPLE), ("treat", "TREAT", PURPLE, ORANGE),
            ("moon", "MOON", MOONY, PURPLE), ("night", "NIGHT", GHOST, PURPLE), ("dead", "DEAD", TOXIC, PURPLE),
            ("shadow", "SHADOW", GHOST, PURPLE), ("clown", "CLOWN", ORANGE, TOXIC), ("fright", "FRIGHT", WHITE, ORANGE),
            ("pumpkin", "PUMPKIN", ORANGE, TOXIC), ("king", "KING", MOONY, ORANGE), ("jack", "JACK", WHITE, ORANGE),
            ("town", "TOWN", TOXIC, PURPLE))):
        for j, t in enumerate(times(s, pre)[:3]):
            put((k + j) % 2, text, t - 0.05, t + 1.2, face, shade)

    for n, (a, b, t) in enumerate(lines(s)):                 # the title line across the pair
        side = n % 2
        if not free(a, b):
            continue
        used.append((a, b))
        word_on((cl, cr)[side], s, "THIS IS", a, b, (WHITE, ORANGE)[n % 2], (PURPLE, PURPLE)[n % 2])
        word_on((cl, cr)[1 - side], s, "HALLOWEEN", t - 0.05, b, (ORANGE, MOONY)[n % 2], (PURPLE, TOXIC)[n % 2])

    hooks = runs(s)
    end = c.duration - 0.3
    marks = [0.3] + [x for h in hooks for x in h] + [end]
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 1.0 or (KING[0] - 0.1 <= a < KING[1]):
            continue
        for st in (cl, cr):
            if any(abs(a - h[0]) < 0.01 for h in hooks):
                st.twinkle(a, b, (PURPLE, TOXIC), count=4, steps=40, z=1)
            else:
                st.snow(a, b, count=2, speed=4, z=1)
    a, b = KING
    marks = sorted(x for u in used for x in u if a < x < b)
    edges = [a + 0.1] + marks + [b - 0.1]
    for t0, t1 in zip(edges[::2], edges[1::2]):
        if t1 - t0 > 0.8 and free(t0 + 0.01, t1 - 0.01):
            for st in (cl, cr):
                st.stripes(t0, t1, (ORANGE, PURPLE), n=6, side="bottom", z=2)
    s.windows = [(0.0, c.duration)]
