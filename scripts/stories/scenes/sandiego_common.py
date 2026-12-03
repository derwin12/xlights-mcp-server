"""Shared pixel art and timing for Jason Mraz 'Snow in San Diego' (lyric video, 3:22).

The video: Jason in a tweed newsboy cap and dark green shirt in front of a red velvet curtain, lyric lines fading in,
a few drifting snowflakes; the gold script title card at both ends.
The song (never quote it): a sunny beach town that never sees snow; the hook - his love lasts until it snows in San
Diego (and in Acapulco) - i.e. forever. Stories: the beach at Christmas - palm trees with lights, surf, sand, the sun
in a Santa hat - and the impossible snow finally falling on it (a snowman in sunglasses, a surfing Santa), ending in
red / green / gold with a heart.

`choruses(s)` = the hook runs (snow ... San Diego), with Opalite's key names for the copied generic prop scripts.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []      # filled in from the timing (see choruses); hand-set spans override
_SPANS_FILE = Path(__file__).with_name("sandiego_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]

PAL = {"R": (230, 20, 20), "r": (130, 0, 10), "P": (255, 120, 190), "G": (20, 190, 50),
       "g": (0, 110, 30), "Y": (255, 220, 40), "y": (200, 130, 0), "W": (255, 255, 255), "w": (190, 200, 220),
       "B": (120, 75, 35), "b": (70, 40, 20), "O": (255, 110, 10), "o": (170, 60, 10), "K": (20, 18, 24),
       "k": (70, 68, 78), "S": (240, 200, 120), "s": (200, 150, 80), "C": (120, 210, 255), "T": (0, 190, 175),
       "t": (0, 110, 120), "E": (250, 200, 160), "D": (30, 90, 220), "d": (15, 45, 140), "V": (200, 60, 255),
       "N": (30, 30, 40), "L": (255, 80, 60), "Q": (255, 245, 170)}

SUN, SEA, SAND, CORAL = (255, 200, 30), (0, 192, 176), (240, 200, 120), (255, 80, 48)
RED, GREEN, WHITE, GOLD = (230, 0, 24), (0, 176, 48), (255, 255, 255), (255, 192, 64)
ICE, DEEP, CREAM = (192, 232, 255), (150, 0, 16), (255, 230, 180)
NIGHT = (6, 4, 18)
DAY_TOP, DAY_BOT = (20, 110, 235), (140, 215, 255)
DUSK_TOP, DUSK_BOT = (40, 30, 120), (255, 120, 70)
SNOW_TOP, SNOW_BOT = (40, 60, 110), (170, 190, 220)
# names the copied Opalite / Happy Boy prop scripts expect
TEAL, LAV, AQUA, PINK, CYAN, PURPLE, ORANGE = SEA, (180, 160, 255), (120, 230, 255), (255, 120, 190), ICE, \
    (130, 90, 255), SEA
SKY, SP_ORANGE, BROWN = (90, 180, 255), WHITE, (140, 85, 40)   # no orange on the props (user 2026-12-03)
OPAL = (SEA, SUN, RED, ICE, WHITE)

ART = {
    # palm tree wrapped in Christmas lights
    "palm": """
..GG....GG...
.G..GGGG..G..
G..GGgGGG..G.
..G..BB..G...
.G...BR...G..
.....BB......
.....YB......
.....BB......
.....BG......
.....BB......
.....RB......
.....BB......
....BBBB.....""",
    "palm2": """
..GG....GG...
.G..GGGG..G..
G..GGgGGG..G.
..G..BB..G...
.G...BY...G..
.....BB......
.....GB......
.....BB......
.....BR......
.....BB......
.....YB......
.....BB......
....BBBB.....""",
    # snowman in sunglasses with a red scarf
    "snowman": """
...KKK...
...KKK...
..KKKKK..
..WWWWW..
..KKWKK..
..WWOWW..
...WWW...
..RRRRR..
.WWWWRWW.
WWWWWRWWW
WWWKWWWWW
WWWWWWWWW
.WWWKWWW.
..WWWWW..""",
    # the sun: a round disc with rays, no face (user 2026-12-03: no smiley-emoji look); fills its 10x10 box
    "sun": """
....YY....
.Y..YY..Y.
..YYYYYY..
..YQQQQY..
YYYQQQQYYY
YYYQQQQYYY
..YQQQQY..
..YYYYYY..
.Y..YY..Y.
....YY....""",
    # surfing Santa on a board
    "surfer": """
.....WW...
...RRRW...
..RRRR....
..EEEE....
..WWWW....
.RRRRRR...
E.RRRR.E..
..RRRR....
..KKKK....
..R..R....
.KK..KK...
LLLLLLLLLL
.LLLLLLLL.""",
    # one wave crest
    "wave": """
.....WWW....
...WWTTTW...
..WTTTTTTW..
.TTTTttTTTT.
TTTttttttTTT""",
    # VW bus with a Christmas tree on the roof
    "bus": """
........G.........
.......GGG........
......GGGGG.......
....BBBBBBBB......
.TTTTTTTTTTTTTTT..
.TCCTCCTCCTCCTCCT.
WWWWWWWWWWWWWWWWWY
WWWWWWWWWWWWWWWWWW
TTTTTTTTTTTTTTTTTT
.TKKTTTTTTTTTKKTT.
..KK.........KK...""",
    # crab in a Santa hat
    "crab": """
....WRR....
....RRRR...
...WWWWW...
.L..K.K..L.
LL.LLLLL.LL
.LLLLLLLLL.
..LLLLLLL..
.L.L...L.L.""",
    # beach umbrella
    "umbrella": """
....RWRWR....
..RRWWRRWWR..
.RRRWWRRRWWR.
RRRRWWRRRRWWR
......B......
......B......
......B......
......B......
......B......""",
    "sandcastle": """
.R.....R.....
SSS...SSS....
SsS...SsS....
SSSSSSSSSSS..
SSsSSKSSsSS..
SSSSSKSSSSS..""",
    "flake": """
..W.W..
W..W..W
.W.W.W.
..WWW..
WWWCWWW
..WWW..
.W.W.W.
W..W..W
..W.W..""",
    "flake_s": """
.W.
WCW
.W.""",
    "surfboard": """
..L..
.LWL.
.LWL.
LLWLL
LLWLL
LLWLL
LLWLL
.LWL.
..L..""",
    "seagull": """
WW...WW
..W.W..
...W...""",
    "gull2": """
.......
WWW.WWW
...W...""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "box": """
..Y.Y..
...Y...
RRRYRRR
RRRYRRR
YYYYYYY
RRRYRRR
RRRYRRR""",
    "box_g": """
..R.R..
...R...
GGGRGGG
GGGRGGG
RRRRRRR
GGGRGGG
GGGRGGG""",
    "santa": """
.......WW
....RRRWW
...RRRR..
..RRRRR..
WWWWWWWW.""",
    "flipflops": """
.T....T..
TTT..TTT.
TKT..TKT.
TTT..TTT.
TTT..TTT.
.T....T..""",
    # a thermometer that never gets cold
    "thermo": """
.www.
.wRw.
.wRw.
.wRw.
.wRw.
.wRw.
.wRw.
RRRRR
RRRRR
.RRR.""",
    "thermo_cold": """
.www.
.w.w.
.w.w.
.w.w.
.w.w.
.wDw.
.wDw.
DDDDD
DDDDD
.DDD.""",
    # the lighthouse on the point
    "lighthouse": """
...Y...
..KKK..
..WWW..
..RRR..
..WWW..
.RRRRR.
.WWWWW.
.RRRRR.
WWWWWWW""",
    "cactus": """
..G..
..G.G
G.G.G
G.GGG
GGG..
..G..
..G..""",
    "candle": """
..Y..
.YOY.
..W..
.WWW.
.WWW.
.WWW.
.WWW.
wwwww""",
    # him: tweed cap, green shirt, jeans (the video's look)
    "guy": """
..BsBsB..
.BBBBBBB.
..EEEEE..
..EKEKE..
..EEEEE..
...EEE...
.ggggggg.
ggggggggg
E.ggggg.E
..ggggg..
..ddddd..
..dd.dd..
..dd.dd..
.KKK.KKK.""",
    # her: long dark hair, red dress
    "girl": """
...bbb...
..bbbbb..
.bbEEEbb.
.bEKEKEb.
.bEEEEEb.
.bbEEEbb.
.bRRRRRb.
.RRRRRRR.
E.RRRRR.E
..RRRRR..
.RRRRRRR.
RRRRRRRRR
...E.E...
..KK.KK..""",
    "ball": """
.RWWT.
RRWWTT
YYYWWW
YYYWWW
.DDWW.""",
    "snowball": """
.WW.
WWWW
WWWW
.WW.""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
}


import math

from PIL import Image


def sun_image(n):
    """A pixel sun filling n x n, placed pixel by pixel so it stays symmetric at 10 and 20 px: a disc shading from a
    white-hot centre through yellow to deep gold, 2-px rays on the axes, 1-px rays on the diagonals with a gap."""
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    px = im.load()
    c = (n - 1) / 2
    big = n >= 16
    R = n * (0.25 if big else 0.27)
    gap = 1.5 if big else 0.9
    for y in range(n):
        for x in range(n):
            dx, dy = x - c, y - c
            d = math.hypot(dx, dy)
            col = None
            if d <= R:
                f = d / R
                col = (255, 253, 225) if f < 0.4 else (255, 236, 100) if f < 0.72 else (255, 205, 35)
                if big and f >= 0.88:
                    col = (240, 165, 15)
            elif d >= R + gap:
                if min(abs(dx), abs(dy)) < 1 and d <= n / 2:                         # axis rays, 2 px wide
                    col = (255, 215, 40) if d < R + gap + (3 if big else 1) else (255, 190, 25)
                elif abs(abs(dx) - abs(dy)) < (1.1 if big else 0.1) and d <= (n / 2 - 0.4) * 1.25:  # diagonal rays
                    col = (255, 200, 30)
            if col:
                px[x, y] = col + (255,)
    return im


def art(s, name, scale=1, flip=False):
    if name == "sun":             # drawn, not ASCII (user 2026-12-03: "more like a sun", not the smiley)
        n = 10 * scale
        return s.drawn(f"sd_sun{scale}", n, n, lambda d, im: im.paste(sun_image(n)))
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
    return s.drawn(f"sd_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def sky(s, key, top=DAY_TOP, bot=DAY_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def beach(s, w, h, sea_rows=None, snowy=False):
    """Sea over sand: w x h, the waterline 40% down, foam on the shore; snowy=True dusts the sand white."""
    sea_rows = sea_rows if sea_rows is not None else max(2, round(h * 0.4))

    def draw(d, im):
        for y in range(h):
            if y < sea_rows:
                f = y / max(1, sea_rows - 1)
                col = (int(0 + 20 * f), int(110 + 80 * f), int(170 + 10 * f))
            else:
                col = (245, 245, 250) if snowy and (y - sea_rows) % 2 == 0 else SAND
            d.line([(0, y), (w - 1, y)], fill=col + (255,))
        for x in range(0, w, 3):
            d.point((x + (x // 3) % 2, sea_rows), fill=(255, 255, 255, 255))
    return s.drawn(f"sd_beach{w}x{h}{'s' if snowy else ''}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def _auto_spans(s):
    """Hook runs: each 'diego' (and 'acapulco') marks a hook line; lines < 9 s apart join into one run that starts
    ~2 bars before its first hook word."""
    c = s.cues
    hooks = sorted(times(s, "diego") + times(s, "acapulco"))
    runs = []
    for t in hooks:
        if runs and t - runs[-1][1] < 9.0:
            runs[-1][1] = t
        else:
            runs.append([t, t])
    out = []
    for a, b in runs:
        bars = [x for x in c.bars_in(max(0, a - 7), a)]
        start = bars[-2] if len(bars) >= 2 else max(0.4, a - 4)
        out.append((start, min(c.duration - 1, b + 2.0)))
    return out


def choruses(s):
    c = s.cues
    spans = SPANS or _auto_spans(s)
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        snow = times(s, "snow", a, z)
        diego = times(s, "diego", a, z) + times(s, "acapulco", a, z)
        bars = c.bars_in(a, z) or [a]
        light = snow[0] if snow else (words[0] if words else c.beat_after(a + 0.2))
        onyx = snow[1] if len(snow) > 1 else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = diego[-1] if diego and diego[-1] > opal1 + 0.5 else (words[-1] if words and words[-1] > opal1 + 1
                                                                    else bars[-1])
        out.append(dict(a=a, z=z, words=words, snow=snow, diego=sorted(diego), lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=snow, happy=snow, boys=sorted(diego)))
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


def snowfall(s, t0, t1, x0, x1, *, n=10, scale=1, top=-3, bottom=None, seed=0, z=26):
    """Small flakes drifting down over x0..x1 from t0, staggered, each falling for ~3 s, until t1."""
    import random
    rnd = random.Random(seed)
    bottom = bottom if bottom is not None else s.H + 3
    flake = art(s, "flake_s", scale)
    t = t0
    k = 0
    while t < t1 - 0.5:
        x = rnd.uniform(x0, x1)
        dur = rnd.uniform(2.4, 3.6)
        s.glide(flake, [(t, x, top), (min(t1, t + dur), x + rnd.uniform(-3, 3), bottom)], z=z)
        k += 1
        t += max(0.15, (t1 - t0) / max(1, n * (t1 - t0) / 3.0))
    return k
