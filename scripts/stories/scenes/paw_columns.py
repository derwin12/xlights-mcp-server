"""PAW Patrol Theme - two-tone vertical words on the columns (Matrix - ColL / ColR, 8x40).

    python matrix_scenes.py stories/scenes/paw_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

Each 'paw patrol' splits across the pair - PAW on one column on 'paw', PATROL (scrolls) on the other on 'patrol'
(sides swap each time). Single hook words: DOUBLE, BAY, TEAM, SAVE, WAY, TROUBLE, BIG, SMALL, ROLL, GO. During the
roll call each name's job colour fills the columns in turn. Between words: a sky / mint twinkle in the hooks,
paw-colour stripes climbing in the verses.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from paw_common import (BLUE, GREEN, MINT, ORANGE, PINK, PUP_COLOURS, PUPS, RED, ROLL, SKY, WHITE,  # noqa: E402
                        YELLOW, runs, times)

PREFIX = "paw_columns"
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

    # every 'paw patrol' across the pair
    n = 0
    for t in times(s, "patrol"):
        ps = [x for x in times(s, "paw") if t - 1.2 < x < t]
        if not ps:
            continue
        a, b = ps[-1] - 0.05, t + 0.6
        if not free(a, b):
            continue
        used.append((a, b))
        side = n % 2
        word_on((cl, cr)[side], s, "PAW", a, b, (WHITE, YELLOW)[n % 2], (BLUE, RED)[n % 2])
        word_on((cl, cr)[1 - side], s, "PATROL", t - 0.05, b, (RED, BLUE)[n % 2], (YELLOW, WHITE)[n % 2])
        n += 1

    for k, (pre, text, face, shade) in enumerate((
            ("double", "DOUBLE", YELLOW, RED), ("bay", "BAY", SKY, WHITE), ("team", "TEAM", WHITE, BLUE),
            ("save", "SAVE", GREEN, YELLOW), ("way", "WAY", ORANGE, WHITE), ("trouble", "TROUBLE", RED, YELLOW),
            ("big", "BIG", YELLOW, BLUE), ("small", "SMALL", PINK, WHITE), ("roll", "ROLL", GREEN, WHITE),
            ("go", "GO", WHITE, RED))):
        for j, t in enumerate(times(s, pre)[:3]):
            put((k + j) % 2, text, t - 0.05, t + 0.9, face, shade)

    # roll call: each name's job colour fills the columns, alternating sides
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    for j, (t, name) in enumerate(calls):
        t1 = calls[j + 1][0] if j + 1 < len(calls) else ROLL[1] + 0.2
        if free(t, t1):
            (cl, cr)[j % 2].sweep(t, t1, PUP_COLOURS[name], ("bottom", "top")[j % 2], z=2)
    if calls:
        used.append((calls[0][0], ROLL[1] + 0.2))

    hooks = runs(s)
    end = c.duration - 0.3
    marks = sorted({0.3, end} | {x for h in hooks for x in h})
    for a, b in zip(marks, marks[1:]):
        if b - a < 0.8:
            continue
        in_hook = any(h[0] <= a < h[1] for h in hooks)
        for st in (cl, cr):
            if in_hook:
                st.twinkle(a, b, (SKY, MINT), count=4, steps=30, z=1)
            elif free(a + 0.01, b - 0.01):
                st.stripes(a, b, (RED, BLUE, YELLOW), n=6, side="bottom", z=1)
    s.windows = [(0.0, c.duration)]
