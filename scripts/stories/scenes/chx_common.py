"""Shared pixel art, colours and timing for Jonas Brothers 'Coming Home This Christmas' ft. Kenny G (2026; the official
video from 'A Very Jonas Christmas Movie', 1:50 edit, song 110.3 s).

The video: a big city train station at Christmas - ticket machines, a Christmas market with peppermint swirls, garlands
and a giant red/green bauble tree, Nick in a camel overcoat, Joe in a brown shearling jacket, Kevin in green; a flash
mob of Santas, Kenny G playing sax by the tree (~74-84 s), an overhead shot of the crowd (~90-96 s), then a blue train
with a yellow stripe (PARIS / AMSTERDAM on its sign) that lifts off in gold sparks.
Colours (all new, >= 40 RGB from every earlier song): train blue, camel coat, peppermint pink, garland pine, brass,
deep Santa red, white.
Singers: Nick ("Lyrics - Singing Tree Female", JonasNick on Matrix - 1L) sings verse / pre alone; Joe ("... Male",
JonasJoe on Matrix - 2R) joins from the pre's second half; both through the choruses.

Song parts (Genius + phrases, bars ~1.97 s):
  intro 0-7.4 / verse 7.4-23.4 / pre 23.4-39.4 / chorus 1 39.4-55.3 / chorus 2 55.3-71.0 /
  sax break + chant 71.0-89.5 (Kenny G) / last chorus 89.5-104.0 (train) / outro 104.0-110.3.

`choruses(s)` returns the hook runs with the key names the generic prop scripts read: 'santa' = the 'coming'
words, 'town' = the 'home' words.
"""

import math
import random

INTRO = (0.0, 7.4)
VERSE = (7.4, 23.4)
PRE = (23.4, 39.4)
CH1 = (39.4, 55.3)
CH2 = (55.3, 71.0)
SAX = (71.0, 89.5)
SOLO = (71.6, 79.2)          # Kenny G alone (no voices)
CH3 = (89.5, 104.0)
OUTRO = (104.0, 110.3)
SPANS = [CH1, CH2, SAX, CH3]
PARTS = [("intro", INTRO), ("verse", VERSE), ("pre", PRE), ("ch1", CH1), ("ch2", CH2), ("sax", SAX), ("ch3", CH3),
         ("outro", OUTRO)]

TRAIN, CAMEL, PEPPER, PINE = (8, 104, 216), (200, 120, 72), (255, 112, 136), (8, 200, 104)
BRASS, SRED, WHITE = (216, 184, 8), (160, 32, 24), (255, 255, 255)
WARM = (255, 214, 140)       # lit windows
NAVY = (6, 26, 70)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Jonas-Brothers-Coming-Home-This-Christmas.story.json")

PAL = {"B": TRAIN, "b": (4, 52, 130), "C": WARM, "Y": BRASS, "y": (150, 120, 6), "W": WHITE, "w": (200, 210, 225),
       "R": SRED, "r": (110, 18, 14), "P": PEPPER, "G": PINE, "g": (4, 110, 56), "T": CAMEL, "t": (130, 74, 40),
       "k": (110, 112, 124), "K": (70, 72, 84), "O": (255, 140, 20), "o": (255, 200, 40), "N": NAVY,
       "S": (150, 90, 60), "s": (100, 56, 36)}

ART = {
    # the video's blue train (side view, heading right): nose car and a carriage, lit windows, brass stripe
    "nose": """
.bbbbbbbbbbbbbb......
bBBBBBBBBBBBBBBBB....
BCCCBBCCCBBCCCBBBBB..
BCCCBBCCCBBCCCBBBBWWB
BBBBBBBBBBBBBBBBBBBBBB
YYYYYYYYYYYYYYYYYYYYYY
WWWWWWWWWWWWWWWWWWWWW.
.kk..kk.......kk..kk..
""",
    "car": """
.bbbbbbbbbbbbbbbbbb.
bBBBBBBBBBBBBBBBBBBB
BCCCBBCCCBBCCCBBCCCB
BCCCBBCCCBBCCCBBCCCB
BBBBBBBBBBBBBBBBBBBB
YYYYYYYYYYYYYYYYYYYY
WWWWWWWWWWWWWWWWWWWW
.kk..kk......kk..kk.
""",
    # Kenny G's soprano-curve sax: mouthpiece top left, body down, bell opening up on the right
    "sax": """
.K........
.Yy.......
..Y.......
..YY......
..YYy.....
..YYY.....
..YYYy....
..YYYY....
..YyYY..YY
..YYYY.YYY
..YYyYYYYy
..YYYYYYY.
...YYYYY..
....YYY...
""",
    "note": """
..YYY
..Y.Y
..Y.Y
..Y..
YYY..
YYY..
""",
    "note2": """
..YYYYY
..Y...Y
..Y...Y
YYY.YYY
YYY.YYY
""",
    "suitcase": """
....kkk....
...k...k...
TTTTTTTTTTT
TtTTTTTTTtT
TtTPPTTGGtT
TtTPPTTGGtT
TtTTTYYTTtT
TtTTTTTTTtT
TTTTTTTTTTT
.k.......k.
""",
    "plane": """
.B.............
.BB............
.BBB....W......
WWWWWWWWWWWWWW.
.WCWCWCWCWCWWWW
.......WW......
......WW.......
""",
    "house": """
......R......
.....RRR..kk.
....RRRRR.kk.
...RRRRRRRRR.
..RRRRRRRRRRR
.RRRRRRRRRRRRR
..TTTTTTTTTT.
..TCCTTTTCCT.
..TCCTGGTCCT.
..TTTTGGTTTT.
..TTTTGYTTTT.
..TTTTGGTTTT.
""",
    "wreath": """
..GGGGG..
.GgGGGgG.
GG.....GG
Gg.....gG
GG.....GG
.GgRRRgG.
..GRRRG..
...R.R...
""",
    "heart": """
.PP...PP.
PPPP.PPPP
PPPPPPPPP
PPPPPPPPP
.PPPPPPP.
..PPPPP..
...PPP...
....P....
""",
    "star": """
....Y....
....Y....
...YYY...
YYYYYYYYY
.YYYYYYY.
..YYYYY..
..YY.YY..
.YY...YY.
.Y.....Y.
""",
    "flake": """
...W...
.W.W.W.
..WWW..
WWWBWWW
..WWW..
.W.W.W.
...W...
""",
    "candle": """
..o..
.oOo.
..O..
WWWWW
WPPPW
.PPP.
.PPP.
.PPP.
.PPP.
GPPPG
GgGgG
""",
    "moon": """
...WWWW.
..WWW...
.WWW....
WWWW....
WWWW....
WWWW....
.WWW....
..WWW...
...WWWW.
""",
    "gift": """
...Y...Y...
....Y.Y....
PPPPPYPPPPP
PPPPPYPPPPP
YYYYYYYYYYY
PPPPPYPPPPP
PPPPPYPPPPP
PPPPPYPPPPP
""",
    "gift2": """
..W.W..
...W...
BBBWBBB
WWWWWWW
BBBWBBB
BBBWBBB
""",
    "santahat": """
.......WW
.....RRWW
....RRR..
...RRRR..
..RRRRRR.
.RRRRRRR.
WWWWWWWWW
""",
    "tree": """
.....Y.....
....YYY....
.....G.....
....GPG....
...GGGGG...
....GGB....
...GYGGG...
..GGGGGPG..
...GGBGG...
..GGGGGGG..
.GPGGGYGGG.
GGGGBGGGGGG
.....t.....
....ttt....
""",
}


def rows_of(name):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


def art(s, name, scale=1, flip=False, recolor=None):
    """An ART sprite; recolor = {"P": "G", ...} swaps palette letters."""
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
    return s.drawn(f"chx_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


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
    return s.drawn(f"chx_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


def fit(s, name, maxw, fmax=2.5, fy=1.0, flip=False, recolor=None):
    """The sprite as big as fits `maxw` LEDs wide (at most fmax times)."""
    return art_big(s, name, min(fmax, maxw / len(rows_of(name)[0])), fy, flip, recolor)


def train(s, cars=2, scale=1, flip=False, sign=None):
    """Nose car + `cars` carriages in one picture (heading right; flip = heading left). sign: a word over car 1."""
    nose, car = rows_of("nose"), rows_of("car")
    parts = [car] * cars + [nose]
    w = sum(len(p[0]) for p in parts) + (len(parts) - 1)
    h = len(nose)

    def draw(d, im):
        x = 0
        for p in parts:
            for y, row in enumerate(p):
                for i, ch in enumerate(row):
                    if ch in PAL:
                        xx = (w - 1 - (x + i)) if flip else (x + i)
                        d.rectangle([xx * scale, y * scale, xx * scale + scale - 1, y * scale + scale - 1],
                                    fill=PAL[ch] + (255,))
            x += len(p[0]) + 1
    return s.drawn(f"chx_train{cars}_{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def clock(s, key, size, minute, hour=11, rim=TRAIN):
    """The station clock: white face, blue rim, hour marks, hands at `minute` (0-59) / `hour`."""
    def draw(d, im):
        c = (size - 1) / 2
        d.ellipse([0, 0, size - 1, size - 1], fill=rim + (255,))
        d.ellipse([1, 1, size - 2, size - 2], fill=(235, 238, 245, 255))
        for k in range(12):
            a = k * math.pi / 6
            d.point((round(c + (c - 2) * math.sin(a)), round(c - (c - 2) * math.cos(a))), fill=NAVY + (255,))
        for frac, ln, col in ((hour / 12 + minute / 720, c * 0.5, SRED), (minute / 60, c * 0.8, NAVY)):
            a = frac * 2 * math.pi
            d.line([(c, c), (c + ln * math.sin(a), c - ln * math.cos(a))], fill=col + (255,))
        d.point((round(c), round(c)), fill=BRASS + (255,))
    return s.drawn(f"chx_clock{key}_{size}_{minute}_{hour}", size, size, draw)


def swirl(s, size, phase):
    """A peppermint swirl lollipop (the station market's big swirls), turning: pink / white bands by angle."""
    def draw(d, im):
        c = (size - 1) / 2
        for y in range(size):
            for x in range(size):
                r = math.hypot(x - c, y - c)
                if r <= c:
                    a = math.atan2(y - c, x - c) + r * 0.45 + phase
                    col = PEPPER if math.sin(a * 3) > 0 else WHITE
                    d.point((x, y), fill=col + (255,))
    return s.drawn(f"chx_swirl{size}_{round(phase * 100)}", size, size, draw)


def hearth(s, w, h, frame):
    """A brick fireplace with flames (frame = flicker step): camel bricks, red mantel, orange/gold fire."""
    rnd = random.Random(frame)

    def draw(d, im):
        d.rectangle([0, 0, w - 1, 1], fill=SRED + (255,))                       # mantel
        d.rectangle([1, 2, w - 2, h - 1], fill=PAL["t"] + (255,))               # brick
        for y in range(3, h, 2):
            for x in range(1 + (y // 2) % 2, w - 1, 3):
                d.point((x, y), fill=CAMEL + (255,))
        ix0, ix1, iy0 = 3, w - 4, 4
        d.rectangle([ix0, iy0, ix1, h - 1], fill=(30, 10, 6, 255))              # the opening (dim, not black)
        for x in range(ix0, ix1 + 1 if frame < 99 else ix0):    # frame >= 99: unlit
            top = h - 2 - rnd.randint(1, max(2, (h - iy0) - 2))
            for y in range(top, h - 1):
                f = (y - top) / max(1, h - 1 - top)
                col = (255, 220, 60) if f > 0.6 else (255, 140, 20) if f > 0.25 else (220, 40, 10)
                d.point((x, y), fill=col + (255,))
        d.line([(ix0, h - 1), (ix1, h - 1)], fill=PAL["s"] + (255,))           # log
    return s.drawn(f"chx_hearth{w}x{h}_{frame}", w, h, draw)


def board(s, w, rows, key):
    """The station's departures board: navy panel, brass lettering (3x5 font), one row per (text, colour)."""
    from matrix_scenes import mb
    h = 2 + len(rows) * 7

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=NAVY + (255,))
        d.rectangle([0, 0, w - 1, h - 1], outline=(40, 70, 130, 255))
        for i, (text, col) in enumerate(rows):
            mb.blit_text(im, text, 2, 2 + i * 7, tuple(col) + (255,), 1)
    return s.drawn(f"chx_board{key}_{w}", w, h, draw)


def skyline(s, key, w, h, lit=0.45, seed=3):
    """City blocks (the train's view in): navy buildings, warm windows."""
    rnd = random.Random(seed)

    def draw(d, im):
        x = 0
        while x < w:
            bw, bh = rnd.randint(4, 8), rnd.randint(h // 2, h)
            d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=(36, 56, 120, 255))
            for yy in range(h - bh + 1, h - 1, 2):
                for xx in range(x + 1, x + bw - 1, 2):
                    if rnd.random() < lit:
                        d.point((xx, yy), fill=WARM + (255,))
            x += bw + rnd.randint(0, 1)
    return s.drawn(f"chx_sky{key}{w}x{h}_{round(lit * 100)}", w, h, draw)


def sky(s, key, top=(0, 6, 40), bot=(8, 40, 110), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def choruses(s):
    """Hook runs; 'coming' -> santa, 'home' -> town, under every key name the generic scripts read."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        santa = times(s, "coming", a, z)
        town = times(s, "home", a, z)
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


def lines(s):
    """Every title line: (a, b, t_home) from its 'coming' to its 'home' (+1.2 s hold)."""
    out = []
    for t in times(s, "home"):
        cc = [x for x in times(s, "coming") if t - 2.5 < x < t]
        if cc and (not out or cc[-1] - 0.1 > out[-1][1]):
            out.append((cc[-1] - 0.1, min(t + 1.2, s.cues.duration - 0.3), t))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def part_of(t):
    for name, (a, b) in PARTS:
        if a <= t < b:
            return name
    return "outro"
