"""Shared pixel art and timing for Gene Autry 'Frosty The Snowman' (the 2026 official animated video, 174 s).

The video, a pastel storybook: three kids (yellow hood + mustard scarf, green bobble hat, brown cap + navy scarf) roll
snowballs and build a snowman; the black top hat with a holly sprig goes on and Frosty comes alive in gold sparkles.
They play in the snow; a bunny, an owl, a horse at the fence, a robin on a branch and a deer look on. The hot sun;
over the red-brick bridge to the pink-brick village with a broom, a traffic cop and a car; back over the bridge, the
animals again, and the goodbye - the kids wave and Frosty walks off over the far hill.
Song parts (word timing): intro 0-6, verse 6-26 (building him), 28.6-49.8 the magic hat / he comes alive,
instrumental 50-95, 95-129 the sun / the village / the traffic cop, 129-143 goodbye, 145-161 the magic again,
162-172.6 the thumpety-thump finale.
Scenes are objects and animals from the video (no faces on bodies except the snowman's own coal face).

`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("gaf_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]
DEFAULT_SPANS = [(28.6, 49.8), (105.8, 129.3), (145.0, 172.6)]

# song parts (word timing, fixed.json)
INTRO = (0.0, 6.0)
VERSE1 = (6.0, 25.8)       # building him: pipe, button nose, coal eyes
MAGIC = (28.6, 49.8)       # the magic hat - he comes alive, dances, plays
BREAK = (50.0, 95.0)       # the long instrumental: the video's woodland animals
VERSE2 = (95.0, 129.3)     # the hot sun, running to the village with the broomstick, the traffic cop
GOODBYE = (129.3, 143.0)   # goodbye, don't cry, back again
FINAL = (145.0, 172.6)     # the magic again, then the thumpety-thump finale over the hills

# this song's own colours (story.json uses the same hexes; >= 42 RGB from every earlier song)
SKY, SCARF, HOLLY, MUSTARD = (126, 182, 212), (206, 54, 84), (48, 138, 96), (214, 194, 48)
COAT, TOWN, FROST, NAVY = (132, 78, 48), (228, 142, 156), (230, 222, 237), (36, 66, 122)
WHITE, SNOW = (255, 255, 255), (246, 249, 255)
CARROT = (240, 130, 40)
# names the copied prop scripts expect
RED, GREEN, GOLD, BLUE, DEEP, ICE, TEAL, LAV, PINK = SCARF, HOLLY, MUSTARD, SKY, NAVY, FROST, SKY, FROST, TOWN
AMBER, INDIGO, NEONY, PINE, STEEL, VIOLET = MUSTARD, NAVY, MUSTARD, HOLLY, SKY, TOWN
NEON, BEER, WHISKEY, STAGE, DENIM, BOTTLE = TOWN, MUSTARD, COAT, NAVY, SKY, HOLLY

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Gene-Autry-Frosty-The-Snowman.story.json")

PAL = {"H": (72, 74, 94), "h": (110, 112, 134), "W": SNOW, "w": (176, 200, 228), "K": (20, 20, 26), "k": (64, 64, 76),
       "R": SCARF, "r": (140, 30, 56), "G": HOLLY, "g": (24, 90, 60), "Y": MUSTARD, "y": (150, 132, 20),
       "O": CARROT, "o": (190, 90, 20), "N": COAT, "n": (84, 48, 26), "T": (200, 150, 100), "t": (150, 104, 66),
       "B": SKY, "b": (80, 130, 170), "D": NAVY, "d": (20, 36, 70), "P": TOWN, "p": (170, 90, 104),
       "F": (255, 236, 160), "S": (255, 205, 175), "s": (225, 160, 130), "C": (250, 250, 255), "M": (190, 190, 205)}

ART = {
    # Frosty, full body: three snowballs, top hat with holly, coal face, carrot, striped scarf, coal buttons
    "frosty": """
....HHHHH....
....HhHHH....
....HHHGR....
..hhhhhhhhh..
....WWWWW....
...WKWWWKW...
...WWWOOWW...
...WKWWWKW...
....WKKKW....
..RRRRRRRRR..
..WRWRWRWRWR.
..WWWWKWWWR..
.WWWWWWWWWWR.
.WWWWWKWWWWW.
.wWWWWWWWWWw.
..wWWWWWWWw..
.WWWWWWWWWWW.
WWWWWWWWWWWWW
WWWWWWKWWWWWW
WWWWWWWWWWWWW
wWWWWWWWWWWWw
.wwWWWWWWWww.""",
    # the black top hat with the holly sprig
    "hat": """
..HHHHHHH..
..HhHHHHH..
..HhHHHHH..
..HHHHHHH..
..HHHHGGR..
..ddddddd..
hhhhhhhhhhh
.hhhhhhhhh.""",
    # a rolling snowball
    "ball": """
..WWWW..
.WWWWWW.
WWWWWWWW
WWWWWWWW
WWWWWWWw
WWWWWWww
.wWWWww.
..wwww..""",
    # the hot sun (orange-gold rings, as in the video)
    "sun": """
....YY.YY....
..Y..YYY..Y..
...YYYYYYY...
.Y.YFFFFFY.Y.
..YFFOOOFFY..
YYYFOOOOOFYYY
.YYFOOFOOFYY.
YYYFOOOOOFYYY
..YFFOOOFFY..
.Y.YFFFFFY.Y.
...YYYYYYY...
..Y..YYY..Y..
....YY.YY....""",
    # the bunny sitting in the snow, ears up
    "bunny": """
..TT.TT...
..TS.TS...
..TS.TS...
..TT.TT...
.TTTTTT...
.TKTTKT...
.TTSSTT...
..TTTT....
.TTTTTTT..
TTTTTTTTWW
TTTTTTTTWW
.TT.TT.T..""",
    # the owl on a branch
    "owl": """
.N.....N.
.NNNNNNN.
NFFNNNFFN
NFKFNFKFN
NNFFOFFNN
.NNTTTNN.
.NTnTnTN.
.NTTTTTN.
.NTnTnTN.
..NNNNN..
nnnOnOnnn""",
    # the robin on a twig
    "robin": """
...NNN...
..NNKNN..
..NNNNNO.
.NRRRRN..
.RRRRRRN.
.RRRRRRNN
..RRRRN.N
...NNN...
nnnnKnKnn""",
    # the fawn: spotted back, white tail
    "deer": """
.N.N........
.NNN........
NNKNN.......
.NNNN.......
..NN........
..NNNNNNNNN.
..NWNNWNNWNW
..NNNNNNNNN.
..N.N...N.N.
..N.N...N.N.
..n.n...n.n.""",
    # the chestnut horse with a cream mane
    "horse": """
.........NN...
........NFNN..
.......NFNKNN.
......NFNNNNNN
.....NFNN...nn
NNNNNNNNN.....
NNNNNNNNN.....
NNNNNNNNN.....
.N.N...N.N....
.N.N...N.N....
.n.n...n.n....""",
    # the broomstick
    "broom": """
....N
....N
....N
....N
....N
....N
...nN
..YYYY
.YYYYYY
.YyYyYY
YyYyYyYY""",
    # the traffic cop's STOP paddle
    "stop": """
..RRRRR..
.RRRRRRR.
RRWRWRWRR
RRWRWRWRR
RRRRRRRRR
.RRRRRRR.
..RRRRR..
....k....
....k....
....k....""",
    # a little round car (navy, as in the village scene)
    "car": """
....DDDDD.....
...DBBDBBD....
DDDDDDDDDDDDD.
DDDDDDDDDDDDDF
DkkDDDDDDkkDD.
.kMk....kMk...
..k......k....""",
    # the three kids, head and shoulders (yellow hood, green bobble hat, brown cap)
    "kid1": """
..R...
.YYYY.
YYSSYY
YSKSKY
.SSSS.
YYYYYY
YYyYYY
YYYYYY
.D..D.""",
    "kid2": """
..W...
.GGGG.
GGGGGG
.SKSK.
.SSSS.
GGGGGG
GYGGYG
GGGGGG
.D..D.""",
    "kid3": """
.NNNN.
NNNNNN
.NSSNN
.SKSKS
.SSSS.
DDDDDD
KKKKKK
KKKKKK
.K..K.""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "flake": """
..W..
W.W.W
.WWW.
W.W.W
..W..""",
    "sparkle": """
...F...
...F...
..FYF..
FFYWYFF
..FYF..
...F...
...F...""",
    "foot": """
.bb.
bBBb
bBBb
.bb.""",
    "note": """
...WW
...WW
...W.
...W.
.WWW.
WWWW.
.WW..""",
    "holly": """
GG..GG.
GGGRGGG
.GGRGG.
..RRR..""",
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
    return s.drawn(f"gaf_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, flip=False, fy=1.0):
    """ART sprite drawn f times larger (fractional scale); fy stretches it taller (1.5 = 50% taller, same width)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    g = f * fy
    W, H = round(w * f), round(h * g)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=PAL[ch] + (255,))
    tall = f"t{round(fy * 100)}" if fy != 1.0 else ""
    return s.drawn(f"gaf_{name}x{round(f * 100)}{tall}{'f' if flip else ''}", W, H, draw)


def sky(s, key, top=(70, 120, 170), bot=(200, 225, 245), w=None, h=None):
    """A vertical gradient backdrop (default: the video's pastel winter sky)."""
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def snowfield(s, key, rows=6, w=None):
    """White rolling snow ground `rows` tall with a soft blue shadow line."""
    W = w or s.W

    def draw(d, im):
        import math
        for x in range(W):
            top = round(1 + math.sin(x / 5.0) * 1.0)
            d.line([(x, top), (x, rows - 1)], fill=SNOW + (255,))
            d.point((x, min(rows - 1, top + 2)), fill=(214, 228, 245, 255))
    return s.drawn(f"{key}{W}x{rows}", W, rows, draw)


def pines(s, key, w=None, h=8, color=(60, 90, 120)):
    """A row of distant blue-grey pines (the video's tree line)."""
    W = w or s.W

    def draw(d, im):
        x = 0
        k = 0
        while x < W + 4:
            th = h - (k % 3)
            for yy in range(th):
                half = (yy * 3) // th + 0
                d.line([(x - half, h - th + yy), (x + half, h - th + yy)], fill=color + (255,))
            x += 4 + (k % 2)
            k += 1
    return s.drawn(f"{key}{W}x{h}", W, h, draw)


def snowfall(s, a, b, n=10, z=40, every=0.7, color=SNOW):
    """Light falling snow: single-pixel flakes drifting down the whole height."""
    W, H = s.W, s.H
    dot = s.drawn(f"gaf_dot{color[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=color + (255,)))
    t, k = a, 0
    while t < b - 1.0:
        x = (k * 7 + 3) % max(1, W)
        dur = min(b - t, 2.5 + (k % 3) * 0.8)
        s.glide(dot, [(t, x, -1), (t + dur, x + (1 if k % 2 else -1), H + 1)], z=z)
        t += every / max(1, n / 10)
        k += 1


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def choruses(s):
    c = s.cues
    spans = SPANS or DEFAULT_SPANS
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        frosty = times(s, "frosty", a, z)
        thump = times(s, "thump", a, z)
        bars = c.bars_in(a, z) or [a]
        light = frosty[0] if frosty else (words[0] if words else c.beat_after(a + 0.2))
        onyx = thump[0] if thump else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = frosty[-1] if frosty and frosty[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=frosty, merry=frosty, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=frosty, happy=frosty, boys=thump, snow=thump,
                        diego=frosty, thunder=frosty, strike=thump, low=frosty, drink=thump,
                        frosty=frosty, thump=thump))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def frosty_rows(hat=True, face=True, scarf=True):
    """ART['frosty'] with parts left off (building him: plain snowballs -> the face -> the hat and scarf)."""
    rows = [r for r in ART["frosty"].strip("\n").splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    rows = [list(r.ljust(w, ".")) for r in rows]
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if not hat and y <= 3:
                row[x] = "."
            if not face and 5 <= y <= 8 and ch in "KO":
                row[x] = "W"
            if not scarf and 9 <= y <= 12 and ch == "R":
                row[x] = "W" if y <= 10 else "."
            if not face and y >= 11 and ch == "K":
                row[x] = "W"
    return ["".join(r) for r in rows]


def frosty(s, f=1.0, hat=True, face=True, scarf=True, flip=False, tag="", fy=1.0):
    """Frosty (or the snowman on his way to being Frosty) drawn f times the 13x22 sprite; fy stretches him taller at
    the same width (the mega trees: user 2026-12-07 "50% taller"). The hat is charcoal grey (black would be an unlit
    LED and vanish on a dark sky)."""
    rows = frosty_rows(hat, face, scarf)
    if flip:
        rows = [r[::-1] for r in rows]
    w, h = len(rows[0]), len(rows)
    g = f * fy
    W, H = max(1, round(w * f)), max(1, round(h * g))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=PAL[ch] + (255,))
    tall = f"t{round(fy * 100)}" if fy != 1.0 else ""
    key = f"gaf_frosty{tag}{int(hat)}{int(face)}{int(scarf)}x{round(f * 100)}{tall}{'f' if flip else ''}"
    return s.drawn(key, W, H, draw)
