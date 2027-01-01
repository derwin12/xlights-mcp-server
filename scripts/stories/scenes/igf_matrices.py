"""I Gotta Feeling (2026) - Matrix - 2R (48x32): THE NIGHT CLOCK.

    python matrix_scenes.py stories/scenes/igf_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

A wall clock runs through the night: the minute hand steps on every bar from 8 o'clock to midnight (the final hook),
the hour hand following. Beside it the part of the night: TONITE in the hooks (a ring on each 'night'), the clock
shaking on the beats in the chants, a party hat dropping on in the rap; in the bridge the hands whirl through the
week (one turn per sung day, the day under the clock); at midnight on the final hook's last 'night' it strikes 12:
a white flash, gold rings, GOOD / NIGHT beside it, and the clock fades.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_art import clock  # noqa: E402
from igf_common import (BEAT, CHANT1, CHANT2, CYAN, DAYS, GOLD, HOOKS, MAGENTA, NAVY, NEON, RAP, RED,  # noqa: E402
                        UV, WHITE, days, nights, part)

PREFIX = "igf_2r"


def _c(col, a=255):
    return tuple(col[:3]) + (a,)


def hat_key(s):
    def draw(d, im):
        d.polygon([(0, 8), (4, 0), (8, 8)], fill=_c(MAGENTA))
        for y in (3, 6):
            d.line([(4 - y // 2, y), (4 + y // 2, y)], fill=_c(NEON))
        d.point((4, 0), fill=_c(GOLD))
    return s.drawn("igf_hat", 9, 9, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    r = 12
    cx, cy = 13, H / 2
    tx = 37                                         # the text column right of the clock (x 26-47)
    s.wash(0, end, (6, 6, 26), z=0, fade_in=1.5, fade_out=1.5)
    lastn = (nights(s, *HOOKS[-1]) or [HOOKS[-1][1]])[-1]
    ds = days(s)
    bars = [0.5] + c.bars_in(0.6, lastn - 0.05) + [lastn]
    nb = len(bars) - 1
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        mins = 8 * 60 + 240 * k / max(1, nb - 1)           # 8:00 -> 12:00 by the last 'night'
        pt = part(p)
        if pt == "days":
            continue
        if pt in ("chant", "rap"):
            bt = [p] + c.beats_in(p + 0.05, q - 0.05) + [q]
            for j, (u, v) in enumerate(zip(bt, bt[1:])):
                s.pic(clock(s, r, mins, rim=(NEON, CYAN, MAGENTA, UV)[j % 4]), u, v, cx + (1 if j % 2 else -1), cy,
                      z=20)
        else:
            s.pic(clock(s, r, mins), p, q, cx, cy, fade_in=1.0 if p == 0.5 else 0, z=20)
    # the weekday whirl
    if ds:
        a = DAYS[0]
        pts = [a] + [t for t, _ in ds] + [DAYS[1]]
        frames = []
        for n, (p, q) in enumerate(zip(pts, pts[1:])):
            steps = 8
            for i in range(steps):
                u = p + (q - p) * i / steps
                frames.append((u, p + (q - p) * (i + 1) / steps, (n * 720 + i * 90) % 720))
        for u, v, m in frames:
            s.pic(clock(s, r, m), u, v, cx, cy, z=20)
        for n, (t, d) in enumerate(ds):
            t1 = ds[n + 1][0] if n + 1 < len(ds) else DAYS[1]
            s.pic(s.word(d, (WHITE, NEON, CYAN, MAGENTA, GOLD, RED, RED, GOLD)[n % 8], font=6, shade=UV), t, t1,
                  tx, cy, z=30)
    # hooks: TONITE + rings
    for hi, (a, b) in enumerate(HOOKS):
        for n, t in enumerate(nights(s, a, b)):
            s.ring(t, cx, cy, (GOLD, RED, NEON)[(n + hi) % 3], r=22, width=2, dur=0.6, z=15)
        b2 = min(b, lastn - 0.1) if hi == 2 else b
        s.show(s.word("TO", WHITE, font=6, shade=RED), a + 0.2, b2, tx, cy - 8, enter="right", exit="fade", z=30)
        s.show(s.word("NITE", GOLD, font=6, shade=RED), a + 0.5, b2, tx, cy + 4, enter="right", exit="fade",
               hits=nights(s, a, b2), z=30)
        s.twinkle(a, b, (WHITE, GOLD), count=5, z=2)
    # chants: LET'S DO IT, one word per bar; rap: the party hat
    for a, b in (CHANT1, CHANT2):
        for k, t in enumerate(c.bars_in(a, b)):
            w = ("LET'S", "DO", "IT!")[k % 3]
            s.pic(s.word(w, (NEON, CYAN, MAGENTA)[k % 3], font=6, shade=UV), t, t + 4 * BEAT - 0.05, tx, cy, z=30)
        s.wash(a, b, (18, 4, 46), z=1, fade_in=0.3, fade_out=0.3)
    a, b = RAP
    s.wash(a, b, (18, 4, 46), z=1, fade_in=0.3, fade_out=0.3)
    s.pic(hat_key(s), a, a + 0.5, cx, -5, to=(cx, cy - r - 2), z=25)
    s.hold(hat_key(s), a + 0.5, b, cx, cy - r - 2 if cy - r - 2 > 4 else 4, hits=c.beats_in(a + 0.6, b)[::2],
           amp=1, fade_out=0.3, z=25)
    for t in c.bars_in(a, b):
        s.sweep(t, t + 0.7, (NEON, CYAN, MAGENTA)[int(t) % 3], "right", band=(0.62, 1.0), z=10)
    # midnight
    t = lastn
    s.wash(t, t + 0.25, WHITE, z=40, fade_out=0.2)
    for k, col in enumerate((GOLD, WHITE, RED)):
        s.ring(t + 0.1 + 0.2 * k, cx, cy, col, r=40, width=3, dur=0.8, z=35)
    s.pic(clock(s, r, 720 - 0.01, rim=GOLD), t, t + 1.2, cx, cy, to=(W / 2, cy), z=20)
    s.pic(clock(s, r, 720 - 0.01, rim=GOLD), t + 1.2, end, W / 2, cy, fade_out=1.5, z=10)
    s.show(s.word("GOOD", GOLD, font=6, shade=RED), t + 1.2, end, W / 2, cy - 6, enter="pop", exit="fade", z=30)
    s.show(s.word("NIGHT", WHITE, font=6, shade=NAVY), t + 1.5, end, W / 2, cy + 6, enter="pop", exit="fade", z=30)
    s.twinkle(t, end, (GOLD, WHITE), count=20, steps=14, z=3)
    s.windows = [(0.0, c.duration)]
