"""Shared timing, colours and 8-bit art for Aerosmith 'Dream On' (2026; audio-only upload, no music video; 80 BPM).

Idea: AN 8-BIT GUITARIST PLAYS THROUGH A PSYCHEDELIC DREAM (user 2026-12-19: "make it hit powerful in the drops and
psychadelic with the colors if you can do 8bit renditions of the guitarist"). The guitarist is our own game sprite
(`hero`): long hair with a light streak, open waistcoat, flared trousers, a single-cut guitar; poses strum down / up,
windmill, lean-back solo, jump, and pop-art colourways that change on the beat in the drops. Behind everything:
`psy` - flat bands of neon colour (tunnel, spiral, rays, waves, melt, flower) stepping through the palette every
half beat like an old console. Words: single hook words only.
"""

import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import local_paths  # noqa: E402

FUCH, VIO, AQUA, ACID = (242, 53, 236), (106, 89, 255), (56, 255, 235), (136, 255, 77)
SUN, TANG, PURP, HOT = (245, 255, 102), (217, 72, 0), (226, 38, 255), (230, 92, 156)
WHITE, INK = (255, 255, 255), (12, 4, 26)
BEAT = 60 / 79.6
END = 261.0                                  # the last note has died away (the file runs on to 265.8)

PARTS = [("intro", (0.0, 37.7)), ("verse1", (37.7, 73.0)), ("pre1", (73.0, 86.6)), ("break1", (86.6, 99.07)),
         ("verse2", (99.07, 117.9)), ("rise1", (117.9, 123.86)), ("drop1", (123.86, 142.04)), ("solo", (142.04, 163.40)),
         ("drop2", (163.40, 181.52)), ("wave1", (181.52, 193.42)), ("wave2", (193.42, 205.11)),
         ("wave3", (205.11, 215.3)), ("scream", (215.3, 222.78)), ("drop3", (222.78, 252.15)), ("outro", (252.15, END))]
P = dict(PARTS)
LOUD = ("rise1", "drop1", "drop2", "wave1", "wave2", "wave3", "scream", "drop3")
KICKS = (99.07, 123.86, 163.40, 181.52, 193.42, 205.11, 222.78, 234.49, 252.15)      # measured on the recording
BLACKOUTS = {123.86: 0.42, 163.40: 0.40, 205.11: 0.32, 222.78: 0.75}                # seconds of black just before
DROPS = [P["drop1"], P["drop2"], (181.52, 215.3), P["drop3"]]
CH = ";".join(f"{a}-{b}" for a, b in DROPS)
COLS = {"intro": (VIO, AQUA), "verse1": (AQUA, PURP), "pre1": (SUN, FUCH), "break1": (VIO, HOT), "verse2": (ACID, VIO),
        "rise1": (TANG, SUN), "drop1": (FUCH, ACID), "solo": (AQUA, HOT), "drop2": (SUN, PURP), "wave1": (AQUA, FUCH),
        "wave2": (ACID, TANG), "wave3": (SUN, FUCH), "scream": (WHITE, PURP), "drop3": (FUCH, AQUA), "outro": (VIO, AQUA)}
# v4: every loud part has its own four neons, so the choruses build instead of all looking alike (all six only at the end)
ICE, AMBER = (150, 214, 255), (255, 170, 30)
HUES = {"rise1": (TANG, SUN, FUCH, AMBER), "drop1": (FUCH, AMBER, VIO, HOT), "drop2": (AQUA, ACID, VIO, SUN),
        "wave1": (AQUA, VIO, ICE, PURP), "wave2": (AMBER, FUCH, SUN, TANG), "wave3": (FUCH, AQUA, SUN, VIO),
        "scream": (ICE, PURP, WHITE, AQUA), "drop3": (FUCH, AQUA, TANG, ACID, VIO, SUN)}
HUES_ALL = HUES["drop3"]


def hue(part, k):
    h = HUES.get(part, HUES_ALL)
    return h[k % len(h)]


# colour ramps for the psychedelic bands: neighbours contrast in hue, dark gaps keep the LEDs from washing to white
D1, D2 = (40, 0, 90), (0, 40, 90)
RAMPS = {"calm": (D1, VIO, D2, AQUA, D1, PURP), "warm": (D1, TANG, SUN, TANG, D1, FUCH), "acid": (D2, ACID, D1, FUCH, D2, SUN),
         "full": (FUCH, D1, SUN, ACID, D2, AQUA, VIO, D1, TANG), "ice": (D2, AQUA, WHITE, AQUA, D1, VIO),
         "hot": (D1, FUCH, HOT, SUN, HOT, PURP)}


# ------------------------------------------------------------------------------- the 8-bit guitarist
WAYS = [dict(hair=(104, 58, 40), lite=(250, 240, 210), skin=(246, 196, 160), vest=PURP, trs=(60, 90, 220), boot=TANG, gtr=SUN, trim=WHITE),
        dict(hair=VIO, lite=WHITE, skin=(255, 150, 210), vest=ACID, trs=FUCH, boot=SUN, gtr=AQUA, trim=WHITE),
        dict(hair=TANG, lite=SUN, skin=(150, 240, 255), vest=FUCH, trs=ACID, boot=WHITE, gtr=HOT, trim=SUN),
        dict(hair=FUCH, lite=WHITE, skin=(255, 240, 120), vest=VIO, trs=AQUA, boot=HOT, gtr=ACID, trim=WHITE),
        dict(hair=AQUA, lite=WHITE, skin=(200, 160, 255), vest=TANG, trs=SUN, boot=FUCH, gtr=PURP, trim=WHITE),
        dict(hair=ACID, lite=SUN, skin=(255, 190, 130), vest=HOT, trs=VIO, boot=AQUA, gtr=TANG, trim=WHITE),
        dict(hair=HOT, lite=WHITE, skin=(170, 255, 170), vest=SUN, trs=PURP, boot=ACID, gtr=VIO, trim=WHITE)]
OLD = dict(WAYS[0], hair=(206, 210, 226), lite=WHITE)           # the mirror shows the years
HW, HH = 32, 34


def hero_im(pose, way=0):
    """The guitarist, 32x34, feet on the bottom row (jump: feet up), with a 1-pixel dark outline."""
    c = way if isinstance(way, dict) else WAYS[way % len(WAYS)]
    im = Image.new("RGBA", (HW, HH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    R = lambda x0, y0, x1, y1, col: d.rectangle([x0, y0, x1, y1], fill=tuple(col) + (255,))    # noqa: E731
    Ln = lambda p, col, w=2: d.line(p, fill=tuple(col) + (255,), width=w)                      # noqa: E731
    skin2 = tuple(int(v * 0.78) for v in c["skin"])
    hx, hy = {"lean": (7, 4), "jump": (11, 1)}.get(pose, (11, 3))           # head's top left (7 wide, 8 tall)
    bx, by = 11, {"jump": 10}.get(pose, 12)                                # torso's top left
    # legs: flared trousers, boots
    if pose == "jump":
        Ln([(13, 20), (6, 24), (3, 27)], c["trs"], 4)
        Ln([(17, 20), (23, 23), (27, 22)], c["trs"], 4)
        R(0, 26, 4, 28, c["boot"])
        R(26, 20, 29, 23, c["boot"])
    elif pose == "lean":
        Ln([(12, 21), (9, 26), (6, 31)], c["trs"], 4)
        Ln([(16, 21), (21, 25), (20, 31)], c["trs"], 4)
        R(3, 31, 9, 32, c["boot"])
        R(18, 31, 24, 32, c["boot"])
    else:
        spread = 2 if pose == "wind" else 0
        Ln([(12, 21), (10 - spread, 26), (8 - spread, 30)], c["trs"], 4)
        Ln([(17, 21), (19 + spread, 26), (21 + spread, 30)], c["trs"], 4)
        R(5 - spread, 31, 11 - spread, 32, c["boot"])
        R(18 + spread, 31, 24 + spread, 32, c["boot"])
    # torso: bare chest, open waistcoat, belt
    tx = bx - (1 if pose == "lean" else 0)
    R(tx, by, tx + 7, 20 if pose != "jump" else 18, c["skin"])
    R(tx, by, tx + 1, by + 8, c["vest"])
    R(tx + 6, by, tx + 7, by + 8, c["vest"])
    R(tx, by + 8, tx + 7, by + 8, c["trim"])
    # hair behind, face, hair in front with the light streak
    R(hx - 1, hy + 1, hx + 7, hy + 11, c["hair"])
    R(hx, hy - 1, hx + 6, hy + 1, c["hair"])
    R(hx + 1, hy + 2, hx + 5, hy + 7, c["skin"])
    R(hx + 2, hy + 8, hx + 4, hy + 8, skin2)
    R(hx, hy + 1, hx + 2, hy + 2, c["hair"])
    R(hx + 4, hy + 1, hx + 6, hy + 2, c["hair"])
    R(hx + 5, hy, hx + 5, hy + 8, c["lite"])
    R(hx + 1, hy + 4, hx + 2, hy + 4, (60, 60, 110))                       # shades
    R(hx + 4, hy + 4, hx + 4, hy + 4, (60, 60, 110))
    if pose in ("wind", "lean", "jump"):
        R(hx + 2, hy + 6, hx + 4, hy + 7, (170, 30, 60))                   # shouting
    else:
        R(hx + 2, hy + 6, hx + 4, hy + 6, skin2)
    # guitar: body at the hip (viewer's left), neck up to the right
    gx, gy = {"jump": (13, 15), "lean": (13, 17)}.get(pose, (12, 18))
    nx, ny = {"lean": (27, 2), "jump": (29, 6)}.get(pose, (29, 10))
    Ln([(gx + 2, gy), (nx, ny)], (150, 84, 40), 2)
    Ln([(gx + 2, gy - 1), (nx, ny - 1)], (235, 225, 190), 1)
    R(nx - 1, ny - 3, nx + 2, ny, c["gtr"])                                # headstock
    d.ellipse([gx - 7, gy - 3, gx + 1, gy + 5], fill=c["gtr"] + (255,))
    d.ellipse([gx - 2, gy - 4, gx + 5, gy + 3], fill=c["gtr"] + (255,))
    R(gx - 3, gy, gx - 2, gy + 2, INK)                                     # pick-ups
    R(gx + 1, gy - 1, gx + 1, gy + 1, INK)
    d.point((gx - 5, gy + 2), fill=c["trim"] + (255,))
    # fretting arm (viewer's right), strumming arm
    mx, my = (gx + 2 + nx) // 2 + 2, (gy + ny) // 2
    Ln([(tx + 7, by + 1), (tx + 11, by + 4), (mx, my + 1)], c["skin"], 2)
    R(mx - 1, my - 1, mx + 1, my + 1, c["skin"])
    sh = (tx, by + 1)
    if pose == "wind":
        Ln([sh, (tx - 4, by - 5), (tx - 5, by - 11)], c["skin"], 2)
        R(tx - 7, 0, tx - 4, 2, c["skin"])
    elif pose == "up":
        Ln([sh, (tx - 5, by + 2), (tx - 5, by + 3)], c["skin"], 2)
        R(gx - 5, gy - 5, gx - 3, gy - 3, c["skin"])
    else:
        Ln([sh, (tx - 4, by + 4), (gx - 2, gy + 1)], c["skin"], 2)
        R(gx - 3, gy + 3, gx - 1, gy + 5, c["skin"])
    # outline, so he stands out from the neon bands
    a = np.array(im)
    on = a[..., 3] > 0
    grow = on.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        grow |= np.roll(np.roll(on, dy, 0), dx, 1)
    a[grow & ~on] = INK + (255,)
    return Image.fromarray(a)


def hero(s, pose, way=0, f=1.0, fy=1.0, flip=False):
    im = hero_im(pose, way)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = max(1, round(HW * f)), max(1, round(HH * f * fy))
    tag = "old" if isinstance(way, dict) else way % len(WAYS)
    return s.drawn(f"dream_hero_{pose}{tag}_{w}x{h}{'f' if flip else ''}", w, h,
                   lambda d, cv: cv.paste(im.resize((w, h), Image.NEAREST), (0, 0)))


GTR_RED = (232, 24, 48)


def guitar_im(w, h, col, trim=WHITE, lit=-1):
    """An electric guitar standing on its body, after the user's photo (2026-12-23): two horns, white pickguard, three
    pick-ups, knobs, dark neck with dots, maple headstock. lit 0-5 = a string flashes."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (w - 1) / 2
    bh = round(h * 0.46)
    y0 = h - bh
    X = lambda u: c + u * (w - 1) / 2                                # noqa: E731  -1..1 across
    Y = lambda v: y0 + v * (bh - 1)                                  # noqa: E731  0..1 down the body
    body = [(-.95, .0), (-.62, .0), (-.45, .16), (.45, .2), (.6, .08), (.88, .08), (.9, .24), (.74, .42), (.82, .56), (1, .72), (.97, .9),
            (.7, 1), (-.7, 1), (-.97, .9), (-1, .72), (-.84, .54), (-.78, .4), (-.98, .2)]
    d.polygon([(X(u), Y(v)) for u, v in body], fill=tuple(col) + (255,))
    shade = tuple(int(v * 0.72) for v in col)
    d.line([(X(-.7), h - 1), (X(.7), h - 1)], fill=shade + (255,))
    guard = [(-.42, .2), (.5, .22), (.72, .14), (.68, .36), (.6, .46), (.84, .72), (.6, .76), (.3, .6), (-.4, .6), (-.58, .5), (-.38, .36)]
    d.polygon([(X(u), Y(v)) for u, v in guard], fill=tuple(trim) + (255,))
    nw = max(1, w // 7)
    n0, n1 = round(h * 0.13), round(Y(.24))
    d.rectangle([c - nw, n0, c + nw, n1], fill=(122, 66, 52, 255))   # the dark neck, lifted: black is unlit
    for k, y in enumerate(range(n0 + 1, n1, 3)):
        d.line([(c - nw, y), (c + nw, y)], fill=(206, 200, 196, 255))
        if k % 2 and nw > 1:
            d.point((round(c), y + 1), fill=(255, 240, 200, 255))
    maple = (255, 190, 96, 255)
    d.polygon([(c - nw, n0 - 1), (c - nw - 1, n0 * 0.3), (c, 0), (c + nw + 1, 0), (c + nw + 1, n0 * 0.5), (c + nw, n0 - 1)], fill=maple)
    for y in range(1, n0 - 1, 2):
        d.point((round(c - nw - 1), y), fill=(230, 230, 240, 255))   # tuners
    for v in (.27, .39, .51):                                        # three pick-ups on the guard
        d.line([(X(-.34), Y(v)), (X(.3), Y(v))], fill=(120, 110, 150, 255))
    d.rectangle([X(-.36), Y(.64), X(.34), Y(.64) + max(0, bh // 24)], fill=(190, 194, 214, 255))      # bridge
    if w >= 12:
        for u, v in ((.44, .55), (.62, .66)):
            d.point((round(X(u)), round(Y(v))), fill=(120, 110, 150, 255))
    if lit >= 0:
        x = round(c - nw + (lit % (2 * nw + 1)))
        d.line([(x, 1), (x, Y(.64))], fill=(255, 255, 120, 255))
    return im


def guitar(s, w, h, col, lit=-1):
    im = guitar_im(w, h, col, lit=lit)
    return s.drawn(f"dream_gtr{w}x{h}_{col[0]}-{col[1]}_{lit}", w, h, lambda d, cv: cv.paste(im, (0, 0)))


# ------------------------------------------------------------------------------- the psychedelic bands
def psy_im(w, h, style, ramp, phase, dim=1.0, bands=9, wrap=False):
    """Flat colour bands; phase counts half beats. wrap=True: seamless round a 360 tree."""
    y, x = np.mgrid[0:h, 0:w].astype(float)
    cx, cy = (w - 1) / 2, (h - 1) / 2
    k = max(w, h) / 2
    dx, dy = (x - cx) / k, (y - cy) / k
    r, th = np.hypot(dx, dy), np.arctan2(dy, dx)
    u = 2 * math.pi * x / w
    t = phase / 4
    if wrap:
        v = {"tunnel": y / h * 2.2 + 0.10 * np.sin(2 * u + t), "spiral": y / h * 2 + u / (2 * math.pi) * 2,
             "rays": u / (2 * math.pi) * 2 + 0.12 * np.sin(y / h * 9 + t), "wave": y / h * 2 + 0.22 * np.sin(u * 2 + y / h * 5),
             "melt": 0.6 * np.sin(u + t * 0.8) * np.cos(y / h * 6) + y / h + 0.3 * np.sin(2 * u - y / h * 8),
             "flower": y / h * 1.8 + 0.3 * np.abs(np.sin(2 * u + y / h * 3))}[style]
    else:
        v = {"tunnel": r * 1.1 + 0.05 * np.sin(4 * th + t), "spiral": r * 0.9 + th / (2 * math.pi) * 2,
             "rays": th / (2 * math.pi) * 2 + 0.1 * np.sin(r * 7 - t), "wave": y / h * 0.9 + 0.16 * np.sin(x / w * 7 + t * 0.7),
             "melt": 0.35 * np.sin(x / w * 5 + t) + 0.35 * np.cos(y / h * 5 - t * 0.6) + 0.4 * r,
             "flower": r * (1.15 + 0.4 * np.cos(6 * th + t * 0.5))}[style]
    cols = RAMPS[ramp]
    n = len(cols)
    f = n if wrap else max(n, bands)
    idx = np.floor(v * f - phase).astype(int) % n
    pal = np.array(cols, float) * dim
    return Image.fromarray(np.dstack([pal[idx].astype("uint8"), np.full((h, w), 255, "uint8")]), "RGBA")


def psy(s, style, ramp, phase, dim=1.0, wrap=False, w=None, h=None):
    w, h = w or s.W, h or s.H
    phase %= 2 * len(RAMPS[ramp])
    return s.drawn(f"dream_psy_{style}_{ramp}{phase}_{round(dim * 100)}_{w}x{h}{'w' if wrap else ''}", w, h,
                   lambda d, cv: cv.paste(psy_im(w, h, style, ramp, phase, dim, wrap=wrap), (0, 0)))


def steps(c, a, b, div=2):
    """Beat steps from a to b, each beat cut into div parts."""
    ts = [a] + c.beats_in(a + 0.12, b - 0.08) + [b]
    out = [p + (q - p) * k / div for p, q in zip(ts, ts[1:]) for k in range(div)] + [b]
    return list(zip(out, out[1:]))


def hushed(s, key, spots, low=0.22):
    """The bands with a dark, soft-edged pool behind each performer: spots = ((x, half width), ...)."""
    tag = "_".join(f"{round(x)}.{round(hw)}" for x, hw in spots)

    def draw(d, cv):
        im = np.array(s.images[key].convert("RGBA")).astype(float)
        x = np.arange(im.shape[1]) + 0.5
        f = np.ones(im.shape[1])
        for cx, hw in spots:
            f = np.minimum(f, np.clip(low + (np.abs(x - cx) - hw) * 0.16, low, 1.0))
        im[..., :3] *= f[None, :, None]
        cv.paste(Image.fromarray(im.astype("uint8")), (0, 0))
    w, h = s.size(key)
    return s.drawn(f"dream_hush{tag}_{key.split('dream_psy')[-1].replace('.png', '')}", w, h, draw)


def trip(s, a, b, style, ramp, dim=1.0, div=2, z=1, wrap=False, rev=False, fade=0.0, spots=()):
    """The bands running from a to b, one step per beat part; spots = where performers stand (see hushed)."""
    if spots:
        st = steps(s.cues, a, b, div)
        for k, (p, q) in enumerate(st):
            s.pic(hushed(s, psy(s, style, ramp, -k if rev else k, dim, wrap), spots), p, q, s.W / 2, s.H / 2, z=z,
                  fade_in=fade if fade and k == 0 else 0, fade_out=fade if fade and k == len(st) - 1 else 0)
        return
    st = steps(s.cues, a, b, div)
    for k, (p, q) in enumerate(st):
        s.pic(psy(s, style, ramp, -k if rev else k, dim, wrap), p, q, s.W / 2, s.H / 2, z=z,
              fade_in=fade if fade and k == 0 else 0, fade_out=fade if fade and k == len(st) - 1 else 0)


# ------------------------------------------------------------------------------- small 8-bit props
PAL = {"W": WHITE, "S": SUN, "T": TANG, "F": FUCH, "V": VIO, "A": AQUA, "G": ACID, "P": PURP, "H": HOT, "K": (90, 90, 130),
       "N": (150, 84, 40), "n": (205, 130, 70), "L": (250, 240, 210), "D": (60, 30, 110), "O": (255, 205, 60), "C": (176, 160, 255), "o": (190, 130, 20)}
ART = {
    "note": """
...AAAAA
...AAAAA
...A...A
...A...A
...A...A
.AAA.AAA
AAAA.AAA
.AA...A.
""",
    "coin": """
..OOOO..
.OOoLOO.
OOoOOOOO
OOoOOOOO
OOoOOOOO
OOoOOOOO
.OOooOO.
..OOOO..
""",
    "tear": """
....W....
....A....
...AAA...
...AAA...
..AAAAA..
.AAWAAAA.
.AWAAAAV.
.AWAAAAV.
.AAAAAVV.
..AAVVV..
""",
    "sun": """
......S......
.S....S....S.
..S.......S..
....SSSSS....
...SSOOOSS...
...SOOOOOS...
SS.SOOOOOS.SS
...SOOOOOS...
...SSOOOSS...
....SSSSS....
..S.......S..
.S....S....S.
......S......
""",
    "moon": """
...LLLL...
..LLLL....
.LLLL.....
.LLLL.....
LLLLL.....
LLLLL.....
LLLLLL....
.LLLLLL..L
..LLLLLLLL
...LLLLLL.
""",
    "jester": """
OO.........OO
OFF..OOO..VVO
.FFF..T..VVV.
.FFFF.T.VVVV.
..FFFFTVVVV..
..FFFFTVVVV..
...FFFTVVV...
..OSOSOSOSO..
..SOSOSOSOS..
""",
    "wizard": """
......V......
.....VVV.....
.....VSV.....
....VVVVV....
....VVVSV....
...VSVVVVV...
...VVVVVVV...
..VVVVSVVVV..
..VVVVVVVVV..
AAAAAAAAAAAAA
.AAAAAAAAAAA.
""",
    "cup": """
.OOOOOOOOO.
OOLOOOOOOOO
O.LOOOOOO.O
O.LOOOOOO.O
.OLOOOOOOO.
...OOOOO...
....OOO....
.....o.....
....ooo....
...ooooo...
""",
    "laugh": """
F.F.SSS.F.F
.F.SSSSS.F.
F.SSSSSSS.F
.SSSSSSSSS.
..AAAAAAA..
...AAAAA...
....AAA....
.....A.....
""",
    "wing": """
.......WWW
....WWWWWW
..WWWWWWWW
WWWWLWWWWW
.WWWWLWWWW
..WWWWLWWW
....WWWLWW
......WWWW
""",
    "cloud": """
.....CCCC.....
..CCCCCCCCC...
.CCCCCCCCCCCC.
CCCCCCCCCCCCCC
CVVCCCCVVCCCCC
.VVVVVVVVVVVV.
""",
    "star": """
....S....
....S....
...SSS...
SSSSWSSSS
.SSWWWSS.
..SSWSS..
..SSSSS..
.SSS.SSS.
.S.....S.
""",
}


def art(s, name, f=1.0, fy=1.0, flip=False):
    rows = ART[name].strip("\n").split("\n")
    w, h = max(map(len, rows)), len(rows)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in PAL:
                im.putpixel((x, y), tuple(PAL[ch]) + (255,))
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    W_, H_ = max(1, round(w * f)), max(1, round(h * f * fy))
    return s.drawn(f"dream_{name}_{W_}x{H_}{'f' if flip else ''}", W_, H_,
                   lambda d, cv: cv.paste(im.resize((W_, H_), Image.NEAREST), (0, 0)))


def fit(s, name, maxw, maxh=999, fmax=3.0, fy=1.0, flip=False):
    w, h = s.size(art(s, name))
    return art(s, name, min(fmax, maxw / w, maxh / (h * fy)), fy, flip)


def die(s, n, size, col=WHITE):
    def draw(d, im):
        d.rounded_rectangle([0, 0, size - 1, size - 1], radius=2, fill=col + (255,), outline=INK + (255,))
        a, m, z = size * 0.25, size * 0.5, size * 0.75
        pts = {1: [(m, m)], 2: [(a, a), (z, z)], 3: [(a, a), (m, m), (z, z)], 4: [(a, a), (z, a), (a, z), (z, z)],
               5: [(a, a), (z, a), (m, m), (a, z), (z, z)], 6: [(a, a), (a, m), (a, z), (z, a), (z, m), (z, z)]}[n]
        r = max(1, size // 10)
        for x, y in pts:
            d.rectangle([round(x) - r, round(y) - r, round(x), round(y)], fill=PURP + (255,))
    return s.drawn(f"dream_die{n}_{size}_{col[2]}", size, size, draw)


def book(s, w, h, flip):
    """An open book; flip 0-3 = the page in the air."""
    def draw(d, im):
        m = w // 2
        d.rectangle([0, 3, w - 1, h - 1], fill=PURP + (255,))
        for x0, x1 in ((2, m - 1), (m + 1, w - 3)):
            d.rectangle([x0, 1, x1, h - 4], fill=(250, 240, 210, 255))
            for y in range(4, h - 6, 3):
                d.line([(x0 + 2, y), (x1 - 2, y)], fill=(130, 100, 190, 255))
        px = (w - 4, round(m + w * 0.2), round(m - w * 0.2), 3)[flip]
        d.polygon([(m, 1), (px, -2 + abs(px - m) // 6), (px, h - 8 + abs(px - m) // 6), (m, h - 4)], fill=AQUA + (255,))
        d.line([(m, 0), (m, h - 3)], fill=INK + (255,))
    return s.drawn(f"dream_book{w}x{h}_{flip}", w, h, draw)


def hourglass(s, w, h, frac, col=AQUA):
    """frac = share of the sand already below."""
    def draw(d, im):
        c = (w - 1) / 2
        mid = h / 2
        for y in range(2, h - 2):
            half = max(0.6, abs(y + 0.5 - mid) / (mid - 2) * (w / 2 - 2))
            d.line([(c - half, y), (c + half, y)], fill=(30, 20, 80, 255))
            d.point((round(c - half), y), fill=col + (255,))
            d.point((round(c + half), y), fill=col + (255,))
            top, bot = y < mid, y >= mid
            if (top and y > 2 + (mid - 3) * frac) or (bot and y > h - 3 - (mid - 3) * frac):
                if half >= 1.4:
                    d.line([(c - half + 1, y), (c + half - 1, y)], fill=SUN + (255,))
        if frac < 0.98:
            d.line([(c, mid - 1), (c, h - 3)], fill=SUN + (255,))
        for y in (0, 1, h - 2, h - 1):
            d.line([(0, y), (w - 1, y)], fill=TANG + (255,))
    return s.drawn(f"dream_hg{w}x{h}_{round(frac * 40)}_{col[0]}", w, h, draw)


def amp(s, w, h, pump, col):
    """A speaker cabinet with two cones; pump = cones pushed out and lit."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(52, 34, 96, 255), outline=col + (255,))
        d.rectangle([2, 2, w - 3, 3], fill=tuple(SUN if pump else (150, 120, 40)) + (255,))
        r = min(w / 2 - 2, (h - 6) / 4)
        for cy in (5 + r, h - 2 - r):
            cx = (w - 1) / 2
            rr = r if pump else r - 1
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=tuple(col if pump else (100, 84, 150)) + (255,))
            d.ellipse([cx - rr / 2, cy - rr / 2, cx + rr / 2, cy + rr / 2], fill=(WHITE if pump else (60, 44, 110)) + (255,))
    return s.drawn(f"dream_amp{w}x{h}_{int(pump)}_{col[0]}-{col[1]}", w, h, draw)


def title(s, text, c1, c2, scale=1):
    """A word in two bright colours, upper half / lower half, with a dark rim: reads on top of the neon bands."""
    m = np.array(s.images[s.word(text, WHITE, scale, font=6)])[..., 3] > 0
    ys = np.where(m.any(1))[0]
    m = np.pad(m[ys[0]: ys[-1] + 1], 1)
    grow = m.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        grow |= np.roll(np.roll(m, dy, 0), dx, 1)
    h, w = m.shape
    a = np.zeros((h, w, 4), "uint8")
    a[grow] = INK + (255,)
    half = np.arange(h)[:, None] < h / 2
    a[m & half] = tuple(c1) + (255,)
    a[m & ~half] = tuple(c2) + (255,)
    tag = "".join(ch if ch.isalnum() else f"u{ord(ch)}" for ch in text)
    return s.drawn(f"dream_ti{tag}{scale}_{c1[0]}-{c1[2]}_{c2[0]}-{c2[2]}", w, h, lambda d, cv: cv.paste(Image.fromarray(a), (0, 0)))


def vtext(s, text, cols, shade, gap=-1, scale=1):
    """Letters stacked top to bottom; cols = one colour per letter in turn, shade = the lower half's colour."""
    ims = [s.images[title(s, ch, cols[i % len(cols)], shade, scale)] for i, ch in enumerate(text)]
    w, h = max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)

    def draw(d, cv):
        y = 0
        for im in ims:
            cv.paste(im, ((w - im.width) // 2, y), im)
            y += im.height + gap
    tag = "-".join(f"{c[0]}{c[2]}" for c in cols)
    return s.drawn(f"dream_vt{text}{scale}_{tag}_{shade[0]}", w, h, draw)


# ------------------------------------------------------------------------------- the real drums (drums.json, from the stem)
_DR = local_paths.WORK / "Aerosmith-Dream-On/drums.json"
DRUMS = json.loads(_DR.read_text()) if _DR.exists() else {"kick": [], "snare": [], "cym": [], "on": []}


def drumming(t):
    """True while the drum kit is really playing."""
    return any(a <= t < b for a, b in DRUMS["on"])


def drum_steps(c, a, b, div=4):
    """(start, end, hit letters) for drummer_im: kick k, snare l / r in turn, crash c - each on what the record plays."""
    out, side = [], 0
    for p, q in steps(c, a, b, div):
        h = lambda n: any(p - 0.04 <= t < q - 0.04 for t in DRUMS[n])                                   # noqa: E731
        s = ("c" if h("cym") else "") + ("k" if h("kick") else "")
        if h("snare"):
            s += "lr"[side % 2]
            side += 1
        s = "c" if "c" in s else s
        if out and out[-1][2] == s == "":
            out[-1] = (out[-1][0], q, s)
        else:
            out.append((p, q, s))
    return out


def part_of(t):
    return next((n for n, (a, b) in PARTS if a <= t < b), "outro")


def times(s, prefix, t0=0.0, t1=1e9):
    pre = (prefix,) if isinstance(prefix, str) else tuple(prefix)
    return [t for w, t, _ in s.cues.words if w.lower().strip("'\".,!?").startswith(pre) and t0 <= t < t1]


def ons(s, t0=0.0, t1=1e9):
    """(dream, on) start times of every sung title."""
    ws = s.cues.words
    return [(w[1], v[1]) for w, v in zip(ws, ws[1:])
            if w[0].lower().startswith("dream") and v[0].lower().strip("',.!") == "on" and t0 <= w[1] < t1]


def choruses(s):
    out = []
    for a, z in DROPS:
        bars = s.cues.bars_in(a, z) or [a]
        out.append(dict(a=a, z=z, words=bars[::2], happy=bars[::2], rounds=bars[::2], merry=bars[::4], hits=bars[::2],
                        lightning=a, onyx=bars[min(2, len(bars) - 1)], sky1=a + 1, opal1=bars[len(bars) // 2], sky2=bars[-1],
                        opal2=min(bars[-1] + 1.2, z - 0.3), sunshine=None, sleepless=None))
    return out


from song_palette import load as _load  # noqa: E402
PALETTE = _load("F:/ShowFolderAI/Aerosmith-Dream-On.story.json")
