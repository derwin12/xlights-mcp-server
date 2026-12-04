"""Teknova 'Popcorn 2k18' - Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): two popcorn boxes playing catch.

    python matrix_scenes.py stories/scenes/popcorn_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

A striped box in each window; the wall between is the gap. Drops: on every note a piece pops out of one box and arcs
over the wall into the other, alternating sides (POP / CORN on the windows each 4 bars). Builds: both boxes hop on
the beats, faster at the end. Breaks: kernels hop in the boxes, butter-yellow glow. Outro: a Santa hat on the left
box, a gold star over the right, twinkle.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import (BREAKS, BUILDS, BUTTER, DEEP, DROPS, GOLD, GREEN, NIGHT, OUTRO, RED, WHITE,  # noqa: E402
                            art, piece, pops)

PREFIX = "popcorn_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    by = ly + 6
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=1.5, fade_out=1.5)
    box = art(s, "box")
    beats = c.beats_in(0.5, end)
    hop = [t for a, b in BUILDS for t in c.beats_in(a, b)]
    for x in (lx, rx):
        s.show(box, 0.6, end, x, by, enter="bottom", enter_s=0.8, exit="fade", exit_s=1.5, hits=hop, amp=2, z=20)
    for a, b in DROPS:
        notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a + 0.2, b)))
        for n, t in enumerate(notes):
            x0, x1 = (lx, rx) if n % 2 == 0 else (rx, lx)
            s.glide(piece(s, n), [(t, x0, by - 5), (t + 0.35, (x0 + x1) / 2, ly - 10), (t + 0.7, x1, by - 5)], z=25)
        for k, t in enumerate(c.bars_in(a, b)[::4]):
            for m, w, col in ((L, "POP", BUTTER), (R, "CORN", WHITE)):
                st = s.on(m)
                st.show(s.word(w, col, font=6, shade=DEEP), t + (0 if m == L else 0.45), t + 1.3, st.W / 2, 5,
                        enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for a, b in BREAKS:
        for m in (L, R):
            s.on(m).wash(a, b, (50, 30, 0), z=1, fade_in=0.5, fade_out=0.5)
        for i, t in enumerate(c.beats_in(a, b)):
            x = (lx, rx)[i % 2] + (-2, 2)[i // 2 % 2]
            s.pic(art(s, "kernel"), t, t + 0.3, x, by - 4, to=(x, by - 7), z=19)
    a = OUTRO[0]
    s.show(art(s, "santa"), a, end, lx + 1, by - 6, enter="top", exit="fade", exit_s=1.5, z=22)
    s.show(art(s, "star"), a, end, rx, by - 10, enter="pop", exit="fade", exit_s=1.5, z=22)
    for m in (L, R):
        s.on(m).twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=4, z=2)
    s.windows = [(0.0, end)]
