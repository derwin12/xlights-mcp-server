"""Shared timing, colours and pixel art for U2 'New Year's Day' (2026; the official video on Matrix Garage Left).

Idea: THE YEARS RUN HOME TO 2027. A year counter starts in 1983 (the year of the song) and runs through the verses to 2026;
it flips to 2027 on the first beat of the instrumental. Then midnight travels round the world, city by city (Sydney, Tokyo,
Cairo, Paris, London, New York), the last choruses are the party, and the first sunrise of 2027 ends it. From the video:
riders with a white flag, snow, the red sky. (Pictures Of You has the ball drop, the 10..1 and the champagne: not here.)
Colours: aurora teal and violet on snow, crimson for the red sky, gold for 2027, coral for the sunrise.
"""
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from adv_common import big, dim, paste, rgba, star_pts  # noqa: E402,F401
from matrix_scenes import text_image  # noqa: E402
from rawm_common import sky, steps, title, vtext  # noqa: E402,F401

TEAL, VIOLET, CRIM, GOLD, CORAL = (0, 200, 170), (128, 60, 235), (232, 18, 44), (255, 184, 30), (255, 104, 60)
WHITE, SNOW, FROST, NIGHT, FIR = (255, 255, 255), (206, 224, 255), (150, 205, 255), (10, 16, 66), (0, 110, 96)
SKIN, HAIR, STEEL, SLATE = (246, 200, 168), (120, 76, 46), (130, 146, 186), (66, 84, 156)
END, FADE = 252.0, 0.3                                        # the record fades from 247 s and is out at 252
# bar lines of the record (134 BPM, a bar is 1.8 s, the chords go round every 4 bars)
PARTS = [("intro", (0.0, 8.64)), ("riff", (8.64, 37.48)), ("v1", (37.48, 73.49)), ("ch1", (73.49, 95.13)), ("v2", (95.13, 116.75)),
         ("v3", (116.75, 138.41)), ("ch2", (138.41, 152.83)), ("midnight", (152.83, 156.43)), ("tour", (156.43, 178.05)),
         ("solo", (178.05, 215.92)), ("final", (215.92, 244.70)), ("dawn", (244.70, END))]
P = dict(PARTS)
FLIP = P["midnight"][0]
LOUD = ("ch1", "v3", "ch2", "midnight", "solo", "final")
HOOKS = [(73.49, 95.13), (138.41, 156.43), (178.05, 244.7)]
CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
COLS = {"intro": (FROST, TEAL), "riff": (TEAL, VIOLET), "v1": (FROST, VIOLET), "ch1": (VIOLET, GOLD), "v2": (CRIM, WHITE), "v3": (CRIM, GOLD),
        "ch2": (TEAL, GOLD), "midnight": (GOLD, WHITE), "tour": (VIOLET, TEAL), "solo": (CRIM, TEAL), "final": (GOLD, VIOLET), "dawn": (CORAL, GOLD)}
SKIES = {"intro": ((6, 12, 60), (10, 70, 100)), "riff": ((8, 14, 74), (12, 90, 110)), "v1": ((14, 26, 100), (70, 100, 190)),
         "ch1": ((40, 14, 100), (110, 40, 130)), "v2": ((150, 6, 24), (240, 70, 30)), "v3": ((100, 8, 40), (200, 60, 30)),
         "ch2": ((6, 50, 90), (20, 130, 120)), "midnight": ((60, 20, 90), (150, 80, 20)), "tour": ((10, 12, 70), (60, 30, 120)),
         "solo": ((16, 10, 80), (90, 24, 100)), "final": ((50, 14, 100), (150, 60, 40)), "dawn": ((70, 50, 150), (255, 130, 70))}
CITIES = [("SYDNEY", 156.43), ("TOKYO", 167.23), ("CAIRO", 178.05), ("PARIS", 188.87), ("LONDON", 197.90), ("NEW YORK", 206.91)]
YEARS = [(0, 1983), (37.48, 1983), (138.41, 2026), (FLIP, 2027), (1e9, 2027)]


def hot(nm):
    return nm in LOUD


def part_of(t):
    return next((nm for nm, (a, b) in PARTS if a <= t < b), "dawn")


def year_at(t):
    if t >= FLIP - .05:
        return 2027
    if t >= 138.3:
        return 2026
    if t < 37.4:
        return 1983
    return min(2026, 1983 + int(43 * (t - 37.48) / (138.41 - 37.48) + .02))


def year_spans(c, a, b):
    """[(t0, t1, year)]: the year is only changed on a beat."""
    out = []
    for t, u in steps(c, a, b, 1):
        y = year_at(t + .03)
        if out and out[-1][2] == y:
            out[-1][1] = u
        else:
            out.append([t, u, y])
    return out


def fades(nm, first, last):
    return dict(fade_in=1.2 if nm == "intro" and first else 0, fade_out=FADE if nm == "dawn" and last else 0)


def parts(s):
    for nm, (a, b) in PARTS:
        yield nm, max(a, .3), min(b, s.cues.duration), fades(nm, a <= .3, b >= END)


def backdrop(s, nm, a, b, k=.7, z=1, **kw):
    s.pic(sky(s, *SKIES[nm], k), a, b, s.W / 2, s.H / 2, z=z, **kw)


def every(c, a, b, n):
    st = steps(c, a, b, 1)[::n]
    return [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]


def beat(c, t):
    return min(c.beats, key=lambda v: abs(v - t))


def strikes(c):
    """[(city, arrives, midnight strikes, leaves)] for the tour round the world, on bar lines."""
    ends = [t for _, t in CITIES[1:]] + [P["final"][0]]
    out = []
    for (nm, a), b in zip(CITIES, ends):
        a, b = beat(c, a), beat(c, b)
        out.append((nm, a, min(c.bars_in(a + 2.5, b), key=lambda t: abs(t - (a + (b - a) * .42))), b))
    return out


def said(c, word, a=0.0, b=1e9):
    return [t for w, t, _ in c.words if w == word and a <= t < b]


def snowfall(s, a, b, n, z=30, seed=0, fall=3.2):
    flake = s.drawn("fl", 1, 1, lambda d, im: d.point((0, 0), fill=rgba(WHITE)))
    for j in range(n):
        t = a + (b - a - fall) * j / max(1, n)
        x = (j * 29 + seed * 7) % s.W
        if t + fall <= b:
            s.pic(flake, t, t + fall, x, -1, to=(x + (-3, 4, 0)[j % 3], s.H + 1), z=z)


# ------------------------------------------------------------------------------------------------ digits and fireworks
def drums(kind, a, b):
    """The record's own kick / snare hits (drum_hits.py on the separated drum track), seconds."""
    p = Path("F:/ShowFolderAI/SongWork/U2-New-Years-Day/drums.json")
    return [t for t in json.loads(p.read_text())[kind] if a - .05 <= t < b]


def picks(a=0.0, b=1e9, gap=0.0):
    """The guitar solo's picked notes (nyd_guitar.py): [(seconds, pitch place 0..1, strength 0..1)], at least `gap` apart."""
    out = []
    for t, u, v in json.loads(Path("F:/ShowFolderAI/SongWork/U2-New-Years-Day/guitar.json").read_text()):
        if a <= t < b and (not out or t - out[-1][0] >= gap):
            out.append((t, u, v))
    return out


# The opening builds (user 2026-12-30: "everything coming in at once .. a bit more staggered as the music builds"): who joins when.
# Rows not named are there from the start (the 1983 counter, the video, the singer's matrix).
ENTER = ((1.42, "Matrix Garage Right"), (3.22, "Matrix Seeds"), (5.03, "Window Frame-Upper-*,Group - Arches,TV-Right,Group - Pixel Tree"),
         (8.64, "Matrix-mini-*,Group - Floods,Matrix - Col*,Group - Pixie Poles"), (12.25, "Group - Candy Canes,Group - Pixie Spheres"),
         (15.85, "Group - House Outline,Eaves - Icicles,Wreath-*"), (19.45, "Group - PixStakes,Group - Yard Boarders"),
         (23.06, "Group - Spiral Trees,Spiral X *,ChromaFlake *,EFlake46"),
         (26.67, "FlatTree-*,Group - Flat Tree*,?? 360 Mini Tree*,Pole *,?? Star - *,Group - Pixel Tree Stars"),
         (30.27, "Group - Presents,Group - Triple Arches,SS Spinner *,Ornament *,Group - Column Matrices"))


def enters(row):
    """When a row or one of its models joins in."""
    import fnmatch
    alias = {"Arches-": "Group - Arches", "Pixie Pole": "Group - Pixie Poles", "Spiral Tree-": "Group - Spiral Trees", "PixStake-": "Group - PixStakes",
             "Cane-": "Group - Candy Canes", "PixTree-": "Group - Pixel Tree"}
    row = next((g for k, g in alias.items() if row.startswith(k)), row)
    return next((t for t, pats in ENTER if any(fnmatch.fnmatchcase(row, p) for p in pats.split(","))), 0.0)


@lru_cache(None)
def small_guitar_im(h, lean, col, lit):
    """A small electric guitar, tilted a little; the strings flash when lit."""
    from dream_common import guitar_im
    q = 6
    big_ = guitar_im(round(h * .4) * q, h * q, col, lit=2 if lit else -1)
    pad = Image.new("RGBA", (round(h * .8) * q, round(h * 1.06) * q), (0, 0, 0, 0))
    pad.alpha_composite(big_, ((pad.width - big_.width) // 2, (pad.height - big_.height) // 2))
    pad = pad.rotate(lean, Image.BICUBIC)
    sm = pad.convert("RGBa").resize((pad.width // q, pad.height // q), Image.BOX).convert("RGBA")
    sm.putalpha(sm.getchannel("A").point(lambda v: 255 if v >= 120 else 0))
    return rim(sm)


@lru_cache(None)
def player_im(h, k, coat, hat, gtr):
    """A guitarist in a winter coat; k 0/1 = strum up / down, the body rocks with it."""
    def draw(p):
        dx = -.5 if k else .5
        for x in (6.8, 10.8):
            p.line([(x, 15), (x + (1.2 if x > 8 else -1.2), 23)], SLATE, 2.6)
        p.poly([(5 + dx, 8), (12.4 + dx, 8), (13 + dx, 17), (4.4 + dx, 17)], coat)
        p.dot(8.7 + dx, 4.8, 2.9, SKIN, 3.1)
        p.poly([(5.3 + dx, 3.6), (12.1 + dx, 3.6), (10.7 + dx, .7), (6.7 + dx, .7)], hat)
        p.line([(5.3 + dx, 3.5), (12.1 + dx, 3.5)], WHITE, .9)
        for x in (7.4, 10):
            p.box(x - .45 + dx, 4.7, x + .45 + dx, 6, (60, 40, 60))
        p.line([(8, 13.6), (20.4, 8.6)], (206, 130, 70), 1.7)                               # neck
        p.box(19.6, 7, 21.8, 9.4, GOLD, .4)
        p.dot(6.2, 14.8, 3.5, gtr, 2.9)                                                    # body
        p.dot(9, 13.4, 2.4, gtr, 2.2)
        p.dot(6.8, 14.4, 1.2, WHITE, 1)
        p.line([(12 + dx, 9.4), (15.4, 11.2)], coat, 2.2)                                    # hand on the neck
        p.dot(15.4, 11, 1.1, SKIN)
        e = (6.8, 16.6) if k else (6.4, 12.4)                                               # strumming hand
        p.line([(5.4 + dx, 9.4), (2.6, 12.6), e], coat, 2.2)
        p.dot(e[0], e[1], 1.2, SKIN)
    return rim(big(round(h * .95), h, draw))


@lru_cache(None)
def drummer_im(w, h, kick, snare, hat, bob):
    """A drummer in a winter hat behind the kit, seen from the front; kick / snare / hat light up when they are hit."""
    def draw(p):
        y = bob * .8
        p.poly([(18, 13 + y), (30, 13 + y), (33, 27), (15, 27)], VIOLET)                              # coat
        p.dot(24, 8 + y, 4.2, SKIN, 4.4)
        p.poly([(19, 6 + y), (29, 6 + y), (27, 1 + y), (21, 1 + y)], CRIM)
        p.line([(19, 6 + y), (29, 6 + y)], WHITE, 1.4)
        for x in (22.2, 25.8):
            p.box(x - .5, 7.6 + y, x + .5, 9.4 + y, (60, 40, 60))
        lh = (13, 21) if snare else (12, 11)                                                          # the stick is down on the drum, or up
        rh = (37, 13) if hat else (36, 6)
        p.line([(18.5, 15 + y), lh], VIOLET, 3)
        p.line([(29.5, 15 + y), rh], VIOLET, 3)
        p.line([lh, (9, 23.4) if snare else (6, 5)], (255, 238, 190), 1.3)
        p.line([rh, (42, 14.4) if hat else (43, 1)], (255, 238, 190), 1.3)
        p.box(3, 24, 14, 30, WHITE if snare else TEAL, .6)                                             # snare
        p.line([(3, 24), (14, 24)], GOLD, 1.4)
        p.line([(42, 15), (42, 31)], SLATE, 1.2)                                                      # hi-hat
        p.line([(37, 15.4 if hat else 14.6), (47, 15.4 if hat else 14.6)], WHITE if hat else GOLD, 1.8)
        r = 9.4 if kick else 8.4                                                                      # bass drum
        p.dot(26, 23, r, GOLD, r)
        p.dot(26, 23, r - 1.8, WHITE if kick else CRIM, r - 1.8)
        if kick:
            p.dot(26, 23, 3.4, CORAL, 3.4)
    return big(w, h, draw, 32)


INK = (14, 8, 40)
# bold digits, two LEDs a stroke at 7 x 10: the 6-row font's thin 2 and slashed 0 did not read from the street
BOLD = {k: v.split() for k, v in {
    "0": ".#####. ####### ##...## ##...## ##...## ##...## ##...## ##...## ####### .#####.",
    "1": "..###.. .####.. .####.. ...##.. ...##.. ...##.. ...##.. ...##.. .###### .######",
    "2": ".#####. ####### ##...## .....## ....### ..####. .####.. ###.... ####### #######",
    "3": "######. ####### .....## .....## ..#####. ..##### .....## .....## ####### ######.",
    "4": "##...## ##...## ##...## ##...## ####### ####### .....## .....## .....## .....##",
    "5": "####### ####### ##..... ######. ####### .....## .....## ##...## ####### .#####.",
    "6": ".#####. ######. ##..... ######. ####### ##...## ##...## ##...## ####### .#####.",
    "7": "####### ####### .....## ....### ....##. ...###. ...##.. ..###.. ..##... ..##...",
    "8": ".#####. ####### ##...## ##...## .#####. .#####. ##...## ##...## ####### .#####.",
    "9": ".#####. ####### ##...## ##...## ####### .###### .....## .....## .###### .#####."}.items()}
BOLD["3"][4] = "..####."


def bold_digit(ch):
    im = Image.new("RGBA", (7, 10), (0, 0, 0, 0))
    for y, row in enumerate(BOLD[ch]):
        for x, on in enumerate(row):
            if on == "#":
                im.putpixel((x, y), rgba(WHITE))
    return im


def rim(im):
    """A dark line round the letters (one LED wider on every side), so they read over fireworks and sun rays."""
    a = im.getchannel("A")
    out = Image.new("RGBA", (im.width + 2, im.height + 2), (0, 0, 0, 0))
    dark = Image.new("RGBA", im.size, rgba(INK))
    for dx in range(3):
        for dy in range(3):
            out.paste(dark, (dx, dy), a)
    out.paste(im, (1, 1), a)
    return out


def glyph(ch, w, h, col, shade=None):
    """One character stretched to w x h LEDs, the lower half in the shade colour (two-tone, both bright)."""
    g = bold_digit(ch) if ch in BOLD and w >= 6 else text_image("O" if ch == "0" else ch, WHITE, None, (0, 0), 6, 1).convert("RGBA")
    if ch not in BOLD:
        g = g.crop(g.getchannel("A").getbbox())
    m = g.getchannel("A").resize((w, h), Image.NEAREST)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    top, low = Image.new("RGBA", (w, h), rgba(col)), Image.new("RGBA", (w, h), rgba(shade or col))
    top.paste(low.crop((0, 0, w, h - h // 2)), (0, h // 2))
    im.paste(top, (0, 0), m)
    return im


@lru_cache(None)
def word_im(word, w, h, gap, col, shade=None):
    im = Image.new("RGBA", (len(word) * (w + gap) - gap, h), (0, 0, 0, 0))
    for i, ch in enumerate(word):
        if ch != " ":
            im.paste(glyph(ch, w, h, col, shade), (i * (w + gap), 0))
    return rim(im)


@lru_cache(None)
def stack_im(word, w, h, gap, cols):
    im = Image.new("RGBA", (w, len(word) * (h + gap) - gap), (0, 0, 0, 0))
    for i, ch in enumerate(word):
        im.paste(glyph(ch, w, h, *cols[i % len(cols)]), (0, i * (h + gap)))
    return rim(im)


@lru_cache(None)
def reel_im(ch, w, h, col, lit=True, roll=None):
    """One wheel of the counter: a brass-edged drum with a digit; roll=(next digit, 0..1) shows it half turned."""
    im = Image.new("RGBA", (w, h), rgba(STEEL if lit else SLATE))
    d = ImageDraw.Draw(im)
    d.rectangle([1, 1, w - 2, h - 2], fill=rgba((22, 26, 84)))
    gw, gh = w - 3, h - 6
    face = Image.new("RGBA", (w - 2, h - 2), (0, 0, 0, 0))
    if roll:
        off = round(roll[1] * (h - 2))
        face.paste(glyph(ch, gw, gh, col, WHITE), (0, 2 - off))
        face.paste(glyph(roll[0], gw, gh, GOLD, WHITE), (0, 2 - off + h - 2))
    else:
        face.paste(glyph(ch, gw, gh, col, WHITE), (0, 2))
    im.paste(face, (1, 1), face)
    d.line([(0, 0), (w - 1, 0)], fill=rgba(GOLD))
    d.line([(0, h - 1), (w - 1, h - 1)], fill=rgba(GOLD))
    return im


@lru_cache(None)
def counter_im(year, w, h, col, roll=0.0):
    """The four wheels side by side in w x h; roll turns every wheel that changes to year + 1."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rw = (w - 3) // 4
    x0 = (w - (rw * 4 + 3)) // 2
    a, b = str(year), str(year + 1)
    for i in range(4):
        im.paste(reel_im(a[i], rw, h, col, True, (b[i], roll) if roll and a[i] != b[i] else None), (x0 + i * (rw + 1), 0))
    return im


@lru_cache(None)
def burst_im(sz, k, col, tip=WHITE, n=12):
    """A firework: k = 0..3, opening, full, falling sparks."""
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m, r = (sz - 1) / 2, sz / 2 - .5
    r0, r1 = ((0, .4), (.15, .75), (.45, 1), (.75, 1))[k]
    for i in range(n):
        a = 2 * math.pi * i / n
        far = 1 if i % 2 else .72
        drop = (0, 0, .04, .1)[k] * sz
        p = (m + math.cos(a) * r * r0 * far, m + math.sin(a) * r * r0 * far + drop)
        q = (m + math.cos(a) * r * r1 * far, m + math.sin(a) * r * r1 * far + drop)
        c = col if i % 2 else tip
        if k < 3:
            d.line([p, q], fill=rgba(c), width=2 if sz > 26 and k == 1 else 1)
        else:
            d.point(p, fill=rgba(c))
        d.rectangle([q[0] - .5, q[1] - .5, q[0] + .5, q[1] + .5], fill=rgba(tip if k < 3 else c))
    if k == 0:
        d.ellipse([m - 1.5, m - 1.5, m + 1.5, m + 1.5], fill=rgba(WHITE))
    return im


BOOMS = (GOLD, CRIM, TEAL, VIOLET, CORAL, WHITE)


def firework(s, t, x, y, sz, col, end, z=12, launch=None, life=1.1):
    """A rocket's trail (launch = the y it starts from), then the burst in four pictures."""
    if launch is not None:
        tr = s.drawn("trail", 2, 5, lambda d, im: (d.line([(0, 0), (0, 4)], fill=rgba(GOLD)), d.line([(1, 0), (1, 1)], fill=rgba(WHITE))))
        s.pic(tr, t - .45, t, x, launch, to=(x, y), z=z - 1)
    q = life / 4
    for k in range(4):
        a, b = t + k * q, min(end, t + (k + 1) * q)
        if b - a > .05:
            im = burst_im(sz, k, col, WHITE if col != WHITE else GOLD)
            paste(s, f"fw{sz}_{k}_{BOOMS.index(col)}", im, a, b, at=(round(x - sz / 2), round(y - sz / 2)), z=z)


def show_fireworks(s, a, b, *, every_n=2, sizes=(20, 26, 16), top=.15, low=.5, z=12, launch=True, seed=0, cols=BOOMS, xs=None):
    bs = s.cues.beats_in(a + (.45 if launch else 0), b - .5)[::every_n]
    for i, t in enumerate(bs):
        j = i + seed
        x = xs[j % len(xs)] if xs else (.2, .75, .45, .88, .3, .6, .1)[j % 7] * s.W
        y = (top + (low - top) * ((j * 5) % 7) / 6) * s.H
        firework(s, t, round(x), round(y), sizes[j % len(sizes)], cols[j % len(cols)], b, z, s.H if launch else None)


# ------------------------------------------------------------------------------------------------ the snow country
@lru_cache(None)
def aurora_im(w, h, k, wrap=False, cols=(TEAL, VIOLET), n=12):
    """Night sky with curtains of northern lights; k = 0..n-1 loops. wrap: both edges meet (a tree)."""
    im = Image.new("RGBA", (w, h), rgba(NIGHT))
    px = im.load()
    ph = 2 * math.pi * k / n
    per = 2 * math.pi / w if wrap else 2 * math.pi / 66
    for x in range(w):
        for band, (c, y0, amp, ln, f) in enumerate(((cols[0], .16, .09, .42, 2), (cols[1], .36, .10, .36, 3), (cols[0], .60, .07, .28, 2))):
            if band == 2 and not wrap:
                continue
            top = (y0 + amp * math.sin(per * x * f + ph * (1, -1, 1)[band] + band * 1.7)) * h
            bright = .55 + .45 * math.sin(per * x * (5 + band) - ph * 2 + band)
            L = ln * h * (.7 + .3 * bright)
            for y in range(max(0, int(top)), min(h, int(top + L))):
                v = (1 - (y - top) / L) ** 1.3 * (.35 + .65 * bright)
                b = px[x, y]
                px[x, y] = tuple(min(255, int(b[i] + c[i] * v)) for i in range(3)) + (255,)
    for i in range(w * h // 90):
        x, y = (i * 37 + 11) % w, (i * 23 + 5) % h
        if (i + k) % 5:
            px[x, y] = rgba(SNOW if i % 3 else WHITE)
    return im


@lru_cache(None)
def hills_im(w, h, col=SNOW, seed=0, wrap=False):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in range(w):
        u = 2 * math.pi * x / (w if wrap else 60)
        far = h * (.32 + .2 * math.sin(u * 2 + seed + 1))
        d.line([(x, far), (x, h)], fill=rgba(dim(col, .55)))
        y = h * (.55 + .22 * math.sin(u + seed))
        d.line([(x, y), (x, h)], fill=rgba(dim(col, .85)))
        d.point((x, y), fill=rgba(WHITE))
    return im


@lru_cache(None)
def fir_im(h, col=FIR, snow=True):
    def draw(p):
        p.box(8.4, 20, 10.6, 24, HAIR)
        for y0, y1, w in ((0, 8, 3.6), (4, 13, 5.4), (8, 18, 7), (13, 22, 8.4)):
            p.poly([(9.5, y0), (9.5 + w, y1), (9.5 - w, y1)], col)
            if snow:
                p.line([(9.5 - w * .9, y1 - .8), (9.5 + w * .2, y1 - 1.4)], SNOW, 1.3)
    return big(max(5, round(h * .8)), h, draw)


@lru_cache(None)
def horse_im(h, k, flag=True, coat=WHITE, shade=(170, 190, 235), rider=SLATE, cloth=WHITE):
    """A white horse at the gallop with a rider and the white flag, facing right; k = 0..3."""
    k %= 4
    lift = (0, .8, 1.4, .6)[k]

    def draw(p):
        y = -lift
        legs = (((9, 19), (5, 23.4)), ((12, 19), (10, 23.6)), ((21, 18), (25, 22)), ((23, 18), (28, 20.6))) if k == 0 else \
               (((9, 19), (10, 22), (7, 23.6)), ((12, 19), (14, 23.4)), ((21, 18), (20, 23.4)), ((23, 18), (25, 21), (23, 23))) if k == 1 else \
               (((9, 19), (13, 21), (12, 23.4)), ((12, 19), (16, 21.6), (15, 23.6)), ((21, 18), (17, 21), (18, 23)), ((23, 18), (20, 21.6), (22, 23))) if k == 2 else \
               (((9, 19), (7, 23.4)), ((12, 19), (9, 22), (8, 23.6)), ((21, 18), (24, 21), (22, 23.4)), ((23, 18), (27, 20), (26, 23)))
        for i, pts in enumerate(legs):
            p.line([(a, b + y) for a, b in pts], shade if i % 2 else coat, 1.9)
        p.poly([(8, 13 + y), (3, 12 + y + k % 2), (0, 15.6 + y + k % 2), (3, 17 + y), (7, 16 + y)], shade)      # tail
        p.dot(11.6, 15.6 + y, 4.6, coat, 4.2)
        p.dot(16, 15.4 + y, 6, coat, 3.6)
        p.dot(21, 15 + y, 4.2, coat, 4)
        p.poly([(20, 12 + y), (24, 16 + y), (30, 9 + y), (27, 6 + y)], coat)                                       # neck
        p.poly([(27, 5.4 + y), (31, 6 + y), (35, 10 + y), (33.6, 12 + y), (28, 10 + y)], coat)                     # head
        p.poly([(28, 6 + y), (28.6, 3 + y), (30, 6 + y)], coat)
        p.line([(27.4, 5.6 + y), (24, 8 + y), (21, 12 + y)], shade, 1.8)                                         # mane
        p.box(31, 7.6 + y, 32, 8.6 + y, SLATE)
        p.poly([(13, 12.6 + y), (19, 12.6 + y), (19, 5 + y), (14.4, 5 + y)], rider)                                # rider
        p.line([(17, 12 + y), (19.6, 14 + y), (18, 18 + y)], rider, 2.2)
        p.line([(18, 7 + y), (23, 9.6 + y)], rider, 1.8)
        p.dot(17, 3 + y, 2.2, SKIN)
        p.poly([(14.4, 2.6 + y), (19.4, 2 + y), (18, -.4 + y), (15.4, -.2 + y)], CRIM)
        if flag:
            p.line([(14, 12 + y), (9, -1 + y)], GOLD, 1)
            v = (0, 1, 0, -1)[k]
            p.poly([(9, -.6 + y), (4.6, .4 + v + y), (-1, -.4 - v + y), (.4, 6 - v + y), (5.8, 7 + v + y), (11.2, 6.4 + y)], cloth)
    return big(round(h * 1.5), h, lambda p: draw(_Shift(p, 1.0, 1.6, .955)))


class _Shift:
    """A Pen moved by (dx, dy) and scaled, so a drawing can use a little room outside its unit box."""
    def __init__(self, p, dx, dy, k):
        self.p, self.dx, self.dy, self.k = p, dx, dy, k

    def t(self, x, y):
        return x * self.k + self.dx, y * self.k + self.dy

    def dot(self, x, y, r, c, ry=None):
        self.p.dot(*self.t(x, y), r * self.k, c, (ry or r) * self.k)

    def box(self, x0, y0, x1, y1, c, *a):
        self.p.box(*self.t(x0, y0), *self.t(x1, y1), c, *a)

    def poly(self, pts, c):
        self.p.poly([self.t(*q) for q in pts], c)

    def line(self, pts, c, w=1):
        self.p.line([self.t(*q) for q in pts], c, w * self.k)


@lru_cache(None)
def village_im(w, h, k=0):
    """A sleeping village: steep snowy roofs, a church with a pointed spire, a few warm windows."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = w / 66
    for i, (x, ww, top, col) in enumerate(((1, 13, .52, SLATE), (13, 11, .6, (110, 60, 130)), (39, 13, .5, (40, 110, 130)), (52, 13, .58, SLATE))):
        x0, x1, y = round(x * u), round((x + ww) * u) - 1, round(h * top)
        d.rectangle([x0 + 1, y, x1 - 1, h - 1], fill=rgba(col))
        d.polygon([(x0 - 1, y), ((x0 + x1) / 2, y - h * .24), (x1 + 1, y)], fill=rgba(SNOW))
        for j, xx in enumerate((x0 + 3, x1 - 4)):
            d.rectangle([xx, y + 3, xx + 1, y + 5], fill=rgba(GOLD if (i + j + k) % 3 else (70, 70, 140)))
    c = round(31 * u)
    d.rectangle([c - 4, round(h * .42), c + 4, h - 1], fill=rgba((150, 156, 210)))
    d.polygon([(c - 5, round(h * .42)), (c, 0), (c + 5, round(h * .42))], fill=rgba(WHITE))
    d.ellipse([c - 2, round(h * .48), c + 2, round(h * .48) + 4], fill=rgba(GOLD))
    d.rectangle([c - 1, h - 6, c + 1, h - 1], fill=rgba(CRIM))
    d.rectangle([0, h - 2, w, h], fill=rgba(SNOW))
    return im


# ------------------------------------------------------------------------------------------------ the globe
LAND = [[(-168, 66), (-140, 70), (-95, 72), (-62, 58), (-54, 48), (-70, 42), (-81, 27), (-97, 26), (-104, 20), (-86, 12), (-106, 22), (-117, 33), (-125, 48), (-150, 60)],
        [(-80, 8), (-60, 10), (-36, -6), (-40, -22), (-58, -38), (-70, -54), (-74, -40), (-71, -18), (-81, -5)], [(-52, 60), (-22, 70), (-30, 82), (-60, 80)],
        [(-10, 37), (-9, 44), (0, 50), (8, 58), (20, 70), (60, 70), (110, 76), (178, 68), (160, 58), (140, 54), (128, 40), (120, 24), (106, 10), (98, 16), (88, 22), (78, 8),
         (70, 22), (56, 26), (44, 12), (36, 30), (28, 38), (14, 40)],
        [(-16, 14), (-8, 34), (10, 37), (32, 31), (50, 11), (40, -6), (34, -26), (20, -35), (12, -16), (8, 4), (-8, 5)],
        [(114, -22), (131, -12), (142, -11), (153, -27), (146, -39), (130, -32), (115, -34)], [(-9, 51), (-8, 59), (0, 58), (2, 51)], [(130, 32), (142, 45), (145, 43), (138, 34)]]


@lru_cache(None)
def _map():
    m = Image.new("L", (360, 180), 0)
    d = ImageDraw.Draw(m)
    for poly in LAND:
        d.polygon([(x + 180, 90 - y) for x, y in poly], fill=255)
    return m


@lru_cache(None)
def globe_im(sz, lon, white=False, night=None):
    """The Earth turned to longitude lon; white = under snow; night = -1..1, where midnight stands across the disc (gold line)."""
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    px, m, r, mp = im.load(), (sz - 1) / 2, sz / 2 - .3, _map().load()
    for y in range(sz):
        for x in range(sz):
            u, v = (x - m) / r, (m - y) / r
            if u * u + v * v > 1:
                continue
            la = math.asin(v)
            lo = math.asin(max(-1, min(1, u / max(.05, math.cos(la)))))
            land = mp[int(math.degrees(lo) + lon + 180) % 360, min(179, int(90 - math.degrees(la)))] > 0
            c = (WHITE if white else (60, 200, 90)) if land else ((90, 140, 230) if white else (16, 70, 200))
            if abs(math.degrees(la)) > 72:
                c = WHITE
            if night is not None:
                if abs(u - night * math.cos(la)) < 1.3 / r:
                    c = GOLD
                elif u < night * math.cos(la):
                    c = dim(c, .3)
            if u * u + v * v > .86:
                c = tuple(int(a * .6 + b * .4) for a, b in zip(c, FROST))
            px[x, y] = rgba(c)
    return im


# ------------------------------------------------------------------------------------------------ people
@lru_cache(None)
def pal_im(h, pose, coat, hat, k=0, legs=SLATE):
    """A person in a winter coat, scarf and bobble hat. pose: up / wave / link (arms out to the neighbours) / spark."""
    v = k % 2

    def draw(p):
        for x in (6.6, 9.8):
            p.line([(x, 15), (x + (.4 if v else -.4), 22.6)], legs, 2.4)
        p.poly([(5, 8), (11.4, 8), (12.6, 17.4), (3.8, 17.4)], coat)
        ends = {"up": ((2.4, 1.4 + v), (14, 2.4 - v)), "wave": ((2.6, 14), (13.6, 2 + v)), "link": ((-1, 11.4), (17.4, 11.4)), "spark": ((3, 14), (14.6, 5 - v))}[pose]
        for sg, e in zip((-1, 1), ends):
            p.line([(8.2 + sg * 2.6, 9.2), e], coat, 2.3)
            if pose != "link":
                p.dot(e[0], e[1], 1.2, SKIN)
        p.dot(8.2, 4.8, 2.9, SKIN, 3.1)
        p.box(5.4, 7, 11, 8.8, GOLD if hat != GOLD else CRIM, .6)
        p.poly([(4.8, 3.4), (11.6, 3.4), (10.2, .5), (6.2, .5)], hat)
        p.dot(8.2, .3, 1, WHITE)
        p.line([(4.8, 3.3), (11.6, 3.3)], WHITE, .9)
        for x in (6.9, 9.5):
            p.box(x - .45, 4.5, x + .45, 5.9, (60, 40, 60))
    return big(round(h * .69), h, draw)


@lru_cache(None)
def crowd_im(w, h, k, cols, torch=False):
    """Heads and raised arms of a crowd, two rows; cols are the coats in turn."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for row, (y, step, r) in enumerate(((h * .42, 9, 2), (h * .66, 10, 2.5))):
        for i, x in enumerate(range(-2 + row * 5, w + 6, step)):
            c = cols[(i + row) % len(cols)]
            b = (i + k + row) % 2
            yy = y - b
            d.rectangle([x - 3, yy + r, x + 3, h], fill=rgba(c))
            for sg in (-1, 1):
                if (i + row + (sg > 0)) % 3:
                    d.line([(x + sg * 3, yy + r + 2), (x + sg * 4, yy - 4 - b)], fill=rgba(c), width=2)
                    if torch and sg > 0:
                        d.rectangle([x + 3, yy - 7 - b, x + 4, yy - 5 - b], fill=rgba(GOLD if b else CORAL))
                        d.point((x + 4 - b, yy - 8 - b), fill=rgba(WHITE))
            d.ellipse([x - r, yy - r, x + r, yy + r], fill=rgba(SKIN))
            d.rectangle([x - r, yy - r - 1, x + r, yy - 1], fill=rgba((CRIM, TEAL, GOLD, VIOLET, WHITE)[(i * 2 + row) % 5]))
    return im


@lru_cache(None)
def spark_im(sz, k):
    """A sparkler's star."""
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = (sz - 1) / 2
    for i in range(8):
        a = math.pi * i / 4 + (k % 2) * math.pi / 8
        r = m * (1 if (i + k) % 2 else .6)
        d.line([(m, m), (m + math.cos(a) * r, m + math.sin(a) * r)], fill=rgba(GOLD if i % 2 else WHITE))
    d.rectangle([m - .5, m - .5, m + .5, m + .5], fill=rgba(WHITE))
    return im


@lru_cache(None)
def heart_pts(n, cx, cy, r):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n + math.pi
        out.append((cx + r * math.sin(t) ** 3, cy - r / 16 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
    return out


@lru_cache(None)
def heart_line_im(w, h, r, part, col=GOLD):
    """A heart written in the air with two sparklers, part 0..1 of it drawn."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = heart_pts(80, w / 2, h / 2 - 1, r)
    n = round(40 * part)
    for i in range(n):
        for p in (pts[i], pts[-1 - i]):
            d.rectangle([p[0] - .5, p[1] - .5, p[0] + .5, p[1] + .5], fill=rgba(WHITE if i % 4 == 0 else col))
    return im


@lru_cache(None)
def paper_im(w, h):
    """A newspaper front page: a thick headline (the word goes over it), a photo, columns of print."""
    im = Image.new("RGBA", (w, h), rgba((236, 230, 214)))
    d = ImageDraw.Draw(im)
    ink = (90, 96, 140)
    d.rectangle([0, 0, w - 1, h - 1], outline=rgba((190, 180, 160)))
    d.rectangle([3, 2, w - 4, 3], fill=rgba(CRIM))
    y = round(h * .5)
    d.rectangle([3, y, w // 2 - 2, h - 4], fill=rgba((60, 90, 180)))
    d.ellipse([6, y + 3, 14, y + 11], fill=rgba(GOLD))
    d.rectangle([3, h - 7, w // 2 - 2, h - 4], fill=rgba(WHITE))
    for yy in range(y, h - 3, 3):
        d.line([(w // 2 + 1, yy), (w - 4 - (yy * 3) % 5, yy)], fill=rgba(ink))
    return im


@lru_cache(None)
def wall_im(w, h, hole):
    """A brick wall of ice; hole = 0..1, light breaking through the middle."""
    im = Image.new("RGBA", (w, h), rgba((60, 100, 190)))
    d = ImageDraw.Draw(im)
    for r, y in enumerate(range(0, h, 6)):
        for x in range(-6 + (r % 2) * 6, w, 12):
            d.rectangle([x, y, x + 10, y + 4], fill=rgba((120, 180, 245) if (x // 12 + r) % 3 else (160, 210, 255)))
    if hole:
        m, c = w / 2, h / 2
        for R, col in ((1.0, WHITE), (.84, GOLD), (.55, (255, 226, 120))):
            pts = []
            for i in range(18):
                a = 2 * math.pi * i / 18
                q = (1 if i % 2 else .62) * R * hole
                pts.append((m + math.cos(a) * w * .56 * q, c + math.sin(a) * h * .6 * q))
            d.polygon(pts, fill=rgba(col))
    return im


# ------------------------------------------------------------------------------------------------ the cities
@lru_cache(None)
def city_im(name, w, h, k=0):
    """One landmark that says which city it is, drawn for 66 x 30 and lit from inside; k makes windows and lamps wink."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u, v = w / 66, h / 30
    X, Y = (lambda x: x * u), (lambda y: y * v)

    def poly(pts, c):
        d.polygon([(X(x), Y(y)) for x, y in pts], fill=rgba(c))

    def box(x0, y0, x1, y1, c):
        d.rectangle([X(x0), Y(y0), X(x1), Y(y1)], fill=rgba(c))

    def line(pts, c, wd=1):
        d.line([(X(x), Y(y)) for x, y in pts], fill=rgba(c), width=wd)

    def block(x0, x1, top, c):
        box(x0, top, x1, 30, c)
        for yy in range(int(top) + 2, 28, 3):
            for xx in range(int(x0) + 1, int(x1), 2):
                if (xx * 7 + yy * 5 + k * 3) % 5 < 2:
                    d.point((X(xx), Y(yy)), fill=rgba(GOLD))

    if name == "SYDNEY":
        pts = [(x, 21 - 15 * math.sin(math.pi * (x + 2) / 40)) for x in range(-2, 39, 2)]          # the harbour bridge
        line(pts, STEEL, 2)
        for i, (x, y) in enumerate(pts):
            line([(x, y), (x, 21)], dim(STEEL, .7))
            if (i + k) % 2:
                d.point((X(x), Y(y) - 1), fill=rgba(GOLD))
        box(0, 20.6, 40, 22, STEEL)
        for x0, top, wd in ((36, 14, 10), (42, 8, 13), (50, 11, 12), (57, 15, 9)):                  # the opera house sails
            poly([(x0, 25), (x0 + wd * .95, top), (x0 + wd, 25)], WHITE)
            poly([(x0 + wd * .62, 25), (x0 + wd * .95, top), (x0 + wd, 25)], SNOW)
            line([(x0, 25), (x0 + wd * .95, top)], (TEAL, CORAL, VIOLET)[(int(x0) + k) % 3])
        box(33, 25, 66, 27, (190, 120, 90))
        box(0, 27, 66, 30, (20, 70, 190))
        for i in range(8):
            line([((i * 9 + k * 4) % 66, 28.4), ((i * 9 + k * 4) % 66 + 4, 28.4)], (GOLD, TEAL, WHITE)[i % 3])
    elif name == "TOKYO":
        poly([(16, 30), (43, 6), (70, 30)], (90, 110, 200))                                       # Mount Fuji
        poly([(35, 13), (43, 6), (51, 13), (48, 16), (45, 13.4), (42, 17), (38.6, 13.6)], WHITE)
        for i, (hw, y) in enumerate(((5, 5), (6.6, 10), (8.2, 15.4), (9.8, 21))):                   # the pagoda
            box(14 - hw * .5, y, 14 + hw * .5, y + 5.6, (255, 190, 90) if (i + k) % 2 else (220, 130, 60))
            poly([(14 - hw - 1.6, y + 1), (14 - hw + 1, y - 1.4), (14, y - 2.8), (14 + hw - 1, y - 1.4), (14 + hw + 1.6, y + 1)], CRIM)
        line([(14, -1), (14, 3)], GOLD)
        for i, x in enumerate((30, 40, 50, 60)):                                                   # paper lanterns
            d.ellipse([X(x) - 2, Y(23), X(x) + 2, Y(27.4)], fill=rgba((CRIM, WHITE)[(i + k) % 2]))
        box(0, 28.4, 66, 30, (60, 60, 140))
    elif name == "CAIRO":
        for a, b, top, c in ((30, 66, 8, (226, 160, 60)), (2, 34, 5, GOLD), (52, 74, 17, (226, 160, 60))):
            m = (a + b) / 2
            poly([(a, 27), (m, top), (b, 27)], c)
            poly([(m, top), (b, 27), (m + (b - a) * .16, 27)], dim(c, .62))
            for r in range(1, 5):
                yy = top + (27 - top) * r / 5
                line([(m - (m - a) * r / 5, yy), (m, yy)], dim(c, .8))
        box(0, 26.4, 66, 30, (200, 130, 50))
        for i, x in enumerate((22, 34, 46)):                                                       # camels walk by
            g = (i + k) % 2
            d.ellipse([X(x), Y(21), X(x) + 6, Y(25)], fill=rgba(CRIM if i % 2 else VIOLET))
            line([(x + 6, 23), (x + 8, 19), (x + 10, 19.4)], (255, 226, 160), 2)
            line([(x + 1 + g, 25), (x + 1, 28)], (255, 226, 160))
            line([(x + 5 - g, 25), (x + 5, 28)], (255, 226, 160))
    elif name == "PARIS":
        for x0, x1, t in ((0, 9, 20), (9, 17, 18), (49, 57, 19), (57, 66, 21)):
            block(x0, x1, t, SLATE)
            poly([(x0, t), (x0 + 2, t - 3), (x1 - 2, t - 3), (x1, t)], (110, 130, 200))
        c1, c2 = (GOLD, CORAL) if k % 2 else ((255, 220, 120), GOLD)
        poly([(33, -1), (34.6, 12), (37.6, 20), (44, 30), (38, 30), (33, 23.6), (28, 30), (22, 30), (28.4, 20), (31.4, 12)], c1)
        box(28.6, 19, 37.4, 20.4, c2)
        box(30.8, 11.4, 35.2, 12.6, c2)
        for i in range(9):
            x, y = ((33, 5), (32.4, 9), (34, 15), (31, 17), (36, 18), (28, 25), (38, 25), (25, 28), (41, 28))[i]
            if (i + k) % 2:
                d.point((X(x), Y(y)), fill=rgba(WHITE))
    elif name == "LONDON":
        block(0, 14, 20, (110, 90, 120))
        c = (214, 160, 84)
        box(15, 9, 23, 30, c)                                                                       # the clock tower
        poly([(14.4, 9), (19, -1), (23.6, 9)], TEAL)
        for x in (15, 17.6, 20.4, 23):
            line([(x, 17), (x, 30)], dim(c, .7))
        d.ellipse([X(19) - 3.4, Y(12.6) - 3.4, X(19) + 3.4, Y(12.6) + 3.4], fill=rgba(WHITE))
        line([(19, 12.6), (19, 10.2)], CRIM)
        line([(19, 12.6), (19.6, 10.8)], CRIM)
        cx, cy, r = X(47), Y(15), 13.4 * min(u, v)                                                 # the big wheel
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba(VIOLET), width=2)
        for i in range(12):
            a = 2 * math.pi * (i + (k % 4) / 4) / 12
            if i % 2 == 0:
                d.line([(cx, cy), (cx + math.cos(a) * r, cy + math.sin(a) * r)], fill=rgba(STEEL))
            d.rectangle([cx + math.cos(a) * r - 1, cy + math.sin(a) * r - 1, cx + math.cos(a) * r + 1, cy + math.sin(a) * r + 1], fill=rgba((CRIM, WHITE, TEAL)[i % 3]))
        line([(47, 15), (41, 30)], STEEL, 2)
        line([(47, 15), (53, 30)], STEEL, 2)
        box(25, 24, 35, 28.4, CRIM)                                                                # a red bus
        for x in (26.4, 29, 31.6):
            box(x, 24.8, x + 1.4, 25.6, WHITE)
        box(0, 28.6, 66, 30, (40, 80, 170))
    else:                                                                                          # NEW YORK
        for i, (x0, x1, t) in enumerate(((22, 29, 14), (29, 35, 18), (47, 54, 13), (54, 60, 9), (60, 66, 16))):
            block(x0, x1, t, SLATE if i % 2 else (90, 70, 170))
        block(36, 46, 12, (120, 130, 200))
        block(38, 44, 6, (150, 160, 225))
        box(40, 2, 42, 6, (CRIM, TEAL, GOLD)[k % 3])
        line([(41, -2), (41, 2)], WHITE)
        g = (70, 210, 160)                                                                         # the statue with her torch
        box(5, 24, 15, 30, (190, 150, 110))
        poly([(6.6, 24), (8, 11), (12, 11), (13.6, 24)], g)
        d.ellipse([X(10) - 2, Y(8.6) - 2, X(10) + 2, Y(8.6) + 2.4], fill=rgba(g))
        for a in (-1, 0, 1):
            line([(10 + a * 1.4, 7), (10 + a * 3, 4.4)], g)
        line([(12, 12), (15.4, 4)], g, 2)
        box(14.6, .6 + k % 2 * .6, 17, 3.6, GOLD if k % 2 else CORAL)
        line([(8, 14), (6, 18)], g, 2)
    return im


# ------------------------------------------------------------------------------------------------ dawn, lanterns, tree, bell
@lru_cache(None)
def sun_im(w, h, r, k, wrap=False):
    """Half a sun on the horizon (the picture's lower edge) with rays that turn a little."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = w / 2 - .5
    n = 18
    for i in range(n):
        a0 = math.pi * (i + (k % 4) / 4 * 2) / n
        if i % 2 == 0:
            R = w + h
            d.polygon([(m, h), (m - math.cos(a0) * R, h - math.sin(a0) * R), (m - math.cos(a0 + math.pi / n) * R, h - math.sin(a0 + math.pi / n) * R)],
                      fill=rgba((255, 150, 60) if i % 4 else (255, 90, 90)))
    d.ellipse([m - r - 2, h - r - 2, m + r + 2, h + r + 2], fill=rgba(CORAL))
    d.ellipse([m - r, h - r, m + r, h + r], fill=rgba(GOLD))
    d.ellipse([m - r * .6, h - r * .6, m + r * .6, h + r * .6], fill=rgba((255, 240, 170)))
    return im


@lru_cache(None)
def lantern_im(h, col=CORAL, k=0):
    def draw(p):
        p.poly([(4, 3), (14, 3), (16.6, 10), (13, 20), (5, 20), (1.4, 10)], col)
        p.poly([(6, 9), (12, 9), (11.6, 20), (6.4, 20)], (255, 238, 150) if col == GOLD else GOLD)
        p.box(5, 20, 13, 21.6, CRIM)
        p.dot(9, 19, 2.2 if k % 2 else 1.6, WHITE)
    return big(round(h * .75), h, draw)


@lru_cache(None)
def bloom_im(w, h, lit, k=0, gold=True):
    """A bare winter tree; its buds light up one after another (lit 0..1): the year begins again."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    tips = []

    def branch(x, y, a, ln, depth):
        x1, y1 = x + math.cos(a) * ln, y - math.sin(a) * ln
        d.line([(x, y), (x1, y1)], fill=rgba((150, 110, 190) if depth > 2 else (176, 150, 226)), width=3 if depth == 5 else 2 if depth > 2 else 1)
        if depth == 0:
            return
        if depth < 4:
            tips.append((x1, y1))
        for sg, turn in ((-1, .5), (1, .42)):
            branch(x1, y1, a + sg * turn * (1.15 if depth > 3 else .95), ln * .77, depth - 1)
    branch(w / 2 - .5, h - 2, math.pi / 2, h * .25, 5)
    order = sorted(range(len(tips)), key=lambda i: (i * 17) % len(tips))
    cols = (GOLD, CORAL, WHITE, (255, 120, 170)) if gold else (WHITE, FROST)
    for j, i in enumerate(order[:round(len(tips) * lit)]):
        x, y = tips[i]
        r = 1 if (j + k) % 3 else .5
        d.rectangle([x - r, y - r, x + r, y + r], fill=rgba(cols[(j + (k if j % 2 else 0)) % len(cols)]))
    d.ellipse([-4, h - 4, w + 3, h + 6], fill=rgba(SNOW))
    return im


@lru_cache(None)
def bell_im(w, h, lean, col=GOLD):
    def draw(p):
        m = 24 * w / h / 2
        a = lean * .17
        R = lambda x, y: (m + x * math.cos(a) - y * math.sin(a), 3 + x * math.sin(a) + y * math.cos(a))  # noqa: E731
        p.box(0, 0, 2 * m, 1.8, (190, 110, 60))
        p.dot(m, 2.6, 1.3, STEEL)
        c = R(-lean * 1.2, 15.4)
        p.dot(c[0], c[1], 1.6, CRIM)
        p.poly([R(-1.6, 1.4), R(1.6, 1.4), R(3, 4.4), R(3.4, 10), R(5, 13.6), R(-5, 13.6), R(-3.4, 10), R(-3, 4.4)], col)
        p.line([R(-5, 13.6), R(5, 13.6)], (255, 234, 150), 1.5)
        p.line([R(-1.8, 4), R(-2.4, 10.6)], (255, 244, 200), 1.2)
        p.line([R(-3.2, 9), R(3.2, 9)], CORAL, .9)
    return big(w, h, draw)


@lru_cache(None)
def flag_im(w, h, k, col=WHITE, shade=SNOW):
    """The white flag on its pole, blown to the right; k = 0..3."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(1, 1), (1, h - 1)], fill=rgba((200, 140, 70)), width=2)
    d.rectangle([0, 0, 2, 0], fill=rgba(GOLD))
    fh = min(round(h * .45), w)
    for x in range(3, w):
        u = (x - 3) / max(1, w - 4)
        y = 3 + 2.0 * u * math.sin(2 * math.pi * (u * 1.1 - k / 4)) + 1
        sl = math.cos(2 * math.pi * (u * 1.1 - k / 4))
        d.line([(x, y), (x, y + fh)], fill=rgba(col if sl > -.2 else shade))
    return im
