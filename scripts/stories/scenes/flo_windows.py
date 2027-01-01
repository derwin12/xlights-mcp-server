"""Flo Rida 'My House' - the three windows, each its own story.

    python matrix_scenes.py stories/scenes/flo_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/flo_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/flo_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1  CHAMPAGNE: the bottle on the sill, the flute filling a notch per bar in the verses; on every drop the cork
           pops and the spray fills the window; in the hooks the bottle sways on the beats; in the builds the fizz
           climbs faster; the rap: a shot glass slid in on 'shot'
  Upper-3  THE THRONE: the gold throne, the crown on top swaying on the beats; fire torches either side flicker in
           the hooks (the video's fire); in the builds the throne glows brighter on the ramp; on each drop the crown
           jumps and a gold ring
  Seeds    THE PARTY ROOM: a disco ball swinging on its string, three guests sway at the bottom (hands up on the
           drops and each 'welcome'), silver balloons; verse 2 switches to the morning window (sun, blinds, clock);
           the rap: a scoreboard HOME counting up on the beats
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flo_common as C  # noqa: E402
from flo_common import (CYAN, GOLD, ICE, ORANGE, PURPLE, RED, SILVER, WHITE, balloon, bars, beats, blinds, bottle,
                        clock, crowd, crown, first, glass, part, spray, sun, sway, swing_line, throne, times,
                        welcomes)  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
WHICH = "u1" if "Upper-1" in M else "u3" if "Upper-3" in M else "seeds"
PREFIX = f"flo_win_{WHICH}"


def frames(s, fn, a, b, x, y, step=0.1, z=20):
    t, k = a, 0
    while t < b - 0.02:
        q = min(b, t + step)
        s.pic(fn(k), t, q, x, y, z=z)
        t, k = q, k + 1


def frame_border(s, a, b, col):
    W, H = s.W, s.H
    k = s.drawn(f"flo_wf{W}x{H}{col[0]}{col[2]}", W, H,
                lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=col + (255,)))
    s.pic(k, a, b, W / 2, H / 2, z=40, fade_in=0.3, fade_out=0.3)


def champagne(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    bk = bottle(s, 9, 17, cork=True)                          # bigger (user)
    bo = bottle(s, 9, 17, cork=False)
    by = H - 9
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        frame_border(s, a, b, C.COLS[name][0])
        if kind in ("verse", "intro"):
            bs = [a] + bars(s, a + 0.2, b) + [b]
            for i, (p, q) in enumerate(zip(bs, bs[1:])):
                s.pic(glass(s, 7, 12, fill=min(0.9, 0.15 + i * 0.12), bubbles=i), p, q, X, 6.5, z=22)
            s.pic(bk, a, b, X, by, z=20)
        elif kind in ("chorus", "post"):
            sway(s, bo, a, b, X, by, amp=1, every=1, z=20)
            s.twinkle(a, b, (GOLD, WHITE), count=6, z=2)
        elif kind in ("pre", "build"):
            s.pic(bk, a, b, X, by, z=20)
            from flo_fx import ramp_marks
            for t in ramp_marks(s, a, b):
                s.morph(t, t + 0.4, ((0, by - 7), (W - 1, by - 7)), ((0, 0), (W - 1, 0)), [GOLD, WHITE],
                        head=2, duration=60, z=10)
        elif kind == "rap":
            s.pic(bo, a, b, X, by, z=20)
            sh = first(s, "shot", a, b, 148.0)
            g = glass(s, 7, 12, fill=0.8)
            s.pic(g, sh, sh + 0.4, -5, 6.5, to=(X, 6.5), z=22)
            s.pic(g, sh + 0.4, b, X, 6.5, z=22)
            swing_line(s, a, sh, (PURPLE, GOLD), head=2, z=3, hits=bars(s, a, b))
        else:
            s.pic(bo, a, b, X, by, z=20, fade_out=2.0)
    for t in C.DROPS + [first(s, "pop", 0, 10, 6.7)]:
        top = round(by - 17 / 2)                              # the bottle neck
        frames(s, lambda k: spray(s, W, top, k), t, t + 1.4, X, top / 2, step=0.08, z=24)
        s.ring(t, X, by - 8, WHITE, r=14, width=1, dur=0.5)


def torch(s, k):
    def draw(d, im):
        d.rectangle([1, 6, 2, 11], fill=(120, 80, 40, 255))
        h = 4 + (k % 3)
        for y in range(h):
            w = 2 if y > 1 else 1
            c = (ORANGE, (255, 200, 40), RED)[(y + k) % 3]
            d.line([(1.5 - w / 2 + (k + y) % 2 * 0.5, 6 - h + y), (1.5 + w / 2, 6 - h + y)], fill=c + (255,))
    return s.drawn(f"flo_torch{k % 6}", 4, 12, draw)


def throne_win(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    th = throne(s, 13, 16)
    cr = crown(s, 9)
    ty = H - 9
    cy = ty - 11
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        frame_border(s, a, b, GOLD)
        s.pic(th, a, b, X, ty, z=18)
        if kind in ("chorus", "post"):
            sway(s, cr, a, b, X, cy, amp=1, every=1, z=22)
            for side in (-1, 1):
                frames(s, lambda k: torch(s, k + (side > 0)), a, b, X + side * 7, 7, step=0.12, z=20)
        elif kind in ("pre", "build"):
            s.pic(cr, a, b, X, cy, z=22)
            from flo_fx import ramp_marks
            for t in ramp_marks(s, a, b):
                s.ring(t, X, ty, GOLD, r=12, width=1, dur=0.4, z=10)
        else:
            sway(s, cr, a, b, X, cy, amp=1, every=2, z=22)
            swing_line(s, a, b, (C.COLS[name][0], GOLD), head=2, z=3, hits=bars(s, a, b))
    for t in C.DROPS:
        s.pic(cr, t, t + 0.3, X, cy, to=(X, cy - 6), z=24)
        s.pic(cr, t + 0.3, t + 0.6, X, cy - 6, to=(X, cy), z=24)
        s.ring(t, X, cy, GOLD, r=16, width=2, dur=0.6, z=30)
        s.wash(t - 0.025, t + 0.15, WHITE, z=45, fade_out=0.1)
    for t in welcomes(s):
        s.ring(t, X, cy, WHITE, r=10, width=1, dur=0.4, z=29)


def disco_swing(s, a, b, x, top, d=10, amp=3):
    """The disco ball on its string, swinging like a pendulum on the beats."""
    from bieber_common import disco
    bts = [a] + beats(s, a + 0.05, b) + [b]
    k = 0
    for i, (p, q) in enumerate(zip(bts, bts[1:])):
        xa, xb = (x - amp, x + amp) if i % 2 == 0 else (x + amp, x - amp)
        n = max(1, round((q - p) / 0.12))
        for j in range(n):
            t0 = p + (q - p) * j / n
            t1 = p + (q - p) * (j + 1) / n
            f0 = (1 - math.cos(math.pi * j / n)) / 2
            f1 = (1 - math.cos(math.pi * (j + 1) / n)) / 2
            x0, x1 = xa + (xb - xa) * f0, xa + (xb - xa) * f1
            s.pic(disco(s, d, (k % 8) / 8), t0, t1, x0, top + d / 2 + 2, to=(x1, top + d / 2 + 2), z=22)
            k += 1


def party_room(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        frame_border(s, a, b, C.COLS[name][0])
        if name == "v2":                                    # morning window
            bl = first(s, "blinds", a, b, a + 0.4)
            s.pic(sun(s, 12), a, bl + 0.5, X, H, to=(X, 12), z=10)
            frames(s, lambda k: blinds(s, W - 4, 24, min(1.0, k / 6)), bl, bl + 0.9, X, 14, step=0.15, z=12)
            s.pic(blinds(s, W - 4, 24, 1.0), bl + 0.9, b, X, 14, z=12)
            frames(s, lambda k: clock(s, 12, -k / 12), bl + 2.5, b, X, 32, step=0.1, z=16)
            continue
        if kind == "rap":
            sc = [a] + beats(s, a + 0.1, b) + [b]
            s.show(s.word("HOME", GOLD, font=6), a, b, X, 7, enter="top", z=30)
            for i, (p, q) in enumerate(zip(sc, sc[1:])):
                s.pic(s.word(str(i % 100).rjust(2, "0"), WHITE, font=6, shade=PURPLE), p, q, X, 18, z=30)
            crowd(s, a, b, 3, H - 7, z=12, every=2)
            continue
        d = 10
        disco_swing(s, a, b, X, 0, d=d, amp=2 if kind in ("verse", "intro", "outro") else 4)
        s.pic(s.drawn(f"flo_string{H}", 1, 3, lambda dd, im: dd.line([(0, 0), (0, 2)], fill=SILVER + (255,))),
              a, b, X, 1.5, z=21)
        raise_at = [t for t in C.DROPS if a - 0.05 <= t < b] + welcomes(s, a, b)
        crowd(s, a, b, 3, H - 7, raise_at=raise_at, hold=0.6, z=12, every=1 if kind in ("chorus", "post") else 2)
        if kind in ("chorus", "post"):
            s.twinkle(a, b, (CYAN, GOLD, WHITE, RED), count=10, z=2)
            for j, t in enumerate(bars(s, a, b)[::2]):
                col = (SILVER, (220, 190, 120), ICE)[j % 3]
                x = (5, W - 5, 9)[j % 3]
                s.pic(balloon(s, 4, col), t, min(b, t + 3.5), x, H + 4, to=(x + 2, -6), z=8)
        elif kind in ("pre", "build"):
            from flo_fx import ramp_marks
            for t in ramp_marks(s, a, b):
                s.ring(t, X, 7, C.COLS[name][0], r=18, width=1, dur=0.4, z=5)
    for t in C.DROPS:
        s.wash(t - 0.025, t + 0.15, WHITE, z=45, fade_out=0.1)
        s.ring(t, X, 7, GOLD, r=30, width=2, dur=0.6, z=44)


def build(s):
    {"u1": champagne, "u3": throne_win, "seeds": party_room}[WHICH](s)
