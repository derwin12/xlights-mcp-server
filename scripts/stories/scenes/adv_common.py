"""Shared timing, colours and pixel art for 'That Time Of Year' (2026).

Idea: A GIANT ADVENT CALENDAR. Every musical phrase opens another numbered door with a holiday tradition behind it; at the
last chorus door 24 opens and everything comes out. All art is original: the host is Pip, a round two-ball snowman with a
lime bobble hat, a plum and straw scarf, ember mittens and a small red button nose. No film clip, no film characters.
Colours (story.json, new for this song): lime, orchid, spruce, plum, mint, straw, sky blue, ember.
Tempo: 100-133 BPM, drifting with the band - the beats come from the owner's older timing track.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rawm_common import sky, steps, title, vtext  # noqa: E402,F401

LIME, ORCHID, SPRUCE, PLUM = (134, 181, 0), (207, 95, 227), (35, 171, 125), (134, 0, 144)
MINT, STRAW, SKY, EMBER = (81, 220, 136), (220, 217, 155), (35, 125, 220), (255, 74, 35)
SALMON, WHITE, SNOW, FLAME = (220, 129, 124), (255, 255, 255), (226, 236, 255), (255, 190, 50)
WOOD, WOOD_D, BLUE = (176, 104, 52), (112, 62, 34), (30, 60, 150)
END, FADE = 214.2, 1.6
PARTS = [("intro", (0.0, 34.3)), ("ride", (34.3, 44.98)), ("v1", (44.98, 59.8)), ("t1", (59.8, 79.3)), ("v2", (79.3, 93.97)),
         ("v3", (93.97, 107.86)), ("t2", (107.86, 127.1)), ("v4", (127.1, 138.5)), ("t3", (138.5, 160.4)),
         ("slow", (160.4, 182.7)), ("final", (182.7, 204.4)), ("outro", (204.4, END))]
P = dict(PARTS)
LOUD = ("v1", "v2", "v3", "v4", "final", "outro")
HOOKS = [(44.98, 59.8), (79.3, 107.86), (127.1, 138.5), (182.7, 214.2)]
CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
COLS = {"intro": (SKY, STRAW), "ride": (SPRUCE, ORCHID), "v1": (LIME, ORCHID), "t1": (EMBER, STRAW), "v2": (ORCHID, MINT),
        "v3": (SKY, LIME), "t2": (PLUM, SALMON), "v4": (MINT, EMBER), "t3": (EMBER, SKY), "slow": (SKY, ORCHID),
        "final": (EMBER, LIME), "outro": (SPRUCE, STRAW)}
SKIES = {"intro": ((10, 24, 70), (40, 80, 130)), "ride": ((14, 60, 70), (40, 120, 100)), "v1": ((60, 20, 90), (130, 60, 140)),
         "t1": ((90, 24, 30), (170, 80, 40)), "v2": ((20, 80, 80), (60, 150, 110)), "v3": ((20, 40, 120), (50, 120, 180)),
         "t2": ((70, 0, 80), (150, 60, 90)), "v4": ((20, 90, 60), (110, 150, 40)), "t3": ((100, 30, 20), (180, 90, 50)),
         "slow": ((8, 14, 60), (60, 40, 120)), "final": ((90, 20, 100), (220, 90, 60)), "outro": ((10, 60, 60), (60, 130, 90))}
# door openings: (time, item); the time is a phrase start of the recording
DOORS = [(44.98, "holly"), (48.6, "bell"), (52.55, "heart"), (56.5, "star"), (59.8, "wreath"), (64.28, "cookie"), (68.28, "boat"),
         (72.08, "stocking"), (76.0, "fire"), (79.35, "note"), (83.6, "gift"), (94.05, "moon"), (97.4, "candle"), (101.1, "sun"),
         (104.47, "flake"), (107.86, "bauble"), (111.8, "cake"), (120.78, "house"), (127.12, "mug"),
         (131.2, "bird"), (138.53, "mitten"), (145.57, "lights"), (149.47, "tree"), (182.7, "tree")]      # 24 = the last chorus
ITEMS = sorted({n for _, n in DOORS})
ITEM_COL = dict(holly=PLUM, bell=SPRUCE, heart=SKY, star=PLUM, wreath=EMBER, cookie=SKY, boat=ORCHID, stocking=SPRUCE, fire=BLUE,
                note=PLUM, gift=SKY, moon=BLUE, candle=PLUM, sun=SKY, flake=BLUE, bauble=SPRUCE, cake=SPRUCE, house=BLUE,
                mug=SPRUCE, bird=SKY, mitten=PLUM, lights=BLUE, tree=PLUM)


def rgba(c):
    return tuple(int(v) for v in c) + (255,)


def dim(c, k):
    return tuple(int(v * k) for v in c)


def hot(nm):
    return nm in LOUD


def parts(s):
    for nm, (a, b) in PARTS:
        yield nm, max(a, .5), min(b, s.cues.duration), dict(fade_in=1.5 if nm == "intro" else 0, fade_out=1.4 if nm == "outro" else 0)


def paste(s, name, im, t0, t1, *, at=None, to=None, z=10, **kw):
    """Place an image by its top-left corner (kept where drawn although the engine crops it)."""
    bb = im.getchannel("A").getbbox()
    if not bb or t1 <= t0:
        return None
    key = s._key(f"adv_{name}")
    if key not in s.images:
        s.image(f"adv_{name}", im)
    x0, y0 = at or (0, 0)
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    s.pic(key, t0, t1, x0 + cx, y0 + cy, to=(to[0] + cx, to[1] + cy) if to else None, z=z, **kw)
    return key


def backdrop(s, nm, a, b, k=.7, z=1, **kw):
    s.pic(sky(s, *SKIES[nm], k), a, b, s.W / 2, s.H / 2, z=z, **kw)


def big(w, h, draw, U=24):
    """Draw in a U-high unit space at 8x, shrink to w x h pixels with hard edges."""
    q = 8
    im = Image.new("RGBA", (w * q, h * q), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = h * q / U
    draw(Pen(d, k))
    a = im.getchannel("A").resize((w, h), Image.BOX)
    pre = Image.new("RGBA", im.size, (0, 0, 0, 0))
    pre.paste(im, (0, 0), im)
    small = pre.convert("RGBa").resize((w, h), Image.BOX).convert("RGBA")
    small.putalpha(a.point(lambda v: 255 if v >= 120 else 0))
    return small


class Pen:
    """ImageDraw in units."""
    def __init__(self, d, k):
        self.d, self.k = d, k

    def p(self, pts):
        return [(x * self.k, y * self.k) for x, y in pts]

    def dot(self, x, y, r, c, ry=None):
        ry = ry or r
        self.d.ellipse([(x - r) * self.k, (y - ry) * self.k, (x + r) * self.k, (y + ry) * self.k], fill=rgba(c))

    def box(self, x0, y0, x1, y1, c, r=0):
        self.d.rounded_rectangle([x0 * self.k, y0 * self.k, x1 * self.k, y1 * self.k], radius=r * self.k, fill=rgba(c))

    def poly(self, pts, c):
        self.d.polygon(self.p(pts), fill=rgba(c))

    def line(self, pts, c, w=1.0):
        self.d.line(self.p(pts), fill=rgba(c), width=max(1, round(w * self.k)), joint="curve")

    def arc(self, x, y, r, a0, a1, c, w=1.0):
        self.d.arc([(x - r) * self.k, (y - r) * self.k, (x + r) * self.k, (y + r) * self.k], a0, a1, fill=rgba(c), width=max(1, round(w * self.k)))


def star_pts(x, y, r, n=5, inner=.45, rot=-90):
    return [(x + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(rot + i * 180 / n)),
             y + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)]


def item_im(name, sz, k=0):
    """One holiday tradition, sz x sz, k = 0/1 two poses (swing, twinkle, flicker)."""
    v = k % 2
    t = 1 if v else -1

    def draw(p):
        if name == "holly":
            for sg in (-1, 1):
                p.poly([(12, 13), (12 + sg * 4, 7), (12 + sg * 6, 9), (12 + sg * 9, 5), (12 + sg * 11, 10), (12 + sg * 9, 13), (12 + sg * 7, 16)], LIME)
                p.line([(12, 13), (12 + sg * 9, 9)], SPRUCE, 1)
            for x, y in ((9.5, 15), (14.5, 15), (12, 19)):
                p.dot(x, y, 3, EMBER)
                p.dot(x - 1, y - 1, .8, WHITE)
        elif name == "bell":
            o = t * 1.4
            p.poly([(12 + o, 3), (16 + o, 6), (17 + o / 2, 14), (21, 19), (3, 19), (7 + o / 2, 14), (8 + o, 6)], FLAME)
            p.line([(9 + o, 8), (8.4 + o / 2, 15)], WHITE, 1.2)
            p.box(3, 18, 21, 20, (220, 140, 30), 1)
            p.dot(12 - o * 1.5, 21.4, 2, EMBER)
            p.dot(12 + o, 2.6, 1.8, EMBER)
        elif name == "heart":
            r = 5.2 + .5 * v
            p.dot(7.4, 8.6, r, EMBER)
            p.dot(16.6, 8.6, r, EMBER)
            p.poly([(2.6 - .4 * v, 11), (21.4 + .4 * v, 11), (12, 22)], EMBER)
            p.dot(7, 7.4, 1.7, WHITE)
        elif name == "star":
            p.poly(star_pts(12, 13, 11.4, rot=-90 + 6 * t), FLAME)
            p.poly(star_pts(12, 13, 6, rot=-90 + 6 * t), (255, 240, 170))
        elif name == "wreath":
            for i in range(12):
                a = math.radians(i * 30)
                p.dot(12 + 7.6 * math.cos(a), 12 + 7.6 * math.sin(a), 3.4, LIME if i % 2 else SPRUCE)
            for i in range(6):
                a = math.radians(i * 60 + 30 * v)
                p.dot(12 + 7.6 * math.cos(a), 12 + 7.6 * math.sin(a), 1.4, (EMBER, FLAME)[i % 2])
            p.poly([(12, 20), (6, 17), (6, 23.6)], ORCHID)
            p.poly([(12, 20), (18, 17), (18, 23.6)], ORCHID)
        elif name == "cookie":
            p.poly(star_pts(12, 12.6, 11.4, 6, .62, -90 + 8 * t), (206, 128, 62))
            p.line([*star_pts(12, 12.6, 9, 6, .6, -90 + 8 * t), star_pts(12, 12.6, 9, 6, .6, -90 + 8 * t)[0]], WHITE, 1)
            for i in range(6):
                a = math.radians(i * 60)
                p.dot(12 + 4 * math.cos(a), 12.6 + 4 * math.sin(a), 1.1, (EMBER, MINT, ORCHID)[i % 3])
        elif name == "boat":
            p.poly([(2, 15 + v), (22, 15 + v), (18, 20 + v), (6, 20 + v)], EMBER)
            p.line([(12, 2 + v), (12, 15 + v)], WOOD, 1.2)
            p.poly([(13, 3 + v), (20, 13 + v), (13, 13 + v)], WHITE)
            p.poly([(11, 5 + v), (5, 13 + v), (11, 13 + v)], LIME)
            for i in range(4):
                p.dot(3 + i * 6 + v, 21.6, 2.4, SKY)
        elif name == "stocking":
            o = t * .6
            p.poly([(7 + o, 5), (16 + o, 5), (16, 14), (21, 17), (20, 21), (11, 21), (7, 17)], EMBER)
            p.box(5.6 + o, 2, 17.4 + o, 6.4, WHITE, 1.5)
            p.poly([(16.5, 14.6), (21, 17), (20, 21), (17, 21)], LIME)
            p.poly([(7, 16), (11, 21), (7.6, 18.6)], LIME)
            p.box(7.4 + o / 2, 9, 15.8 + o / 2, 11, STRAW)
        elif name == "fire":
            p.box(1, 1, 23, 23, (150, 60, 50), 1)
            for y in (4, 8):
                p.line([(1, y), (23, y)], (200, 100, 80), .6)
            p.box(4, 8, 20, 23, (50, 16, 40), 2)
            p.poly([(6, 21), (8 + v, 14), (10, 17), (12 - v, 9.6), (14, 16), (16 + v, 13), (18, 21)], EMBER)
            p.poly([(8.6, 21), (12 + t, 14), (15.6, 21)], FLAME)
            p.box(5, 20.6, 19, 22.4, WOOD, .8)
        elif name == "note":
            y = 1 if v else 0
            p.line([(8, 18 + y), (8, 5 + y), (19, 3 + y), (19, 15 + y)], MINT, 1.8)
            p.poly([(8, 4 + y), (19, 2 + y), (19, 6 + y), (8, 8 + y)], MINT)
            p.dot(5.8, 18.6 + y, 3.2, MINT, 2.6)
            p.dot(16.8, 16 + y, 3.2, MINT, 2.6)
        elif name == "gift":
            p.box(3, 10, 21, 22, ORCHID, .8)
            p.box(2, 7 - v, 22, 11 - v, (236, 150, 250), .8)
            p.box(10.4, 7 - v, 13.6, 22, LIME)
            for sg in (-1, 1):
                p.poly([(12, 7 - v), (12 + sg * 7, 2 - v), (12 + sg * 7.4, 7 - v)], LIME)
        elif name == "moon":
            p.dot(11, 12, 10, STRAW)
            p.dot(15.6, 9.6, 8.6, BLUE)
            for x, y in ((17, 7), (20, 14)):
                p.poly(star_pts(x, y, 3 + v if x == 17 else 4 - v, 4, .35), WHITE)
        elif name == "candle":
            p.box(8.4, 10, 15.6, 21, WHITE, .8)
            for y in (12, 16):
                p.poly([(8.4, y + 2), (15.6, y), (15.6, y + 1.6), (8.4, y + 3.6)], EMBER)
            p.box(4, 20.4, 20, 23, FLAME, 1)
            p.poly([(12 + t, 0.6), (15.4, 6), (12, 10), (8.6, 6)], FLAME)
            p.poly([(12 + t * .5, 4), (13.6, 7), (12, 9.4), (10.4, 7)], WHITE)
        elif name == "sun":
            for i in range(8):
                a = math.radians(i * 45 + (11 if v else -11))
                p.line([(12 + 7 * math.cos(a), 12 + 7 * math.sin(a)), (12 + 11.4 * math.cos(a), 12 + 11.4 * math.sin(a))], EMBER, 1.8)
            p.dot(12, 12, 6.8, FLAME)
        elif name == "flake":
            for i in range(6):
                a = math.radians(i * 60 + 30 * v)
                x, y = math.cos(a), math.sin(a)
                p.line([(12, 12), (12 + 11 * x, 12 + 11 * y)], WHITE, 1.5)
                for sg in (-1, 1):
                    b = a + sg * .8
                    p.line([(12 + 6 * x, 12 + 6 * y), (12 + 6 * x + 4 * math.cos(b), 12 + 6 * y + 4 * math.sin(b))], MINT, 1.2)
            p.dot(12, 12, 2, SKY)
        elif name == "bauble":
            o = t * .8
            p.box(10.4 + o, 1, 13.6 + o, 5, FLAME, .5)
            p.dot(12 + o, 13.4, 9, ORCHID)
            p.poly([(3.4 + o, 12), (20.6 + o, 12), (20.6 + o, 15.6), (3.4 + o, 15.6)], STRAW)
            p.dot(8.4 + o, 8.4, 1.8, WHITE)
        elif name == "cake":
            p.box(3, 11, 21, 21, (176, 96, 46), 2)
            p.poly([(3, 13), (4, 9), (20, 9), (21, 13), (18, 15.4), (15, 13), (12, 16), (9, 13), (6, 15.4)], WHITE)
            for i, x in enumerate((6, 10, 14, 18)):
                p.dot(x, 18, 1.3, (EMBER, LIME, FLAME, ORCHID)[(i + v) % 4])
            p.dot(12, 7, 2.4, EMBER)
            p.poly([(12, 6), (17, 3), (16, 7)], LIME)
        elif name == "house":
            p.box(4, 11, 20, 22, SALMON)
            p.box(15, 2, 18.6, 9, (150, 60, 50))
            p.poly([(1.6, 12), (12, 3), (22.4, 12)], WHITE)
            p.box(10, 15, 14, 22, PLUM, 1)
            for x in (5.4, 15.6):
                p.box(x, 14, x + 3.2, 17.6, FLAME if v else STRAW)
        elif name == "mug":
            p.arc(18, 14, 4, -90, 90, EMBER, 1.8)
            p.box(4, 9, 18, 22, EMBER, 2)
            p.box(4, 13, 18, 16, STRAW)
            p.dot(11, 9, 7, (130, 70, 40), 1.8)
            for x in (8, 13):
                p.box(x - 1.4, 6.6, x + 1.4, 9.4, WHITE, .5)
            for x in (8, 14):
                p.line([(x, 5), (x + t, 3.4), (x - t, 1.6), (x, .4)], SNOW, 1)
        elif name == "bird":
            p.dot(12, 13, 8, (150, 100, 70))
            p.dot(14, 15, 6, EMBER)
            p.poly([(5, 13), (0.6, 8 + 3 * v), (2, 16)], (120, 76, 50))
            p.poly([(6, 12), (13, 13), (7, 17 - 6 * v)], (200, 150, 110))
            p.poly([(19, 9), (23, 10.6), (19, 12)], FLAME)
            p.dot(16, 9.6, 1.4, WHITE)
            p.dot(16.3, 9.6, .8, BLUE)
            for x in (11, 14):
                p.line([(x, 20), (x, 23)], FLAME, 1)
        elif name == "mitten":
            for j, (x, c1, c2) in enumerate(((6.4, EMBER, STRAW), (17.6, LIME, WHITE))):
                y = (v if j == 0 else 1 - v) * 1.2
                p.box(x - 4.4, 5 + y, x + 4.4, 17 + y, c1, 4)
                p.dot(x + (5 if j == 0 else -5), 13 + y, 2.4, c1)
                p.box(x - 4.4, 16 + y, x + 4.4, 20.4 + y, c2, 1)
                p.poly(star_pts(x, 10.6 + y, 2.8, 4, .4), c2)
            p.line([(6.4, 5), (12, 1.6), (17.6, 5)], ORCHID, 1)
        elif name == "lights":                                    # nine lights on a branched stand
            p.box(11, 6, 13, 21, FLAME)
            p.box(6, 20.4, 18, 23, FLAME, 1)
            for r in (2.6, 5.1, 7.6, 10.1):
                p.arc(12, 9, r, 0, 180, FLAME, 1)
            for i in range(9):
                x = 12 + (i - 4) * 2.53
                y0 = 5 if i == 4 else 8
                p.box(x - .7, y0, x + .7, y0 + 2.4, WHITE)
                p.dot(x + (.3 if (i + v) % 2 else -.3), y0 - 1.6, 1.05, EMBER if (i + v) % 2 else FLAME, 1.7)
        elif name == "tree":
            p.box(10.4, 19, 13.6, 23, WOOD)
            for y0, y1, w in ((3, 10, 5.6), (7, 15, 8), (12, 20, 10.4)):
                p.poly([(12, y0), (12 + w, y1), (12 - w, y1)], SPRUCE)
                p.line([(12 - w + 1, y1), (12 + w - 1, y1)], LIME, 1)
            for i, (x, y) in enumerate(((10, 9), (14, 12), (8, 14), (12, 16.6), (17, 18), (6, 18))):
                p.dot(x, y, 1.3, (EMBER, FLAME, ORCHID)[(i + v) % 3])
            p.poly(star_pts(12, 3, 3 + .6 * v), FLAME)
    return big(sz, sz, draw)


def pip_im(h, k=0, pose="stand", flip=False):
    """Pip the snowman, h px tall (3/4 as wide). pose: stand / point / cheer; k = bounce frame."""
    w = round(h * .84)
    v = k % 2

    def draw(p):
        y = .7 * v
        p.dot(10, 17.6, 6.2, SNOW, 5.8)
        for sg in (-1, 1):
            if pose == "cheer" or (pose == "point" and sg == 1):
                end = (10 + sg * 8.6, 9 - 1.5 * v) if pose == "cheer" else (18.6, 12 - v)
            else:
                end = (10 + sg * 8, 17 + sg * (v - .5) * 2)
            p.line([(10 + sg * 5, 14.6), end], WHITE, 1.8)
            p.dot(end[0], end[1], 1.7, EMBER)
        p.dot(10, 9 + y, 4.9, WHITE, 4.6)
        p.box(5.4, 12.2 + y, 14.6, 14.4 + y, PLUM, 1)
        for x in (7, 10, 13):
            p.box(x - .5, 12.2 + y, x + .5, 14.4 + y, STRAW)
        p.box(12, 13.6 + y, 14.2, 18.4 + y, PLUM, .6)
        p.box(12, 17 + y, 14.2, 18.4 + y, STRAW, .3)
        p.poly([(5.2, 7 + y), (6.4, 2.6 + y), (13.6, 2.6 + y), (14.8, 7 + y)], LIME)
        p.box(4.8, 5.6 + y, 15.2, 7.4 + y, STRAW, .8)
        p.dot(10, 2 + y * 1.4, 1.8, ORCHID)
        for sg in (-1, 1):
            p.dot(10 + sg * 2, 9 + y, .85, BLUE)
            p.dot(10 + sg * 3.3, 10.8 + y, .8, SALMON)
        p.dot(10, 10.2 + y, .95, EMBER)
        for q in (18, 20.6):
            p.dot(9, q, .8, BLUE)
    im = big(w, h, draw)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def digits_im(n, col=WHITE):
    g = {"0": "757", "1": "262", "2": "737", "3": "737"}
    glyph = {"0": ("111", "101", "101", "101", "111"), "1": ("010", "110", "010", "010", "111"), "2": ("111", "001", "111", "100", "111"),
             "3": ("111", "001", "111", "001", "111"), "4": ("101", "101", "111", "001", "001"), "5": ("111", "100", "111", "001", "111"),
             "6": ("111", "100", "111", "101", "111"), "7": ("111", "001", "010", "010", "010"), "8": ("111", "101", "111", "101", "111"),
             "9": ("111", "101", "111", "001", "111")}
    _ = g
    t = str(n)
    im = Image.new("RGBA", (4 * len(t) - 1, 5), (0, 0, 0, 0))
    for i, ch in enumerate(t):
        for y, row in enumerate(glyph[ch]):
            for x, bit in enumerate(row):
                if bit == "1":
                    im.putpixel((i * 4 + x, y), rgba(col))
    return im


def calendar_im(w, h, opened=0, k=.75):
    """The calendar: 6 x 4 numbered doors; the first `opened` stand open with their small picture lit."""
    im = Image.new("RGBA", (w, h), rgba((52, 14, 60)))
    d = ImageDraw.Draw(im)
    cw, ch = w // 6, h // 4
    face = (SPRUCE, EMBER, SKY, ORCHID, (150, 140, 40))
    for i in range(24):
        x, y = (i % 6) * cw, (i // 4 if False else i // 6) * ch
        if i < opened:
            d.rectangle([x, y, x + cw - 2, y + ch - 2], fill=rgba(dim(ITEM_COL[DOORS[i][1]], .55 * k)))
            it = item_im(DOORS[i][1], min(cw, ch) - 1, 0)
            im.paste(it, (x, y), it)
        else:
            d.rectangle([x, y, x + cw - 2, y + ch - 2], fill=rgba(dim(face[(i * 3 + i // 6) % 5], k * .62)))
            n = digits_im(i + 1, STRAW)
            im.paste(n, (x + (cw - 1 - n.width) // 2, y + (ch - 1 - 5) // 2), n)
    return im


def door_im(w, h, col, open_=1.0):
    """One big door: a gold frame on a coloured room, two leaves folded out (open_ 0 shut .. 1 open)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    leaf = max(2, w // 9)
    x0, x1 = leaf, w - 1 - leaf
    d.rectangle([x0, 0, x1, h - 1], fill=rgba(FLAME))
    d.rectangle([x0 + 1, 1, x1 - 1, h - 2], fill=rgba(dim(col, .5)))
    if open_ >= 1:
        for sg, x in ((-1, 0), (1, w - leaf)):
            d.polygon([(x, 2 if sg < 0 else 0), (x + leaf - 1, 0 if sg < 0 else 2), (x + leaf - 1, h - 1 if sg < 0 else h - 3), (x, h - 3 if sg < 0 else h - 1)], fill=rgba(EMBER))
    else:
        half = round((x1 - x0) / 2 * (1 - open_))
        d.rectangle([x0 + 1, 1, x0 + half, h - 2], fill=rgba(EMBER))
        d.rectangle([x1 - half, 1, x1 - 1, h - 2], fill=rgba(EMBER))
        for x in (x0 + half - 2, x1 - half + 2):
            d.rectangle([x, h // 2 - 1, x, h // 2 + 1], fill=rgba(FLAME))
    return im


def toy_im(kind, h, flip=False):
    """A carousel animal on its pole: horse / goose / hare / bear."""
    c = dict(horse=ORCHID, goose=WHITE, hare=STRAW, bear=(200, 120, 60))[kind]

    def draw(p):
        p.box(11.4, 0, 12.8, 24, FLAME)
        if kind == "horse":
            p.dot(12, 13, 7, c, 3.8)
            p.poly([(15, 13), (17, 4), (20, 4), (23, 8), (19, 9), (19, 14)], c)
            p.line([(16, 5), (15, 11)], LIME, 1.6)
            for x in (6.6, 9, 15, 17.6):
                p.line([(x, 15), (x + (1 if x > 12 else -1), 22)], c, 1.7)
            p.poly([(5.4, 11), (1, 12), (3, 18)], LIME)
        elif kind == "goose":
            p.dot(11, 15, 7, c, 4.8)
            p.line([(16, 14), (17.4, 5)], c, 2.6)
            p.dot(18, 4.6, 2.4, c)
            p.poly([(20, 4), (23.6, 5.4), (20, 6.4)], EMBER)
            p.poly([(5, 13), (1, 9), (4, 17)], c)
            for x in (10, 14):
                p.line([(x, 19), (x, 22.6)], EMBER, 1.4)
        elif kind == "hare":
            p.dot(11, 15, 6.6, c, 4.6)
            p.dot(17.6, 10, 3.6, c)
            for x in (16, 19):
                p.dot(x, 4, 1.4, c, 4)
            p.dot(4.6, 13.6, 2, WHITE)
            for x in (7, 15):
                p.dot(x, 20.6, 2.6, c, 1.5)
        else:
            p.dot(11, 15, 7, c, 5)
            p.dot(18, 9.6, 4.2, c)
            for x in (15.6, 20.4):
                p.dot(x, 6, 1.6, c)
            p.dot(20.4, 11, 1.8, STRAW)
            for x in (6.6, 14.6):
                p.box(x - 1.6, 17, x + 1.6, 22, c, 1)
        p.box(8.6, 10.4, 14.4, 13, dict(horse=MINT, goose=EMBER, hare=PLUM, bear=SKY)[kind], 1)
    im = big(h, h, draw)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def nutcracker_im(w, h, k=0, col=EMBER):
    """A wooden soldier w x h; k odd = jaw open and the baton up."""
    v = k % 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (w - 1) / 2
    bw = w * .30
    y = lambda f: round(h * f)  # noqa: E731
    d.rectangle([c - bw * .8, y(.0), c + bw * .8, y(.17)], fill=rgba(PLUM))
    d.line([(c - bw * .8, y(.17)), (c + bw * .8, y(.17))], fill=rgba(FLAME))
    d.rectangle([c - bw * .75, y(.19), c + bw * .75, y(.33)], fill=rgba((250, 200, 160)))
    for sg in (-1, 1):
        d.point((round(c + sg * bw * .4), y(.24)), fill=rgba(BLUE))
    d.rectangle([c - bw * .5, y(.30), c + bw * .5, y(.33) + v], fill=rgba(WHITE))
    if v:
        d.line([(c - bw * .3, y(.33)), (c + bw * .3, y(.33))], fill=rgba((150, 20, 40)))
    d.rectangle([c - bw, y(.37), c + bw, y(.66)], fill=rgba(col))
    d.line([(c, y(.37)), (c, y(.66))], fill=rgba(FLAME))
    d.line([(c - bw, y(.60)), (c + bw, y(.60))], fill=rgba(WHITE))
    for sg in (-1, 1):
        x = round(c + sg * (bw + 1.5))
        up = v and sg == 1
        d.line([(x, y(.39)), (x, y(.20) if up else y(.58))], fill=rgba(col), width=2 if w > 12 else 1)
        d.point((x, y(.18) if up else y(.60)), fill=rgba(WHITE))
        d.rectangle([min(c + sg * bw * .25, c + sg * bw * .9), y(.67), max(c + sg * bw * .25, c + sg * bw * .9), y(.90)], fill=rgba(STRAW))
        d.rectangle([min(c + sg * bw * .2, c + sg * bw), y(.91), max(c + sg * bw * .2, c + sg * bw), h - 1], fill=rgba((110, 70, 200)))
    return im


def clock_im(w, h, tick=0, minute=0.0):
    """A grandfather clock filling w x h; tick = -1/0/1 pendulum, minute 0..1 = how near midnight."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (w - 1) / 2
    d.polygon([(0, 4), (c, 0), (w - 1, 4)], fill=rgba(FLAME))
    d.rectangle([1, 4, w - 2, h - 1], fill=rgba(WOOD))
    d.rectangle([0, h - 3, w - 1, h - 1], fill=rgba(WOOD_D))
    r = (w - 5) / 2
    cy = 5 + r
    d.ellipse([c - r, cy - r, c + r, cy + r], fill=rgba(WHITE))
    for i in range(12):
        a = math.radians(i * 30)
        d.point((round(c + (r - 1) * math.cos(a)), round(cy + (r - 1) * math.sin(a))), fill=rgba(SPRUCE))
    a = math.radians(-90 - 360 * (1 - minute) * .9)
    d.line([(c, cy), (c + (r - 1.6) * math.cos(a), cy + (r - 1.6) * math.sin(a))], fill=rgba(EMBER))
    a = math.radians(-90 - 60 * (1 - minute))
    d.line([(c, cy), (c + r * .5 * math.cos(a), cy + r * .5 * math.sin(a))], fill=rgba(PLUM))
    y0 = round(cy + r + 2)
    d.rectangle([4, y0, w - 5, h - 5], fill=rgba((40, 70, 90)))
    px = c + tick * (w / 2 - 6)
    d.line([(c, y0), (px, h - 9)], fill=rgba(FLAME))
    d.ellipse([px - 1.5, h - 10, px + 1.5, h - 7], fill=rgba((255, 230, 120)))
    return im


def fireplace_im(w, h, k=0, hung=4):
    """A wide stone fireplace with a garland, `hung` stockings and flames (k = flame frame)."""
    im = Image.new("RGBA", (w, h), rgba((74, 26, 44)))
    d = ImageDraw.Draw(im)
    for y in range(0, h, 12):
        for x in range(-(y // 12 % 2) * 12, w, 24):
            d.rounded_rectangle([x + 1, y + 1, x + 22, y + 10], radius=3, fill=rgba(((150, 84, 78), (128, 70, 84), (166, 100, 80))[(x // 12 + y // 12) % 3]))
    m = round(h * .30)
    d.rectangle([0, m - 7, w - 1, m - 1], fill=rgba(WOOD))
    d.line([(0, m - 7), (w - 1, m - 7)], fill=rgba(STRAW))
    fx0, fx1, fy = round(w * .24), round(w * .76), round(h * .56)
    d.rounded_rectangle([fx0, fy, fx1, h + 8], radius=8, fill=rgba((50, 12, 40)))
    n = 7
    for j in range(n):
        x = fx0 + 6 + (fx1 - fx0 - 12) * j / (n - 1)
        t = h * (.30 - .055 * abs(j - 3)) * (.8 + .28 * ((j * 3 + k * 2) % 4) / 3)
        lean = ((j + k) % 3 - 1) * 3
        d.polygon([(x - 7, h - 6), (x + lean, h - 6 - t), (x + 7, h - 6)], fill=rgba(EMBER))
        d.polygon([(x - 4, h - 6), (x + lean * .5, h - 6 - t * .6), (x + 4, h - 6)], fill=rgba(FLAME))
    d.rounded_rectangle([fx0 + 6, h - 8, fx1 - 6, h - 3], radius=2, fill=rgba(WOOD))
    for x in range(0, w, 5):
        y = m + 2 + 4 * abs(math.sin(x / 25 * math.pi))
        d.ellipse([x - 4, y - 4, x + 4, y + 3], fill=rgba(SPRUCE if x % 10 else LIME))
        if x % 15 == 0:
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=rgba((EMBER, FLAME, ORCHID, SKY)[(x // 15 + k) % 4]))
    sz = round(h * .26)
    for j in range(hung):
        it = item_im("stocking", sz, k + j)
        im.paste(it, (round(w * (j + .5) / hung - sz / 2), m + 5), it)
    return im


def big_tree_im(w, h, k=0, lit=1.0, two=False):
    """A whole cone as a Christmas tree: boughs, swags of garland and baubles all the way round (wraps at the sides)."""
    im = Image.new("RGBA", (w, h), rgba((10, 70, 52)))
    d = ImageDraw.Draw(im)
    tier = max(7, h // 9)
    for y in range(0, h + tier, tier):
        for x in range(-4, w + 4, 4):
            d.polygon([(x - 2, y), (x + 2, y), (x, y + tier * .75)], fill=rgba(SPRUCE if (x // 4 + y // tier) % 2 else (24, 130, 80)))
            d.line([(x, y), (x, y + 2)], fill=rgba(LIME))
    balls = (EMBER, FLAME, ORCHID, SKY) if not two else (ORCHID, WHITE, MINT, EMBER)
    garl = STRAW if not two else (236, 150, 250)
    for i, y in enumerate(range(tier, h, tier * 2)):
        for x in range(w):
            yy = y + 2.4 * math.sin(2 * math.pi * x / (w / 4))
            d.point((x, round(yy)), fill=rgba(garl if (x + k) % 3 else WHITE))
            d.point((x, round(yy) + 1), fill=rgba(dim(garl, .7)))
    r = 2 if h > 60 else 1.5
    for i, y in enumerate(range(tier + tier // 2 + 2, h, tier)):
        for j in range(4):
            x = (j * w / 4 + (i % 2) * w / 8 + 2) % w
            on = (i + j + k) % 2 == 0 or lit < 1
            c = balls[(i + j) % 4]
            d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(c if on else dim(c, .45)))
            if on:
                d.point((round(x - 1), round(y - 1)), fill=rgba(WHITE))
    return im


def present_cone_im(w, h, k=0, two=False):
    """The cone wrapped as one huge present: diagonal paper, two ribbons, spots that change on the beat."""
    a, b, rib = (EMBER, SALMON, STRAW) if not two else (SKY, MINT, ORCHID)
    im = Image.new("RGBA", (w, h), rgba(dim(a, .75)))
    d = ImageDraw.Draw(im)
    for y in range(3, h, 8):
        for x in range((y // 8 % 2) * 4, w, 8):
            d.rectangle([x, y, x + 1, y + 1], fill=rgba(WHITE if (x // 8 + y // 8 + k) % 2 else b))
    for x in (w // 4, w * 3 // 4):
        d.rectangle([x - 1, 0, x + 1, h - 1], fill=rgba(rib))
    for y in (h // 3, h * 3 // 4):
        d.rectangle([0, y - 1, w - 1, y + 1], fill=rgba(rib))
    return im
