"""Painted pictures for the projector: led_paint's lit, shaded look on the 2nd floor wall and the lower roof as ONE picture.

Used by projection_painted.py. Units are layout inches: x as in dream_projection.py, y DOWN from the eave (the wall is 0 to 56.5, the roof
58 to 96). The sky is on the wall, the sea / hills / clouds are on the roof. Main figures stand on the two wide pieces of bare siding (LEFT, RIGHT).
A scene is s_name(p, t, u, k, C): t seconds in the song, u seconds in the scene, k beat pulse 1..0, C the song's colours.
"""
import math
import random
from contextlib import contextmanager
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from led_paint import Paint, ease, mix, smin
from projection_kit import CLOUD, D, H, S, W, XX

LEFT, RIGHT, FOOT, GUTTER = 31.5, 236.5, 56.5, 96.0
CHAMPAGNE = dict(line=(255, 215, 154), soft=(210, 130, 40), top=(2, 4, 26), mid=(6, 18, 104), low=(12, 44, 190))
_r = random.Random(4)
STARS = [(_r.uniform(-52, 335), _r.uniform(2, 50), _r.uniform(.35, .8), _r.random()) for _ in range(80)]
PUFFS = [[(k * 520 / n + _r.uniform(-9, 9), _r.uniform(11, 25), _r.uniform(-3, 4)) for k in range(n)] for n in (24, 21, 18)]
CLOUDS = cv2.resize(np.tile(CLOUD, (1, 2)), (W * 2, H), interpolation=cv2.INTER_LINEAR)
X0 = (np.arange(W, dtype=np.float32) + .5) / S + XX[0, 0]
Y0 = (np.arange(H, dtype=np.float32) + .5) / S


class Wall(Paint):
    """A Paint the size of the lit strip. box() narrows the work to one figure, which keeps a frame quick."""

    def __init__(self):
        self.ss, self.X, self.Y = S, *np.meshgrid(X0, Y0)
        self.start()

    def start(self):
        self.buf, self.stamps = np.zeros((H, W, 3), np.float32), []

    @contextmanager
    def box(self, x, y, rx, ry=None):
        ry = ry or rx
        full = self.X, self.Y, self.buf
        a, b = np.searchsorted(X0, (x - rx, x + rx))
        c, d = np.searchsorted(Y0, (y - ry, y + ry))
        w = np.s_[c:d, a:b]
        self.X, self.Y, self.buf = (f[w] for f in full)
        try:
            yield b > a + 2 and d > c + 2
        finally:
            self.X, self.Y, self.buf = full

    def light(self, x, y, r, c, k=1.0):
        with self.box(x, y, r * 2.6) as ok:
            if ok:
                self.glow(x, y, r, c, k)


# ------------------------------------------------------------------ parts
def sky(p, C, t, stars=1.0, top=None, mid=None, low=None):
    p.sky([(0, top or C["top"]), (30, mid or C["mid"]), (FOOT, low or C["low"]), (GUTTER, mid or C["mid"])])
    for x, y, r, q in STARS:
        v = stars * (.35 + .65 * math.sin(t * (.7 + q) + q * 40))
        if v > .1:
            with p.box(x, y, 3) as ok:
                if ok:
                    p.glow(x, y, r * 1.6, (170, 200, 255), v * .8)
                    p.over(p.cover(p.ell(x, y, r, r)), (255, 255, 255), v)


def haze(p, t, c, a, y0=0, y1=FOOT, speed=3.0):
    """Slow soft cloud light between two heights."""
    i = int(t * speed * S) % W
    n = CLOUDS[:, i:i + W]
    m = np.clip((n - .45) * 2, 0, 1) * np.clip((p.Y - y0) / 12, 0, 1) * np.clip((y1 - p.Y) / 12, 0, 1)
    p.buf += (m * a)[..., None] * np.asarray(c, np.float32) / 255


def ribbon(p, t, c, y=26, a=.9, phase=0.0):
    """A floating ribbon of light that runs the length of the wall: bright at its lower edge, melting upwards."""
    e = y + 12 * np.sin(X0 * .017 + t * .5 + phase) + 5 * np.sin(X0 * .041 - t * .7 + phase)
    d = e[None, :] - p.Y
    m = np.where(d > 0, np.exp(-d / 11), np.exp(-(d / .9) ** 2)) * a
    p.buf += m[..., None] * np.asarray(c, np.float32) / 255


def sea(p, t, y0=FOOT, deep=(1, 10, 66), crest=(40, 120, 255), lights=()):
    """Water from row y0 down, with the reflection of each light (x, colour, strength) as a path of glitter."""
    j = int(np.searchsorted(Y0, y0))
    full = p.X, p.Y, p.buf
    p.X, p.Y, p.buf = (f[j:] for f in full)
    d = p.Y - y0 + 1
    f = 13 * np.log(d + 6)
    rip = np.clip(np.sin(f + 1.3 * np.sin(p.X * .05 + t * .8) + .9 * np.sin(p.X * .021 - t * .5) - t * 2.2), 0, 1) ** 1.2
    rip = rip * (.45 + .55 * np.clip(np.sin(p.X * .045 - t * .6 + f * .8) + .6, 0, 1))
    p.buf[:] = np.asarray(deep, np.float32) / 255 * (.55 + d / 60)[..., None] + rip[..., None] * np.asarray(crest, np.float32) / 255 * .7
    for x, c, k in lights:
        path = np.exp(-((p.X - x) / (7 + d * .55)) ** 2)
        glit = np.clip(np.sin(f * 1.7 - t * 3 + 1.4 * np.sin(p.X * .12 + t)), 0, 1) ** 1.5
        p.buf += (path * (.16 + 1.1 * glit) * k)[..., None] * np.asarray(c, np.float32) / 255
    p.X, p.Y, p.buf = full


def cloudfloor(p, t, light, shade):
    """Banks of cloud on the roof, lit from above; every bank has its own puffs and drifts at its own speed."""
    j = int(np.searchsorted(Y0, FOOT))
    Y, buf = p.Y[j:], p.buf[j:]
    i = int(t * 5 * S) % W
    n = CLOUDS[j:, i:i + W]
    for b, puffs in enumerate(PUFFS):
        base, c1 = FOOT + 9 + b * 14, mix(shade, light, .55 + .22 * b)
        top = np.full(W, base + 6.0, np.float32)
        for x, r, dy in puffs:
            q = (X0 - x + t * (1.5 + 1.4 * b) + 60) % 520 - 60
            top = np.minimum(top, np.where(np.abs(q) < r, base + dy - np.sqrt(np.maximum(0, r * r - q * q)) * .55, 1e9))
        top = cv2.GaussianBlur(top[None, :], (0, 0), S * 1.1)[0]
        d = Y - top[None, :] + (n - .5) * 5
        m = np.clip(d / 2.2, 0, 1)[..., None]
        g = (np.exp(-np.maximum(d, 0) / (9 + 3 * b)) * (.7 + .6 * n))[..., None]
        buf[:] = buf * (1 - m) + (np.asarray(shade, np.float32) * (1 - g) + np.asarray(c1, np.float32) * g) / 255 * m


def disc(p, x, y, r, a=1.0):
    """The sun: a wide warm glow, slow rays, a bright face."""
    p.light(x, y, r * 3.4, (255, 110, 30), .7 * a)
    p.light(x, y, r * 1.7, (255, 190, 90), .6 * a)
    with p.box(x, y, r * 1.4) as ok:
        if ok:
            p.solid(p.ell(x, y, r, r), ((255, 140, 30), (255, 206, 90), (255, 250, 214)), R=r, a=a)


def beams(p, x, y, t, c, a, n=11, reach=90):
    ang, r = np.arctan2(p.Y - y, p.X - x), np.hypot(p.X - x, p.Y - y)
    p.buf += (np.clip(np.sin(ang * n + t * .5), 0, 1) ** 2 * np.exp(-r / reach) * a)[..., None] * np.asarray(c, np.float32) / 255


def moon(p, x, y, r, a=1.0):
    p.light(x, y, r * 2.8, (90, 130, 255), .55 * a)
    with p.box(x, y, r * 1.3) as ok:
        if ok:
            p.solid(p.ell(x, y, r, r), ((96, 116, 190), (214, 224, 250), (255, 255, 246)), R=r, a=a)
            for dx, dy, q in ((-.35, -.2, .22), (.2, .3, .28), (.35, -.35, .14), (-.15, .5, .12), (-.6, .25, .1)):
                p.over(p.cover(p.ell(x + dx * r, y + dy * r, q * r, q * r * .9), 1.2), (150, 164, 214), .5 * a)


LAND = [(-1.75, .75, .5, .38), (-1.4, .45, .3, .3), (-1.05, -.25, .3, .5), (-.95, -.6, .16, .35), (.25, .15, .42, .4), (.4, -.3, .25, .42), (.2, .85, .4, .22),
        (1.25, .8, .95, .4), (1.4, .3, .35, .3), (.85, .4, .25, .25), (2.35, -.45, .36, .24), (-.7, 1.2, .35, .16), (1.85, .1, .2, .14)]


def earth(p, x, y, r, t, a=1.0):
    """The turning Earth, lit from the upper left, with weather and a blue rim of air."""
    p.light(x, y, r * 1.75, (40, 110, 255), .75 * a)
    with p.box(x, y, r * 1.12) as ok:
        if not ok:
            return
        u, v = (p.X - x) / r, (y - p.Y) / r
        q = u * u + v * v
        z = np.sqrt(np.clip(1 - q, 0, 1))
        lat, lon = np.arcsin(np.clip(v, -1, 1)), np.arctan2(u, z) + t * .28
        land = np.full_like(u, -9)
        for lo, la, sx, sy in LAND:
            d = (lon - lo + math.pi) % math.tau - math.pi
            land = np.maximum(land, 1 - np.hypot(d / sx, (lat - la) / sy))
        land += .16 * np.sin(lon * 9 + 2 * np.sin(lat * 7)) * np.cos(lat * 11)
        cl = np.clip(np.sin(lon * 3 + 2.2 * np.sin(lat * 6 + 1) + t * .2) * np.sin(lat * 9 + 1.5 * np.sin(lon * 4)) - .45, 0, 1) * 1.6
        m = np.clip(land * 9, 0, 1)[..., None]
        ice = np.clip((np.abs(lat) - 1.2) * 8, 0, 1)[..., None]
        ground = np.asarray((52, 150, 62), np.float32) * (1 - np.clip(np.sin(lat * 5 + .6), 0, 1)[..., None] * .4) + np.asarray((120, 84, 10), np.float32) * np.clip(np.sin(lat * 5 + .6), 0, 1)[..., None] * .7
        c = np.asarray((10, 62, 200), np.float32) * (1 - m) + ground * m
        c = c * (1 - ice) + 245 * ice
        c = c * (1 - cl[..., None] * .85) + 250 * cl[..., None] * .85
        lit = np.clip((-u * .5 + v * .5 + z * .75), 0, 1)[..., None]
        c = c / 255 * (.1 + 1.12 * lit) + np.clip(1 - z, 0, 1)[..., None] ** 2.2 * np.asarray((.25, .6, 1.0), np.float32) * (.25 + lit)
        k = np.clip((1 - np.sqrt(q)) * r * S + .5, 0, 1)[..., None] * a
        p.buf[:] = p.buf * (1 - k) + c * k


def bird(p, x, y, s, flap, C, way=1, a=1.0):
    """A gliding white bird; s is about a sixth of its wing span."""
    f = math.sin(flap)
    ramp = ((70, 90, 170), mix((210, 224, 255), C["line"], .3), (255, 255, 255))
    with p.box(x, y, s * 4.6, s * 4) as ok:
        if not ok:
            return
        for far in (1, 0):                                               # the far wing is darker
            rp = tuple(mix(c, (40, 60, 150), .45 * far) for c in ramp)
            ex, ey = x - way * (.2 - .9 * far) * s, y - 1.7 * s * f - .2 * s
            tx, ty = ex - way * (1.5 - 1.1 * far) * s, y - (3.0 * f - .5 * abs(f)) * s
            p.solid(smin(p.cap(x + way * .2 * s, y - .1 * s, ex, ey, .72 * s, .5 * s), p.cap(ex, ey, tx, ty, .5 * s, .08 * s), .3 * s), rp, R=.7 * s, a=a)
        body = smin(p.cap(x - way * 1.5 * s, y + .15 * s, x + way * 1.0 * s, y - .1 * s, .22 * s, .55 * s), p.ell(x + way * 1.5 * s, y - .38 * s, .48 * s, .44 * s), .5 * s)
        tail = p.cap(x - way * 1.3 * s, y + .12 * s, x - way * 2.5 * s, y + .35 * s, .2 * s, .42 * s)
        p.solid(np.minimum(body, tail), ramp, R=.6 * s, a=a)
        p.solid(p.cap(x + way * 1.9 * s, y - .36 * s, x + way * 2.35 * s, y - .28 * s, .17 * s, .03 * s), ((190, 90, 10), (255, 170, 50), (255, 220, 120)), R=.2 * s, a=a)
        p.over(p.cover(p.ell(x + way * 1.62 * s, y - .48 * s, .09 * s, .09 * s)), (14, 16, 50), a)


def heart(p, x, y, r, a=1.0, glow=.5):
    p.light(x, y, r * 1.9, (230, 16, 60), glow * a)
    with p.box(x, y, r * 1.35) as ok:
        if ok:
            u, v = np.abs(p.X - x) / (1.62 * r), .56 - (p.Y - y) / (1.62 * r)      # the exact distance to a heart, tip at v = 0
            e = np.maximum(u + v, 0) * .5
            low = np.sqrt(np.minimum(u * u + (v - 1) ** 2, (u - e) ** 2 + (v - e) ** 2)) * np.sign(u - v)
            sd = np.where(u + v > 1, np.hypot(u - .25, v - .75) - math.sqrt(2) / 4, low) * 1.62 * r
            sd = cv2.GaussianBlur(sd.astype(np.float32), (0, 0), max(.5, .1 * r * S), borderType=cv2.BORDER_REPLICATE) - .04 * r      # no hard ridge down the middle
            p.solid(sd, ((84, 0, 28), (222, 14, 54), (255, 104, 118)), R=r * .6, key=(-.5, -.7, .5), rim=(170, 50, 110), a=a)
            p.over(p.cover(p.ell(x - .5 * r, y - .42 * r, .2 * r, .11 * r, -.7), .1 * r), (255, 226, 228), .8 * a)


def star4(p, x, y, r, C, white=False, a=1.0):
    """A four-pointed star with a soft halo."""
    p.light(x, y, r * .75, C["soft"], .8 * a)
    with p.box(x, y, r * 1.1) as ok:
        if ok:
            d = np.sqrt(np.abs(p.X - x)) + np.sqrt(np.abs(p.Y - y))
            p.over(np.clip((1 - d / math.sqrt(r)) * 6, 0, 1), (255, 255, 255) if white else C["line"], a)
            p.glow(x, y, r * .16, (255, 255, 255), a)


def drop(p, x, y, r, a=1.0):
    p.light(x, y, r * 2, (50, 130, 255), .4 * a)
    with p.box(x, y - r, r * 1.6, r * 3.4) as ok:
        if ok:
            p.solid(smin(p.ell(x, y, r, r * 1.1), p.cap(x, y - .5 * r, x, y - 3.1 * r, r * .7, .04 * r), .4 * r), ((8, 50, 170), (70, 160, 255), (226, 246, 255)), R=r,
                    key=(-.6, -.5, .5), rim=(130, 200, 255), a=a)
            p.over(p.cover(p.ell(x - .38 * r, y - .1 * r, .16 * r, .36 * r, .3)), (255, 255, 255), a)


def petal(p, x, y, r, rot, a=1.0):
    with p.box(x, y, r * 1.6) as ok:
        if ok:
            p.solid(p.ell(x, y, r, r * .6, rot), ((100, 0, 30), (226, 24, 64), (255, 130, 140)), R=r * .5, a=a)


def rose(p, x, y, r, o, sway=0.0):
    """A rose on its stem, foot at y; o 0..1 is how far it has grown and opened."""
    h = r * 3.1 * ease(o * 1.5)
    bx, by, g = x + sway, y - h, ease((o - .35) / .65)
    with p.box(x, y - r * 2.4, r * 2.2, r * 3.6) as ok:
        if not ok:
            return
        G = ((6, 60, 30), (34, 150, 60), (150, 230, 110))
        p.solid(p.cap(x, y, bx, by, .13 * r, .1 * r), G, R=.13 * r)
        for sg, q in ((-1, .36), (1, .56)):
            lx, ly, z = x + sway * q, y - h * q, ease((o * 1.5 - q) * 2)
            if z > .05:
                p.solid(p.ell(lx + sg * .62 * r * z, ly - .22 * r * z, .66 * r * z, .24 * r * z, -sg * .45), G, R=.25 * r)
        R0 = r * (.35 + .65 * g)
        p.glow(bx, by, R0 * 1.7, (210, 20, 60), .35)
        for ring, (n, d, q) in enumerate(((5, .56, .62), (5, .36, .5), (3, .18, .36))):
            for i in range(n):
                th = i * math.tau / n + ring * .7 + .1 * math.sin(o * 9)
                k = .55 + .45 * ring / 2
                p.solid(p.ell(bx + math.cos(th) * d * R0 * (.4 + .6 * g), by + math.sin(th) * d * R0 * .85 * (.4 + .6 * g), q * R0, q * R0 * .74, th + 1.57),
                        tuple(tuple(v * k for v in c) for c in ((120, 0, 34), (232, 22, 62), (255, 120, 134))), R=.3 * R0, rim=(90, 10, 40))
        a2 = np.arctan2(p.Y - by, p.X - bx)
        d2 = np.hypot(p.X - bx, p.Y - by) / R0
        p.over(np.clip(np.sin(a2 + d2 * 22) - .35, 0, 1) * (d2 < .28), (110, 0, 34), .8)


def hourglass(p, x, y, r, q, t, C):
    """Centre x, y; half height r; q 0..1 is how much sand has run through."""
    p.light(x, y, r * 1.1, C["soft"], .35)
    with p.box(x, y, r * .85, r * 1.15) as ok:
        if not ok:
            return
        v = (p.Y - y) / r
        wide = r * (.06 + .5 * np.clip(np.abs(v) / .82, 0, 1) ** .75)
        glass = np.maximum(np.abs(p.X - x) - wide, np.abs(p.Y - y) - .84 * r)
        p.solid(glass, ((10, 30, 110), (40, 90, 200), (150, 200, 255)), R=.3 * r, rim=(120, 180, 255), a=.6)
        inn = glass + .05 * r
        sand = ((150, 74, 10), (246, 168, 60), (255, 236, 170))
        dip = .1 * r * np.clip(1 - np.abs(p.X - x) / (.35 * r), 0, 1)
        p.solid(np.maximum(inn, np.maximum((y - .78 * r * (1 - q)) + dip - p.Y, p.Y - y)), sand, R=.2 * r)
        p.solid(np.maximum(inn, np.maximum((y + .84 * r - .72 * r * q ** .7) - dip * 2 - p.Y, y - p.Y)), sand, R=.2 * r)
        p.over(p.cover(np.maximum(np.abs(p.X - x - .1 * np.sin(p.Y * 3 + t * 20)) - .025 * r, np.maximum(y - p.Y, p.Y - y - .8 * r))), (255, 222, 140), 1 if q < .98 else 0)
        p.over(p.cover(p.cap(x - .3 * r, y - .62 * r, x - .14 * r, y - .24 * r, .03 * r, .015 * r), .6), (255, 255, 255), .8)
        for s in (-1, 1):
            p.solid(p.cap(x - .56 * r, y + s * .92 * r, x + .56 * r, y + s * .92 * r, .1 * r), ((90, 44, 10), (220, 150, 60), (255, 232, 170)), R=.1 * r)
            p.solid(p.cap(x + s * .54 * r, y - .88 * r, x + s * .54 * r, y + .88 * r, .045 * r), ((90, 44, 10), (220, 150, 60), (255, 232, 170)), R=.05 * r)


@lru_cache(16)
def _letters(text, size):
    f = ImageFont.truetype("georgiab.ttf", int(size * S * 1.35))
    ws = [f.getlength(c) for c in text]
    gap = size * S * .22
    im = np.zeros((H, W), np.float32)
    x, out = (183 - X0[0]) * S - (sum(ws) + gap * (len(text) - 1)) / 2, []
    for c, w in zip(text, ws):
        g = Image.new("L", (W, H))
        ImageDraw.Draw(g).text((x + w / 2, (FOOT + 20.5) * S), c, font=f, fill=255, anchor="mm")
        out.append(np.asarray(g, np.float32) / 255)
        x += w + gap
    return im, out


def word(p, text, on, C, size=24):
    """Big letters on the roof; on(i) 0..1 is how lit letter i is."""
    face = np.clip((p.Y - FOOT - 8) / 26, 0, 1)[..., None]
    c = np.asarray((255, 255, 255), np.float32) / 255 * (1 - face) + np.asarray(C["line"], np.float32) / 255 * face
    lit = sum(m * on(i) for i, m in enumerate(_letters(text, size)[1]))
    halo = cv2.resize(cv2.GaussianBlur(cv2.resize(lit, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), S * .9), (W, H))
    p.buf *= 1 - .75 * np.clip(halo * 1.6, 0, 1)[..., None]                    # dark behind the word, so it reads on shingles
    p.buf += (halo * .8)[..., None] * np.asarray(C["soft"], np.float32) / 255
    p.buf[:] = p.buf * (1 - lit[..., None]) + c * lit[..., None]


# ------------------------------------------------------------------ scenes
def s_moonsea(p, t, u, k, C):
    sky(p, C, t)
    haze(p, t, (40, 70, 190), .35)
    moon(p, RIGHT, 24, 17)
    star4(p, LEFT, 24, 15 + 2 * math.sin(t), C)
    sea(p, t, lights=((RIGHT, (190, 214, 255), .9), (LEFT, C["line"], .5)))


def s_sunrise(p, t, u, k, C):
    v = ease(u / 5)
    sky(p, C, t, stars=1 - v, mid=mix(C["mid"], (70, 30, 120), v), low=mix(C["low"], (255, 120, 50), v))
    beams(p, LEFT, 58 - 30 * v, t, (255, 170, 80), .55 * v)
    haze(p, t, (255, 120, 90), .4 * v)
    disc(p, LEFT, 60 - 32 * v, 14 + .8 * k)
    for i in range(3):
        bird(p, RIGHT - 14 + 15 * i + 3 * math.sin(t * .5 + i), 30 - 9 * (i % 2) + 2 * math.sin(t + i), 4.4 - .5 * i, t * 5 + i, C, way=-1, a=v)
    sea(p, t, deep=mix((1, 10, 66), (40, 16, 70), v), crest=mix((40, 120, 255), (255, 130, 90), v * .6), lights=((LEFT, (255, 190, 90), 1.2 * v),))


def s_tide(p, t, u, k, C):
    """The sea comes up the wall and slides back."""
    sky(p, C, t, low=(10, 50, 170))
    moon(p, RIGHT + 4, 15, 10)
    rush = ease(u / 3) * (1 - .45 * ease((u - 3.4) / 3))
    for n, (c0, c1) in enumerate((((4, 28, 120), (20, 80, 210)), ((6, 48, 160), (40, 130, 240)), ((6, 56, 176), (70, 170, 255)), ((4, 40, 150), (60, 160, 255)), ((3, 30, 120), (90, 190, 255)))):
        y = 78 - 62 * rush + n * 17 * (.3 + .7 * rush) + 5 * np.sin(X0 * .035 + t * 1.1 + n * 2) + 2.4 * np.sin(X0 * .09 - t * 1.7 + n)
        d = p.Y - y[None, :]
        m = np.clip(d * S * .5, 0, 1)[..., None]
        g = np.exp(-np.maximum(d, 0) / 10)[..., None]
        p.buf[:] = p.buf * (1 - m) + (np.asarray(c0, np.float32) * (1 - g) + np.asarray(c1, np.float32) * g) / 255 * m
        lace = np.exp(-(d / 1.4) ** 2) + np.exp(-np.maximum(d, 0) / 6) * (d > 0) * np.clip(np.sin(p.X * .5 + 2 * np.sin(p.Y * .4 + t)) * np.sin(p.Y * .8 - t * 2 + n), 0, 1) ** 2
        p.over(np.clip(lace, 0, 1), mix((255, 255, 255), C["line"], .25), .92)
    for i in range(16):
        q = (t * .7 + i * .37) % 1
        x, y = (i * 61.8) % 400 - 50, 76 - 62 * rush - 16 * math.sin(math.pi * q)
        with p.box(x, y, 3) as ok:
            if ok:
                p.over(p.cover(p.ell(x, y, .9, .9)), (230, 244, 255), (1 - q) * rush)


def s_earth(p, t, u, k, C):
    sky(p, C, t, top=(1, 2, 18), mid=(3, 10, 70), low=(6, 24, 130))
    ribbon(p, t, C["soft"], 30, .5)
    ribbon(p, t, C["line"], 40, .55, 2.0)
    earth(p, LEFT, 27, 21 + .7 * k, t)
    moon(p, RIGHT, 22, 12)
    star4(p, 130, 22, 8 + 2 * k, C, True)
    cloudfloor(p, t, (120, 170, 255), (4, 14, 90))
    for i in range(6):
        star4(p, -4 + 64 * i, 78 + 4 * math.sin(t * .8 + i * 2), (9 if i % 2 else 13) * (.8 + .35 * k * ((i + int(t)) % 2)), C, i % 2 == 0)


def s_birds(p, t, u, k, C):
    sky(p, C, t, stars=.5, low=(40, 80, 210))
    moon(p, 130, 24, 15)
    haze(p, t, (90, 130, 255), .45)
    for i in range(7):
        x = -90 + (u * 34 + i * 61) % 470
        bird(p, x, 18 + 20 * ((i * 37) % 10) / 10 + 3 * math.sin(t * 1.1 + i), 6.4 - .5 * (i % 3), t * 6 + i * 1.7, C)
    cloudfloor(p, t, (190, 210, 255), (14, 40, 150))


def s_stars(p, t, u, k, C):
    sky(p, C, t, top=(1, 2, 16), mid=(3, 9, 64), low=(6, 22, 116))
    haze(p, t, (30, 50, 170), .4)
    for i, (x, y, r) in enumerate(((LEFT, 27, 25), (RIGHT, 26, 25), (130, 18, 11), (0, 12, 9), (62, 44, 9), (212, 44, 9), (262, 12, 10), (-30, 40, 8), (300, 20, 8))):
        v = ease((u - .22 * i) / .6)
        if v > 0:
            star4(p, x, y, r * v * (.92 + .08 * math.sin(t * 2.4 + i * 2)) * (1 + .06 * k), C, i % 3 == 0)
    sea(p, t, deep=(1, 6, 44), crest=(20, 70, 210), lights=((LEFT, C["line"], .8), (RIGHT, C["line"], .8), (130, (190, 214, 255), .3)))
    q = (u - 2.6) / 1.1
    if 0 < q < 1:
        for j in range(16):
            x, y = 90 + 170 * q - j * 2.6, 4 + 36 * q - j * .55
            p.light(x, y, 1.6 - .08 * j, (255, 255, 255), (1 - j / 16) * (1 - q * .5))


def s_morning(p, t, u, k, C):
    v = ease(u / 4)
    sky(p, C, t, stars=1 - v, top=mix(C["top"], (20, 50, 170), v), mid=mix(C["mid"], (90, 110, 220), v), low=mix(C["low"], (255, 170, 90), v))
    beams(p, RIGHT, 60 - 26 * v, t, (255, 200, 110), .6 * v, 13, 130)
    disc(p, RIGHT, 60 - 28 * v, 16 + .8 * k)
    for i in range(3):
        bird(p, LEFT - 16 + 16 * i, 32 - 10 * (i % 2) + 2 * math.sin(t + i), 4.6, t * 5 + i * 2, C, a=v)
    for n, c in enumerate(((60, 70, 170), (30, 90, 120), (14, 84, 64), (6, 50, 34))):
        y = 58 + n * 9 + (5 - n) * np.sin(X0 * (.022 + .006 * n) + n * 2.1) + 1.5 * np.sin(X0 * .07 + n)
        d = p.Y - y[None, :]
        m = np.clip(d * S * .5, 0, 1)[..., None] * (p.Y > FOOT)[..., None]
        near = np.exp(-((X0 - RIGHT) / 150) ** 2)[None, :, None]
        g = np.exp(-np.maximum(d, 0) / 3.5)[..., None] * (.25 + .75 * near) * v
        p.buf[:] = p.buf * (1 - m) + (np.asarray(c, np.float32) * (.5 + .5 * v) * (1 - g) + np.asarray((255, 196, 110), np.float32) * g) / 255 * m


def s_hourglass(p, t, u, k, C, secs=18.0):
    sky(p, C, t, stars=.7, top=(4, 3, 28), mid=(20, 14, 92), low=(50, 30, 120))
    ribbon(p, t, C["soft"], 34, .5)
    q = min(1.0, u / secs)
    for x in (LEFT, RIGHT):
        hourglass(p, x, 28, 25, q, t, C)
    y = 80 + 5 * np.sin(X0 * .018 + .6) + 3 * np.sin(X0 * .05) - 12 * q                     # the sand gathers on the roof
    for n in range(3):
        d = p.Y - (y + n * 9 + 3 * np.sin(X0 * .03 + n * 2))[None, :]
        m = (np.clip(d * S * .5, 0, 1) * (p.Y > FOOT))[..., None]
        g = np.exp(-np.maximum(d, 0) / 5)[..., None]
        p.buf[:] = p.buf * (1 - m) + (np.asarray((120, 56, 14), np.float32) * (1 - g) + np.asarray((255, 196, 100), np.float32) * g) / 255 * m * (.7 + .1 * n)
    for i in range(40):
        z = (t * .55 + i * .618) % 1
        x, yy = (LEFT if i % 2 else RIGHT) + ((i * 37) % 21 - 10) * (.5 + z * 1.6), FOOT + 26 * z * z
        p.light(x, yy, .8, (255, 220, 140), 1 - z * .5)


def s_heart(p, t, u, k, C):
    sky(p, C, t, stars=.6, top=(8, 2, 26), mid=(36, 6, 72), low=(84, 8, 70))
    for x in (LEFT, RIGHT):
        d = np.hypot(p.X - x, p.Y - 28)
        for j in range(3):
            w = (u * .8 + j / 3) % 1
            p.buf += (np.exp(-((d - 18 - 90 * w) / 2.4) ** 2) * (1 - w) ** 1.6 * .55)[..., None] * np.asarray((255, 60, 100), np.float32) / 255
        heart(p, x, 28, 21 * (1 + .09 * k), glow=.5 + .4 * k)
    p.over((p.Y > FOOT) * .45, (20, 2, 40))
    for i in range(6):
        heart(p, -4 + 64 * i, 78, 11 * (1 + .14 * k * ((i + int(u * 1.6)) % 2)), glow=.45)


def s_tears(p, t, u, k, C):
    sky(p, C, t, stars=.35, top=(1, 3, 16), mid=(3, 12, 66), low=(6, 30, 126))
    haze(p, t, (40, 80, 170), .4)
    sea(p, t, deep=(1, 8, 52), crest=(24, 84, 220))
    for i in range(14):
        q = (u * .42 + i * .618) % 1
        x = (LEFT, RIGHT, LEFT - 17, RIGHT + 14, LEFT + 17, RIGHT - 16, 131)[i % 7]
        land, r = 76 + (i * 5) % 14, 4.6 if i % 7 < 2 else 2.9
        if q < .5:
            drop(p, x, -14 + (land + 14) * (q / .5) ** 1.7, r)
        else:
            w = (q - .5) * 2
            with p.box(x, land, 44, 18) as ok:
                if ok:
                    d = np.hypot(p.X - x, (p.Y - land) * 2.6)
                    for j in (0, 9):
                        if 40 * w > j:
                            p.over(np.exp(-((d - 40 * w + j) / 1.5) ** 2) * (1 - w), C["line"], .95)


def s_roses(p, t, u, k, C):
    sky(p, C, t, stars=.8, top=(6, 3, 30), mid=(24, 10, 86), low=(64, 16, 100))
    ribbon(p, t, C["soft"], 32, .45, 1.0)
    for i, (x, r) in enumerate(((LEFT, 12.5), (RIGHT, 12.5), (LEFT - 24, 7), (LEFT + 25, 7), (RIGHT - 22, 7), (RIGHT + 22, 7), (131, 8))):
        rose(p, x, 58, r, min(1.0, u / 3.2 - .1 * (i % 3)), 1.6 * math.sin(t * .8 + i))
    y = 66 + 3 * np.sin(X0 * .03)
    g = np.clip((p.Y - y[None, :]) / 30, 0, 1)[..., None] * (p.Y > FOOT)[..., None]
    p.buf[:] = p.buf * (1 - g * .6) + np.asarray((110, 4, 44), np.float32) / 255 * g * .6
    for i in range(34):                                                   # petals drift down over the roof
        z = (t * .09 * (1 + (i % 4) * .15) + i * .618) % 1
        petal(p, (i * 61.8 + 20 * math.sin(t * .6 + i)) % 450 - 45, 50 + 50 * z, 3.6 + (i % 3) * .8, t * .8 + i, min(1, z * 6))


def s_goodbye(p, t, u, k, C, secs=9.0, text="GOODBYE"):
    s = ease(u / 1.5)
    sky(p, C, t)
    haze(p, t, (40, 70, 190), .35)
    ribbon(p, t, C["line"], 34, .35 * s)
    moon(p, LEFT, 26, 15)
    for i in range(4):                                                    # the birds leave
        bird(p, 170 + u * 13 + 22 * i, 40 - u * 2.6 - 7 * (i % 2), 5.2 - .22 * u, t * 6 + i, C, a=1 - ease((u - secs + 2) / 2))
    sea(p, t, deep=(1, 6, 44), crest=(20, 66, 200), lights=((LEFT, (190, 214, 255), .7),))
    word(p, text, lambda i: ease((u - .2 - .2 * i) / .5) * (1 - ease((u - secs + 2.4 - .22 * (len(text) - 1 - i)) / .8)), C)
