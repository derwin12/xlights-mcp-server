"""Flo Rida 'My House' - Matrix - 2R (48x32): the DJ booth of the house party.

    python matrix_scenes.py stories/scenes/flo_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

  intro  the eye scanner small in the corner, the record spinning up, ACCESS on the booth
  verse  the record spins, an equalizer pumps on the beats, the swing line sways across behind
  build  the equalizer climbs to the top a notch per beat, faster, the record spins faster; 3-2-1
  drops  the booth flashes white, rings out of the speakers
  hooks  the record + both speakers pumping, the equalizer on every half beat, 'welcome' throws WELCOME across
  post   HUD ring with the record inside, swaying
  rap    a scoreboard: HOME vs AWAY, the home score jumps on 'home' / 'slam' / 'touchdown'
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flo_common as C  # noqa: E402
from flo_common import (CYAN, GOLD, GREEN, PURPLE, RED, WHITE, beats, countdown, drop_burst, eye_scan, first,
                        hud_ring, part, speaker, swing_line, times, welcomes)  # noqa: E402
from bieber_common import eq_bars, record  # noqa: E402

PREFIX = "flo_2r"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    end = c.duration - 0.2
    rnd = random.Random(3)

    def spin(a, b, x, y, d, speed=1.0, z=20, label=GOLD):
        t, k = a, 0
        step = 0.1
        while t < b - 0.02:
            q = min(b, t + step)
            s.pic(record(s, d, (k * 0.125 * speed) % 1, label), t, q, x, y, z=z)
            t, k = q, k + 1

    def eq(a, b, step_beats=1, climb=False, cols=(CYAN, GOLD, WHITE)):
        pts = beats(s, a, b)
        if step_beats == 0.5:
            pts = sorted(pts + [(p + q) / 2 for p, q in zip(pts, pts[1:])])
        pts = [a] + [t for t in pts if t > a + 0.05] + [b]
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            if climb:
                top = (i + 1) / len(pts)
                lv = [min(1.0, top * rnd.uniform(0.8, 1.1)) for _ in range(8)]
            else:
                lv = [rnd.uniform(0.25, 1.0) for _ in range(8)]
            s.pic(eq_bars(s, 30, 12, lv, cols, key="feq"), p, q, X, H - 7, z=18)

    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.2), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        if kind == "intro":
            t, k = a, 0
            while t < b - 0.02:
                q = min(b, t + 0.1)
                s.pic(eye_scan(s, 14, k / 24, min(1.0, k / 8)), t, q, 9, 9, z=22)
                t, k = q, k + 1
            spin(a + 1.0, b, X + 8, 12, 18, speed=0.5)
            s.show(s.word("ACCESS", CYAN), a + 1.5, b, X, H - 4, enter="fade", z=24)
        elif kind in ("verse",):
            spin(a, b, X, 11, 18)
            eq(a, b, 1, cols=(col[0], col[1], WHITE))
            swing_line(s, a, b, (col[0], WHITE), head=3, z=4, hits=C.bars(s, a, b))
        elif kind in ("pre", "build"):
            w0 = first(s, "welcome", b - 1.5, b + 1, b)
            stop = C.SILENCE[0] if name == "brk1" else w0
            spin(a, stop, X, 11, 18, speed=2.0)
            eq(a, stop - 0.1, 1, climb=True, cols=(col[0], WHITE, WHITE))   # no 3-2-1 (user)
        elif kind in ("chorus",):
            spin(a, b, X, 11, 18, speed=1.5, label=RED)
            for side in (-1, 1):
                pts = [a] + beats(s, a + 0.05, b) + [b]
                for p, q in zip(pts, pts[1:]):
                    m = min(q, p + 0.12)
                    s.pic(speaker(s, 9, 16, 1.0, col[0]), p, m, X + side * 19, 11, z=19)
                    s.pic(speaker(s, 9, 16, 0.0, col[0]), m, q, X + side * 19, 11, z=19)
            eq(a, b, 0.5, cols=(col[0], col[1], WHITE))
            for t in welcomes(s, a - 1.2, b):
                wk = s.word("WELCOME", WHITE, font=6, shade=col[0])
                ww = s.size(wk)[0]
                s.pic(wk, t, min(b, t + 1.6), W + ww / 2, 11, to=(-ww / 2, 11), z=30)
        elif kind == "post":
            from flo_sketch import neon_logo
            last = b >= C.PARTS[-2][1][1] - 0.1                    # the last post: hold the sign through the outro
            neon_logo(s, a, end if last else b, draw_s=0.65 * (b - a), fade_out=1.5 if last else 0.3)   # slow trace (user)
            swing_line(s, a, b, (col[1], WHITE), head=4, z=4)
        elif kind == "rap":
            pts = [a] + [t for w in ("home", "slam", "touch") for t in times(s, w, a, b)] + [b]
            pts = sorted(set(pts))
            s.show(s.word("HOME", GOLD), a, b, 12, 5, enter="top", z=30)
            s.show(s.word("AWAY", PURPLE), a, b, W - 12, 5, enter="top", z=30)
            for i, (p, q) in enumerate(zip(pts, pts[1:])):
                s.pic(s.word(str(i * 7), WHITE, font=6, shade=GOLD), p, q, 12, 16, z=30)
                if i:
                    s.ring(p, 12, 16, GOLD, r=16, width=1, dur=0.5)
            s.pic(s.word("0", WHITE, font=6, shade=PURPLE), a, b, W - 12, 16, z=30)
            eq(a, b, 2, cols=(PURPLE, GOLD, WHITE))
        else:                                                   # outro: the last post's sign is still lit
            pass
    for t in C.DROPS:
        drop_burst(s, t, X, 11)
