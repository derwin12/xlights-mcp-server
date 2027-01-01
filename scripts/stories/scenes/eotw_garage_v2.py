"""The End Of The World - Matrix Garage Right (48x27), repainted with led_paint: the concert on the round stage.

    python paint_story.py stories/scenes/eotw_garage_v2.py SEQ --model "Matrix Garage Right" --size 48x27 --out NEW.xsq

Same song times as eotw_garage.py. Shots, after the music video: the singer in the spotlight, the ring of players from
the ceiling, black figures on a blue wall, a close-up, and the whole stage as the light closes at the end.
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import T  # noqa: E402
from led_paint import Paint, ease, mix, smin  # noqa: E402

PREFIX = "eotw_garage2"
FPS = 10
PAINTED = None
SKIN = ((140, 60, 66), (232, 152, 124), (255, 204, 172))
BROWN = ((22, 9, 20), (70, 32, 32), (142, 76, 54))
HAIR = ((30, 12, 22), (98, 46, 40), (196, 112, 76))
DRESS = ((18, 14, 66), (62, 58, 158), (158, 168, 244))
WARM = ((58, 10, 58), (150, 40, 104), (255, 150, 140))
# arm poses: (elbow dx, dy, hand dx, dy) from the shoulder, for the arm on the right; the left one mirrors
POSES = {"down": (2.4, 3.4, 3.8, 6.8), "out": (4.6, 1.6, 9.4, -0.4), "up": (4.4, -1.2, 6.6, -6.2), "heart": (2.6, 3.0, -1.9, 2.4)}
_r = random.Random(5)
DUST = [(_r.random() * 48, _r.random() * 20, _r.random()) for _ in range(16)]


def frill(p, x, y, half, t, k=0.0):
    """A ruffled lower edge: y wanders along the width."""
    return y + 0.45 * np.sin((p.X - x) * 2.3 + k) + 1.2 * ((p.X - x) / max(half, 1)) ** 2 * -0.6 + 0.12 * math.sin(t * 1.6 + k)


def singer(p, x, y, t, arms, sing, C, lamps=(), k=1.0):
    """Whole figure, feet at (x, y), about 25 LEDs tall at k = 1."""
    sway = 0.35 * math.sin(t * 1.1)

    def P(dx, dy):                                                          # more sway towards the head
        return x + dx * k + sway * (-dy / 25), y + dy * k
    rim = (90, 110, 190) if C is DRESS else (230, 110, 60)
    L = dict(rim=rim, rim_dir=(0.5, -0.8), lamps=lamps, key=(-0.25, -0.85, 0.5))
    hx, hy = P(0, -21)
    for sd in (-1, 1):                                                      # long hair behind the shoulders
        p.solid(p.cap(hx + sd * 1.7 * k, hy, hx + sd * 2.7 * k, hy + 5.0 * k, 1.7 * k, 0.9 * k), HAIR, R=1.6, **L)
    for (y0, y1, w0, w1, f) in ((-6.5, 0, 6.2, 11.6, 0), (-10.5, -4.8, 3.6, 8.0, 2), (-13.8, -9.3, 2.0, 4.9, 4)):   # tiers
        xa, ya = P(0, y0)
        yb = frill(p, x, y + y1 * k, w1 * k, t, f)
        u = np.clip((p.Y - ya) / ((y1 - y0) * k), 0, 1)
        half = (w0 + (w1 - w0) * u ** 0.8) * k
        sd = np.maximum(np.maximum(np.abs(p.X - xa) - half, ya - p.Y), p.Y - yb) * 0.8
        fold = 0.5 + 0.5 * np.sin((p.X - xa) / np.maximum(half, 1) * (9 + f))
        dark = tuple(mix(c, (0, 0, 20), 0.45) for c in C)
        p.solid(sd, C, R=2.2 * k, paint=[(fold * 0.75, dark)], **L)
    bx, by = P(0, -16.2)
    p.solid(smin(p.ell(bx, by, 2.5 * k, 2.4 * k), p.ell(*P(0, -13.4), 1.9 * k, 1.8 * k), 1.2), C, R=2.0, **L)     # bodice
    p.solid(p.cap(*P(0, -19.5), *P(0, -17.6), 1.1 * k, 1.3 * k), SKIN, R=1.4, **L)                                # neck
    p.solid(p.cap(*P(-2.6, -17.6), *P(2.6, -17.6), 1.0 * k), SKIN, R=1.2, **L)                                    # shoulders
    p.solid(np.abs(p.Y - frill(p, bx, by + 0.1 * k, 4, t)) - 0.75 * k + np.clip(np.abs(p.X - bx) - 3.6 * k, 0, 9), C, R=0.8, **L)
    for sd, (ex, ey, wx, wy) in zip((-1, 1), arms):
        s0, e0, h0 = P(sd * 3.2, -16.9), P(sd * (3.2 + ex), -16.9 + ey), P(sd * (3.2 + wx), -16.9 + wy)
        p.solid(smin(p.cap(*s0, *e0, 1.05 * k, 0.85 * k), p.cap(*e0, *h0, 0.85 * k, 0.7 * k), 0.5), C, R=1.0, **L)
        p.solid(p.ell(*h0, 0.95 * k, 0.95 * k), SKIN, R=1.0, **L)
    p.solid(p.ell(hx, hy - 0.3 * k, 3.0 * k, 3.3 * k), HAIR, R=2.4, **L)
    p.solid(p.ell(hx, hy + 0.5 * k, 2.15 * k, 2.6 * k), SKIN, R=3.0, **L)
    p.over(p.cover(np.maximum(p.ell(hx, hy + 0.3 * k, 2.5 * k, 2.9 * k), p.Y - (hy - 0.9 * k))), HAIR[1])          # fringe
    if k > 0.8:
        ex, ey = math.floor(hx), math.floor(hy + 0.3)
        lid = t % 3.7 < 0.15
        for dx in (-1, 1):
            p.stamp(ex + dx, ey, (120, 70, 70) if lid else (30, 14, 40))
        p.stamp(ex, ey, (240, 168, 138))
        p.stamp(ex, ey + 1, (222, 140, 114))
        p.stamp(ex, ey + 2, (150, 10, 40) if sing > 0.35 else (226, 60, 90))


def spot(p, x, t, c, a=1.0, wide=15):
    """The beam from above, with drifting dust in it."""
    half = 4 + (wide - 4) * p.Y / 27
    beam = np.clip(1 - np.abs(p.X - x - 0.8 * math.sin(t * 0.5)) / half, 0, 1) ** 1.3
    p.buf += (beam * a * (0.62 - 0.012 * p.Y))[..., None] * np.asarray(c, np.float32) / 255
    for dx, dy, ph in DUST:
        X, Y = dx, (dy - t * (0.5 + ph)) % 20
        v = max(0.0, 1 - abs(X - x) / (2 + wide * Y / 27)) * (0.5 + 0.5 * math.sin(t * 1.3 + ph * 30))
        if v > 0.1:
            p.dot(int(X), int(Y), (210, 225, 255), 0.7 * v * a)


def floor(p, C, c, x=None, a=1.0):
    """The pale round stage: bright where the light falls, darker at its edge, with the singer's shadow."""
    sd = p.ell(24, 33, 33, 17.5)
    p.over(p.cover(p.ell(24, 34, 33.5, 17.8)), tuple(v * 0.28 for v in c))
    d = np.clip(1 - np.hypot((p.X - 24) / 27, (p.Y - 24) / 13), 0, 1)
    m = p.cover(sd)[..., None]
    p.buf = p.buf * (1 - m) + np.asarray(c, np.float32) / 255 * (0.42 + 0.62 * d)[..., None] * m
    if x is not None:
        p.over(p.cover(p.ell(x, 25.6, 13.5, 2.0), 1.6), tuple(v * 0.22 for v in c), 0.75)
        p.over(p.cover(p.cap(x - 8, 23.5, x - 16, 18.8, 1.8, 1.1), 1.2), tuple(v * 0.4 for v in c), 0.45)


def close(p, t, arms, sing, C):
    warm = C is WARM
    p.sky([(0, (44, 6, 40) if warm else (2, 3, 16)), (27, (96, 22, 50) if warm else (8, 14, 46))])
    spot(p, 24, t, (255, 150, 90) if warm else (110, 140, 255))
    floor(p, C, (255, 176, 120) if warm else (150, 178, 240), 24)
    singer(p, 24, 25.6, t, arms, sing, C)


def empty(p, t):
    p.sky([(0, (2, 3, 16)), (27, (8, 14, 46))])
    spot(p, 24, t, (255, 190, 120), 0.8)
    floor(p, DRESS, (150, 170, 226))
    for j in range(3):                                                      # petals she left on the stage
        p.over(p.cover(p.ell(20 + j * 4, 23 + (j % 2), 1.2, 0.6, j)), (240, 70, 110))


def above(p, t, pulse):
    p.sky([(0, (2, 3, 14)), (27, (4, 6, 24))])
    p.glow(24, 13.5, 17, (40, 70, 170), 0.5)
    r = np.hypot(p.X - 24, p.Y - 13.5)
    p.over(p.cover(r - 13.3), (26, 36, 84))
    p.over(p.cover(r - 10.2), (120, 146, 214))
    v = np.exp(-(r / 7.5) ** 2) * p.cover(r - 10.2)
    p.buf += v[..., None] * np.asarray((110, 110, 60), np.float32) / 255
    a0 = t * 0.16
    for k in range(14):                                                     # players: head, shoulders and a glowing violin
        a = k * math.tau / 14 + a0
        c, s = math.cos(a), math.sin(a)
        p.solid(p.ell(24 + 11.8 * c, 13.5 + 11.8 * s, 0.85, 1.6, a), ((40, 26, 70), (96, 74, 150), (170, 150, 220)), R=1)
        p.glow(24 + 10.8 * c, 13.5 + 10.8 * s, 1.0, (255, 130, 30), 0.75 + 0.5 * pulse * (k % 2))
    a = 0.9 + a0 * 1.5
    p.over(p.cover(p.cap(24, 13.5, 24 + 7.5 * math.cos(a), 13.5 + 7.5 * math.sin(a), 2.6, 1.0), 1.0), (44, 60, 124), 0.7)
    ang = np.arctan2(p.Y - 13.5, p.X - 24)
    for q, R0, C in ((0, 4.6, DRESS), (1.3, 3.0, DRESS)):                   # the dress from above: turning ruffles
        p.solid(r - R0 - 0.45 * np.sin(ang * 9 + t * 0.8 + q), C, R=1.6)
    p.solid(p.cap(21.9, 13.5, 26.1, 13.5, 0.8), SKIN, R=1)
    p.solid(p.ell(24, 13.3, 1.5, 1.6), HAIR, R=1.4)


def wall(p, t, pulse, beat, warm):
    """Black figures on a lit wall: harp, singer, two violins, cello. The bows follow the beat."""
    top, mid, low = ((74, 12, 76), (226, 62, 74), (255, 186, 74)) if warm else ((10, 30, 104), (34, 84, 190), (112, 172, 248))
    p.sky([(0, top), (12, mid), (23, low)])
    p.glow(15, 13, 12, (255, 190, 90) if warm else (120, 170, 255), 0.32 + 0.12 * pulse)
    B, E = (3, 2, 10), (5, 4, 14)
    s = p.cap(9.6, 3.6, 8.6, 22.6, .65)                                     # harp
    for a, b in (((9.6, 3.6), (7.4, 2.9)), ((7.4, 2.9), (5.4, 5.2)), ((5.4, 5.2), (3.0, 5.0)), ((3.0, 5.0), (1.9, 7.2)),
                 ((1.9, 7.2), (7.6, 22.4))):
        s = np.minimum(s, p.cap(*a, *b, .62))
    s = np.minimum(s, p.cap(6.4, 22.8, 10.4, 22.8, .8))
    p.over(p.cover(s), B)
    for i in range(4):
        x = 3.8 + i * 1.5
        y0, y1 = 5.4 - 0.3 * i, 11.0 + 3.6 * i
        glint = max(0.0, math.sin(t * 5 + i * 1.7)) * 0.6 + 0.25
        p.over(p.cover(p.cap(x, y0, x, y1, .16)), (255, 236, 190) if warm else (205, 228, 255), glint)
    sw = 0.3 * math.sin(t * 1.3)
    f = np.minimum(p.ell(17 + sw, 5.6, 1.7, 1.9), p.cap(15.8 + sw, 5.6, 15.4 + sw, 9.4, 1.0, .6))        # singer
    f = np.minimum(f, p.cap(17 + sw, 8, 17, 12.6, 1.7, 1.25))
    u = np.clip((p.Y - 12) / 11, 0, 1)
    f = np.minimum(f, np.maximum(np.maximum(np.abs(p.X - 17) - 1.3 - 5.8 * u - .45 * np.sin(p.Y * 2.4), 12 - p.Y), p.Y - 23))
    lift = 1.5 * math.sin(t * 0.9)
    f = np.minimum(f, np.minimum(p.cap(18 + sw, 9, 21, 9.6 - lift * .4, .7), p.cap(21, 9.6 - lift * .4, 23.2, 7.4 - lift, .6)))
    p.over(p.cover(f), B)
    bow = math.sin(math.pi * beat)
    for j, x in enumerate((29, 36.4)):                                      # violins
        q = bow if j == 0 else -bow
        g = smin(p.ell(x, 9.6, 1.4, 1.6), p.cap(x + .5, 12, x + .4, 17, 1.35, 1.5), .8)
        g = np.minimum(g, np.minimum(p.cap(x + .3, 17.4, x - 2.2, 17.6, .95), p.cap(x - 2.2, 17.6, x - 2.4, 22.8, .65)))
        g = np.minimum(g, np.minimum(p.cap(x + 1.6, 18.4, x + 1.6, 22.8, .35), p.cap(x - .8, 18.6, x + 2, 18.6, .4)))
        g = np.minimum(g, np.minimum(p.ell(x - 2.0, 11.7, 1.5, .75, -.15), p.cap(x - 2.4, 11.8, x - 4.8, 12.2, .3)))
        g = np.minimum(g, p.cap(x + .6, 12.6, x - 2.0 + q * .8, 14.2, .6))
        p.over(p.cover(g), E)
        p.over(p.cover(p.cap(x - 3.6 + q * .9, 8.2 - q * .8, x - 1.6 + q * .6, 14.6 - q * .6, .24)), E)
    x = 44
    g = smin(p.ell(x, 8.4, 1.4, 1.6), p.cap(x + .4, 11, x + .8, 17, 1.4, 1.6), .8)                       # cello
    g = np.minimum(g, np.minimum(p.cap(x + .4, 17.6, x - 2.6, 18, .9), p.cap(x - 2.6, 18, x - 3, 22.8, .65)))
    g = np.minimum(g, np.minimum(p.ell(x - 2.4, 17.8, 1.7, 2.7, .25), p.cap(x - 1.8, 15, x - .8, 7.4, .32)))
    g = np.minimum(g, p.cap(x, 12, x - 2.2 + bow * .6, 15.6, .6))
    p.over(p.cover(np.minimum(g, p.cap(x + 1.8, 18.6, x + 1.8, 22.8, .4))), E)
    p.over(p.cover(p.cap(x - 6 + bow * 1.3, 17.2, x + .4 + bow * 1.3, 15.8, .22)), E)
    p.over(p.cover(23 - p.Y), (30, 8, 26) if warm else (6, 10, 34))
    p.over(p.cover(np.abs(p.Y - 23.3) - .3), low, 0.35)


def portrait(p, t, sing, tear):
    """The close-up against the blue wall, her shadow beside her."""
    p.sky([(0, (14, 40, 112)), (27, (30, 84, 170))])
    p.glow(10, 8, 17, (70, 130, 230), 0.4)
    x, y = 22 + 0.3 * math.sin(t * .9), 11.2 + 0.25 * math.sin(t * 1.4)
    p.over(p.cover(np.minimum(p.ell(x + 11, y + .5, 7.6, 9.6), p.cap(x + 12, y + 8, x + 14, 27, 6, 11)), 1.4), (6, 14, 54), 0.85)
    L = dict(key=(-0.6, -0.5, 0.6), rim=(60, 90, 170), rim_dir=(0.9, -0.2))
    p.solid(smin(p.ell(x + .6, y - 1.4, 8.2, 8.8), smin(p.cap(x + 6.2, y, x + 7.6, y + 10, 2.6, 1.9), p.cap(x - 5.8, y, x - 6.4, y + 7, 2.0, 1.3), 1), 2),
            BROWN, R=4.5, **L)
    p.solid(smin(p.cap(x + .4, y + 6, x + .6, y + 11, 2.5, 3.0), p.cap(x - 9, y + 14.6, x + 10, y + 14.6, 3.2), 3), SKIN, R=3.6, **L)
    p.solid(np.abs(p.Y - frill(p, x, y + 16, 12, t)) - 1.5 + np.clip(np.abs(p.X - x) - 14, 0, 9), DRESS, R=1.5, **L)
    p.solid(p.cap(x + 5.9, y + 5, x + 6.4, y + 11.5, 1.5, 1.0), BROWN, R=1.6, **L)
    p.solid(smin(p.ell(x - .3, y, 5.2, 6.4), p.ell(x - .4, y + 4.6, 3.0, 3.2), 2), SKIN, R=5.5, **L)
    fr = np.maximum(p.ell(x, y - 2.2, 6.2, 5.8), p.Y - (y - 2.6 - .13 * (p.X - x + 1) ** 2 * -.35 + .3 * np.sin(p.X * 2.1)))
    p.solid(fr, BROWN, R=3, **L)
    for sg in (-1, 1):                                                      # soft cheek colour
        p.glow(x - .4 + sg * 3.1, y + 3.0, 1.5, (190, 20, 40), 0.28)
    ix, iy = math.floor(x), math.floor(y)
    lid = t % 4.1 < 0.16
    for sg in (-1, 1):                                                      # brow, lashes, eye: mirrored about her nose
        for d in (2, 3, 4):
            x1 = ix - 1 + sg * d
            p.stamp(x1, iy - 1 - (d == 3), (104, 50, 48), .8)
            p.stamp(x1, iy + (1 if lid else 0), (44, 16, 34))
            if not lid:
                p.stamp(x1, iy + 1, (52, 88, 150) if d == 3 else (244, 236, 240))
    p.stamp(ix - 1, iy + 3, (206, 112, 100))
    open_ = sing > .35
    for d in (-2, -1, 0):
        p.stamp(ix + d, iy + 5, (222, 48, 84) if d != -1 or not open_ else (110, 6, 34))
    p.stamp(ix - 1, iy + 6, (255, 96, 124))
    p.stamp(ix + 6, iy + 4, (255, 255, 255), .6 + .4 * math.sin(t * 5))      # earring
    if tear is not None and tear < 1:
        q = iy + 2 + int(tear * 8)
        p.stamp(ix - 3, q, (210, 240, 255))
        p.stamp(ix - 3, q - 1, (120, 180, 255), .6)


def wide(p, t, arms, shut):
    """The whole stage; `shut` 0..1 is the circle of light closing on her."""
    p.sky([(0, (2, 3, 14)), (27, (5, 8, 30))])
    spot(p, 24, t, (110, 140, 255), 1, 9)
    p.over(p.cover(p.ell(24, 18.4, 22.5, 7.6)), (22, 34, 84))
    p.over(p.cover(p.ell(24, 17, 18.6, 5.6)), (128, 154, 222))
    p.glow(24, 17, 6, (120, 120, 80), .5)
    pl = []
    for k in range(16):
        a = k * math.tau / 16 + .2
        if math.sin(a) > -.55:
            pl.append((24 + 20.4 * math.cos(a), 18.6 + 6.3 * math.sin(a), k))
    for x, y, k in sorted(pl, key=lambda q: q[1]):
        if y > 16.4:
            continue
        p.solid(smin(p.ell(x, y - 2.6, .9, 1), p.cap(x, y - 1, x, y + .6, 1.0, 1.3), .5), ((24, 18, 52), (74, 62, 128), (140, 130, 200)), R=1.2)
    singer(p, 24, 18.4, t, arms, 0, DRESS, k=.58)
    for x, y, k in sorted(pl, key=lambda q: q[1]):
        if y > 16.4:
            p.solid(smin(p.ell(x, y - 2.6, 1, 1.1), p.cap(x, y - 1, x, y + .9, 1.1, 1.5), .5), ((24, 18, 52), (80, 66, 136), (150, 140, 210)), R=1.3)
            p.glow(x + (1.3 if x < 24 else -1.3), y - .9, .9, (255, 130, 30), .7 + .2 * math.sin(t * 6 + k))
    if shut > 0:
        r = np.hypot(p.X - 24, (p.Y - 12.5)) - (30 * (1 - shut) + 5.5 * shut)
        p.buf *= np.clip(.5 - r / 3, 0, 1)[..., None]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    p = Paint(s.W, s.H)
    beats = c.beats_in(0, end + 1)
    A = [("close", .6, [(0, "down"), (T["sun"], "up"), (12.6, "down"), (T["sea"], "out"), (19, "heart")]), ("above", 21.1),
         ("wall", 27.1), ("close", 33.7, [(0, "out"), (T["birds"], "up"), (40.6, "down"), (T["stars"], "up"), (47, "down")]),
         ("wall", 49.0), ("close", 61.3, [(0, "down"), (T["morning"], "up"), (67, "heart")]), ("face", 68.7), ("above", 75.9),
         ("close", 82.8, [(0, "out"), (87.9, "down"), (T["heart"], "heart")]), ("face", 97.7), ("wall", 104.4),
         ("close", 111.1, [(0, "out"), (113, "up")]), ("empty", T["bye1"] - .3), ("warmwall", T["key"]),
         ("warm", 125.1, [(0, "out"), (127.5, "up"), (130, "out")]), ("above", 132.6),
         ("close", 139.1, [(0, "down"), (141.5, "up")]), ("empty", T["bye2"] - .3), ("wall", T["swell"]), ("wide", 159.5, None), (None, end)]
    petals = [(b, (j * 17) % 46 + 1) for j, b in enumerate(c.beats_in(T["key"], 131))]
    notes = [(b, j) for j, b in enumerate(b for a, z in ((27.5, 31.5), (49.4, 59), (104.8, 109), (117.6, 123), (150, 157.5)) for b in c.bars_in(a, z))]
    words = [("THE END", 53.2, 55.2, 23, (255, 255, 255), (90, 130, 215)), ("THE END", 108.9, 111.0, 23, (255, 255, 255), (90, 130, 215)),
             ("GOODBYE", T["bye1"], 116.8, 8, (255, 214, 90), (200, 40, 90)), ("GOODBYE", T["bye2"], 147.4, 8, (255, 214, 90), (200, 40, 90))]
    text = {w[0] + str(w[3]): s.images[s.word(w[0], w[4], font=6, shade=w[5])] for w in words}

    def pulse(t):
        k = [b for b in beats if b <= t + 1e-3]
        return math.exp(-(t - k[-1]) / .2) if k else 0.0

    def beat(t):
        """Beats counted as a smooth number, for bows and other steady swings."""
        k = [i for i, b in enumerate(beats) if b <= t + 1e-3]
        if not k or k[-1] + 1 >= len(beats):
            return 0.0
        i = k[-1]
        return i + (t - beats[i]) / (beats[i + 1] - beats[i])

    def sing(t):
        return 1.0 if any(w[1] <= t < w[1] + max(.12, (w[2] - w[1]) * .7) for w in c.words) else 0.0

    def arms(poses, t):
        k = max(i for i, q in enumerate(poses) if q[0] <= t)
        u = ease((t - poses[k][0]) / .9) if k else 1.0
        a = mix(POSES[poses[k - 1][1]], POSES[poses[k][1]], u) if k else POSES[poses[0][1]]
        d = .35 * math.sin(t * 1.7)                                         # never quite still
        return [(a[0], a[1] + d * .5, a[2], a[3] + d), (a[0], a[1] - d * .5, a[2], a[3] - d)]

    def shot(j, t):
        p.start()
        kind, t0 = A[j][:2]
        if kind in ("close", "warm"):
            close(p, t, arms(A[j][2], t), sing(t), WARM if kind == "warm" else DRESS)
        elif kind == "empty":
            empty(p, t)
        elif kind == "above":
            above(p, t, pulse(t))
        elif kind in ("wall", "warmwall"):
            wall(p, t, pulse(t), beat(t) / 2, kind == "warmwall")
            for a, i in notes:
                u = (t - a) / 2.2
                if 0 <= u < 1:
                    x, y = 7 + (i * 5) % 9 + 6 * u, 8 - 10 * u
                    cc = ((255, 255, 255), (255, 224, 110), (180, 240, 255))[i % 3]
                    p.over(p.cover(np.minimum(p.ell(x, y + 2, 1.3, 1, -.4), np.minimum(p.cap(x + 1.1, y + 2, x + 1.1, y - 2.4, .38),
                           p.cap(x + 1.1, y - 2.4, x + 2.6, y - 1.3, .42)))), cc, ease((1 - u) * 3))
        elif kind == "face":
            portrait(p, t, sing(t), (t - T["cry"]) / 1.8 if t >= T["cry"] and t0 > 90 else None)
        else:
            wide(p, t, arms([(0, "out"), (163, "heart")], t), ease((t - 162) / 6))
        for a, x in petals:
            u = (t - a) / 2.8
            if 0 <= u < 1 and kind in ("warm", "warmwall"):
                p.solid(p.ell(x + 3 * math.sin(u * 6 + x), -2 + 31 * u, 1.5, .85, u * 8), ((170, 20, 70), (255, 92, 130), (255, 206, 214)), R=1)
        return np.asarray(p.out(level=1.0), np.float32)

    def frame(t):
        j = max([i for i, q in enumerate(A[:-1]) if q[1] <= t] or [0])
        im = shot(j, max(t, A[0][1]))
        if j and t - A[j][1] < .5 and t:                                    # a short dissolve between shots
            u = ease((t - A[j][1] + .05) / .5)
            im = im * u + shot(j - 1, t) * (1 - u)
        im *= ease((t - .3) / 1.4) * ease((end - .3 - t) / 1.6)
        out = Image.fromarray(np.clip(im + .5, 0, 255).astype(np.uint8), "RGB")
        for w, a, b, y, _, _ in words:
            v = min(ease((t - a) / .3), ease((b - t) / .4))
            if v > 0:
                wd = text[w + str(y)]
                if v < 1:
                    wd = wd.copy()
                    wd.putalpha(wd.getchannel("A").point(lambda q: int(q * v)))
                bx = (s.W - wd.width) // 2
                shade = Image.new("RGB", (wd.width + 2, wd.height + 2))
                out.paste(shade, (bx - 1, y - wd.height // 2 - 1), Image.new("L", shade.size, int(150 * v)))
                out.paste(wd, (bx, y - wd.height // 2), wd)
        return out

    s.frame = frame
    n, last, t0 = int(end * FPS), None, 0.0
    for i in range(n + 1):
        im = (PAINTED[i] if PAINTED else frame(i / FPS)) if i < n else None
        if last is None or im is None or im.tobytes() != last.tobytes():
            if last is not None:
                s.pic(s.image(f"f{round(t0 * FPS):04d}", last), t0, i / FPS, s.W / 2, s.H / 2, z=20)
            last, t0 = im, i / FPS
