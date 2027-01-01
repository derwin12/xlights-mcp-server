"""Shared timing, colours and pixel art for Stella Lefty 'Boston' (2026).

Idea: A CHRISTMAS TRAIN TO BOSTON. A lit steam train runs through the snow to the city, the house party round the piano
(the music video), Santa's NICE list ticked off on the hook word, skating on the pond in the bridge. All art is original.
Colours (user: Christmas blend): ice blue and white verses with a little candle gold, red / green / gold choruses.
Tempo 123 BPM; the music stops at 158.5 (silence and talking follow on the video: cut).
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from adv_common import big, dim, paste, rgba, star_pts  # noqa: E402,F401
from rawm_common import sky, steps, title, vtext  # noqa: E402,F401

RED, GREEN, GOLD, ICE = (232, 24, 36), (16, 168, 60), (255, 190, 40), (90, 190, 255)
BLUE, WHITE, SNOW, PINE = (24, 70, 210), (255, 255, 255), (214, 232, 255), (10, 110, 60)
CREAM, DENIM, WOOD, BRICK = (250, 232, 196), (70, 120, 200), (170, 96, 44), (176, 58, 44)
SKIN, HAIR, STEEL = (244, 196, 164), (104, 66, 50), (120, 140, 180)
END, FADE = 159.0, 1.0
PARTS = [("intro", (0.0, 15.6)), ("v1", (15.6, 46.25)), ("ch1", (46.25, 61.55)), ("post1", (61.55, 76.2)), ("v2", (76.2, 99.6)),
         ("ch2", (99.6, 114.8)), ("post2", (114.8, 129.55)), ("bridge", (129.55, 145.3)), ("final", (145.3, END))]
P = dict(PARTS)
LOUD = ("ch1", "post1", "ch2", "post2", "bridge")
HOOKS = [(46.25, 76.2), (99.6, 145.3)]
CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
COLS = {"intro": (ICE, WHITE), "v1": (ICE, BLUE), "ch1": (RED, GOLD), "post1": (GREEN, RED), "v2": (WHITE, ICE), "ch2": (RED, GREEN),
        "post2": (GOLD, RED), "bridge": (GREEN, GOLD), "final": (ICE, GOLD)}
SKIES = {"intro": ((4, 12, 60), (30, 70, 140)), "v1": ((6, 24, 90), (60, 120, 190)), "ch1": ((60, 6, 24), (150, 50, 30)),
         "post1": ((6, 60, 34), (40, 120, 60)), "v2": ((30, 60, 140), (130, 180, 230)), "ch2": ((90, 8, 20), (190, 70, 30)),
         "post2": ((80, 40, 6), (170, 90, 20)), "bridge": ((4, 40, 60), (20, 120, 90)), "final": ((4, 8, 50), (40, 50, 130))}


def hot(nm):
    return nm in LOUD


def parts(s):
    for nm, (a, b) in PARTS:
        yield nm, max(a, .3), min(b, s.cues.duration), fades(nm, a <= .3, b >= END)


def fades(nm, first, last):
    return dict(fade_in=1.0 if nm == "intro" and first else 0, fade_out=.8 if nm == "final" and last else 0)


def backdrop(s, nm, a, b, k=.7, z=1, **kw):
    s.pic(sky(s, *SKIES[nm], k), a, b, s.W / 2, s.H / 2, z=z, **kw)


def every(c, a, b, n):
    st = steps(c, a, b, 1)[::n]
    return [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]


def said(c, word, a=0.0, b=1e9):
    return [t for w, t, _ in c.words if w == word and a <= t < b]


def snowfall(s, a, b, n, z=30, seed=0, fall=3.0):
    flake = s.drawn("bos_fl", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=rgba(SNOW)))
    for j in range(n):
        t = a + (b - a - fall) * j / n
        x = (j * 29 + seed * 7) % s.W
        if t + fall <= b:
            s.pic(flake, t, t + fall, x, -2, to=(x + (-3, 3, 0)[j % 3], s.H + 2), z=z)


# ------------------------------------------------------------------------------------------------ the train
@lru_cache(None)
def loco_im(h, k=0):
    """Red steam engine facing right (about 1.5 h wide); k turns the wheels."""
    def draw(p):
        p.box(1, 3, 12, 6, GREEN, 1)                       # cab roof
        p.box(2, 5, 11, 18, RED)
        p.box(4, 7, 9, 12, GOLD)
        p.box(11, 9, 31, 18, RED, 2)                       # boiler
        p.box(11, 12, 31, 13.4, GOLD)
        p.box(25, 2, 28.6, 9, STEEL)                       # funnel
        p.box(24, 1, 29.6, 3, GOLD)
        p.dot(18, 8.6, 2.4, GOLD)
        p.dot(31, 13, 3.4, GREEN)                          # wreath on the front
        p.dot(31, 13, 1.5, CREAM)
        p.poly([(31, 18), (35.6, 22), (28, 22)], GOLD)
        for x, r in ((6.5, 4), (15.5, 4), (23.5, 3.2)):
            p.dot(x, 23 - r, r, STEEL)
            p.dot(x, 23 - r, r * .55, WHITE)
            a = math.radians(45 * k + x * 9)
            p.line([(x - r * .8 * math.cos(a), 23 - r - r * .8 * math.sin(a)), (x + r * .8 * math.cos(a), 23 - r + r * .8 * math.sin(a))], RED, 1.3)
    return big(round(h * 1.5), h, draw)


@lru_cache(None)
def coach_im(h, col, k=0):
    def draw(p):
        p.box(1, 5, 25, 8, SNOW, 1)
        p.box(1.6, 7, 24.4, 19, col)
        p.box(1.6, 15.6, 24.4, 17, GOLD)
        for i, x in enumerate((4, 11, 18)):
            p.box(x, 9, x + 4.4, 14, GOLD if (i + k) % 3 else CREAM)
        p.box(24, 17, 27, 18.6, STEEL)
        for x in (6.5, 19.5):
            p.dot(x, 20, 3, STEEL)
            p.dot(x, 20, 1.4, WHITE if k % 2 else GOLD)
    return big(round(h * 1.12), h, draw)


@lru_cache(None)
def train_im(h, n=2, k=0):
    """Engine in front (right), n coaches behind it."""
    lo, cs = loco_im(h, k), [coach_im(h, (GREEN, BLUE, RED)[i % 3], k + i) for i in range(n)]
    w = lo.width + sum(c.width - 1 for c in cs)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    x = 0
    for c in reversed(cs):
        im.alpha_composite(c, (x, 0))
        x += c.width - 1
    im.alpha_composite(lo, (w - lo.width, 0))
    return im


def steam(s, a, b, x, y, z=22, back=16, every_n=1, tag=""):
    for i, t in enumerate(s.cues.beats_in(a, b - .9)[::every_n]):
        r = 5 + i % 2 * 2
        s.pic(s.drawn(f"bos_puff{r}{tag}", r, r - 1, lambda d, im, r=r: d.ellipse([0, 0, r - 1, r - 2], fill=rgba(SNOW))), t, t + .85, x, y,
              to=(x - back, y - 7), z=z, fade_out=.3)


# ------------------------------------------------------------------------------------------------ the city
@lru_cache(None)
def city_im(w, h, k=0, col=(44, 56, 130), snow=True):
    """Boston from the harbour: a cable bridge, the clock tower with its pointed top, a tall glass slab, town blocks."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lite = tuple(min(255, v + 34) for v in col)

    def block(x0, x1, top, c, lit=True):
        d.rectangle([x0, top, x1, h - 1], fill=rgba(c))
        if snow:
            d.line([(x0, top), (x1, top)], fill=rgba(SNOW))
        for yy in range(top + 2, h - 1, 3):
            for xx in range(x0 + 1, x1, 2):
                if lit and (xx * 13 + yy * 7 + k * 5) % 5 < 2:
                    d.point((xx, yy), fill=rgba(GOLD))
    u = w / 66
    for i, (x, ww, t) in enumerate(((22, 7, .5), (30, 6, .36), (46, 6, .44), (53, 6, .3), (60, 6, .52))):
        block(round(x * u), round((x + ww - 1) * u), round(h * t), lite if i % 2 else col)
    x0, x1 = round(53 * u), round(58 * u)
    block(x0, x1, round(h * .14), (60, 110, 190))                                    # the glass slab
    cx, t = round(40 * u), round(h * .3)                                              # the clock tower
    d.rectangle([cx - 3, t, cx + 3, h - 1], fill=rgba((150, 130, 120)))
    d.polygon([(cx - 3, t), (cx, max(0, round(h * .04))), (cx + 3, t)], fill=rgba(GREEN))
    d.rectangle([cx - 2, t + 2, cx + 2, t + 6], fill=rgba(CREAM))
    d.line([(cx, t + 4), (cx, t + 3)], fill=rgba(RED))
    d.line([(cx, t + 4), (cx + (1 if k % 2 else -1), t + 4)], fill=rgba(RED))
    for yy in range(t + 9, h - 1, 3):
        d.point((cx - 1 + 2 * (k % 2), yy), fill=rgba(GOLD))
    px, deck = round(11 * u), round(h * .78)                                          # the bridge
    d.rectangle([0, deck, round(21 * u), deck + 1], fill=rgba(STEEL))
    for i in range(1, 6):
        for sg in (-1, 1):
            d.line([(px, round(h * .3)), (px + sg * round(i * 2 * u), deck)], fill=rgba((150, 176, 230) if (i + k) % 2 else WHITE))
    d.polygon([(px, round(h * .22)), (px + 2, h - 1), (px - 2, h - 1)], fill=rgba(CREAM))
    return im


@lru_cache(None)
def house_im(w, h, col, k=0, seed=0):
    """A bow-front brick town house: snowy roof, lit windows, a wreath on the door."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 3, w - 1, h - 1], fill=rgba(col))
    d.rectangle([0, 1, w - 1, 3], fill=rgba(SNOW))
    d.rectangle([w - 4, 0, w - 2, 2], fill=rgba(BRICK))
    for r, y in enumerate(range(6, h - 9, 6)):
        for j, x in enumerate((2, w - 6)):
            on = (r + j + k + seed) % 3 != 0
            d.rectangle([x, y, x + 3, y + 3], fill=rgba(GOLD if on else (60, 60, 130)))
            d.line([(x, y + 4), (x + 3, y + 4)], fill=rgba(SNOW))
    m = w // 2
    d.rectangle([m - 2, h - 8, m + 2, h - 1], fill=rgba(GREEN if col != PINE else RED))
    d.rectangle([m - 1, h - 7, m + 1, h - 5], fill=rgba(RED if col != PINE else GOLD))
    d.point((m, h - 6), fill=rgba(WHITE))
    return im


@lru_cache(None)
def pine_im(h, k=0, lit=False):
    def draw(p):
        p.box(8, 20, 11, 24, WOOD)
        for y0, y1, w in ((1, 9, 5), (6, 15, 7), (11, 21, 9.2)):
            p.poly([(9.5, y0), (9.5 + w, y1), (9.5 - w, y1)], GREEN if lit else PINE)
            p.line([(9.5 - w * .8, y1 - .6), (9.5 + w * .5, y1 - .6)], SNOW, 1.2)
        if lit:
            for i, (x, y) in enumerate(((8, 7), (12, 12), (6, 13), (9, 17), (14, 18), (4, 19))):
                p.dot(x, y, 1.3, (RED, GOLD, ICE)[(i + k) % 3])
            p.poly(star_pts(9.5, 2.6, 3.4), GOLD)
    return big(round(h * .8), h, draw)


# ------------------------------------------------------------------------------------------------ the party
@lru_cache(None)
def person_im(h, k, top, legs, hair, pose="dance"):
    """A party guest: k = 0/1 two dance frames. Long coloured shapes, no detail that reads oddly at LED size."""
    v = 1 if k % 2 else -1

    def draw(p):
        p.poly([(5.6, 14), (10.4, 14), (11 + v, 23.4), (8.6 + v, 23.4), (8, 17), (7.4 - v, 23.4), (5 - v, 23.4)], legs)
        p.poly([(5, 8), (11, 8), (10.6, 15), (5.4, 15)], top)
        for sg in (-1, 1):
            up = pose == "cheer" or sg == v
            end = (8 + sg * 6.4, 3.4) if up else (8 + sg * 6.6, 12)
            p.line([(8 + sg * 2.4, 8.8), (8 + sg * 5, 8 if up else 10), end], top, 1.9)
            p.dot(end[0], end[1], 1.1, SKIN)
        p.dot(8, 4.6, 3.6, hair, 3.8)
        p.box(4.6, 4.4, 11.4, 8.6, hair, 1)
        p.dot(8, 5.2, 2.5, SKIN, 2.8)
    return big(round(h * .68), h, draw)


def claps(c):
    """Where the dancers clap (garage) and the yard flashes (boston_claps.py): beat 4 of the bar, in the last half of post2 beats 2 and 4."""
    out = []
    for nm, a, b in (("post1", 61.5, 69.2), ("post2", 114.7, 129.5)):
        bars = c.bars_in(a - .1, b)
        for i, t in enumerate(bars):
            bt = c.beats_in(t - .05, t + 2.4)[:4]
            out += [bt[j] for j in ((1, 3) if nm == "post2" and i >= len(bars) // 2 else (3,)) if j < len(bt) and bt[j] < b - .2]
    return out


@lru_cache(None)
def dancer_im(h, pose, top, legs, hair, hat, skirt=False):
    """A big dancer for the garage door: stepL / stepR / kick / up / clap."""
    def draw(p):
        lean = {"stepL": -1.2, "stepR": 1.2}.get(pose, 0)
        feet = {"stepL": (4, 10), "stepR": (8, 14), "kick": (7.4, 15.4), "up": (7, 11), "clap": (6, 12)}[pose]
        for i, x in enumerate(feet):
            y = 20 if pose == "kick" and i else 22.4
            p.line([(8.2 + i * 1.6, 16), (x, y)], SKIN if skirt else legs, 2.3)
            p.line([(x - .8, y + .9), (x + 1.4, y + .9)], WOOD, 1.7)
        if skirt:
            p.poly([(6.8, 13.4), (11.2, 13.4), (13.6 + lean, 19.6), (4.4 + lean, 19.6)], legs)
        p.poly([(5.8 + lean, 9), (12.2 + lean, 9), (11.4, 16), (6.6, 16)], top)
        arms = {"up": ((3.6, 2.6), (14.4, 2.6)), "clap": ((8.2, .9), (9.8, .9)), "stepL": ((3.2, 14), (15.4, 8.6)), "stepR": ((2.6, 8.6), (14.8, 14)),
                "kick": ((3.2, 14), (14.8, 14))}[pose]
        for sg, end in zip((-1, 1), arms):
            el = (9 + sg * 5.4 + lean, 6.4 if pose in ("up", "clap") else 11.6)
            p.line([(9 + sg * 2.6 + lean, 9.8), el, end], top, 1.9)
            p.dot(end[0], end[1], 1.2, SKIN)
        x = 9 + lean
        p.dot(x, 6, 3.2, hair, 3.4)
        if skirt:
            p.box(x - 3.2, 6, x + 3.2, 10.4, hair, 1)
        p.dot(x, 6.5, 2.5, SKIN, 2.6)
        for sg in (-1, 1):
            p.box(x + sg * 1.15 - .3, 6, x + sg * 1.15 + .3, 7, (70, 44, 36))
        p.line([(x - .8, 8.3), (x + .8, 8.3)], (200, 60, 60), .6)
        p.poly([(x - 3, 5), (x + 3, 5), (x + 1.6, 1.8)], hat)
        p.line([(x - 3, 5), (x + 3, 5)], WHITE, 1.3)
    return big(round(h * .72), h, draw)


@lru_cache(None)
def piano_im(w, h, k=0):
    """An upright piano from the front, the keys light up in turn; she sits cross-legged on top (cream shirt, jeans)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = round(h * .52)
    d.rectangle([0, t, w - 1, h - 1], fill=rgba(WOOD))
    d.rectangle([0, t, w - 1, t + 1], fill=rgba((222, 146, 80)))
    ky = t + max(4, (h - t) // 3)
    d.rectangle([1, ky, w - 2, ky + 3], fill=rgba(WHITE))
    for x in range(2, w - 2, 3):
        d.line([(x, ky), (x, ky + 1)], fill=rgba((70, 60, 110)))
    for j in range(3):
        x = 2 + (k * 7 + j * 9) % (w - 5)
        d.rectangle([x, ky + 2, x + 1, ky + 3], fill=rgba((RED, GREEN, GOLD)[j]))
    d.rectangle([2, ky + 4, 3, h - 1], fill=rgba((120, 62, 26)))
    d.rectangle([w - 4, ky + 4, w - 3, h - 1], fill=rgba((120, 62, 26)))
    g = big(t + 6, t + 1, lambda p: _sitter(p, k))
    im.alpha_composite(g, (w // 2 - g.width // 2, 0))
    return im


def _sitter(p, k):
    v = k % 2
    x = 15
    p.dot(x, 6 + .5 * v, 5, HAIR, 5.6)
    p.box(x - 5, 6, x + 5, 14, HAIR, 2)
    p.poly([(x - 5, 11), (x + 5, 11), (x + 6, 20), (x - 6, 20)], CREAM)
    p.line([(x + 4, 12), (x + 9, 14 - 6 * v), (x + 11, 10 - 7 * v)], CREAM, 2.6)
    p.line([(x - 4, 12), (x - 8, 16), (x - 4, 18)], CREAM, 2.6)
    p.dot(x, 6.4 + .5 * v, 3.6, SKIN, 4.2)
    p.line([(x - 2, 19.6), (x - 10, 20), (x + 2, 23)], DENIM, 3.6)
    p.line([(x + 2, 19.6), (x + 10, 20), (x - 2, 23)], DENIM, 3.6)


@lru_cache(None)
def skater_im(h, k, top, legs, hat):
    v = k % 2

    def draw(p):
        p.line([(9, 14), (8 - 2 * v, 21)], legs, 2.6)
        p.line([(9, 14), (14 + 2 * v, 19)], legs, 2.6)
        for x, y in ((8 - 2 * v, 21.6), (14 + 2 * v, 19.6)):
            p.line([(x - 2, y + 1), (x + 3, y + 1)], WHITE, 1.2)
        p.poly([(7, 7), (12, 7), (12, 15), (6, 15)], top)
        p.line([(8, 9), (2, 11 - 3 * v)], top, 2)
        p.line([(11, 9), (17, 8 + 3 * v)], top, 2)
        p.dot(10, 4.6, 2.7, SKIN)
        p.poly([(7, 4), (10, -.6), (13, 4)], hat)
        p.box(6.6, 3, 13.4, 4.6, WHITE, .6)
        p.poly([(8, 7), (2, 6 + 2 * v), (3, 9 + v), (8, 9)], GOLD)      # scarf flying behind
    return big(round(h * .8), h, draw)


@lru_cache(None)
def list_im(w, h, ticks):
    """Santa's list: a paper scroll, one line a tick; ticked lines turn green."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([2, 3, w - 3, h - 4], fill=rgba((236, 214, 168)))
    for y in (0, h - 5):
        d.rounded_rectangle([0, y, w - 1, y + 4], 2, fill=rgba(RED))
        d.line([(2, y + 1), (w - 3, y + 1)], fill=rgba((255, 120, 110)))
    n = max(1, (h - 12) // 6)
    for i in range(n):
        y = 7 + i * 6
        done = i < ticks
        d.rectangle([11, y + 1, w - 6 - (i * 5) % 6, y + 2], fill=rgba(GREEN if done else (150, 110, 80)))
        d.rectangle([4, y - 1, 8, y + 3], outline=rgba((150, 110, 80)))
        if done:
            d.line([(4, y + 1), (6, y + 3), (9, y - 2)], fill=rgba(RED), width=1)
            d.line([(5, y + 1), (6, y + 2), (9, y - 1)], fill=rgba(RED), width=1)
    return im


@lru_cache(None)
def gift_im(sz, col, rib):
    def draw(p):
        p.box(3, 9, 21, 23, col, .8)
        p.box(2, 7, 22, 11.6, tuple(min(255, v + 40) for v in col), .8)
        p.box(10.4, 7, 13.6, 23, rib)
        for sg in (-1, 1):
            p.poly([(12, 7), (12 + sg * 7, 1.4), (12 + sg * 8, 7)], rib)
    return big(sz, sz, draw)


@lru_cache(None)
def heart_im(sz, col=RED):
    def draw(p):
        p.dot(7.2, 8.4, 5.8, col)
        p.dot(16.8, 8.4, 5.8, col)
        p.poly([(1.9, 10.6), (22.1, 10.6), (12, 22.6)], col)
        p.dot(6.6, 6.8, 1.8, WHITE)
    return big(sz, sz, draw)


# ------------------------------------------------------------------------------------------------ boards and trees
@lru_cache(None)
def lighthouse_im(w, h, beam=0):
    """A red and white lighthouse on a rock; beam = -1 left / 0 front / 1 right."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m, ly = w // 2, round(h * .2)
    if beam:
        x = w + 4 if beam > 0 else -5
        d.polygon([(m, ly), (x, ly - h * .13), (x, ly + h * .13)], fill=rgba((255, 224, 120)))
    top, foot = max(4, w * .26), max(6, w * .46)
    y0, y1 = ly + 2, h - max(3, h // 10)
    for y in range(y0, y1):
        ww = (top + (foot - top) * (y - y0) / max(1, y1 - y0)) / 2
        band = int((y - y0) / max(1, (y1 - y0) / 5))
        d.line([(m - ww, y), (m + ww, y)], fill=rgba(WHITE if band % 2 else RED))
    lw = max(2, round(top / 2))
    d.rectangle([m - lw, ly - 2, m + lw, ly + 1], fill=rgba(WHITE if beam == 0 else GOLD))
    d.polygon([(m - lw - 1, ly - 2), (m, ly - 2 - lw * 2), (m + lw + 1, ly - 2)], fill=rgba(GREEN))
    d.line([(m - lw - 1, ly + 2), (m + lw + 1, ly + 2)], fill=rgba(STEEL))
    wy = y0 + round((y1 - y0) * .3)                                       # a wreath on the tower
    r = max(1, w // 12)
    d.ellipse([m - r - 1, wy - r - 1, m + r + 1, wy + r + 1], fill=rgba(GREEN))
    d.ellipse([m - r + 1, wy - r + 1, m + r - 1, wy + r - 1], fill=rgba(GOLD))
    d.ellipse([-2, y1 - 1, w + 1, h + 4], fill=rgba((90, 104, 140)))
    d.arc([-2, y1 - 1, w + 1, h + 4], 180, 360, fill=rgba(SNOW))
    return im


@lru_cache(None)
def skates_im(w, h, lean=0):
    """One white ice skate hanging by its red laces, swinging a little."""
    def draw(p):
        m = 24 * w / h / 2
        x, y = m - 6 + lean, 7
        p.line([(m, 0), (x + 1, y)], RED, .9)
        p.line([(m, 0), (x + 6.6, y)], RED, .9)
        p.poly([(x, y), (x + 7, y), (x + 7.4, y + 6), (x + 12, y + 8.4), (x + 12, y + 11), (x, y + 11)], WHITE)
        p.box(x - .6, y - .4, x + 7.6, y + 2, GREEN, .5)
        for i in range(3):
            p.line([(x + 4.4, y + 3.4 + i * 1.9), (x + 7.6, y + 3.4 + i * 1.9)], RED, .9)
        for xx in (x + 2.4, x + 9.4):
            p.line([(xx, y + 11), (xx, y + 14)], STEEL, 1.1)
        p.line([(x - 1, y + 14.2), (x + 12.6, y + 14.2), (x + 13.4, y + 12.8)], ICE, 1.1)
    return big(w, h, draw)


@lru_cache(None)
def traps_im(w, h, rows, k=0):
    """The harbour's lobster-trap Christmas tree: stacked wooden traps, buoys and lights, a red lobster on top."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m, base, th = (w - 1) / 2, h - 3, 6
    n = min(rows, 5)
    for r in range(n):
        cnt = 5 - r
        tw = 5
        y1 = base - r * th
        for j in range(cnt):
            x0 = m - cnt * tw / 2 + j * tw
            d.rectangle([x0, y1 - th + 1, x0 + tw - 1, y1], fill=rgba((206, 140, 66)))
            d.rectangle([x0 + 1, y1 - th + 2, x0 + tw - 2, y1 - 1], fill=rgba(PINE))
            d.line([(x0 + tw / 2, y1 - th + 1), (x0 + tw / 2, y1)], fill=rgba((206, 140, 66)))
            d.point((x0 + (j + k) % 4, y1 - th + 1), fill=rgba((RED, GOLD, ICE, WHITE)[(j + r + k) % 4]))
            d.point((x0 + (j + k + 2) % 4, y1 - 2), fill=rgba((GOLD, RED, WHITE, ICE)[(j + r + k) % 4]))
    if n >= 5:
        c = big(11, 11, _lobster(k))
        im.alpha_composite(c, (round(m - 5), max(0, base - 5 * th - 10)))
    d.rectangle([0, h - 2, w - 1, h - 1], fill=rgba(SNOW))
    return im


def _lobster(k):
    v = k % 2

    def draw(p):
        p.dot(12, 13, 4, RED, 6)
        p.poly([(9, 18), (15, 18), (17, 23), (7, 23)], RED)
        for sg in (-1, 1):
            p.line([(12 + sg * 3, 10), (12 + sg * 7, 7)], RED, 2)
            p.dot(12 + sg * (8 + v), 4.6, 3, (255, 90, 70), 4)
            p.line([(12 + sg * 3, 14), (12 + sg * 8, 15)], RED, 1.4)
    return draw


@lru_cache(None)
def duck_im(h, k, scarf, small=False):
    v = k % 2

    def draw(p):
        y = v * .8
        body = GOLD if small else WHITE
        p.dot(11, 15 - y, 8.6, body, 5.6)
        p.poly([(3, 12 - y), (-1, 8 - y), (5, 17 - y)], body)
        p.dot(18, 7 - y, 4.4, body)
        p.poly([(21.4, 6 - y), (26, 8 - y), (21.4, 9.4 - y)], (255, 130, 20))
        p.box(14, 10 - y, 20.6, 12.4 - y, scarf, 1)
        p.box(13, 11 - y, 15.4, 17 - y, scarf, .6)
        p.dot(19, 6 - y, .9, BLUE)
        for x, u in ((9, v), (13, 1 - v)):
            p.line([(x, 20), (x + (1 if u else -1), 23)], (255, 130, 20), 1.5)
    return big(round(h * 1.1), h, draw)


@lru_cache(None)
def crossing_im(w, h, side):
    """A railway crossing post: crossed boards on top, two red lamps that take turns (side 0 / 1 lit)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = w / 2 - .5
    d.rectangle([m - .5, 2, m + .5, h - 1], fill=rgba(STEEL))
    for y in range(4, h, 4):
        d.rectangle([m - .5, y, m + .5, y + 1], fill=rgba(WHITE))
    d.line([(1, 0), (w - 2, 7)], fill=rgba(WHITE), width=2)
    d.line([(w - 2, 0), (1, 7)], fill=rgba(CREAM), width=2)
    r = min(3, w // 4)
    y = 12
    for i, x in enumerate((r, w - 1 - r)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=rgba((255, 20, 20) if i == side else (90, 14, 24)))
        if i == side:
            d.point((x, y - 1), fill=rgba(WHITE))
    d.rectangle([0, h - 2, w - 1, h - 1], fill=rgba(SNOW))
    return im


@lru_cache(None)
def cone_tree_im(w, h, k=0, two=False):
    """The whole cone as a Christmas tree: boughs, garland swags, baubles all the way round."""
    im = Image.new("RGBA", (w, h), rgba((4, 70, 34)))
    d = ImageDraw.Draw(im)
    tier = max(7, h // 9)
    for y in range(0, h + tier, tier):
        for x in range(-4, w + 4, 4):
            d.polygon([(x - 2, y), (x + 2, y), (x, y + tier * .75)], fill=rgba(GREEN if (x // 4 + y // tier) % 2 else (10, 130, 60)))
    balls = (RED, GOLD, WHITE, RED) if not two else (ICE, WHITE, BLUE, GOLD)
    garl = GOLD if not two else ICE
    for y in range(tier, h, tier * 2):
        for x in range(w):
            yy = y + 2.4 * math.sin(2 * math.pi * x / (w / 4))
            d.point((x, round(yy)), fill=rgba(garl if (x + k) % 3 else WHITE))
            d.point((x, round(yy) + 1), fill=rgba(dim(garl, .7)))
    r = 2 if h > 60 else 1.5
    for i, y in enumerate(range(tier + tier // 2 + 2, h, tier)):
        for j in range(4):
            x = (j * w / 4 + (i % 2) * w / 8 + 2) % w
            on = (i + j + k) % 2 == 0
            c = balls[(i + j) % 4]
            d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(c if on else dim(c, .45)))
    return im


@lru_cache(None)
def town_im(w, h, tiers, lit, two=False):
    """Rows of town houses round the cone, one row above the other; windows light up one after another (lit = how many)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n, th = 4, h // 5
    cols = (BRICK, BLUE, PINE, (150, 90, 60)) if not two else (BLUE, PINE, BRICK, (90, 80, 170))
    k = 0
    for r in range(tiers):
        y1 = h - 1 - r * th
        for j in range(n):
            x0 = round(j * w / n)
            x1 = round((j + 1) * w / n) - 1
            top = y1 - th + 4 - (j + r) % 2
            d.rectangle([x0, top, x1, y1 - 1], fill=rgba(dim(cols[(j + r) % 4], .8)))
            d.polygon([(x0, top), (x0 + (x1 - x0) / 2, top - 3), (x1, top)], fill=rgba(SNOW))
            for yy in range(top + 2, y1 - 2, 4):
                for xx in (x0 + 1, x1 - 2):
                    on = (k * 7) % (tiers * n * 4) < lit
                    d.rectangle([xx, yy, xx + 1, yy + 1], fill=rgba(GOLD if on else (30, 34, 80)))
                    k += 1
        d.line([(0, y1), (w, y1)], fill=rgba(SNOW))
    return im


@lru_cache(None)
def ship_im(h, k=0):
    """A tall ship in the harbour with lights strung over its masts."""
    def draw(p):
        p.poly([(2, 17), (31, 17), (28, 23), (6, 23)], RED)
        p.line([(2, 17), (31, 17)], GOLD, 1.2)
        p.line([(30, 17), (36, 13.6)], WOOD, 1.2)
        for x, top in ((10, 3), (18, 1), (25, 4)):
            p.line([(x, top), (x, 17)], WOOD, 1.1)
            p.poly([(x - 3, top + 2), (x + 3, top + 2), (x + 3.6, top + 7), (x - 3.6, top + 7)], WHITE)
            p.poly([(x - 3.6, top + 8), (x + 3.6, top + 8), (x + 4, 15.4), (x - 4, 15.4)], CREAM)
        pts = [(1, 16), (5, 9), (10, 2.4), (14, 2.4), (18, .8), (22, 2.4), (25, 3.4), (30, 8), (35, 13)]
        for i, (x, y) in enumerate(pts):
            p.dot(x, y, 1.1, (RED, GREEN, GOLD)[(i + k) % 3])
        for i, x in enumerate((9, 14, 19, 24)):
            p.dot(x, 20, .9, GOLD if (i + k) % 2 else WHITE)
    return big(round(h * 1.5), h, draw)


@lru_cache(None)
def stack_im(word, lw, lh, gap, cols):
    """Big plain letters one above the other, each lw x lh LEDs: a word that reads on a tree from the street."""
    from matrix_scenes import text_image
    im = Image.new("RGBA", (lw, len(word) * (lh + gap) - gap), (0, 0, 0, 0))
    for i, ch in enumerate(word):
        g = text_image(ch, cols[i % len(cols)], None, (0, 0), 6, 1).convert("RGBA")
        im.paste(g.crop(g.getchannel("A").getbbox()).resize((lw, lh), Image.NEAREST), (0, i * (lh + gap)))
    return im


@lru_cache(None)
def bulbs_im(w, h, k=0, two=False):
    """Strings of big party bulbs swagged round the cone; the lit colour walks along the string on each beat."""
    im = Image.new("RGBA", (w, h), rgba((70, 8, 20) if not two else (8, 24, 80)))
    d = ImageDraw.Draw(im)
    cols = (RED, GREEN, GOLD, WHITE) if not two else (ICE, GOLD, RED, WHITE)
    gap = 12
    for i, y in enumerate(range(3, h + 4, gap)):
        pts = [(x, y + 3 * math.sin(2 * math.pi * (x / w * 2 + i * .25))) for x in range(w)]
        d.line(pts, fill=rgba((120, 150, 120)))
        for j in range(4):
            x = j * w / 4 + (i % 2) * w / 8
            yy = pts[int(x) % w][1]
            c = cols[(i + j) % 4]
            on = (i + j + k) % 3 != 0
            d.ellipse([x, yy + 1, x + 3, yy + 6], fill=rgba(c if on else dim(c, .35)))
    return im
