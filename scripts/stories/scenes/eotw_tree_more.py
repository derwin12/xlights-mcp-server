"""The End Of The World - three more scenes for both mega trees, painted with led_paint, on top of eotw_tree.py's.

    python matrix_scenes.py stories/scenes/eotw_tree_more.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/eotw_tree_more.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ

The Earth turns, then cracks ('the end of the world'); an hourglass runs out ('life goes on'); a rose climbs the tree and
opens after the key change. Everything is laid out on 28x50 and stretched to the tree; objects stay in its front half.
Only these windows are cut from the tree's own layers. Don't run it twice on one file: --overlay would stack a copy.
"""
import math
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from led_paint import Paint, ease  # noqa: E402

PREFIX = "eotw_tree_more"
FPS = 10
WINS = [(51.8, 57.4), (82.6, 89.0), (118.8, 127.6)]
_r = random.Random(3)
STARS = [(_r.random(), _r.random(), _r.random()) for _ in range(46)]
GOLD = ((120, 50, 10), (238, 158, 34), (255, 236, 150))


def build(s):
    c = s.cues
    p = Paint(s.W, s.H)
    fx, fy = s.W / 28, s.H / 50
    p.X, p.Y = p.X / fx, p.Y / fy                                            # draw in 28x50 units
    s.windows = WINS
    beats = c.beats_in(0, c.duration)

    def pulse(t):
        k = [b for b in beats if b <= t + 1e-3]
        return math.exp(-(t - k[-1]) / .2) if k else 0.0

    def stars(t, a=1.0):
        for x, y, ph in STARS:
            v = a * (.35 + .65 * math.sin(t * (1 + ph) + ph * 40))
            if v > .08:
                p.dot(int(x * s.W), int(y * s.H), (215, 228, 255), v)

    def earth(t):
        t0, end = WINS[0]
        crack = ease((t - 54.8) / 1.5)                                       # 'world', then 'it ended'
        p.sky([(0, (3, 3, 22)), (28, (12, 10, 62)), (50, (52, 14, 84))])
        stars(t)
        cy = 28 + 34 * (1 - ease((t - t0) / 1.3))
        cx, R, Q = 14, 5.0, 8.4                                              # wide and high radius: round on the cone
        flat = p.X
        p.X = 14 + (flat - 14) * (.08 + .0184 * p.Y) / (.08 + .0184 * min(cy, 50))   # undo the taper across its height
        p.glow(cx, cy, 10, (255, 70, 20) if crack > .3 else (40, 120, 255), .55 + .3 * pulse(t))
        dx, dy = (p.X - cx) / R, (p.Y - cy) / Q
        lat = np.arcsin(np.clip(dy, -1, 1))
        lon = np.arcsin(np.clip(dx / np.maximum(.08, np.cos(lat)), -1, 1)) + t * .85
        land = np.sin(lon * 2 + 1.1 * np.sin(lat * 2.4)) + .6 * np.sin(lon * 3 + lat * 3 + 2) + .1
        cloud = np.sin(lon * 2.4 - lat * 6 + t * .3) + .6 * np.sin(lon * 5 + lat * 3)
        ice = np.clip((np.abs(lat) - 1.12) * 6, 0, 1)
        p.solid(p.ell(cx, cy, R, Q), ((4, 12, 84), (18, 92, 226), (110, 200, 255)), R=R, key=(-.6, -.5, .6), rim=(70, 130, 255),
                rim_dir=(-.7, -.7), paint=[(np.clip(land * 3, 0, 1), ((6, 60, 20), (44, 176, 40), (196, 226, 70))),
                                          (np.clip((cloud - 1.15) * 2.5, 0, .85), ((90, 100, 160), (230, 238, 255), (255, 255, 255))),
                                          (ice, ((120, 140, 200), (235, 245, 255), (255, 255, 255)))])
        if crack:
            pts = [(-1.0, -8.2), (.9, -4.4), (-1.1, -.6), (1.1, 3.4), (-.4, 8.2)]
            n = crack * 4
            for i, (a, b, start) in enumerate([(pts[k], pts[k + 1], k) for k in range(4)] + [((-1.1, -.6), (-3.8, 1.4), 2), ((1.1, 3.4), (3.5, 1.2), 3)]):
                u = min(1, max(0, n - start))
                if u:
                    q = (cx + a[0], cy + a[1], cx + a[0] + (b[0] - a[0]) * u, cy + a[1] + (b[1] - a[1]) * u)
                    p.over(p.cover(p.cap(*q, .8)), (150, 16, 0), .9)
                    p.over(p.cover(p.cap(*q, .45)), (255, 196, 60))
            for j in range(12):                                              # sparks thrown off the crack
                u = ((t - 55.2) * .8 + j * .37) % 1
                if t > 55.2:
                    g = j * 2.4
                    p.over(p.cover(p.ell(cx + (3 + 7 * u) * math.cos(g), cy + (6 + 13 * u) * math.sin(g), .6, .6)), (255, 170, 50), 1 - u)
        p.X = flat

    def hourglass(t):
        t0, end = WINS[1]
        f = min(1, max(0, (t - t0 - .4) / (end - t0 - 1.0)))                 # share of the sand that has run
        p.sky([(0, (20, 4, 52)), (26, (74, 16, 104)), (50, (170, 52, 96))])
        stars(t, .7)
        p.glow(14, 26, 12, (255, 120, 70), .34 + .12 * pulse(t))
        cx, top, mid, bot = 14, 11, 26, 41
        d = np.abs(p.Y - mid)
        half = .55 + 4.9 * np.clip(d / 11.5, 0, 1) ** .75 * np.where(d > 11.5, np.sqrt(np.clip(1 - ((d - 11.5) / 4.6) ** 2, 0, 1)), 1)
        g = np.maximum(np.abs(p.X - cx) - half, d - 15)
        p.over(p.cover(g), (70, 66, 140), .55)
        sand = ((176, 70, 10), (255, 176, 44), (255, 240, 150))
        lvl = 15.5 + 9.6 * f ** 1.3 + .5 * (1 - ((p.X - cx) / 4) ** 2) * (f > 0)   # it dips in the middle
        up = np.maximum(np.maximum(g + .5, lvl - p.Y), p.Y - mid)
        pile = bot - .6 - 10.5 * f ** .7 + .55 * np.abs(p.X - cx)
        low = np.maximum(np.maximum(g + .5, pile - p.Y), mid + 1 - p.Y)
        for q in (up, low):
            p.solid(q, sand, R=3, key=(-.6, -.5, .6))
        if 0 < f < 1:
            p.over(p.cover(np.maximum(np.abs(p.X - cx - .12 * math.sin(t * 30)) - .42, np.maximum(mid - 1.5 - p.Y, p.Y - (bot - 10 * f ** .7)))), (255, 224, 120))
            for j in range(6):
                u = (t * 2.2 + j / 6) % 1
                p.over(p.cover(p.ell(cx + .8 * math.sin(j * 9), mid + 13 * u, .4, .5)), (255, 246, 190), .8)
        edge = np.abs(g) - .28
        p.over(p.cover(edge), (176, 206, 255), .75)
        p.over(p.cover(p.cap(cx - 3.6, 15, cx - 3.3, 19.5, .45)), (255, 255, 255), .8)                 # glints
        p.over(p.cover(p.cap(cx - 3.8, 34, cx - 4.0, 37, .4)), (255, 255, 255), .55)
        for sd in (-1, 1):
            p.solid(p.cap(cx + sd * 6.0, top, cx + sd * 6.0, bot, .62), GOLD, R=.7)
        for y in (top - .6, bot + .6):
            p.solid(np.maximum(np.abs(p.X - cx) - 7, np.abs(p.Y - y) - 1.3), GOLD, R=1.3)
            p.solid(np.maximum(np.abs(p.X - cx) - 5.4, np.abs(p.Y - (y - 1.6 if y < mid else y + 1.6)) - .7), GOLD, R=.8)

    def rose(t):
        t0, end = WINS[2]
        grow, op = ease((t - t0) / 3.0), ease((t - t0 - 2.6) / 2.6)
        p.sky([(0, (78, 14, 82)), (24, (214, 64, 66)), (50, (255, 178, 56))])
        ang = np.arctan2(p.Y - 15, p.X - 14)
        r = np.hypot(p.X - 14, p.Y - 15)
        p.buf += (np.clip(np.sin(ang * 8 + t * .5), 0, 1) * np.exp(-(r / 20) ** 2) * .4 * op)[..., None] * np.asarray((255, 190, 80), np.float32) / 255
        green = ((6, 50, 40), (30, 140, 66), (170, 232, 96))
        tip = 51 - 33 * grow
        cxs = 14 + 1.7 * np.sin(p.Y * .2 + .4) * np.clip((p.Y - 16) / 10, 0, 1)
        p.solid(np.maximum(np.abs(p.X - cxs) - .95, tip - p.Y), green, R=1)
        for i, y in enumerate((45, 38.5, 32, 26.5)):
            u = ease((51 - 33 * grow < y) * (y - tip) / 5)
            if u > .05:
                sd = 1 if i % 2 else -1
                x0 = 14 + 1.7 * math.sin(y * .2 + .4) * min(1, (y - 16) / 10)
                sway = .12 * math.sin(t * 1.6 + i)
                p.solid(p.ell(x0 + sd * 3.1 * u, y - 1.3 * u, 3.0 * u, 1.45 * u, sd * (-.45 + sway)), green, R=1.3)
                p.over(p.cover(p.cap(x0 + sd * .8, y - .3, x0 + sd * 5.2 * u, y - 2.2 * u, .22)), (12, 84, 48), .8)
        cx, cy, B = 14, max(15.0, tip - 2.5), 1 + .05 * pulse(t)
        for sd in (-1, 1):
            p.solid(p.ell(cx + sd * 2, cy + 4.2, 2.6, 1, sd * -.5), green, R=1)
        outer, inner = ((130, 0, 40), (232, 26, 72), (255, 130, 140)), ((104, 0, 34), (206, 12, 58), (255, 104, 120))
        L = dict(key=(-.4, -.75, .5), rim=(255, 120, 60), rim_dir=(.6, -.6))
        for ring, (n, dist, rx, ry) in enumerate(((5, 4.1, 3.3, 2.7), (5, 2.5, 2.7, 2.2), (3, 1.2, 1.9, 1.6))):
            k = (op if ring == 0 else .35 + .65 * op if ring == 1 else .7 + .3 * op) * B
            for j in range(n):
                a = j * math.tau / n + ring * .6 - 1.57
                x, y = cx + dist * k * math.cos(a), cy + dist * k * math.sin(a) * 1.05
                p.over(p.cover(p.ell(x, y, rx * (.5 + .5 * k) + .35, ry * (.55 + .45 * k) + .35, a + 1.57), .5), (84, 0, 30), .75)
                p.solid(p.ell(x, y, rx * (.5 + .5 * k), ry * (.55 + .45 * k), a + 1.57), outer if (j + ring) % 2 else inner, R=2, **L)
        p.solid(p.ell(cx, cy, 1.3, 1.2), ((90, 0, 30), (180, 6, 50), (255, 90, 110)), R=1.2)
        p.over(p.cover(np.abs(p.ell(cx + .2, cy + .1, 1.6, 1.4)) - .22), (255, 150, 160), .5 * op)
        for j in range(12):                                                  # once open, petals drift down round the tree
            u = (t - t0 - 4.6 - j * .33) / 2.6
            if 0 <= u < 1:
                p.solid(p.ell((j * 11.3) % 28 + 2.5 * math.sin(u * 6 + j), -2 + 54 * u, 1.5, .85, u * 8 + j), ((170, 10, 60), (255, 86, 124), (255, 210, 214)), R=1)

    def frame(t):
        for (a, b), draw in zip(WINS, (earth, hourglass, rose)):
            if a <= t < b:
                p.start()
                draw(t)
                return p.out(level=ease((t - a + .05) / .45) * ease((b - t) / .5))
        return None

    s.frame = frame
    if getattr(s, "no_paint", False):
        return
    for a, b in WINS:
        n = round((b - a) * FPS)
        for i in range(n):
            t = a + i / FPS
            s.pic(s.image(f"{s.W}_{round(t * FPS):04d}", frame(t)), t, t + 1 / FPS, s.W / 2, s.H / 2, z=40)
