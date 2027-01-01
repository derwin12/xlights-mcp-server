"""Shared pixel art and timing for 'Do You Want to Build a Snowman?' (Frozen sing-along, 3:21, the film clip).

The video: little Anna knocks on Elsa's blue door (rosemaling flowers on it) in a green-wainscot hall with red damask
walls; Elsa at her frosty window; the father puts gloves on Elsa's hands by the fire; Anna rides her bike down the
halls, talks to the portraits (the knight on the horse), watches the clock pendulum; Elsa's ice spreads over her
room; the parents leave on a ship at sunset, a storm sinks it, a funeral in the rain; adult Anna in a black mourning
cloak knocks again and sits against the door - Elsa sits against the other side in her frozen room, snow falling.
Personal show (not for sale): recognisable Anna / Elsa / Olaf in drawn pixel art.

Song parts (sections.json): hooks 9.0-17.2, 30.4-40.0, 56.8-63.0, the storm 108.5-121.5, the last hook 166.4-180.0.
`choruses(s)` returns those with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("frozen_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]

# Anna's knocks on the door (onsets measured in the mix) - the five-knock rhythm before each verse
KNOCKS = [7.50, 7.89, 8.17, 8.66, 55.30, 55.69, 56.07, 56.46, 143.53, 143.81, 144.04]
# the film's acts
PLAY = (0.4, 40.0)          # little sisters - snowman, the door shuts
ALONE = (40.0, 56.8)        # Elsa alone at the window, the gloves
HALLS = (56.8, 76.5)        # verse 2: bike in the halls, portraits, the clock
GROWING = (76.5, 108.5)     # ice spreads in Elsa's room, the parents say goodbye, the ship sails
STORM = (108.5, 121.5)      # the storm sinks the ship
FUNERAL = (121.5, 145.5)    # the rain, the stones, the dark hall
DOOR = (145.5, 201.2)       # adult Anna at the door, Elsa in the frozen room, the last hook, snow falls

PAL = {"W": (255, 255, 255), "w": (200, 215, 235), "K": (14, 14, 22), "k": (60, 60, 75),
       "O": (255, 130, 20), "N": (110, 65, 30), "n": (70, 40, 18), "B": (40, 90, 200), "b": (20, 50, 130),
       "C": (150, 232, 255), "c": (31, 127, 168), "T": (88, 224, 255), "L": (123, 79, 216), "l": (80, 45, 150),
       "E": (252, 212, 190), "e": (220, 168, 145), "A": (190, 95, 50), "a": (130, 60, 30),
       "Y": (250, 230, 150), "y": (215, 185, 95), "G": (95, 160, 126), "g": (40, 95, 70),
       "R": (216, 27, 122), "r": (176, 16, 58), "D": (255, 200, 40), "d": (180, 120, 10),
       "P": (216, 27, 122), "S": (250, 238, 220), "V": (60, 40, 80), "v": (30, 20, 45),
       "M": (150, 150, 165), "m": (95, 95, 110)}

# this song's own colours (user 2026-12-04: not the ones from earlier songs) - story.json uses the same hexes
ELSA, MINT, FJORD, CROCUS = (88, 224, 255), (120, 240, 216), (31, 127, 168), (123, 79, 216)
DAMASK, SAGE, MAGENTA, BERRY = (176, 16, 58), (95, 160, 126), (216, 27, 122), (160, 48, 110)
NAVY, MOURN = (22, 32, 94), (58, 31, 92)
WHITE, ICE, TEAL, LAV, PINK = (255, 255, 255), ELSA, MINT, CROCUS, MAGENTA
RED, GREEN, GOLD, BLUE, DEEP = DAMASK, SAGE, (240, 200, 90), FJORD, MOURN
NIGHT, PURPLE = (6, 8, 26), CROCUS
HALL_TOP, HALL_BOT = (110, 20, 30), (40, 70, 60)         # red damask wall over green wainscot
WIN_TOP, WIN_BOT = (40, 80, 160), (190, 225, 255)        # snowy day outside the window
FROST_TOP, FROST_BOT = (10, 20, 60), (60, 110, 170)      # Elsa's frozen room
# names the copied Opalite / San Diego / Text Me prop scripts expect
AQUA, CYAN, ORANGE, SKY, SP_ORANGE, BROWN, SEA, SUN, CORAL = ICE, ICE, GOLD, BLUE, WHITE, (140, 85, 40), BLUE, GOLD, PINK
ROOM_TOP, ROOM_BOT = HALL_TOP, HALL_BOT
OPAL = (TEAL, LAV, WHITE, ICE, PINK)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Frozen-Do-You-Want-To-Build-A-Snowman.story.json")

ART = {
    # Olaf-style snowman: twig hair, big eyes, carrot nose, buck tooth, coal buttons, twig arms
    "olaf": """
.....N.N.....
......N......
....WWWWW....
...WWKWWKW...
...WWWOOOW...
...WWWwWWW...
....WWWWW....
N...WWKWW...N
.N.WWWWWWW.N.
..NWWWKWWWN..
...WWWWWWW...
..WWWWWWWWW..
.WWWWWWWWWWW.
.WWWWWWWWWWW.
..WWWWWWWWW..
...WWWWWWW...""",
    # the snowman with his twig arms raised (narrower: for the 1.5x build on the mega trees)
    "olaf_up": """
....N.N....
.....N.....
...WWWWW...
..WWKWWKW..
..WWWWOOO..
..WWWwWWW..
...WWWWW...
N..WWKWW..N
N.WWWWWWW.N
.NWWWKWWWN.
..WWWWWWW..
.WWWWWWWWW.
WWWWWWWWWWW
WWWWWWWWWWW
.WWWWWWWWW.
..WWWWWWW..""",
    # snowballs for building
    "ball_l": """
..WWWWW..
.WWWWWWW.
WWWWWWWWW
WWWWWWWWW
WWWWWWWWw
.WWWWWWw.
..wwwww..""",
    "ball_m": """
.WWWWW.
WWWWWWW
WWWWWWW
WWWWWWw
.wwwww.""",
    "ball_s": """
.WWW.
WWWWW
WWWWw
.www.""",
    "carrot": """
OOO
.O.""",
    # Elsa's door: blue with rosemaling (lavender / white flowers), gold handle
    "door": """
bbbbbbbbbbb
bBBBBBBBBBb
bBBBLBLBBBb
bBBBBWBBBBb
bBBBLBLBBBb
bBBBBlBBBBb
bBBBBlBBBBb
bBBBBBBBBBb
bBBBBBBBDBb
bBBLBBBBDBb
bBLWLBBBBBb
bBBLBBBBBBb
bBBBlBBBBBb
bBBBlBBBBBb
bBBBBBBBBBb""",
    # little Anna: copper braids up, green dress
    "anna": """
.AA...AA.
.AAAAAAA.
..AEEEA..
..EKEKE..
..EEEEE..
...GGG...
..GGGGG..
.EGGGGGE.
..yyyyy..
..yyyyy..
...e.e...""",
    "anna_k": """
.AA...AA..
.AAAAAAA..
..AEEEA...
..EKEKE...
..EEEEE...
...GGG.EE.
..GGGGGE..
..GGGGG...
..yyyyy...
..yyyyy...
...e.e....""",
    # little Elsa: platinum bun, blue dress
    "elsa": """
...YYY...
..YYYYY..
..YEEEY..
..EKEKE..
..EEEEE..
...BBB...
..BBBBB..
.EBBBBBE.
..BBBBB..
..BBBBB..
...e.e...""",
    # Elsa with her gloves on
    "elsa_g": """
...YYY...
..YYYYY..
..YEEEY..
..EKEKE..
..EEEEE..
...BBB...
..BBBBB..
.CBBBBBC.
..BBBBB..
..BBBBB..
...e.e...""",
    # adult Anna in her black mourning cloak and hood, sitting against the door
    "anna_cloak": """
..kkkk..
.kkAAkk.
.kAEEAk.
.kEKEKk.
.kEEEEk.
kkkkkkkk
kkkkkkkk
.kkkkkk.
kkkkkkkk""",
    # adult Elsa sitting, platinum braid over the shoulder, teal dress
    "elsa_sit": """
..YYYY..
.YYYYYY.
.YEEEEY.
.YEKEKE.
.YEEEEE.
.YYTTTT.
.TYTTTTT
TTYTTTTT
TTTTTTTT""",
    "bike": """
......K..
.....KKK.
..KKKK...
.K..K..K.
KKKKKKKK.
KkKK.KkK.
KKK..KKK.""",
    "clock": """
.dddddd.
dWWWWWWd
dWKWWWWd
dWWKKWWd
dWWWWWWd
.dddddd.
.nnnnnn.
.n....n.
.n....n.
.n....n.
.nnnnnn.
nnnnnnnn""",
    "pend_l": """
d..
.d.
..d
DD.
DD.""",
    "pend_r": """
..d
.d.
d..
.DD
.DD""",
    # the portrait: knight on a white horse in a gold frame
    "portrait": """
DDDDDDDDDD
DVVVVVVVVD
DVVVMVVVVD
DVVMMMVVVD
DVWWWWWVVD
DVWWWWWWVD
DVVWVVWVVD
DVVWVVWVVD
DDDDDDDDDD""",
    "armor": """
.MMM.
.MkM.
.MMM.
MMMMM
MMMMM
.MMM.
.M.M.
.M.M.
MM.MM""",
    "ship": """
.....W.......
.....WW......
....WWWW.....
...WWWWWW....
..WWWWWWW....
.....n.......
nnnnnnnnnnnnn
.NNNNNNNNNNN.
..NNNNNNNNN..""",
    "glove": """
.l.l.
lLlLl
lLLLl
.lLl.
.lll.""",
    "flake": """
...W...
.W.W.W.
..WWW..
WWWCWWW
..WWW..
.W.W.W.
...W...""",
    "flake_s": """
.W.
WCW
.W.""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "crown": """
D.D.D
DDDDD
DTDLD""",
    "stone": """
.mmm.
mmmmm
mmmmm
mmmmm
mmmmm""",
    "raindrop": """
c
c""",
}


def art(s, name, scale=1, flip=False):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"fz_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def sky(s, key, top=HALL_TOP, bot=HALL_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def hall(s, w=None, h=None, key="fz_hall"):
    """The castle hall: red damask wall with a faint diamond pattern over a green wainscot and a dark floor line."""
    W, H = w or s.W, h or s.H

    def draw(d, im):
        wain = int(H * 0.62)
        d.rectangle([0, 0, W - 1, wain - 1], fill=(120, 18, 30, 255))
        for y in range(1, wain - 1, 3):
            for x in range((y // 3 % 2) * 2, W, 4):
                d.point((x, y), fill=(160, 40, 50, 255))
        d.rectangle([0, wain, W - 1, H - 1], fill=(70, 110, 90, 255))
        d.line([(0, wain), (W - 1, wain)], fill=(200, 210, 190, 255))
        for x in range(2, W, 6):
            d.line([(x, wain + 2), (x, H - 3)], fill=(55, 90, 72, 255))
        d.line([(0, H - 1), (W - 1, H - 1)], fill=(60, 30, 40, 255))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def door_big(s, w, h, frost=0.0, key="fz_doorbig"):
    """Elsa's door filling w x h: blue panels, rosemaling flowers, gold handle; frost 0..1 creeps in from the edges."""
    import random

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(20, 50, 130, 255))
        d.rectangle([1, 1, w - 2, h - 2], fill=(40, 90, 200, 255))
        mid = h // 2
        d.line([(1, mid), (w - 2, mid)], fill=(20, 50, 130, 255))
        for cy in (mid // 2, mid + (h - mid) // 2):     # a flower in each panel
            cx = w // 2
            r = max(1, min(w, h) // 8)
            for dx, dy in ((0, -r), (r, 0), (0, r), (-r, 0)):
                d.point((cx + dx, cy + dy), fill=(123, 79, 216, 255))
            d.point((cx, cy), fill=(255, 255, 255, 255))
            d.line([(cx, cy + r + 1), (cx, cy + 2 * r)], fill=(80, 45, 150, 255))
        hx = w - 3 if w > 6 else w - 2
        d.rectangle([hx, mid - 1, hx, mid + 1], fill=(255, 200, 40, 255))
        if frost > 0:
            rnd = random.Random(w * 31 + h)
            for y in range(h):
                for x in range(w):
                    edge = min(x, y, w - 1 - x, h - 1 - y) / max(1, min(w, h) / 2)
                    if rnd.random() < frost * (1.15 - edge) * 0.9:
                        d.point((x, y), fill=(150, 232, 255, 255) if rnd.random() < 0.6 else (255, 255, 255, 255))
    return s.drawn(f"{key}{w}x{h}f{round(frost * 100)}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


DEFAULT_SPANS = [(9.0, 17.2), (30.4, 40.0), (56.8, 63.0), (108.5, 121.5), (166.4, 180.0)]


def choruses(s):
    c = s.cues
    spans = SPANS or DEFAULT_SPANS
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        snow = times(s, "snowman", a, z)
        build = times(s, "build", a, z)
        bars = c.bars_in(a, z) or [a]
        light = build[0] if build else (words[0] if words else c.beat_after(a + 0.2))
        onyx = snow[0] if snow else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = snow[-1] if snow and snow[-1] > opal1 + 0.5 else (words[-1] if words and words[-1] > opal1 + 1
                                                                 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=build, merry=snow, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=build, happy=build, boys=snow, snow=snow,
                        diego=snow))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def walker(s, keys, t0, t1, p0, p1, z=20, beats=None):
    """Move from p0 to p1 over t0..t1, switching between frames `keys` on every beat."""
    marks = [t0] + [t for t in (beats if beats is not None else s.cues.beats_in(t0 + 0.05, t1 - 0.05))] + [t1]
    span = max(1e-6, t1 - t0)

    def at(t):
        f = (t - t0) / span
        return p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(keys[i % len(keys)], a, b, *at(a), to=at(b), z=z)


def snowfall(s, t0, t1, x0, x1, *, n=10, scale=1, top=-3, bottom=None, seed=0, z=26, key="flake_s"):
    """Small flakes drifting down over x0..x1 from t0, staggered, each falling for ~3 s, until t1."""
    import random
    rnd = random.Random(seed)
    bottom = bottom if bottom is not None else s.H + 3
    flake = art(s, key, scale)
    t = t0
    k = 0
    while t < t1 - 0.5:
        x = rnd.uniform(x0, x1)
        dur = rnd.uniform(2.4, 3.6)
        s.glide(flake, [(t, x, top), (min(t1, t + dur), x + rnd.uniform(-3, 3), bottom)], z=z)
        k += 1
        t += max(0.15, (t1 - t0) / max(1, n * (t1 - t0) / 3.0))
    return k


def flicker(s, keys, t0, t1, x, y, z=20, every=0.25):
    """Alternate frames every `every` s."""
    t, i = t0, 0
    while t < t1 - 0.01:
        s.pic(keys[i % len(keys)], t, min(t1, t + every), x, y, z=z)
        t += every
        i += 1


def knocks(t0, t1):
    return [t for t in KNOCKS if t0 <= t < t1]


def frost_glass(s, w, h, frost, key="fz_frostglass"):
    """Frost on clear glass (transparent elsewhere): crystals creep in from the edges, frost 0..1."""
    import random

    def draw(d, im):
        rnd = random.Random(w * 17 + h)
        for y in range(h):
            for x in range(w):
                edge = min(x, y, w - 1 - x, h - 1 - y) / max(1, min(w, h) / 2)
                if rnd.random() < frost * (1.15 - edge) * 0.9:
                    d.point((x, y), fill=(150, 232, 255, 255) if rnd.random() < 0.6 else (255, 255, 255, 255))
    return s.drawn(f"{key}{w}x{h}f{round(frost * 100)}", w, h, draw)


def art_big(s, name, f=1.5, flip=False):
    """ART sprite drawn f times larger (fractional: each source pixel becomes a round(x*f)..round((x+1)*f) block)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    W, H = round(w * f), round(h * f)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([round(x * f), round(y * f), round((x + 1) * f) - 1, round((y + 1) * f) - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"fz_{name}x{round(f * 100)}{'f' if flip else ''}", W, H, draw)


def candle(s, f=2):
    """The funeral candle, f times its old 3x6 size (user 2026-12-04: "make it 2x the size"): wax, wick, two-tone flame."""
    w, h = 3 * f, 6 * f

    def draw(d, im):
        d.rectangle([f, 2 * f, 2 * f - 1, h - 1], fill=(240, 240, 250, 255))               # wax
        d.rectangle([f, 0, 2 * f - 1, f - 1], fill=(255, 210, 120, 255))                  # flame tip
        d.rectangle([f, f, 2 * f - 1, 2 * f - 1], fill=(255, 150, 40, 255))              # flame base
    return s.drawn(f"fz_candle{f}x", w, h, draw)
