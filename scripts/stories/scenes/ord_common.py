"""Shared timing, colours and pixel art for Alex Warren 'Ordinary' (2026, official video on the left garage door).

Idea: AN ORDINARY DAY TURNS INTO STAINED GLASS. A faded little town is painted back into colour, then every chorus the
couple stand under a glowing cathedral window while angels in the clouds look on; vine, candles, the sculptor's block and
gold dust come from single hook words. At the end the two of them float up into the sunset, as in the music video.
Colours: the song's own stained-glass sunset (story.json) - honey gold, dusk rose, teal, periwinkle, cream, wine.
Tempo: 112 BPM with a rolling triplet feel (a bar = 2.14 s).
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rawm_common import cloud, heart, outline, sky, steps, times, title, vtext  # noqa: E402,F401

GOLD, ROSE, TEAL, CREAM = (255, 176, 32), (255, 94, 108), (47, 184, 176), (255, 240, 200)
WINE, PERI, SEA, WHITE = (140, 28, 74), (124, 140, 255), (31, 95, 140), (255, 255, 255)
LEAD, SKIN, HAIR_M, HAIR_F = (52, 46, 74), (250, 208, 178), (134, 92, 56), (110, 58, 40)
LEAF, LEAF_D, GRAPE = (96, 190, 110), (50, 130, 84), (168, 96, 230)
STORY = "F:/ShowFolderAI/Alex-Warren-Ordinary.story.json"
GLASS = (GOLD, ROSE, TEAL, PERI, CREAM, WINE)

BEAT, END, FADE = 60 / 112.0, 183.6, 1.0      # FADE = the end fade: short, so the last scene is seen
PARTS = [("intro", (0.0, 8.1)), ("verse1", (8.1, 26.31)), ("pre1", (26.31, 34.88)), ("ch1a", (34.88, 52.01)),
         ("ch1b", (52.01, 69.17)), ("verse2", (69.17, 94.88)), ("ch2a", (94.88, 112.04)), ("ch2b", (112.04, 129.17)),
         ("bridge", (129.17, 145.25)), ("hush", (145.25, 165.6)), ("final", (165.6, 180.58)), ("outro", (180.58, END))]
P = dict(PARTS)
LOUD = ("ch1a", "ch1b", "ch2a", "ch2b", "bridge", "final")
HOOKS = [(34.88, 69.17), (94.88, 129.17), (129.17, 145.25), (165.6, 180.58)]
CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
COLS = {"intro": (TEAL, CREAM), "verse1": (TEAL, SEA), "pre1": (PERI, ROSE), "ch1a": (GOLD, ROSE), "ch1b": (ROSE, PERI),
        "verse2": (SEA, GOLD), "ch2a": (PERI, GOLD), "ch2b": (TEAL, ROSE), "bridge": (CREAM, PERI),
        "hush": (WINE, GOLD), "final": (GOLD, ROSE), "outro": (GOLD, CREAM)}
SKIES = {"intro": ((16, 40, 58), (34, 74, 84)), "verse1": ((16, 40, 58), (50, 96, 100)), "pre1": ((50, 44, 120), (190, 80, 110)),
         "ch1a": ((60, 40, 130), (220, 100, 90)), "ch1b": ((90, 40, 110), (240, 130, 80)), "verse2": ((20, 56, 90), (70, 120, 130)),
         "ch2a": ((40, 50, 140), (200, 90, 130)), "ch2b": ((24, 90, 110), (230, 120, 100)), "bridge": ((70, 90, 190), (240, 200, 150)),
         "hush": ((30, 12, 44), (110, 30, 60)), "final": ((70, 60, 150), (255, 150, 60)), "outro": ((60, 40, 110), (240, 130, 60))}


# The intro is a harp (user 2026-12-23): a rolling triplet, one note every third of a beat, G B E eight times, then F# A D
# six times. Six pitches: a string each on the drawn harps and a Pixie Pole each (lowest = pole 1), in the same colours.
NOTE0, NOTE_GAP = .57, BEAT / 3
RIFF = [("G4", "B4", "E5")[k % 3] for k in range(24)] + [("F#4", "A4", "D5")[k % 3] for k in range(18)]
PITCHES = ("F#4", "G4", "A4", "B4", "D5", "E5")
NOTE_COL = (GOLD, TEAL, ROSE, PERI, CREAM, (120, 220, 255))


def rgba(c):
    return tuple(int(v) for v in c) + (255,)


def dim(c, k):
    return tuple(int(v * k) for v in c)


def hot(nm):
    return nm in LOUD


def part_of(t):
    return next((n for n, (a, b) in PARTS if a <= t < b), PARTS[-1][0])


def put(s, name, draw, t0, t1, *, W=None, H=None, at=None, to=None, z=10, **kw):
    """Draw on a canvas and place it so its pixels land where they were drawn (drawn() crops to what is lit).
    at = the canvas' top-left corner on the matrix; to = its corner at the end (a slide)."""
    W, H = W or s.W, H or s.H
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw(ImageDraw.Draw(im), im)
    return paste(s, name, im, t0, t1, at=at, to=to, z=z, **kw)


def paste(s, name, im, t0, t1, *, at=None, to=None, z=10, **kw):
    bb = im.getchannel("A").getbbox()
    if not bb or t1 <= t0:
        return None
    key = s._key(f"ord_{name}")
    if key not in s.images:
        s.image(f"ord_{name}", im)
    x0, y0 = at or (0, 0)
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    s.pic(key, t0, t1, x0 + cx, y0 + cy, to=(to[0] + cx, to[1] + cy) if to else None, z=z, **kw)
    return key


def backdrop(s, nm, a, b, k=0.7, z=1, **kw):
    s.pic(sky(s, *SKIES[nm], k), a, b, s.W / 2, s.H / 2, z=z, **kw)


# ----------------------------------------------------------------------------- stained glass
def _lancet_mask(w, h):
    """A pointed gothic arch filling w x h."""
    yy, xx = np.mgrid[0:h, 0:w]
    r = w
    top = min(h - 1, w * 0.87)
    below = yy >= top
    c1 = (xx - (w - 0.5)) ** 2 + (yy - top) ** 2 <= (r - 0.2) ** 2
    c2 = (xx + 0.5) ** 2 + (yy - top) ** 2 <= (r - 0.2) ** 2
    return below | (c1 & c2)


def _panes(w, h, cell, seed):
    """Pane number per pixel (jittered cells) and the lead lines between panes."""
    rnd = random.Random(seed)
    pts = [(x + rnd.uniform(-.3, .3) * cell, y + rnd.uniform(-.3, .3) * cell)
           for y in np.arange(cell / 2, h + cell, cell) for x in np.arange(cell / 2, w + cell, cell)]
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.stack([(xx - px) ** 2 + (yy - py) ** 2 for px, py in pts])
    n = dist.argmin(0)
    lead = np.zeros((h, w), bool)
    lead[:, 1:] |= n[:, 1:] != n[:, :-1]
    lead[1:, :] |= n[1:, :] != n[:-1, :]
    return n, lead, pts


def glass_im(w, h, lit=1.0, k=0, cell=5, seed=3, arch=True, cols=GLASS, base=0.22):
    """A stained-glass window: panes light from the bottom up (lit 0..1); k moves a glow from pane to pane."""
    n, lead, pts = _panes(w, h, cell, seed)
    a = np.zeros((h, w, 4), "uint8")
    order = sorted((int(i) for i in np.unique(n)), key=lambda i: -pts[i][1] + (i * 7 % 5) * 0.6)
    on = set(order[: round(lit * len(order))])
    for i in range(len(pts)):
        c = cols[(i * 5 + i // 3) % len(cols)]
        f = (1.0 if (i + k) % 3 == 0 else 0.72) if i in on else base
        a[n == i] = rgba(dim(c, f))
    a[lead] = rgba(LEAD)
    m = _lancet_mask(w, h) if arch else np.ones((h, w), bool)
    a[~m] = 0
    pm = np.pad(m, 1)
    edge = m & ~(pm[:-2, 1:-1] & pm[2:, 1:-1] & pm[1:-1, :-2] & pm[1:-1, 2:])
    if arch:                                                 # no frame on a full canvas: it would be a seam round a tree
        a[edge] = rgba(dim(CREAM, 0.75))
    return Image.fromarray(a, "RGBA")


def rose_im(sz, k=0, lit=1.0, cols=GLASS):
    """A round rose window: petals round a centre; k turns the colours one petal on."""
    yy, xx = np.mgrid[0:sz, 0:sz]
    c = (sz - 1) / 2
    dx, dy = xx - c, yy - c
    r = np.hypot(dx, dy) / (sz / 2)
    n = 8 if sz < 20 else 12
    th = (np.degrees(np.arctan2(dy, dx)) + 360 + 180 / n) % 360
    seg = (th / (360 / n)).astype(int)
    a = np.zeros((sz, sz, 4), "uint8")
    for ring, (r0, r1) in enumerate(((0.0, 0.24), (0.24, 0.62), (0.62, 0.94))):
        for j in range(n):
            m = (r >= r0) & (r < r1) & (seg == j)
            col = CREAM if ring == 0 else cols[(j * (1 if ring == 1 else 2) + k + ring) % len(cols)]
            f = (1.0 if (j + k) % 2 == 0 else 0.7) if j < lit * n else 0.2
            a[m] = rgba(dim(col, f))
    gap = (th % (360 / n)) * np.pi / 180 * r * sz / 2
    a[(gap < 0.9) & (r > 0.3) & (r < 0.92)] = rgba(LEAD)
    a[(abs(r - 0.62) < 0.9 / sz)] = rgba(LEAD)
    a[(r >= 0.9) & (r <= 1.02)] = rgba(dim(CREAM, 0.8))
    return Image.fromarray(a, "RGBA")


# ----------------------------------------------------------------------------- people and angels
def _him(d, x, y, h, back=False):
    """Him: curly brown hair, the cream jacket, blue jeans. (x, y) = feet centre."""
    u = h / 20
    d.rectangle([x - 2 * u, y - 8 * u, x - 0.4 * u, y - u], fill=rgba((70, 110, 170)))
    d.rectangle([x + 0.4 * u, y - 8 * u, x + 2 * u, y - u], fill=rgba((70, 110, 170)))
    d.rectangle([x - 2 * u, y - u, x + 2.4 * u, y], fill=rgba((150, 110, 80)))
    d.rounded_rectangle([x - 2.8 * u, y - 15 * u, x + 2.8 * u, y - 7.4 * u], radius=u, fill=rgba(CREAM))
    d.ellipse([x - 2 * u, y - 19.4 * u, x + 2 * u, y - 14.6 * u], fill=rgba(SKIN))
    d.pieslice([x - 2.4 * u, y - 20.4 * u, x + 2.4 * u, y - 15.6 * u], 170, 370, fill=rgba(HAIR_M))
    if not back:
        d.rectangle([x - 1.4 * u, y - 15.8 * u, x + 1.4 * u, y - 14.9 * u], fill=rgba((150, 96, 62)))


def _her(d, x, y, h):
    """Her: long dark-red hair, a white dress."""
    u = h / 20
    d.rectangle([x - 1.2 * u, y - 4 * u, x - 0.3 * u, y], fill=rgba(SKIN))
    d.rectangle([x + 0.3 * u, y - 4 * u, x + 1.2 * u, y], fill=rgba(SKIN))
    d.rounded_rectangle([x - 2.5 * u, y - 18.6 * u, x + 2.5 * u, y - 9.5 * u], radius=2 * u, fill=rgba(HAIR_F))
    d.polygon([(x - 1.7 * u, y - 13.6 * u), (x + 1.7 * u, y - 13.6 * u), (x + 3.2 * u, y - 3.6 * u), (x - 3.2 * u, y - 3.6 * u)],
              fill=rgba(WHITE))
    d.ellipse([x - 1.6 * u, y - 18 * u, x + 1.6 * u, y - 13.6 * u], fill=rgba(SKIN))
    d.pieslice([x - 2 * u, y - 18.8 * u, x + 2 * u, y - 14.8 * u], 180, 360, fill=rgba(HAIR_F))


def couple_im(h, k=0, pose="hands"):
    """The two of them, h px tall. pose hands = side by side holding hands; close = dancing close; k sways them."""
    gap = (0.36 if pose == "hands" else 0.25) * h
    w = round(gap + 0.42 * h) + 4
    im = Image.new("RGBA", (w, h + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, up = w / 2, k % 2
    x1, x2 = c - gap / 2, c + gap / 2
    if pose == "hands":
        d.line([(x1 + 0.12 * h, h * 0.5 + 2 - up), (c, h * 0.62 + 2), (x2 - 0.1 * h, h * 0.5 + 1 + up)], fill=rgba(SKIN), width=max(1, h // 14))
    _her(d, x2, h + 1 + (1 - up), h * 0.93)
    _him(d, x1, h + 1 + up, h)
    if pose == "close":
        d.line([(x1 + 0.05 * h, h * 0.46 + 2), (x2 + 0.02 * h, h * 0.5 + 2)], fill=rgba(CREAM), width=max(1, h // 10))
    return outline(im, LEAD)


def angel_im(h, k=0, robe=CREAM, hair=GOLD, flip=False):
    """An angel looking on: halo, robe, wings beating (k), hands on hips - jealous."""
    w = round(h * 1.15) | 1
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (w - 1) / 2
    lift = (0.0, 0.14)[k % 2] * h
    for sg in (-1, 1):
        d.polygon([(c + sg * h * .08, h * .46), (c + sg * h * .54, h * .30 - lift + h * .1), (c + sg * h * .50, h * .62 - lift),
                   (c + sg * h * .28, h * .74 - lift / 2), (c + sg * h * .08, h * .66)], fill=rgba((214, 224, 255)))
        d.line([(c + sg * h * .1, h * .56), (c + sg * h * .46, h * .48 - lift)], fill=rgba(PERI))
    d.polygon([(c - h * .11, h * .42), (c + h * .11, h * .42), (c + h * .25, h - 1), (c - h * .25, h - 1)], fill=rgba(robe))
    d.line([(c - h * .14, h * .66), (c + h * .14, h * .66)], fill=rgba(GOLD))
    d.ellipse([c - h * .13, h * .15, c + h * .13, h * .44], fill=rgba(SKIN))
    d.pieslice([c - h * .16, h * .12, c + h * .16, h * .44], 180, 360, fill=rgba(hair))
    d.ellipse([c - h * .15, 0, c + h * .15, max(2, h * .09)], outline=rgba((255, 226, 90)))
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


# ----------------------------------------------------------------------------- things
def candle_im(h, k=0, wax=CREAM, w=None):
    w = w or max(3, round(h * .3)) | 1
    im = Image.new("RGBA", (w + 4, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (w + 3) / 2
    fh = max(4, round(h * .34))
    d.rectangle([2, fh + 1, w + 1, h - 1], fill=rgba(wax))
    d.line([(w + 1, fh + 1), (w + 1, h - 1)], fill=rgba(dim(wax, .7)))
    d.point((2, fh + 3), fill=rgba(WHITE))
    lean = (0, 1, 0, -1)[k % 4]
    r = max(1.2, w * .42)
    d.polygon([(c + lean, 0), (c + r, fh * .66), (c, fh), (c - r, fh * .66)], fill=rgba(GOLD))
    d.polygon([(c + lean * .5, fh * .4), (c + r * .5, fh * .75), (c, fh), (c - r * .5, fh * .75)], fill=rgba((255, 250, 190)))
    return im


def harp_im(w, h, ring=(), bow=0):
    """A golden concert harp: column left, curved neck, soundbox sloping up to the right, six strings (low = left, long).
    ring = {string: brightness}: 1 = just plucked (white-hot, bent by bow px), less = still ringing."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ring = dict(ring)
    th = max(2, w // 11)
    dark = (176, 112, 20)
    x0, x1 = th, w - 1 - th
    neck = lambda u: h * (.10 + .10 * math.sin(math.pi * min(1, u * 1.15)) + .02 * u)          # noqa: E731
    box = lambda u: h * (.90 - .62 * u)                                                       # noqa: E731
    for i in range(6):
        u = (i + .75) / 6.6
        x = round(x0 + (x1 - x0) * u)
        ya, yb = neck(u) + 1, box(u)
        k = ring.get(i, 0)
        col = NOTE_COL[i]
        if k >= 1:
            ym = (ya + yb) / 2
            d.line([(x, ya), (x + bow, ym), (x, yb)], fill=rgba(col), width=2 if w >= 24 else 1)
            d.line([(x + bow, ym - (yb - ya) * .22), (x + bow, ym + (yb - ya) * .22)], fill=rgba(WHITE))
        else:
            d.line([(x, ya), (x, yb)], fill=rgba(dim(col, .26 + .74 * k)))
    pts = [(x0 + (x1 - x0) * j / 12, neck(j / 12)) for j in range(13)]
    d.line(pts, fill=rgba(GOLD), width=th)
    d.line([(x0, h * .93), (x1, box(1.0))], fill=rgba(dark), width=th + 1)
    d.line([(x0, h * .93 - 1), (x1, box(1.0) - 1)], fill=rgba(GOLD), width=max(1, th - 1))
    d.line([(x1, box(1.0)), pts[-1]], fill=rgba(GOLD), width=th)
    d.rectangle([x0 - th + 1, h * .08, x0, h * .94], fill=rgba(GOLD))
    d.line([(x0 - th + 1, h * .1), (x0 - th + 1, h * .92)], fill=rgba((255, 226, 130)))
    d.ellipse([x0 - th, 0, x0 + 1, h * .09], fill=rgba((255, 226, 130)))
    d.rectangle([0, h * .94, max(6, w * .42), h - 1], fill=rgba(dark))
    return im


def harp(s, w, h, x, y, a, b, z=20, draw=None):
    """The harp plays the riff over a..b: the plucked string swings, the two before it still ring."""
    draw = draw or (lambda ring=(), bow=0: harp_im(w, h, ring, bow))
    t = [NOTE0 + k * NOTE_GAP for k in range(len(RIFF))]
    paste(s, f"harp{w}x{h}", draw(), a, t[0], at=(x, y), z=z, fade_in=min(.25, t[0] - a))
    for k, p in enumerate(RIFF):
        ringing = {PITCHES.index(RIFF[j]): v for j, v in ((k - 2, .35), (k - 1, .65)) if j >= 0}
        ringing[PITCHES.index(p)] = 1
        key = "_".join(f"{i}{round(v * 10)}" for i, v in sorted(ringing.items()))
        half = NOTE_GAP / 2
        for q, bow in ((0, 1), (1, -1)):
            paste(s, f"harp{w}x{h}_{key}_{bow}", draw(ringing, bow), t[k] + q * half, t[k] + (q + 1) * half, at=(x, y), z=z)
    paste(s, f"harp{w}x{h}", draw(), t[-1] + NOTE_GAP, b, at=(x, y), z=z, fade_out=.3)


def washer_im(w, h, k=0, clothes=(ROSE, TEAL, CREAM, GOLD)):
    """A laundromat machine: a steel front, a round door, the wash tumbling (k = 1/8 turns)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=1, fill=rgba((112, 130, 140)))
    d.rectangle([1, 1, w - 2, max(2, h // 7)], fill=rgba((70, 92, 104)))
    d.point((w - 3, 2), fill=rgba((255, 80, 80) if k % 4 < 2 else GOLD))
    for x in range(2, w // 2, 2):
        d.point((x, 2), fill=rgba(CREAM))
    r = min(w - 2, h - h // 7 - 3) / 2
    cx, cy = (w - 1) / 2, h // 7 + 1 + r + .5
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba((205, 218, 224)))
    r -= max(1, r * .18)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba((24, 60, 84)))
    q = r * .42
    for j, col in enumerate(clothes):
        a = math.radians(j * 360 / len(clothes) + k * 45)
        x, y = cx + r * .5 * math.cos(a), cy + r * .5 * math.sin(a)
        d.ellipse([x - q, y - q, x + q, y + q], fill=rgba(col))
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 250, fill=rgba(WHITE))
    return im


def gates_im(w, h, open_=0.0, glow=GOLD):
    """Heaven's gates: golden bars between two pillars, swinging open (0..1) onto light."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pw = max(2, w // 9)
    x0, x1 = pw, w - pw - 1
    mid = (w - 1) / 2
    if open_ > 0:
        half = (x1 - x0) / 2 * open_
        for y in range(round(h * .16), h):
            u = (y - h * .16) / (h * .84)
            d.line([(mid - half, y), (mid + half, y)], fill=rgba((255, 250 - 50 * u, 215 - 110 * u)))
    leaf = (x1 - x0) / 2 * (1 - .82 * open_)
    n = max(2, round(4 * (1 - .5 * open_)))
    for sg, e in ((1, x0), (-1, x1)):
        for j in range(n + 1):
            x = e + sg * leaf * j / n
            top = h * (.30 - .14 * j / n)
            d.line([(x, top), (x, h - 1)], fill=rgba(glow if j % 2 == 0 else dim(glow, .75)))
            d.point((round(x), round(top) - 1), fill=rgba(WHITE))
        for f in (.42, .8):
            d.line([(e, h * f), (e + sg * leaf, h * f)], fill=rgba(glow))
    for x in (0, w - pw):
        d.rectangle([x, round(h * .14), x + pw - 1, h - 1], fill=rgba((232, 226, 250)))
        d.line([(x + pw - 1, round(h * .14)), (x + pw - 1, h - 1)], fill=rgba((170, 160, 210)))
        d.ellipse([x, round(h * .14) - pw, x + pw - 1, round(h * .14) - 1], fill=rgba(glow))
    return im


def vine_im(w, h, grow=1.0, bloom=0, phase=0.0, amp=None):
    """A vine creeping left to right along w (grow 0..1): curling stem, leaves, grapes, roses that open with bloom."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    amp = amp or h * .28
    last = None
    for x in range(round(w * grow)):
        y = h / 2 + amp * math.sin(x / 5.2 + phase)
        if last:
            d.line([last, (x, y)], fill=rgba(LEAF_D), width=2)
        last = (x, y)
    for j, x in enumerate(range(3, max(3, round(w * grow) - 1), 5)):
        y = h / 2 + amp * math.sin(x / 5.2 + phase)
        sg = 1 if j % 2 else -1
        if j % 4 == 1:
            for gx, gy in ((-1, 2), (1, 2), (0, 4), (-2, 4), (2, 4), (-1, 6), (1, 6), (0, 8)):
                d.ellipse([x + gx - .6, y + gy - .6, x + gx + .6, y + gy + .6], fill=rgba(GRAPE if (gx + gy) % 3 else (208, 150, 255)))
        elif j % 4 == 3:
            r = 1.2 + bloom * 1.6
            d.ellipse([x - r, y - 3 - r, x + r, y - 3 + r], fill=rgba(ROSE))
            d.point((round(x), round(y - 3)), fill=rgba(CREAM))
        else:
            d.polygon([(x, y), (x + 3, y + sg * 2), (x + 2, y + sg * 5), (x - 1, y + sg * 4)], fill=rgba(LEAF))
    return im


def block_im(w, h, stage=0, col=(226, 220, 236)):
    """The sculptor's marble: a rough block (0) chiselled step by step (1-4) into a big heart; 5 = turned to gold."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:h, 0:w]
    u, v = (xx - (w - 1) / 2) / (w / 2), ((h - 1) / 2 - yy) / (h / 2)
    X, Y = u * 1.22, v * 1.18 + .12
    f = (X ** 2 + Y ** 2 - 1) ** 3 - X ** 2 * Y ** 3
    hrt = f <= 0
    grow = {0: 99, 1: 7, 2: 4, 3: 2, 4: 0, 5: 0}[stage]
    m = hrt.copy()
    for _ in range(min(grow, 12)):
        p = np.pad(m, 1)
        m = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    if stage == 0:
        m[:] = True
    base = np.array(GOLD if stage == 5 else col, float)
    shade = np.clip(.80 + .22 * (-u * .7 + v * .7), .5, 1.0)
    rnd = np.random.default_rng(4).random((h, w))
    if stage < 4:
        shade = shade * np.where(rnd < .12 * (4 - stage) / 2, .72, 1)
    a = np.zeros((h, w, 4), "uint8")
    a[..., :3] = (base * shade[..., None]).clip(0, 255)
    a[..., 3] = np.where(m, 255, 0)
    im = Image.fromarray(a, "RGBA")
    if stage == 5:
        d = ImageDraw.Draw(im)
        d.ellipse([w * .22, h * .2, w * .36, h * .34], fill=rgba((255, 248, 210)))
    return im


def town_im(w, h, colour=0.0, lit=0):
    """The little town: houses and a chapel. colour 0 = washed-out grey-teal, 1 = fully painted."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    walls, roofs = (GOLD, ROSE, TEAL, PERI, CREAM), (WINE, SEA, (200, 90, 60), (90, 70, 160), TEAL)
    x, j, base = 0, 0, h - 1

    def mix(c):
        g = sum(c) / 3 * .45
        gray = (g * .8, g * 1.02, g * 1.06)
        return tuple(gray[i] * (1 - colour) + c[i] * .85 * colour for i in range(3))
    while x < w:
        bw = 9 + (j * 5) % 4
        chapel = j == 2
        bh = round(h * (.42 + .12 * ((j * 7) % 3) / 2))
        d.rectangle([x, base - bh, x + bw - 1, base], fill=rgba(mix(CREAM if chapel else walls[j % 5])))
        rh = round(h * (.42 if chapel else .2))
        d.polygon([(x - 1, base - bh), (x + bw, base - bh), (x + (bw - 1) / 2, base - bh - rh)], fill=rgba(mix(roofs[j % 5])))
        if chapel:
            cx = round(x + (bw - 1) / 2)
            d.rectangle([cx - 1, base - round(bh * .8), cx + 1, base - round(bh * .35)], fill=rgba(mix(PERI)))
        else:
            for wx in (x + 2, x + bw - 4):
                on = (wx + j + lit) % 3 != 0
                d.rectangle([wx, base - bh + 3, wx + 1, base - bh + 5], fill=rgba(mix((255, 220, 120)) if on else (30, 44, 60)))
        d.rectangle([x + bw // 2 - 1, base - 3, x + bw // 2, base], fill=rgba(mix(WINE)))
        x += bw + 1
        j += 1
    return im


def hourglass_im(w, h, u=0.0, sand=GOLD):
    """An hourglass, u = share of the sand run through."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, m = (w - 1) / 2, (h - 1) / 2
    for y in range(2, h - 2):
        half = max(.6, (w / 2 - 1.5) * abs(y - m) / (m - 2))
        up = y < m
        full = (y > 2 + (m - 3) * u) if up else (y > h - 3 - (m - 3) * u)
        d.line([(c - half, y), (c + half, y)], fill=rgba(sand if full else (46, 70, 110)))
        d.point((round(c - half - .5), y), fill=rgba(CREAM))
        d.point((round(c + half + .5), y), fill=rgba(CREAM))
    if u < 1:
        d.line([(c, m), (c, h - 4)], fill=rgba(sand))
    for y in (0, h - 2):
        d.rectangle([0, y, w - 1, y + 1], fill=rgba((190, 120, 70)))
    return im


def dust(s, a, b, x0, x1, y0, y1, n=14, cols=(GOLD, CREAM, ROSE), seed=0, up=False, z=24, size=1, life=1.3):
    """Gold dust: specks drifting down (or up) over a..b."""
    rnd = random.Random(seed)
    for j in range(n):
        t = a + (b - a) * j / n
        q = min(b, t + life)
        x = rnd.uniform(x0, x1)
        col = cols[j % len(cols)]
        key = s.drawn(f"ord_speck{size}_{col[0]}{col[1]}", size, size, lambda d, im, col=col: d.rectangle([0, 0, size, size], fill=rgba(col)))
        ya, yb = (y1, y0) if up else (y0, y1)
        s.pic(key, t, q, x, ya, to=(x + rnd.uniform(-4, 4), ya + (yb - ya) * (q - t) / life), fade_out=min(.3, (q - t) / 2), z=z)


def shards(s, t, x, y, r=16, z=30, cols=GLASS, dur=.7, seed=1):
    """A pane shattering: small glass triangles flying outward from (x, y)."""
    rnd = random.Random(seed)
    for j in range(12):
        a = 2 * math.pi * j / 12 + rnd.uniform(-.2, .2)
        col = cols[j % len(cols)]
        key = s.drawn(f"ord_shard{j % 3}_{col[0]}{col[1]}", 4, 4, lambda d, im, col=col, j=j: d.polygon(
            [(0, j % 3), (3, 0), (j % 3 + 1, 3)], fill=rgba(col)))
        q = r * rnd.uniform(.7, 1.1)
        s.pic(key, t, t + dur, x + 2 * math.cos(a), y + 2 * math.sin(a), to=(x + q * math.cos(a), y + q * math.sin(a)), fade_out=.3, z=z)


def word_times(s, *prefixes):
    """All sung times of the given words, by part-safe look-up."""
    return sorted(t for p in prefixes for t in times(s, p))
