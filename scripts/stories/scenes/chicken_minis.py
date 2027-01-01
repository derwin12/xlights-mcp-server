"""Chicken Techno - Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): two hens playing catch with an egg.

    python matrix_scenes.py stories/scenes/chicken_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

A hen in each window facing the wall between. Drops: on every cluck an egg flies over the wall from one hen to the
other (alternating), the thrower hops; CHICK / TECHNO on the windows every 4 bars. Groove: they bob on the beats.
Breaks: they peck at corn (straw-yellow glow). Outro: a Santa hat on the left hen, a gold star over the right.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import (BREAKS, BUILDS, CHICK, CYAN, DEEP, DROPS, GOLD, GREEN, NIGHT, OUTRO, RED,  # noqa: E402
                            WHITE, art, clucks)

PREFIX = "chicken_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    hy = ly + 4
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=1.5, fade_out=1.5)
    groove = [t for a, b in BUILDS for t in c.beats_in(a, b)]
    throws = [t for a, b in DROPS for t in clucks(s, a, b - 0.3)]
    pecks = {t for a, b in BREAKS for t in c.beats_in(a, b)}
    for side, (x, flip) in enumerate(((lx, False), (rx, True))):
        mine = [t for n, t in enumerate(throws) if n % 2 == side]
        hits = sorted(groove + mine)
        marks = sorted({0.6, end} | {t for ab in BREAKS for t in ab})
        for p, q in zip(marks, marks[1:]):
            in_break = any(abs(p - a) < 0.01 for a, _ in BREAKS)
            if in_break:      # pecking: down on each beat
                bs = [p] + [t for t in sorted(pecks) if p < t < q] + [q]
                for u, v in zip(bs, bs[1:]):
                    dn = min(v, u + 0.2)
                    s.pic(art(s, "henpeck", flip=flip), u, dn, x, hy + 1, z=20)
                    s.pic(art(s, "hen", flip=flip), dn, v, x, hy, z=20)
            else:
                s.hold(art(s, "hen", flip=flip), p, q, x, hy, hits=[h for h in hits if p < h < q], amp=2,
                       fade_in=1.0 if p == 0.6 else 0, fade_out=1.5 if q == end else 0, z=20)
    for n, t in enumerate(throws):
        x0, x1 = (lx + 6, rx - 6) if n % 2 == 0 else (rx - 6, lx + 6)
        s.glide(art(s, "egg"), [(t, x0, hy - 3), (t + 0.35, (x0 + x1) / 2, ly - 10), (t + 0.7, x1, hy - 3)], z=25)
    for a, b in DROPS:
        for k, t in enumerate(c.bars_in(a, b)[::4]):
            for m, w, col in ((L, "CHICK", CHICK), (R, "TECH", CYAN)):
                st = s.on(m)
                st.show(s.word(w, col, font=5, shade=DEEP), t + (0 if m == L else 0.45), t + 1.3, st.W / 2, 3,
                        enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for a, b in BREAKS:
        for m in (L, R):
            s.on(m).wash(a, b, (45, 32, 4), z=1, fade_in=0.3, fade_out=0.3)
    a = OUTRO[0]
    s.show(art(s, "minisanta"), a, end, lx, hy - 8, enter="top", exit="fade", exit_s=1.5, z=22)
    s.show(art(s, "star"), a, end, rx, 4, enter="pop", exit="fade", exit_s=1.5, z=22)
    for m in (L, R):
        s.on(m).twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=4, z=2)
    s.windows = [(0.0, end)]
