"""Shared pixel art, colours and timing for Boney M. 'Rivers of Babylon' (2026; the 1978 Caribbean video, 3:39).

The video: a white schooner under sail on a turquoise sea, fishermen hauling nets and a pole on the shore, a woman with
a fruit basket on her head, a steel-drum player in a rasta shirt, the band singing on an outdoor stage, palms and
sugar cane, a crowd clapping. The song's own pictures: a river under palms, a far-off city on a hill (gold domes,
a star over it), the stepped tower of a foreign land, a lyre (the song asked for), tears / rain, chains breaking.
Colours (all new, >= 40 RGB from every earlier song): sea green, river blue, palm green, steel-drum vermilion,
sun lime-gold, hibiscus, white.

Timing (PARTS / SPANS) is set from the song's Sections track once the build has run - see PARTS below.
`choruses(s)` returns the hook runs with the key names the generic prop scripts read: 'santa' = the 'rivers'
words, 'town' = the 'babylon' / 'zion' words.
"""

import math
import random

SEA, RIVER, PALM = (16, 232, 160), (0, 80, 160), (72, 152, 24)
VERM, SUN, HIB, WHITE = (216, 80, 32), (216, 232, 24), (248, 80, 104), (255, 255, 255)
NIGHT = (4, 14, 46)
SAND = (232, 196, 120)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Boney-M-Rivers-Of-Babylon.story.json")

PAL = {"S": SEA, "s": (8, 130, 96), "B": RIVER, "b": (0, 40, 96), "G": PALM, "g": (36, 90, 12),
       "V": VERM, "v": (140, 44, 16), "Y": SUN, "y": (150, 160, 10), "H": HIB, "W": WHITE, "w": (196, 206, 214),
       "T": (150, 92, 44), "t": (96, 56, 26), "D": SAND, "d": (170, 130, 70), "K": (90, 92, 104),
       "k": (56, 58, 66), "O": (255, 150, 30), "R": (210, 20, 30), "N": NIGHT, "C": (255, 226, 150)}

ART = {
    # the video's white schooner (heading right): two masts, three sails, brown hull, red waterline
    "boat": """
.....W.....W.......
....WW....WW.......
...WWW...WWW.......
..WWWW..WWWW...W...
.WWWWW.WWWWW..WW...
WWWWWW.WWWWW.WWW...
.....T.....T..T....
TTTTTTTTTTTTTTTTTTT
.tTTTTTTTTTTTTTTTt.
..RRRRRRRRRRRRRRR..
""",
    "palm": """
..GG....GG..
.GGGG..GGGG.
GG..GGGG..GG
G..GGGGGG..G
..GG.TT.GG..
.G...TT...G.
.....TT.....
.....TT.....
.....tT.....
.....Tt.....
.....TT.....
....TTTT....
""",
    # steel pan, seen from the side at a tilt: rasta bands on the skirt, two sticks
    "drum": """
W..........W
.W........W.
..wwwwwwww..
.wKKKKKKKKw.
wKkKKKkKKKKw
.wwwwwwwwww.
.RRRRRRRRRR.
.YYYYYYYYYY.
.GGGGGGGGGG.
.RRRRRRRRRR.
..k......k..
.k........k.
""",
    "fish": """
...SSSS....S
.SSSSSSSS.SS
SWkSSSSSSSSS
SSSSSSSSSSSS
.sSSSSSSS.SS
...ssss....s
""",
    "basket": """
..G.R..O.Y..
.RRGOOYYRRG.
DDDDDDDDDDDD
.DdDdDdDdDd.
.dDdDdDdDdD.
..DdDdDdDd..
...DDDDDD...
""",
    # the stepped tower of the strange land (sand terraces, a dark door, a small shrine on top)
    "tower": """
........DD........
.......dDDd.......
......DDDDDD......
.....dddddddd.....
....DDDDDDDDDD....
...DDDDDkkDDDDD...
..dddddddddddddd..
.DDDDDDDDDDDDDDDD.
DDDDDDDkkkkDDDDDDD
DDDDDDDkkkkDDDDDDD
""",
    # the far city on its hill: walls, gold domes, a tower; a star goes over it in the scenes
    "city": """
.......Y..........
......YYY.....W...
.....YYYYY...WW...
.....YYYYY...WW...
..W..WWWWW...WW...
.WWW.WCWCW.WWWWWW.
.WCW.WWWWW.WCWWCW.
WWWWWWWWWWWWWWWWWW
WCWWCWWCWWWCWWCWWW
WWWWWWWWWWWWWWWWWW
""",
    "lyre": """
Y..........Y
YY........YY
.Y........Y.
.YYYYYYYYYY.
.Y.W.W.W.WY.
.Y.W.W.W.WY.
..YW.W.W.Y..
..YW.W.W.Y..
...YW.W.Y...
...YYYYYY...
....yyyy....
""",
    "note": """
..YYY
..Y.Y
..Y.Y
..Y..
YYY..
YYY..
""",
    "heart": """
.HH...HH.
HHHH.HHHH
HHHHHHHHH
HHHHHHHHH
.HHHHHHH.
..HHHHH..
...HHH...
....H....
""",
    "cloud": """
....www.....
..wwwwwww...
.wwwwwwwwww.
wwwwwwwwwwww
.wwwwwwwwww.
""",
    "drop": """
.B.
BBB
BSB
.B.
""",
    "chain": """
.ww..ww..ww..ww.
w..ww..ww..ww..w
w..ww..ww..ww..w
.ww..ww..ww..ww.
""",
    "chainL": """
.ww..ww.
w..ww..w
w..ww..w
.ww..ww.
""",
    "sun": """
...Y..Y..Y...
....Y.Y.Y....
.Y..YYYYY..Y.
..YYYYYYYYY..
...YYYYYYY...
YYYYYYYYYYYYY
...YYYYYYY...
..YYYYYYYYY..
.Y..YYYYY..Y.
....Y.Y.Y....
""",
    "moon": """
..WWW.
.WWW..
WWW...
WWW...
WWW...
.WWW..
..WWW.
""",
    "star": """
....Y....
....Y....
...YYY...
YYYYYYYYY
.YYYWYYY.
..YYYYY..
..YY.YY..
.YY...YY.
""",
    "candle": """
...O...
..OYO..
..YCY..
...Y...
..WWW..
..WWW..
..WWW..
..WWW..
..WWW..
.DDDDD.
""",
    "hibiscus": """
..H.H..
.HHHHH.
HHHYHHH
.HHHHH.
..HGH..
...G...
""",
    "wave": """
...SSS......SSS...
..S...S....S...S..
SS.....SSSS.....SS
""",
}


def rows_of(name):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


def art(s, name, scale=1, flip=False, recolor=None):
    """An ART sprite; recolor = {"S": "B", ...} swaps palette letters."""
    rows = rows_of(name)
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    w, h = len(rows[0]), len(rows)
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"rob_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, fy=1.0, flip=False, recolor=None):
    """ART sprite drawn f times larger (fractional), fy times taller again (mega-tree pixels sit closer vertically)."""
    rows = rows_of(name)
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    w, h = len(rows[0]), len(rows)
    g = f * fy
    W, H = round(w * f), round(h * g)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=PAL[ch] + (255,))
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))
    return s.drawn(f"rob_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


def fit(s, name, maxw, fmax=2.5, fy=1.0, flip=False, recolor=None):
    """The sprite as big as fits `maxw` LEDs wide (at most fmax times)."""
    return art_big(s, name, min(fmax, maxw / len(rows_of(name)[0])), fy, flip, recolor)


def sky(s, key, top=NIGHT, bot=(10, 50, 120), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"rob_{key}{W}x{H}", W, H, draw)


def water(s, w, h, phase, deep=RIVER, light=SEA, key="w"):
    """Rolling water: a deep band with light crests moving by `phase` (0..1 = one wavelength)."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=deep + (255,))
        for x in range(w):
            y = round((h / 3) * (1 + math.sin((x / 6 + phase) * 2 * math.pi)) / 2)
            d.point((x, y), fill=light + (255,))
            if y + 2 < h and (x + round(phase * 12)) % 7 == 0:
                d.point((x, min(h - 1, y + 2)), fill=WHITE + (255,))
    return s.drawn(f"rob_{key}{w}x{h}_{round(phase * 100)}", w, h, draw)


def sunset(s, w, h, key="sunset"):
    """The video's evening sea: hibiscus-to-gold sky over a dark sea line."""
    def draw(d, im):
        for y in range(h):
            f = y / max(1, h - 1)
            if f < 0.7:
                g = f / 0.7
                col = tuple(int(HIB[i] * (1 - g) * 0.6 + SUN[i] * g * 0.8) for i in range(3))
            else:
                col = (0, 40, 90)
            d.line([(0, y), (w - 1, y)], fill=col + (255,))
    return s.drawn(f"rob_{key}{w}x{h}", w, h, draw)


def stars_bg(s, w, h, seed=1, n=None):
    rnd = random.Random(seed)

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=NIGHT + (255,))
        for _ in range(n or max(4, w * h // 40)):
            d.point((rnd.randrange(w), rnd.randrange(h)), fill=(200, 210, 255, 255))
    return s.drawn(f"rob_stars{w}x{h}_{seed}", w, h, draw)


# ---------------------------------------------------------------- timing

INTRO = VERSE1 = CH1 = VERSE2 = CH2 = BRIDGE = CH3 = OUTRO = (0.0, 0.0)
PARTS = []
SPANS = []


def set_parts(parts):
    """parts = [(name, (a, b)), ...] in order; names: intro / ch1 / v1 / ch2 / v2 / ch3 / ... / outro."""
    global PARTS, SPANS
    PARTS = list(parts)
    SPANS = [ab for n, ab in PARTS if n.startswith("ch")]


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def choruses(s):
    """Hook runs; 'rivers' -> santa, 'babylon' / 'zion' -> town, under every key name the generic scripts read."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        santa = times(s, "river", a, z)
        town = sorted(times(s, "babylon", a, z) + times(s, "zion", a, z))
        bars = c.bars_in(a, z) or [a]
        light = santa[0] if santa else (words[0] if words else c.beat_after(a + 0.2))
        onyx = town[0] if town else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = town[-1] if town and town[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=town, merry=santa, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=santa, happy=santa, boys=town, snow=town,
                        diego=town, thunder=town, strike=town, low=town, drink=town,
                        frosty=santa, thump=town, santa=santa, town=town, kiss=light, stars=sky2, arms=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def part_of(t):
    for name, (a, b) in PARTS:
        if a <= t < b:
            return name
    return "outro"


# the 1978 video edit (219 s), from the vocal stem's phrase grid (2 bars ~4.1 s at 117 BPM) - see
# F:/ShowFolderAI/SongWork/Boney-M-Rivers-Of-Babylon/fix_from_genius.py
set_parts([("intro", (0.0, 20.4)), ("ch1", (20.4, 53.4)), ("v1", (53.4, 89.4)), ("inst1", (89.4, 105.0)),
           ("br1", (105.0, 141.5)), ("ch2", (141.5, 158.5)), ("inst2", (158.5, 175.0)), ("ch3", (175.0, 214.0)),
           ("outro", (214.0, 219.0))])
