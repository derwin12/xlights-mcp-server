"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - vertical words on Matrix - ColL / Matrix - ColR.

    python matrix_scenes.py stories/scenes/textme_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out SEQ

Hook words split across the columns like two phones answering each other: TEXT / ME, MERRY / XMAS on the hook,
HI / HEY, MISS / YOU, LOVE / YOU and LOL in the text-message break, KISS, XO, SELFIE, TWEET / SNAP, DELETE.
Her words in phone blue, his in message green, hook words in Christmas red / gold / white. Long words scroll.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from textme_common import BLUE, DEEP, GOLD, GREEN, RED, WHITE, times  # noqa: E402

PREFIX = "textme_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
MSG = (40, 200, 90)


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

    for n, t in enumerate(times(s, "merry")):
        x = times(s, "christmas", t, t + 1.5)
        t2 = x[0] if x else t + 0.5
        pair(t, t2, t2 + 0.9, "MERRY", "XMAS", (RED, GOLD, WHITE)[n % 3], (GREEN, RED, GOLD)[n % 3])
    for n, t in enumerate(times(s, "text")):
        m = times(s, "me", t, t + 0.8)
        if m:
            pair(t, m[0], m[0] + 0.4, "TEXT", "ME", (BLUE, MSG)[n % 2], WHITE)
        else:
            one(t, t + 0.6, n % 2, "TEXT", (BLUE, MSG)[n % 2])
    for t in times(s, "hi", 82, 84):
        pair(t, t + 0.15, t + 1.0, "HI", "HI", MSG, BLUE)
    for t in times(s, "hey"):
        one(t, t + 1.0, 0, "HEY", BLUE)
    for n, t in enumerate(times(s, "miss", 85, 95)):
        pair(t, t + 0.3, t + 1.2, "MISS", "YOU", (MSG, BLUE)[n % 2], RED)
    for n, t in enumerate(times(s, "love")):
        pair(t, t + 0.3, t + 1.0, "LOVE", "YOU", RED, ((MSG, BLUE, WHITE)[n % 3]))
    for t in times(s, "l", 95, 96) + times(s, "lol"):
        one(t, t + 1.2, 1, "LOL", GOLD)
    for t in times(s, "kiss"):
        one(t, t + 0.9, 0, "KISS", RED)
    for t in times(s, "xo"):
        pair(t, t, t + 1.0, "X", "O", RED, GOLD)
    for t in times(s, "selfie"):
        one(t, t + 1.3, 1, "SELFIE", BLUE)
    for t in times(s, "tweet"):
        one(t, t + 0.9, 0, "TWEET", BLUE)
    for t in times(s, "snap", 105, 107):
        one(t, t + 0.9, 1, "SNAP", GOLD)
    for t in times(s, "delete"):
        one(t, t + 1.2, 0, "DELETE", RED)
    s.windows = [(0.0, c.duration)]
