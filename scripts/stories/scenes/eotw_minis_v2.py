"""The End Of The World - the two mini matrices (25x24 each, one stage), repainted with led_paint.

    python paint_story.py stories/scenes/eotw_minis_v2.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Same story and times as eotw_minis.py: two birds and the heart between them. New: shaded birds twice the size that
breathe, blink, sing and fly; a sky, hills, moon and sun that run across both matrices; the heart lights the birds.
"""
import math
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import T  # noqa: E402
from led_paint import Paint, col, ease, mix, smin  # noqa: E402

PREFIX = "eotw_minis2"
FPS = 10
PAINTED = None                                                              # frames made in parallel by paint_story.py
BLUE = dict(body=((14, 34, 130), (36, 112, 240), (130, 205, 255)), belly=((96, 110, 190), (205, 220, 250), (255, 255, 255)),
            wing=((8, 18, 92), (18, 66, 190), (70, 150, 250)))
PINK = dict(body=((120, 10, 70), (240, 62, 126), (255, 170, 190)), belly=((190, 96, 120), (255, 212, 214), (255, 255, 250)),
            wing=((86, 4, 62), (190, 28, 100), (255, 110, 160)))
# time -> sky top, sky middle, horizon, far hill, near hill, light on the birds, rim light
MOODS = {
    "night": ((2, 4, 26), (6, 16, 62), (22, 52, 120), (10, 24, 70), (4, 10, 36), (190, 205, 255), (70, 110, 200)),
    "dusk": ((16, 4, 46), (62, 14, 88), (170, 44, 100), (56, 14, 78), (24, 6, 44), (255, 205, 225), (190, 60, 120)),
    "teal": ((2, 14, 44), (4, 48, 84), (30, 130, 140), (8, 50, 78), (3, 22, 42), (215, 245, 250), (50, 150, 150)),
    "dawn": ((22, 30, 92), (130, 62, 100), (255, 140, 50), (92, 40, 74), (36, 16, 44), (255, 222, 190), (220, 120, 40)),
    "ember": ((18, 0, 14), (48, 4, 26), (110, 14, 36), (42, 4, 24), (20, 2, 14), (225, 170, 190), (130, 20, 50)),
    "rain": ((6, 12, 34), (14, 28, 62), (34, 58, 100), (16, 30, 60), (7, 14, 32), (170, 190, 225), (60, 90, 140)),
    "gold": ((70, 16, 76), (210, 62, 62), (255, 176, 50), (130, 36, 66), (54, 14, 42), (255, 228, 190), (255, 140, 40)),
}
PLAN = [(0, "night"), (T["h1"], "dusk"), (T["v2"], "teal"), (T["h2"], "dusk"), (T["wake"], "dawn"), (T["cant"], "night"),
        (T["v3"], "ember"), (T["eyes"] - 1, "rain"), (T["key"], "gold"), (T["h4"], "dusk"), (T["hush"], "night")]


def mood(t):
    k = max(i for i, (a, _) in enumerate(PLAN) if a <= t)
    now = MOODS[PLAN[k][1]]
    u = ease((t - PLAN[k][0]) / 1.5)
    return now if k == 0 or u >= 1 else tuple(mix(a, b, u) for a, b in zip(MOODS[PLAN[k - 1][1]], now))


def on(t, a, b, fi=0.6, fo=0.6):
    return ease((t - a) / fi) * ease((b - t) / fo) if a <= t <= b else 0.0


def bird(p, C, x, y, face, t, *, sad=0.0, sing=0.0, bob=0.0, fly=None, seed=0, tint, rim, lamps):
    """Feet at (x, y); face = 1 looks right, -1 left. sad / sing / bob 0..1; fly = wing phase in radians."""
    breath = 0.18 * math.sin(t * 2.2 + seed)
    y0 = y - (0 if fly is None else 2) - 0.9 * bob

    def X(v):
        return x + face * v
    if fly is None:
        for lx in (-0.3, 1.9):
            p.over(p.cover(p.cap(X(lx), y0 - 2, X(lx + 0.3), y, 0.42)), (235, 150, 40))
    hx, hy = 3.4 + 0.8 * sad, -10.4 + 2.9 * sad - 0.5 * sing
    tail = p.cap(X(-4), y0 - 4.6, X(-9.6), y0 - 2.6 + 1.4 * sad - 2.6 * bob, 1.5, 0.95)
    p.solid(tail, C["wing"], R=1.6, key=(-0.4, -0.7, 0.6), tint=tint, rim=rim, lamps=lamps)
    body = smin(p.ell(X(0), y0 - 5.2, 5.5, 4.0 + breath, face * -0.32), p.ell(X(hx), y0 + hy, 3.5, 3.35), 2.4)
    belly = p.cover(p.ell(X(3.0), y0 - 4.3, 3.0, 3.4, face * -0.35), 1.0)
    p.over(p.cover(p.poly([(X(hx + 2.9), y0 + hy - 0.9 - sing), (X(hx + 5.9), y0 + hy + 0.3 - 1.3 * sing + 0.7 * sad),
                           (X(hx + 2.9), y0 + hy + 0.9)])), (255, 190, 40))
    if sing > 0.3:
        p.over(p.cover(p.poly([(X(hx + 2.7), y0 + hy + 0.6), (X(hx + 5.2), y0 + hy + 2.0), (X(hx + 2.7), y0 + hy + 1.9)])),
               (225, 110, 20))
    p.solid(body, C["body"], R=3.6, tint=tint, rim=rim, lamps=lamps, paint=[(belly, C["belly"])])
    if fly is None:
        wing = smin(p.ell(X(-1.7), y0 - 5.6, 3.3, 2.2, face * -0.45), p.cap(X(-3), y0 - 4.6, X(-6.4), y0 - 2.9, 1.2, 0.5), 1.2)
        p.over(p.cover(wing - 0.45), tuple(v * 0.55 for v in C["wing"][0]), 0.6)               # contact shadow
    else:
        f = math.sin(fly)
        wing = smin(p.cap(X(0.6), y0 - 6.5, X(-1.6), y0 - 6.5 - 5.6 * f, 2.0, 1.5),
                    p.cap(X(-1.6), y0 - 6.5 - 5.6 * f, X(-5.6), y0 - 6 - 7.6 * f, 1.5, 0.5), 1.0)
    p.solid(wing, C["wing"], R=2.0, tint=tint, rim=rim, lamps=lamps)
    ex, ey = math.floor(X(hx + 1.1)), math.floor(y0 + hy - 0.4)
    blink = (t * 0.9 + seed * 1.7) % 3.4 < 0.16
    ink = (10, 8, 34)
    if sad > 0.5 or blink:                                                                     # lowered lid
        p.stamp(ex, ey + 1, ink)
        p.stamp(ex + face, ey + 1, ink)
    else:
        for dx in (0, 1):
            for dy in (0, 1):
                p.stamp(ex + face * dx, ey + dy, ink)
        p.stamp(ex + face, ey, (255, 255, 255))
    p.glow(X(hx + 0.5), y0 + hy + 1.9, 1.1, (150, 20, 50), 0.5)                                # cheek


def heart_sd(p, x, y, r, tilt=0.0):
    c, s = math.cos(tilt), math.sin(tilt)
    u, v = ((p.X - x) * c + (p.Y - y) * s) / r, (-(p.X - x) * s + (p.Y - y) * c) / r
    u = np.abs(u)
    lobes = np.hypot(u - 0.48, v + 0.3) - 0.56
    tip = np.maximum((u * 0.75 + v * 0.66) - 0.66, -v - 0.32)
    return np.minimum(lobes, tip) * r * 0.95, ((p.X - x) * c + (p.Y - y) * s)


def heart(p, x, y, r, *, side=0, tilt=0.0, a=1.0, halo=1.0):
    sd, u = heart_sd(p, x, y, r, tilt)
    if side:                                                                                   # a jagged half
        zig = 0.8 * (np.abs(((p.Y - y) * 0.55) % 2 - 1) * 2 - 1)
        sd = np.maximum(sd, (u - zig) * -side)
    p.glow(x, y, r * 2.0, (255, 30, 80), 0.42 * a * halo)
    p.solid(sd, ((150, 0, 40), (255, 34, 84), (255, 150, 160)), R=2.6, a=a, rim=(120, 30, 60))
    if side <= 0:
        p.stamp(x - r * 0.55, y - r * 0.55, (255, 235, 235), a)


def backdrop(p, m, t, sun, moon, stars):
    top, mid, hor, far, near = m[:5]
    p.sky([(0, top), (9, mid), (17, hor), (24, hor)])
    for x, y, ph, big in STARS:
        v = stars * (0.45 + 0.55 * math.sin(t * (1.1 + ph) + ph * 40))
        if v > 0.08:
            p.dot(x, y, (225, 235, 255), v)
            if big:
                p.glow(x + .5, y + .5, 1.2, (120, 160, 255), v * 0.5)
    if moon[2] > 0:
        x, y, a = moon
        p.glow(x, y, 9, (60, 90, 190), 0.6 * a)
        p.solid(p.ell(x, y, 4.3, 4.3), ((120, 140, 205), (222, 230, 255), (255, 255, 246)), R=4.3, a=a)
        for dx, dy, r in ((-1.4, -0.8, 1.0), (1.2, 1.2, 1.2), (1.6, -1.8, .7)):
            p.over(p.cover(p.ell(x + dx, y + dy, r, r), 0.6), (160, 176, 225), 0.6 * a)
    if sun[2] > 0:
        x, y, a = sun
        ang, r = np.arctan2(p.Y - y, p.X - x), np.hypot(p.X - x, p.Y - y)
        rays = np.clip(np.sin(ang * 9 + t * 0.35), 0, 1) * np.exp(-(r / 17) ** 2) * 0.42 * a
        p.buf += rays[..., None] * col((255, 150, 40))
        p.glow(x, y, 11, (255, 120, 30), 0.6 * a)
        p.over(p.cover(p.ell(x, y, 5.2, 5.2), 0.8), (255, 226, 130), a)
        p.over(p.cover(p.ell(x, y, 3.6, 3.6), 1.2), (255, 250, 215), a)
    p.over(p.cover(17.2 + 1.7 * np.sin(p.X * 0.17 + 1) + 0.8 * np.sin(p.X * 0.41) - p.Y, 0.4), far)
    p.over(p.cover(19.8 + 1.2 * np.sin(p.X * 0.23 + 4) - p.Y, 0.4), near)


_r = random.Random(11)
STARS = [(_r.randrange(67), _r.randrange(13), _r.random(), k % 5 == 0) for k in range(34)]


def branch(p, m, t, lamps):
    y = 21.6 + 0.5 * np.sin(p.X * 0.21)
    p.solid(np.abs(p.Y - y) - 1.15, ((44, 20, 30), (128, 74, 48), (222, 156, 98)), R=1.2, tint=m[5], lamps=lamps)
    for x, up, k in LEAVES:
        yy = 21.6 + 0.5 * math.sin(x * 0.21)
        sway = 0.25 * math.sin(t * 1.3 + x)
        p.solid(p.ell(x + sway, yy - up * 1.9, 1.9, 1.0, 0.6 * up * k), ((4, 54, 50), (24, 150, 84), (150, 235, 110)), R=1.0,
                tint=m[5], lamps=lamps)


LEAVES = [(1.6, 1, 1), (22.6, 1, -1), (17, -1, 1), (43.6, 1, 1), (50, -1, -1), (65, 1, -1)]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    p = Paint(W, H)
    lx, rx = 12.5, W - 12.5                                                 # the two matrices' middles
    bx, px, by = lx - 0.5, rx + 0.5, 20.7
    beats = c.beats_in(0, end)
    bars = c.bars_in(6.0, T["love1"] - 1.0)[::2]
    path = [(b, lx - 6 if k % 2 == 0 else rx + 6) for k, b in enumerate(bars)]
    kbars = [T["key"] + 0.6] + c.bars_in(T["key"] + 1.5, 139.2)
    kpath = [(b, lx - 6 if k % 2 == 0 else rx + 6) for k, b in enumerate(kbars)]
    drops = [(a + j * 0.13, (k * 23 + j * 31) % W) for k, a in enumerate(c.beats_in(T["eyes"] - 0.5, T["key"] - 0.8)) for j in range(5)]
    leaves = [(a + j, (k * 19 + j * 37) % W) for k, a in enumerate(c.bars_in(T["wake"], T["heart"] - 3)) for j in (0, 0.9)]
    petals = [(a, (k * 29) % W) for k, a in enumerate(c.beats_in(T["key"], T["h4"]))]
    notes = [(b, k) for k, b in enumerate(c.beats_in(T["birds"] - 0.2, 47.5)[::2])]

    def pulse(t, tau=0.18):
        last = [b for b in beats if b <= t + 1e-3]
        return math.exp(-(t - last[-1]) / tau) if last else 0.0

    def hop(pts, t):
        """The heart rests over one bird, then arcs across the wall to the other."""
        k = max(i for i, q in enumerate(pts) if q[0] <= t)
        if k + 1 == len(pts):
            return pts[k][1], 5.2
        (a, xa), (b, xb) = pts[k], pts[k + 1]
        u = ease(((t - a) / (b - a) - 0.5) * 2)
        return xa + (xb - xa) * u, 5.2 - 3 * math.sin(math.pi * u)

    def frame(t):
        p.start()
        m, k = mood(t), pulse(t)
        moon = max(on(t, -1, T["h1"] + 1, 0.1, 2), on(t, T["cant"], T["v3"] + 1, 2, 1.5), on(t, T["hush"], end + 9, 3, 1))
        rise = ease((t - T["wake"]) / 9)
        dawn, gold = on(t, T["wake"], T["cant"] + 1, 1, 1.5), on(t, T["key"], T["h4"] + 1, 1, 1.5)
        sun = (52, 19 - 11 * rise, dawn) if dawn else (3.5, 4.5, gold)
        stars = max(moon, 0.6 * on(t, T["h1"], T["wake"], 1, 2), 0.6 * on(t, T["h4"], T["hush"] + 2, 1, 1))
        mx = 19 if T["h1"] + 2 < t < T["v3"] + 2 else 61
        backdrop(p, m, t, sun, (mx - 1, 5.6, moon), stars)

        hearts = []                                                         # (x, y, r, side, tilt, alpha)
        if path and path[0][0] - 0.6 <= t < T["love1"]:
            x, y = hop(path, max(t, path[0][0]))
            hearts.append((x, y, 4.0 + 0.6 * k, 0, 0, ease((t - path[0][0] + 0.6) / 0.6)))
        elif T["love1"] <= t < 33.4:
            u, x0 = (t - T["love1"]) / 3.0, path[-1][1] if path else lx
            for sd in (-1, 1):
                hearts.append((x0 + sd * (0.6 + 5 * u), 5.2 + 21 * u ** 2.2, 4.6, sd, sd * 0.9 * u, 1.0))
        elif T["heart"] <= t < T["eyes"]:
            a = on(t, T["heart"], T["eyes"], 0.3, 0.6)
            hearts += [(lx + 6, 5.4, 4.3 + 0.8 * k, -1, 0, a), (rx - 6, 5.4, 4.3 + 0.8 * k, 1, 0, a)]
        elif kpath[0][0] <= t < T["bye2"]:
            x, y = hop(kpath, t)
            hearts.append((x, y, 4.0 + 0.6 * k, 0, 0, ease((t - kpath[0][0]) / 0.6)))
        elif T["bye2"] <= t < 150.5:
            u = t - T["bye2"]
            hearts += [(lx + 5, 5.4, 4.4, -1, 0, on(t, T["bye2"], 150.5, 0.01, 1.5)),
                       (rx - 5, 5.4 - u, 4.4, 1, 0, on(t, T["bye2"], 147.4, 0.01, 1.5))]
        lamps = [(x, y, (255, 40, 90), 0.9 * a * (0.8 + 0.4 * k), 7) for x, y, _, _, _, a in hearts if a > 0]
        if sun[2] > 0:
            lamps.append((sun[0], sun[1], (255, 150, 50), 0.45 * sun[2], 12))
        L = dict(tint=m[5], rim=m[6], lamps=lamps)
        branch(p, m, t, lamps)

        for a, x in leaves:                                                 # leaves and petals tumble down behind the birds
            u = (t - a) / 2.6
            if 0 <= u < 1:
                p.solid(p.ell(x + 3 * math.sin(u * 7), -2 + 24 * u, 1.6, 0.8, u * 9), ((130, 30, 10), (255, 120, 20), (255, 214, 80)), R=0.9)
        for a, x in petals:
            u = (t - a) / 2.8
            if 0 <= u < 1:
                p.over(p.cover(p.ell(x + 3 * math.sin(u * 6 + x), -2 + 25 * u, 1.1, 0.65, u * 8)), (255, 176, 196), 0.95)

        singing = T["v2"] <= t < T["lost"] or t < T["love1"] or T["key"] + 1.6 <= t < T["bye2"]
        sad = max(on(t, T["love1"], T["v2"], .5, .5), on(t, T["lost"] + .4, T["wake"] + 1, .6, .8), on(t, T["cant"], T["key"], .8, .3),
                  on(t, T["bye2"], end + 5, .8, 1))
        half = [i for i, b in enumerate(beats) if b <= t + 1e-3]
        turn = len(half) % 2                                                # they answer each other, beat by beat
        sg = k if singing and sad < 0.3 and t > 3 else 0.0
        bird(p, BLUE, bx, by, 1, t, sad=sad, sing=sg * turn, bob=0.8 * sg * turn, seed=0.4, **L)
        gone1, gone2 = T["lost"], T["bye2"]
        kw = dict(seed=2.1, **L)
        if t < gone1 or T["key"] + 1.6 <= t < gone2:
            face = 1 if T["love1"] <= t < gone1 else -1
            bird(p, PINK, px - (3 if face > 0 else 0), by, face, t, sad=on(t, T["love1"], T["v2"], .5, .5), sing=sg * (1 - turn),
                 bob=0.8 * sg * (1 - turn), **kw)
        for a, d in ((gone1, 2.6), (gone2, 3.0)):                           # she leaves
            if a <= t < a + d:
                u = (t - a) / d
                bird(p, PINK, px - 3 + 21 * u ** 1.5, by - 24 * u ** 1.3, 1, t, fly=t * 17, **kw)
        if T["key"] <= t < T["key"] + 1.6:                                  # and comes back
            u = ease((t - T["key"]) / 1.6)
            bird(p, PINK, px + 20 * (1 - u), by - 17 * (1 - u), -1, t, fly=t * 17, **kw)

        for x, y, r, side, tilt, a in hearts:
            if a > 0:
                heart(p, x, y, r, side=side, tilt=tilt, a=a)
        dt = t - T["love1"]
        if 0 <= dt < 0.8:                                                   # the crack: flash and shards
            x0 = path[-1][1] if path else lx
            p.glow(x0, 5.2, 7 + 14 * dt, (255, 120, 160), 0.6 * (1 - dt / 0.8))
            for j in range(9):
                g = j * 0.7
                p.over(p.cover(p.ell(x0 + 16 * dt * math.cos(g), 5.2 + 13 * dt * math.sin(g) + 9 * dt * dt, .7, .7)), (255, 190, 205), 1 - dt / .8)
        for a, j in notes:
            u = (t - a) / 1.9
            if 0 <= u < 1:
                cc = ((255, 205, 70), (80, 235, 225), (190, 140, 255))[j % 3]
                x = (bx + 8 if j % 2 == 0 else px - 10) + 1.6 * math.sin(u * 6)
                y, q = 8 - 9 * u, ease((1 - u) * 3)
                p.glow(x, y + 1, 3, cc, 0.35 * q)
                p.over(p.cover(np.minimum(p.ell(x, y + 2, 1.35, 1.05, -.4), np.minimum(p.cap(x + 1.1, y + 2, x + 1.1, y - 2.5, .4),
                                                                                    p.cap(x + 1.1, y - 2.5, x + 2.7, y - 1.3, .45)))), cc, q)
        for a, x in drops:                                                  # rain: streaks, then a splash on the branch
            u = (t - a) / 0.75
            if 0 <= u < 1:
                y = -3 + 24 * u
                p.over(p.cover(p.cap(x + .5, y - 2.6, x + .2, y, .12, .55)), (150, 205, 255), 0.85)
            elif 1 <= u < 1.4:
                v = (u - 1) / .4
                for sg2 in (-1, 1):
                    p.over(p.cover(p.ell(x + sg2 * 2 * v, 20 - 2.4 * math.sin(math.pi * v), .5, .5)), (190, 225, 255), 1 - v)
        for a, x0 in ((T["swell"], rx), (T["outro"], lx + 6)):              # one pink feather drifts down
            u = (t - a) / 6.5
            if 0 <= u < 1:
                x, y, r = x0 + 5 * math.sin(u * 11), -2 + 22 * u, 0.7 * math.cos(u * 11)
                p.glow(x, y, 3, (255, 90, 150), .3)
                p.solid(p.ell(x, y, 3.0, 1.1, r), PINK["body"], R=1.1)
        return p.out(level=ease(t / 1.4) * ease((end - t) / 2.5))

    s.frame = frame
    n, last, t0 = int(end * FPS), None, 0.0
    for i in range(n + 1):                                                  # equal neighbours become one longer effect
        im = (PAINTED[i] if PAINTED else frame(i / FPS)) if i < n else None
        if last is None or im is None or im.tobytes() != last.tobytes():
            if last is not None:
                s.pic(s.image(f"f{round(t0 * FPS):04d}", last), t0, i / FPS, W / 2, H / 2, z=20)
            last, t0 = im, i / FPS
