"""The End Of The World - the nine short mega tree scenes repainted with led_paint (times as in eotw_tree.py).

Sun, tide, birds, stars, morning, heart, tears and GOODBYE twice, on the deep blue of the trees' spirals; the AA tree is
champagne, the AAA tree ice. Laid out on 28x50 and stretched to the tree; the street sees columns 7-21.
Written by end_of_the_world_v10.py, which paints on every core and takes the old scenes off.
"""
import math
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import T  # noqa: E402
from eotw_minis_v2 import heart_sd  # noqa: E402
from led_paint import Paint, ease, mix  # noqa: E402

PREFIX = "eotw_tree2"
FPS = 10
WINS = [(T["sun"] - 0.6, 12.4), (T["sea"] - 0.5, 19.0), (T["birds"] - 0.4, 40.6), (T["stars"] - 0.4, 47.4),
        (T["morning"] - 0.6, 68.2), (T["heart"] - 0.5, 96.8), (T["eyes"] - 0.4, 103.4), (T["bye1"] - 0.5, 117.1), (T["bye2"] - 0.5, 148.2)]
WINS = [(round(a * FPS) / FPS, round(b * FPS) / FPS) for a, b in WINS]
CHAMPAGNE = dict(line=(255, 215, 154), soft=(192, 122, 32), ramp=((120, 74, 40), (244, 196, 132), (255, 244, 222)))
ICE = dict(line=(212, 232, 255), soft=(44, 128, 255), ramp=((50, 80, 160), (176, 208, 255), (255, 255, 255)))
_r = random.Random(8)
STARS = [(_r.random(), _r.random(), _r.random()) for _ in range(44)]
TWO_PI = math.tau


def build(s):
    c = s.cues
    p = Paint(s.W, s.H)
    fx, fy = s.W / 28, s.H / 50
    p.X, p.Y = p.X / fx, p.Y / fy
    flat = p.X
    s.windows = [(0, 0)]                                                     # cut nothing: the scenes are opaque
    C = ICE if s.W >= 32 else CHAMPAGNE
    beats = c.beats_in(0, c.duration)

    def pulse(t, tau=.2):
        k = [b for b in beats if b <= t + 1e-3]
        return math.exp(-(t - k[-1]) / tau) if k else 0.0

    def rounded(cy):
        """Undo the cone's taper around row cy, so round things look round."""
        p.X = 14 + (flat - 14) * (.08 + .0184 * p.Y) / (.08 + .0184 * min(max(cy, 6), 50))

    def night(t, top=(1, 3, 18), mid=(4, 14, 96), low=(8, 34, 170), stars=1.0):
        p.sky([(0, top), (26, mid), (50, low)])
        edge = np.clip(1 - (np.abs(flat - 14) / 7.4) ** 2, .12, 1)           # darker towards the edges, like the spirals' blue
        p.buf *= edge[..., None]
        for x, y, ph in STARS:
            v = stars * (.3 + .7 * math.sin(t * (1 + ph) + ph * 40))
            if v > .08:
                p.dot(int(x * s.W), int(y * s.H), (190, 212, 255), v * .8)

    def rays(cx, cy, n, spin, reach, col, a):
        ang, r = np.arctan2((p.Y - cy) * .62, p.X - cx), np.hypot(p.X - cx, (p.Y - cy) * .62)
        p.buf += (np.clip(np.sin(ang * n + spin), 0, 1) ** 1.5 * np.exp(-(r / reach) ** 2) * a)[..., None] * np.asarray(col, np.float32) / 255

    def disc(cx, cy, r, a=1.0):
        p.over(p.cover(p.ell(cx, cy, r + .9, (r + .9) * 1.62), 1.6), (255, 138, 34), .75 * a)
        p.over(p.cover(p.ell(cx, cy, r, r * 1.62), .7), (255, 206, 96), a)
        p.over(p.cover(p.ell(cx, cy - .4, r * .62, r), 1.4), (255, 246, 206), a)

    def water(t, y, glint=None):
        """A dark sea from row y down; its ripples run right round the tree."""
        w = y + .5 * np.sin(flat * TWO_PI / 28 * 3 + t * 1.6)
        m = p.cover(w - p.Y)
        p.over(m, (2, 10, 60))
        rip = np.clip(np.sin(p.Y * 1.9 + 1.1 * np.sin(flat * TWO_PI / 28 * 4 + t) - t * 2), 0, 1) ** 3
        p.over(m * rip, (24, 84, 214), .55)
        if glint:
            path = np.clip(1 - np.abs(flat - 14) / (1.6 + (p.Y - y) * .28), 0, 1)
            p.over(m * path * (.3 + .7 * rip), glint, .95)

    def sunrise(t, t0, t1):
        u = ease((t - t0) / 1.8)
        night(t, mid=mix((4, 12, 90), (20, 24, 128), u), low=mix((8, 30, 150), (150, 60, 60), u), stars=1 - .7 * u)
        cy = 46 - 25 * u
        rounded(cy)
        p.glow(14, cy, 9, (255, 110, 30), .55 * u)
        rays(14, cy, 10, t * .7, 13, (255, 170, 70), .55 * u * (.8 + .4 * pulse(t)))
        disc(14, cy, 3.5 + .25 * pulse(t))
        p.X = flat
        water(t, 39, (255, 190, 90))

    def tide(t, t0, t1):
        night(t, low=(6, 24, 130))
        u = (t - t0) / (t1 - t0)
        rush = ease(u / .55) * (1 - .55 * ease((u - .62) / .38))              # it runs up the shore, then slides back
        for k, (shade, lag) in enumerate((((6, 34, 150), .0), ((10, 66, 206), .1), ((26, 120, 240), .2))):
            y = 50 - (34 - k * 7) * max(0, rush - lag * (1 - rush)) + 1.5 * np.sin(flat * TWO_PI / 28 * 2 + t * 2.4 + k * 2) + .7 * np.sin(flat * TWO_PI / 28 * 5 - t * 3 + k)
            p.over(p.cover(y - p.Y), shade)
            p.over(np.clip(1 - np.abs(p.Y - y - .6) / 1.3, 0, 1), C["line"], .95)                          # foam
            foam = np.clip(np.sin(flat * 2.1 + k * 2 + t) * np.sin(p.Y * 1.3 - t * 2 + k), 0, 1) ** 2
            p.over(np.clip(1 - (p.Y - y) / 6, 0, 1) * (p.Y > y) * foam, (200, 226, 255), .6)
        for j in range(9):                                                   # spray
            v = (t * 1.5 + j * .31) % 1
            p.over(p.cover(p.ell((j * 5.3) % 28, 50 - 34 * rush - 5 * math.sin(math.pi * v), .45, .6)), (255, 255, 255), (1 - v) * rush)

    def bird(x, y, size, flap, a=1.0):
        f, Y = math.sin(flap), p.Y
        p.Y = y + (Y - y) / 1.5                                              # rows sit closer together than columns
        for off in (-28, 0, 28):                                             # they fly right round the tree
            X = x + off
            if not -6 < X < 34:
                continue
            p.solid(p.cap(X - 1.5 * size, y + .7 * size, X + 1.5 * size, y - .3 * size, .75 * size, .5 * size), C["ramp"], R=1, a=a)
            for sd, r in ((-1, .55), (1, .6)):
                ex, ey = X + sd * 1.5 * size, y - 2.1 * size * f
                p.solid(p.cap(X, y, ex, ey, r * size, .55 * size), C["ramp"], R=.8, a=a)
                p.solid(p.cap(ex, ey, X + sd * 3.3 * size, y - 2.7 * size * f + .9 * size, .5 * size, .22), C["ramp"], R=.6, a=a)
        p.Y = Y

    def birds(t, t0, t1):
        night(t)
        rounded(13)
        p.glow(14, 12, 8, (60, 100, 220), .5)
        p.solid(p.ell(14, 12, 3.6, 3.7), ((110, 130, 200), (214, 226, 255), (255, 255, 250)), R=3.6)       # they cross the moon
        p.X = flat
        for k in range(4):
            u = (t - t0 - k * .42) / 3.2
            if u > 0:
                bird((2 + 25 * u + k * 1.5) % 28, 47 - 52 * u + (k % 2) * 4, 1.2 - .1 * (k % 3), t * 11 + k * 1.3)

    def stars(t, t0, t1):
        night(t, mid=(3, 10, 74), low=(6, 22, 124))
        places = [(14, 24), (10, 13), (18, 34), (9.5, 36), (17.5, 15), (13, 43), (15, 7), (19, 25), (8.8, 25)]
        for k, (x, y) in enumerate(places):
            a = t0 + .25 + k * .24
            u = (t - a) / .35
            if u <= 0:
                continue
            g = (1.25 - .25 * ease(u - 1)) * ease(u) * (.86 + .14 * math.sin(t * 3 + k * 2)) * (1.25 if k == 0 else .62 + .12 * (k % 3))
            rounded(y)
            X = 14 + (x - 14)
            col = C["line"] if k % 3 else (255, 255, 255)
            p.glow(X, y, 3.2 * g, C["soft"], .65)
            dx, dy = np.abs(p.X - X), np.abs(p.Y - y) * .62
            p.over(np.clip((1 - (np.sqrt(dx) + np.sqrt(dy)) / math.sqrt(4.3 * g)) * 4, 0, 1), col)          # four points
        p.X = flat
        u = (t - t0 - 2.2) / .8                                              # one shooting star
        if 0 < u < 1:
            x, y = 7 + 15 * u, 8 + 26 * u
            for j in range(9):
                p.over(p.cover(p.ell(x - j * .85, y - j * 1.45, .7 - .06 * j, .8 - .06 * j)), (255, 255, 255), (1 - j / 9) * (1 - u * .5))

    def morning(t, t0, t1):
        u = ease((t - t0) / 2.4)
        night(t, top=mix((1, 3, 18), (10, 30, 120), u), mid=mix((4, 14, 96), (50, 80, 200), u), low=mix((10, 26, 120), (255, 150, 70), u), stars=1 - u)
        cy = 47 - 11 * u
        rounded(cy)
        rays(14, cy, 7, t * .45, 25, (255, 190, 100), .62 * u)               # long beams up the whole tree
        p.glow(14, cy, 10, (255, 120, 40), .5 * u)
        disc(14, cy, 5.2)
        p.X = flat
        for k, (y, col) in enumerate(((39.5, (18, 34, 104)), (43.5, (8, 16, 62)))):                         # hills
            hill = y + 1.9 * np.sin(flat * TWO_PI / 28 * (2 + k) + 1 + k * 2)
            p.over(p.cover(hill - p.Y), col)
            p.over(np.clip(1 - np.abs(p.Y - hill - .4) / .8, 0, 1), (255, 184, 104), .7 * u * (1 - .4 * k))
        for k in range(3):                                                   # small birds going up with the light
            v = (t - t0 - 1.2 - k * .3) / 3
            if v > 0:
                bird(9.5 + k * 4 + 3 * v, 26 - 20 * v + k * 3, .5, t * 12 + k)

    def heart(t, t0, t1):
        k = pulse(t, .16)
        night(t, mid=(10, 6, 62), low=(28, 4, 52), stars=.7)
        cy = 25
        rounded(cy)
        p.glow(14, cy, 7 + 2 * k, (200, 10, 50), .22 + .2 * k)
        bs = [b for b in beats if t - 1.1 < b <= t]
        d = np.hypot(p.X - 14, (p.Y - cy) * .62)
        for b in bs:                                                         # a soft ring leaves on every beat
            q = (t - b) / 1.1
            p.buf += (np.exp(-((d - 6 - 11 * q) / 1.0) ** 2) * .4 * (1 - q) ** 1.5)[..., None] * np.asarray((255, 70, 100), np.float32) / 255
        Y = p.Y
        p.Y = cy + (Y - cy) * .62
        sd, _ = heart_sd(p, 14, cy, 4.0 + .5 * k)
        p.Y = Y
        p.solid(sd, ((96, 0, 30), (228, 10, 44), (255, 70, 90)), R=2.8, key=(-.5, -.7, .5), rim=(120, 20, 60))
        p.over(p.cover(p.ell(12.1, cy - 3.6, .5, 1.0, .5), .7), (255, 200, 205), .8)

    def tears(t, t0, t1):
        night(t, top=(1, 3, 14), mid=(3, 10, 58), low=(6, 26, 120), stars=.35)
        ripples = np.zeros_like(p.Y)
        for k in range(12):
            a = t0 + .1 + k * .31
            x = (14, 10, 17.5, 12, 19, 8.6)[k % 6]
            u = (t - a) / 1.15
            if 0 < u < 1:
                y, r = -4 + 47 * u ** 1.5, 1.45 if k % 3 == 0 else 1.05
                p.glow(x, y, 2.6 * r, (60, 140, 255), .35)
                drop = np.minimum(p.ell(x, y, r, r * 1.5), p.cap(x, y - .6 * r, x, y - 3.9 * r, r * .72, .12))
                p.solid(drop, ((14, 60, 180), (84, 168, 255), (226, 244, 255)), R=1.4, key=(-.6, -.6, .5), rim=(120, 190, 255))
                p.over(p.cover(p.ell(x - .35 * r, y - .2 * r, .3, .6)), (255, 255, 255))
            elif 1 <= u < 2:                                                 # rings spread on the water where they land
                q = u - 1
                ripples += np.exp(-((np.hypot(flat - x, (p.Y - 45) * 2.4) - 7 * q) / .8) ** 2) * (1 - q)
        water(t, 42)
        p.over(np.clip(ripples, 0, 1) * (p.Y > 41.5), C["line"], .9)

    LET = [s.images[s.word(ch, (255, 255, 255), font=6)] for ch in "GOODBYE"]

    def goodbye(t, t0, t1, last):
        night(t, mid=(4, 12, 84), low=(6, 26, 140), stars=.8)
        tilt = p.Y * .11 * (1 if s.W < 32 else -1)                           # a slow veil of light behind the word
        veil = np.clip(np.sin((flat * TWO_PI / 28 + tilt - t * .7)), 0, 1) ** 3
        p.buf += (veil * .1)[..., None] * np.asarray(C["soft"], np.float32) / 255
        step = 9 if s.H >= 60 else 7
        top = (s.H - step * 7) // 2 + 1
        for k, im in enumerate(LET):
            a = t0 + .5 + k * .12
            u = ease((t - a) / .35)
            go = ease((t - t1 + (1.9 if last else .9) - (6 - k) * (.17 if last else .04)) / .8)             # they leave one by one, upwards
            v = u * (1 - go)
            if v <= .03:
                continue
            al = np.asarray(im.getchannel("A"))
            x0, y0 = round(s.W / 2 - im.width / 2), top + k * step - round(go * 7)
            p.glow(14, (y0 + im.height / 2) / fy, 3.4, C["soft"], .2 * v)
            for yy, xx in zip(*np.nonzero(al > 100)):
                p.stamp(x0 + xx, y0 + yy, mix((255, 255, 255), C["line"], .6 * yy / im.height), v)

    draws = [sunrise, tide, birds, stars, morning, heart, tears, lambda *a: goodbye(*a, False), lambda *a: goodbye(*a, True)]

    def frame(t):
        for (a, b), draw in zip(WINS, draws):
            if a - 1e-6 <= t < b - 1e-6:
                p.start()
                p.X = flat
                draw(t, a, b)
                p.X = flat
                return p.out(level=ease((t - a + .08) / .4) * ease((b - t) / .4))
        return None

    s.frame = frame
    painted = getattr(s, "painted", None)
    if painted is None:
        return
    for t, im in painted:
        s.pic(s.image(f"{s.W}_{round(t * FPS):04d}", im), t, t + 1 / FPS, s.W / 2, s.H / 2, z=20)
