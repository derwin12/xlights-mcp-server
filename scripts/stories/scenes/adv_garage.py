"""'That Time Of Year' - the garage doors (story picked by --model). No film clip: original art only.

  "Matrix Garage Right" 66x44  THE COMPLETE STORY: a 24-door Advent calendar. Pip the snowman waits in the snow, then every
                               phrase opens the next door on another tradition; door 24 bursts open and it all comes out
  "Matrix Garage Left" 48x27   the view next door, no words: a toy carousel turning, faster in the loud parts
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402
from adv_common import (DOORS, EMBER, END, FLAME, ITEM_COL, LIME, MINT, ORCHID, P, PLUM, SKY, SNOW, SPRUCE, STRAW, WHITE,  # noqa: E402
                        backdrop, calendar_im, dim, door_im, item_im, parts, paste, pip_im, steps, title, toy_im)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "adv_garL" if "Left" in MODEL else "adv_garR"


def snowfall(s, a, b, n, z=30, seed=0):
    flake = s.drawn("adv_fl", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=C.rgba(SNOW)))
    for j in range(n):
        t = a + (b - a - 3) * j / n
        x = (j * 29 + seed * 7) % s.W
        s.pic(flake, t, t + 3, x, -2, to=(x + (-3, 3, 0)[j % 3], s.H + 2), z=z)


def right(s):
    c = s.cues
    W, H = s.W, s.H

    def pip(a, b, x, foot, h, pose, z=26, flip=False, div=1, **kw):
        for k, (p, q) in enumerate(steps(c, a, b, div)):
            im = pip_im(h, k, pose, flip)
            paste(s, f"pip{h}{pose}{k % 2}{int(flip)}", im, p, q, at=(x - im.width / 2, foot - h), z=z, **kw)

    # intro (talking, very quiet): the shut calendar in the snow, Pip walks along it and looks up; a number winks now and then
    a, b = .5, P["intro"][1]
    paste(s, "cal0", calendar_im(W, H, 0, .8), a, b, z=2, fade_in=2)
    snowfall(s, 1.5, b, 44)
    s.pic(s.drawn("adv_drift", W, 7, lambda d, im: (d.ellipse([-14, 1, 40, 16], fill=C.rgba(SNOW)), d.ellipse([26, 2, 80, 16], fill=C.rgba((200, 216, 250))))),
          a, P["ride"][1], W / 2, H - 3, z=20, fade_in=2)
    walk = steps(c, 4.5, 16.5, 1)
    for k, (p, q) in enumerate(walk):
        u0, u1 = k / len(walk), (k + 1) / len(walk)
        im = pip_im(24, k, "stand")
        paste(s, f"walk{k % 2}", im, p, q, at=(-20 + 44 * u0, H - 27), to=(-20 + 44 * u1, H - 27), z=26)
    pip(16.5, 25, 34, H - 3, 24, "stand")
    pip(25, b, 34, H - 3, 24, "point")
    for k, t in enumerate(c.bars_in(6, b - 1)):
        i = (k * 7 + 3) % 24
        s.ring(t, (i % 6 + .5) * W / 6, (i // 6 + .5) * H / 4, (FLAME, MINT, ORCHID)[k % 3], r=8, width=2, dur=1.0, z=8)

    # ride (the band starts): the title over the bouncing calendar
    a, b = P["ride"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"calr{k % 2}", calendar_im(W, H, 0, (.62, .85)[k % 2]), p, q, z=2)
    pip(a, b, W / 2, H - 1, 22, "cheer")
    for text, t0, t1, col in (("THAT", a, a + 1.9, MINT), ("TIME", a + 1.9, a + 3.8, FLAME), ("OF", a + 3.8, a + 5.4, ORCHID), ("YEAR", a + 5.4, b, LIME)):
        s.show(title(s, text, WHITE, col, 2), t0, t1, W / 2, 9, enter="pop", enter_s=.15, exit="fade", exit_s=.2, z=40, hits=c.beats_in(t0 + .3, t1 - .4), amp=1)

    # the doors: calendar behind, the open door big on the left, Pip on the right
    stop = P["slow"][0]
    for i, (t, name) in enumerate(DOORS[:23]):                      # 24 waits for the last chorus
        e = min(DOORS[i + 1][0], stop)
        paste(s, f"cal{i + 1}", calendar_im(W, H, i, .42), t, e, z=2)
        left = i % 2 == 0
        dx = 1 if left else W - 43
        paste(s, f"half{ITEM_COL[name][0]}_{ITEM_COL[name][2]}", door_im(42, 42, ITEM_COL[name], .5), t, t + .14, at=(dx, 1), z=10)
        paste(s, f"door{ITEM_COL[name][0]}_{ITEM_COL[name][2]}", door_im(42, 42, ITEM_COL[name]), t + .14, e, at=(dx, 1), z=10)
        for k, (p, q) in enumerate(steps(c, t + .14, e, 1)):
            paste(s, f"it_{name}{k % 2}", item_im(name, 32, k), p, q, at=(dx + 5, 6 - (k % 2)), z=14)
        num = title(s, str(i + 1), WHITE, FLAME, 2)
        px = 54 if left else 12
        s.show(num, t, min(e, t + 2.2), px, 9, enter="pop", enter_s=.15, exit="fade", exit_s=.3, z=30)
        pip(t, e, px, H - 1, 26, ("point", "cheer")[i % 2], flip=left)
        s.ring(t + .1, dx + 21, 22, (FLAME, MINT, ORCHID, WHITE)[i % 4], r=30, width=3, dur=.6, z=18)

    # slow: night; the calendar rests, only door 24 glows brighter, Pip alone under the stars
    a, b = P["slow"]
    backdrop(s, "slow", a, b, .8, fade_in=.8)
    s.twinkle(a, b, (WHITE, STRAW, SKY), count=6, z=3)
    s.pic(s.drawn("adv_drift", W, 7, lambda d, im: d.rectangle([0, 0, W, 7], fill=C.rgba(SNOW))), a, b, W / 2, H - 3, z=20)
    bars = [a] + c.bars_in(a + .5, b - .5) + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        g = .35 + .65 * k / max(1, len(bars) - 2)
        z_ = 30
        im = door_im(z_, z_, FLAME, 0)
        paste(s, f"last{round(g * 10)}", im, p, q, at=(W - 34, 9), z=10)
        s.ring(p, W - 19, 24, dim(FLAME, g), r=round(12 + 16 * g), width=3, dur=1.4, z=8)
        s.pic(title(s, "24", WHITE, FLAME, 1), p, q, W - 19, 24, z=16)
    pip(a, b, 15, H - 4, 28, "stand", div=1)
    snowfall(s, a, b, 20, seed=3)

    # final: door 24 opens on the whole sky, the traditions parade round the big tree
    a, b = P["final"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        backdrop(s, ("final", "v3")[k // 4 % 2], p, q, .75)
        paste(s, f"ftree{k % 2}", item_im("tree", 42, k), p, q, at=(W / 2 - 21, 1), z=10)
    names = [n for _, n in DOORS if n != "tree"]
    n, t = 0, a
    beats = c.beats_in(a, b - 1)
    for t in beats[::2]:                                            # one from each side, over the top and down
        for sg in (-1, 1):
            im = item_im(names[n % len(names)], 14, n)
            key = s.image(f"adv_par{names[n % len(names)]}", im)
            x0, x1 = (-8, W * .36) if sg < 0 else (W + 8, W * .64)
            s.pic(key, t, min(b, t + 1.9), x0, 7 + (n % 3) * 4, to=(x1, H - 8), z=18, fade_out=.2)
            n += 1
    for t in c.bars_in(a, b - .7):
        s.ring(t, W / 2, 5, (FLAME, WHITE, ORCHID)[int(t) % 3], r=40, width=4, dur=.8, z=8)
    pip(a, b, 11, H - 1, 22, "cheer", z=28)
    pip(a, b, W - 12, H - 1, 22, "cheer", z=28, flip=True)

    # outro: a greeting, the full calendar twinkling behind
    a, b = P["outro"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"calz{k % 2}", calendar_im(W, H, 24, (.75, 1.0)[k % 2]), p, q, z=2, fade_out=1.2 if q >= b else 0)
    s.pic(s.drawn("adv_band", W, 22, lambda d, im: (d.rectangle([0, 0, W, 22], fill=C.rgba((60, 0, 70))), d.line([(0, 0), (W, 0)], fill=C.rgba(FLAME)),
                                                  d.line([(0, 21), (W, 21)], fill=C.rgba(FLAME)))), a, b, W / 2, H / 2, z=12, fade_out=1.2)
    s.show(title(s, "HAPPY", WHITE, LIME, 1), a, b, W / 2, H / 2 - 5, enter="pop", exit="fade", exit_s=1.2, z=30, hits=c.beats_in(a + .5, b - 2), amp=1)
    s.show(title(s, "HOLIDAYS", WHITE, FLAME, 1), a + .5, b, W / 2, H / 2 + 5, enter="pop", exit="fade", exit_s=1.2, z=30)
    s.windows = [(0.0, c.duration)]


def left(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2

    def canopy(k):
        def draw(d, im):
            cols = (EMBER, STRAW, SPRUCE, STRAW)
            n = 12
            for i in range(n):
                x0, x1 = 2 + (W - 5) * i / n, 2 + (W - 5) * (i + 1) / n
                d.polygon([(X, 0), (x0, 7), (x1, 7)], fill=C.rgba(cols[(i + k) % 4]))
            for i in range(0, W - 3, 3):
                d.rectangle([2 + i, 8, 3 + i, 8], fill=C.rgba((FLAME, ORCHID, MINT)[(i // 3 + k) % 3]))
        return s.drawn(f"adv_canopy{k % 12}", W, 9, draw)
    toys = ("horse", "goose", "bear", "hare", "horse", "goose")
    ang = 0.0
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .6, **fd)
        st = steps(c, a, b, 2)
        rate = {"intro": .045, "slow": .05}.get(nm, .13 if C.hot(nm) else .09)
        for k, (p, q) in enumerate(st):
            f = dict(fade_in=1.5 if nm == "intro" and k == 0 else 0, fade_out=min(1.0, q - p) if nm == "outro" and q == b else 0)
            s.pic(canopy(k // 2 if nm != "intro" else k // 4), p, q, X, 4.5, z=30, **f)
            a1 = ang + rate
            for j, toy in enumerate(toys):
                th, th1 = ang + j * math.pi / 3, a1 + j * math.pi / 3
                x, x1, front = X + 21 * math.sin(th), X + 21 * math.sin(th1), math.cos(th) > 0
                h = 16 if front else 10
                y = 16.5 + (1.2 if (k // 2 + j) % 2 else -1.2) if front else 14
                im = toy_im(toy, h, flip=not front)
                paste(s, f"toy{toy}{h}", im, p, q, at=(x - h / 2, y - h / 2), to=(x1 - h / 2, y - h / 2), z=20 if front else 8, **f)
            ang = a1
        s.pic(s.drawn("adv_base", W, 3, lambda d, im: (d.rectangle([1, 0, W - 2, 2], fill=C.rgba(PLUM)), [d.point((x, 1), fill=C.rgba(FLAME)) for x in range(3, W - 2, 4)])),
              a, b, X, H - 1.5, z=32, **fd)
        s.pic(s.drawn("adv_pole", 3, H - 10, lambda d, im: d.rectangle([0, 0, 2, H], fill=C.rgba(STRAW))), a, b, X, 9 + (H - 11) / 2, z=14, **fd)
        if C.hot(nm):
            for i, t in enumerate(c.bars_in(a, b - .7)):
                s.burst(t, t + .5, (FLAME, WHITE), n=6, at=(6 if i % 2 else W - 6, 12), z=26)
    s.windows = [(0.0, c.duration)]
    _ = END


def build(s):
    (left if "Left" in MODEL else right)(s)
