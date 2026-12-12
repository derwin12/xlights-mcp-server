"""Shared pixel art, colours and timing for Pentatonix 'Meet Me Next Christmas' (2026, Netflix film song, 167.5 s).

The video: a New York night - a theatre marquee, a yellow cab, a woman in a red coat and beret, the group singing in
front of a gingerbread-house stage set hung with coloured bulbs and Christmas trees, a cello, a photo collage.
The video gives few story clues (user 2026-12-08), so the scenes are a parade of Christmas THINGS that change every
couple of bars - no item stays up long - plus the lyric's own objects: the one wish (a shooting star), the checklist
with one box to tick, driving through the snow, the plane that won't be delayed, holding hands, the mistletoe, the
radio switched off, the falsetto notes climbing, the calendar's 25th.
Singers (Neil's timing, one track each): Kirstin (only female voice), Scott (lead), Mitch, Matt (bass), Kevin.

Song parts (Neil's phrases):
  intro 0-9.5 (the a cappella title line at 0.25) / verse 1 9.5-23.2 (Kirstin, the wish) / pre 23.2-34.2 (Kevin,
  the checklist) / chorus 1 34.2-54.6 (Scott: snow, flight, hand) / verse 2 54.6-69.2 (Kirstin, mistletoe) /
  pre 2 69.2-83 (Scott / Kevin) / chorus 2 83-99.5 (the radio, the falsetto) / breath 99.5-104 /
  groove 104-127.5 (Matt's bass 'where to meet me') / final chorus 127.5-147 / tag 147-161.6 / thanks + end.

`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = [(34.2, 54.6), (83.0, 99.5), (127.5, 161.6)]
_SPANS_FILE = Path(__file__).with_name("mmnc_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]
DEFAULT_SPANS = SPANS

INTRO = (0.0, 9.5)
VERSE1 = (9.5, 23.2)
PRE1 = (23.2, 34.2)
CHORUS1 = (34.2, 54.6)
VERSE2 = (54.6, 69.2)
PRE2 = (69.2, 83.0)
CHORUS2 = (83.0, 99.5)
BREATH = (99.5, 104.0)
GROOVE = (104.0, 127.5)
BREAK = GROOVE              # the generic prop scripts' "instrumental" slot
FINAL = (127.5, 147.0)
TAG = (147.0, 161.6)
OUTRO = (161.6, 167.5)
PARTS = [("intro", INTRO), ("verse1", VERSE1), ("pre1", PRE1), ("chorus1", CHORUS1), ("verse2", VERSE2),
         ("pre2", PRE2), ("chorus2", CHORUS2), ("breath", BREATH), ("groove", GROOVE), ("final", FINAL),
         ("tag", TAG), ("outro", OUTRO)]

# this song's own colours (story.json uses the same hexes; checked against every earlier story.json)
COAT, PINEG, MARQUEE, NIGHT = (224, 36, 12), (32, 168, 24), (216, 160, 96), (0, 0, 140)
SPOT, BOKEH, ROSE = (54, 206, 236), (170, 30, 184), (195, 84, 152)
WHITE, SNOW = (255, 255, 255), (246, 249, 255)
GOLDB = (220, 175, 15)      # antique gold, >= 39 RGB from every earlier song's gold (user 2026-12-08)
# names the copied prop scripts expect
RED, GREEN, GOLD, BLUE, DEEP, ICE, TEAL, LAV, PINK = COAT, PINEG, GOLDB, SPOT, NIGHT, SNOW, SPOT, ROSE, ROSE
AMBER, INDIGO, NEONY, PINE, STEEL, VIOLET = GOLDB, NIGHT, GOLDB, PINEG, SPOT, BOKEH
NEON, BEER, WHISKEY, STAGE, DENIM, BOTTLE = COAT, GOLDB, MARQUEE, NIGHT, SPOT, PINEG

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Pentatonix-Meet-Me-Next-Christmas.story.json")

PAL = {"R": (224, 36, 12), "r": (140, 10, 22), "G": (40, 176, 40), "g": (16, 100, 26), "Y": GOLDB, "y": (176, 120, 30),
       "W": SNOW, "w": (186, 204, 232), "B": SPOT, "b": (30, 110, 170), "N": (30, 40, 150), "n": (24, 28, 80),
       "P": ROSE, "V": BOKEH, "O": (244, 130, 36), "T": (196, 124, 60), "t": (136, 78, 36), "S": (250, 205, 175),
       "K": (84, 86, 104), "k": (56, 58, 72), "M": (160, 160, 176), "C": (255, 240, 204), "L": (255, 170, 196)}

ART = {
    "gift": """
...Y...Y...
....Y.Y....
RRRRRYRRRRR
RRRRRYRRRRR
YYYYYYYYYYY
RRRRRYRRRRR
RRRRRYRRRRR
rrrrrYrrrrr
""",
    "gift2": """
..W.W..
...W...
GGGWGGG
WWWWWWW
GGGWGGG
GGGWGGG
gggWggg
""",
    "gift3": """
....P...P....
.....P.P.....
BBBBBBPBBBBBB
BBBBBBPBBBBBB
BBBBBBPBBBBBB
PPPPPPPPPPPPP
BBBBBBPBBBBBB
BBBBBBPBBBBBB
bbbbbbPbbbbbb
""",
    "stocking": """
.WWWWW....
.WWWWW....
..RRRR....
..RRRR....
..RGRR....
..RRRR....
..RRRRRR..
..RRRRRRRR
...RRRRRRR
....RRRRR.
""",
    "cane": """
..RRWW...
.W....RR.
W.......W
R.......W
.......RR
.......WW
.......RR
.......WW
.......RR
.......WW
.......RR
""",
    "bauble": """
...YYY...
....Y....
..RRRRR..
.RRWRRRR.
RRWRRRRRR
YYYYYYYYY
RRRRRRRRR
.RRRRRRR.
..RRRRR..
""",
    "baubleB": """
..MMM..
...M...
.BBBBB.
BBWBBBB
BWBBBBB
WWWWWWW
BBBBBBB
.BBBBB.
""",
    "wreath": """
...GGGGG...
..GgRGgRG..
.GG.....GG.
GgG.....GgG
GR.......RG
Gg.......gG
GgG.....GgG
.GG.....GG.
..GRGgGRG..
...RRRRR...
....R.R....
""",
    "snowman": """
..kkkkk..
..kkkkk..
.kkkkkkk.
..WWWWW..
.WWnWnWW.
.WWWOOWW.
.WWWWWWW.
..RRRRRR.
.WWWWWRWW
WWWWnWWRW
WWWWWWWWW
WWWWnWWWW
.WWWWWWW.
""",
    "ginger": """
...TTT...
..TTTTT..
..TWTWT..
..TTTTT..
..TWWWT..
TTTTTTTTT
.TTTRTTT.
...TGT...
...TRT...
..TT.TT..
.TT...TT.
""",
    "gingerhouse": """
......W......
.....WTW.....
....WTTTW....
...WTTTTTW...
..WTTTTTTTW..
.WWWWWWWWWWW.
..TRTGTRTGT..
..TTTTTTTTT..
..TYYTTTYYT..
..TYYTTTYYT..
..TTTRRRTTT..
..TTTRRRTTT..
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
    "bell": """
....Y....
...YYY...
..YYYYY..
..YYYYY..
..YYYYY..
.YYYYYYY.
YYYYYYYYY
....y....
""",
    "bells": """
.....RRR.....
....RR.RR....
..YY.RRR.YY..
.YYYY...YYYY.
.YYYY...YYYY.
YYYYYY.YYYYYY
.y.y.....y.y.
""",
    "mistletoe": """
....RRR....
...R.R.R...
.....G.....
..GG.G.GG..
.GGgGWGgGG.
GGg.WWW.gGG
.G...W...G.
""",
    "heart": """
.RR...RR.
RRRR.RRRR
RRRRRRRRR
RRRRRRRRR
.RRRRRRR.
..RRRRR..
...RRR...
....R....
""",
    "heartP": """
.PP.PP.
PPPPPPP
PPPPPPP
.PPPPP.
..PPP..
...P...
""",
    "mitten": """
..RRRR.
.RRRRRR
.RRRRRR
RRRRRRR
RRRRRRR
.RRRRR.
.WWWWW.
.WWWWW.
""",
    "car": """
....WWWWWW.....
...RBBRRBBR....
.RRRRRRRRRRRRR.
CRRRRRRRRRRRRRR
RRRRRRRRRRRRRRR
.kk.......kk...
.kk.......kk...
""",
    "taxi": """
.....YYY.......
...YBBYYBBY....
.YYYYYYYYYYYYY.
CYkYkYkYkYkYkYY
YYYYYYYYYYYYYYY
.kk.......kk...
.kk.......kk...
""",
    "plane": """
.R.............
.RR............
.RRR....W......
WWWWWWWWWWWWWW.
.WBWBWBWBWBWWWW
.......WW......
......WW.......
""",
    "cocoa": """
..w.w....
.w.w.....
..w.w....
WWWWWWW..
RRRRRRRRR
RRRRRRR.R
RRRRRRR.R
RRRRRRRRR
.RRRRR...
""",
    "tree": """
.....Y.....
....YYY....
.....G.....
....GRG....
...GGGGG...
....GGB....
...GYGGG...
..GGGGGRG..
...GGPGG...
..GGGGGGG..
.GRGGGYGGG.
GGGGBGGGGGG
.....t.....
....ttt....
""",
    "candle": """
..Y..
.YOY.
..O..
WWWWW
WRRRW
.RRR.
.RRR.
.RRR.
.RRR.
GRRRG
GgGgG
""",
    "radio": """
..........M..
.........M...
........M....
TTTTTTTTTTTTT
TMMMMMTCCCCCT
TMkMkMTCYCCCT
TMMMMMTCCCCCT
TMkMkMTTTTTTT
TMMMMMTYTTYTT
TTTTTTTTTTTTT
""",
    "note": """
..WWW
..W.W
..W.W
..W..
WWW..
WWW..
""",
    "note2": """
..WWWWW
..W...W
..W...W
WWW.WWW
WWW.WWW
""",
    "checklist": """
.YYYYYYYYY.
CCCCCCCCCCC
CMMCMMMMMMC
CMMCMMMMMMC
CCCCCCCCCCC
CMMCMMMMMCC
CMMCMMMMMMC
CCCCCCCCCCC
CRRCMMMMMMC
CR.RMMMMMCC
CRRRCCCCCCC
CCCCCCCCCCC
""",
    "tick": """
.......G
......GG
.....GG.
G...GG..
GG.GG...
.GGG....
..G.....
""",
    "calendar": """
.k.....k...
RRRRRRRRRRR
RRRRRRRRRRR
WWWWWWWWWWW
WrrrWWrrrWW
WWWrWWrWWWW
WrrrWWrrrWW
WrWWWWWWrWW
WrrrWWrrrWW
WWWWWWWWWWW
""",
    "clock": """
...YYYYY...
..YWWWWWY..
.YWWWkWWWY.
YWWWWkWWWWY
YWWWWkWWWWY
YWWWWkkkWWY
YWWWWWWWWWY
.YWWWWWWWY.
..YWWWWWY..
...YYYYY...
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
    "sleigh": """
R..............
RR...RRRRRR....
RRR.RRRRRRRR...
RRRRRRRRRRRRR..
RRYRRRRRRRRYRR.
.RRRRRRRRRRRR..
..Y.......Y....
YYYYYYYYYYYYYYY
""",
    "reindeer": """
.t.t.........
..tt.........
..TT.........
.TTTR........
..TTTTTTTTT..
...TTTTTTTTT.
...TT.....TT.
...T.T...T.T.
""",
    "santahat": """
.......WW
.....RRWW
....RRR..
...RRRR..
..RRRRRR.
.RRRRRRR.
WWWWWWWWW
WWWWWWWWW
""",
    "cardinal": """
...RR...
..RRRR..
.RRkRRRO
RRRRRRR.
.RRRRRR.
..RRRR..
...rr...
""",
    "envelope": """
CCCCCCCCCCC
CWCCCCCCCWC
CCWCCCCCWCC
CCCWRCRWCCC
CCCCRRRCCCC
CCCCCRCCCCC
CCCCCCCCCCC
""",
    "train": """
..........RR...
.RRRRR....RR...
.RWWWR.GGGGGGG.
.RRRRRRGGGGGGGY
.RRRRRRRRRRRRRY
.YYYYYYYYYYYYY.
kk.kkk.kkk.kk..
.k..k...k...k..
""",
    "lantern": """
..kkk..
.k...k.
kkkkkkk
k.YYY.k
k.YOY.k
k.YYY.k
kkkkkkk
.kkkkk.
""",
    "holly": """
.GG...GG.
GGGG.GGGG
.GGgRgGG.
...RRR...
.GGgRgGG.
GGGG.GGGG
.GG...GG.
""",
    "beret": """
....R....
.RRRRRRR.
RRRRRRRRR
RRRRRRRRR
.rrrrrrr.
""",
    "nogo": """
R.....R
.R...R.
..R.R..
...R...
..R.R..
.R...R.
R.....R
""",
}


def art(s, name, scale=1, flip=False, recolor=None):
    """An ART sprite; recolor = {"R": "G", ...} swaps palette letters (same shape in another colour)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"mmnc_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, fy=1.0, flip=False, recolor=None):
    """ART sprite drawn f times larger (fractional), fy times taller again (mega-tree pixels sit closer vertically)."""
    rows = [r for r in ART[name].strip(chr(10)).splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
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
    return s.drawn(f"mmnc_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


def fit(s, name, maxw, fmax=2.5, fy=1.0, flip=False, recolor=None):
    """The sprite as big as fits `maxw` LEDs wide (at most fmax times)."""
    rows = [r for r in ART[name].strip(chr(10)).splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return art_big(s, name, min(fmax, maxw / w), fy, flip, recolor)


def sky(s, key, top=(0, 0, 40), bot=(10, 20, 90), w=None, h=None):
    """A vertical gradient backdrop (default: the video's New York night)."""
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def snowfield(s, key, rows=5, w=None):
    W = w or s.W

    def draw(d, im):
        import math
        for x in range(W):
            top = round(1 + math.sin(x / 4.0) * 1.0)
            d.line([(x, top), (x, rows - 1)], fill=SNOW + (255,))
            d.point((x, min(rows - 1, top + 2)), fill=(200, 215, 240, 255))
    return s.drawn(f"{key}{W}x{rows}", W, rows, draw)


def skyline(s, key, h=12, w=None, seed=3):
    """New York blocks with lit windows (the video's opening shot), dark navy with gold windows."""
    import random
    W = w or s.W
    rnd = random.Random(seed)

    def draw(d, im):
        x = 0
        while x < W:
            bw, bh = rnd.randint(4, 8), rnd.randint(h // 2, h)
            d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=(20, 24, 70, 255))
            for yy in range(h - bh + 1, h - 1, 2):
                for xx in range(x + 1, x + bw - 1, 2):
                    if rnd.random() < 0.45:
                        d.point((xx, yy), fill=(255, 210, 120, 255))
            x += bw + rnd.randint(0, 1)
    return s.drawn(f"{key}{W}x{h}", W, h, draw)


def bulbs(s, key, w=None, colors=(COAT, PINEG, GOLDB, SPOT, ROSE)):
    """A string of coloured bulbs on a sagging wire (the gingerbread stage's lights)."""
    import math
    W = w or s.W

    def draw(d, im):
        for x in range(W):
            y = round(1 + 2 * math.sin(math.pi * (x % 16) / 16))
            d.point((x, y), fill=(40, 70, 40, 255))
            if x % 4 == 2:
                d.rectangle([x, y + 1, x, y + 2], fill=colors[(x // 4) % len(colors)] + (255,))
    return s.drawn(f"{key}{W}", W, 5, draw)


def snowfall(s, a, b, n=10, z=40, every=0.7, color=SNOW):
    W, H = s.W, s.H
    dot = s.drawn(f"mmnc_dot{color[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=color + (255,)))
    t, k = a, 0
    while t < b - 1.0:
        x = (k * 7 + 3) % max(1, W)
        dur = min(b - t, 2.5 + (k % 3) * 0.8)
        s.glide(dot, [(t, x, -1), (t + dur, x + (1 if k % 2 else -1), H + 1)], z=z)
        t += every / max(1, n / 10)
        k += 1


def tw(s, text, face, shade, font=6, scale=1):
    """Two-tone emphasis word (user 2026-12-08: '2 color text' on the lyrics to stress): BRIGHT shade."""
    return s.word(text, face, scale=scale, font=font, shade=shade)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def choruses(s):
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        meet = times(s, "meet", a, z)
        xmas = times(s, "christmas", a, z)
        bars = c.bars_in(a, z) or [a]
        light = meet[0] if meet else (words[0] if words else c.beat_after(a + 0.2))
        onyx = xmas[0] if xmas else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = xmas[-1] if xmas and xmas[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=xmas, merry=xmas, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=meet, happy=meet, boys=xmas, snow=xmas,
                        diego=xmas, thunder=xmas, strike=xmas, low=xmas, drink=xmas,
                        frosty=meet, thump=xmas, meet=meet, christmas=xmas))
    return out


DROP = 0.6      # the star leaves the Mega Star this long before 'christmas' and lands on the tree image


# Every 'meet me next christmas' line from Neil's per-singer timing: (meet, me, next, christmas, christmas end).
# The merged Lyrics track keeps one singer per moment, so it missed Matt's line at 114.0 (Kirstin + Mitch echo it at
# 115.7 - one long line here, held through the echo) and his line at 127.65 (user 2026-12-08: "it starts at 1:54").
LINES = [(0.25, 0.65, 0.9, 1.25, 1.9), (18.5, 18.7, 18.9, 19.35, 19.95), (32.2, 32.4, 32.6, 33.0, 33.75),
         (52.5, 52.9, 53.15, 53.6, 54.2), (66.4, 66.65, 66.9, 67.3, 67.9), (79.95, 80.4, 80.6, 80.95, 82.3),
         (100.5, 100.95, 101.2, 101.4, 102.0), (114.0, 114.65, 114.9, 115.3, 117.8),
         (127.65, 128.4, 128.6, 128.9, 129.45), (145.1, 145.5, 145.7, 146.2, 146.7),
         (152.3, 152.5, 152.6, 153.05, 153.7), (159.2, 159.35, 159.5, 159.8, 160.6)]


def title_lines(s):
    """Each title line: (a, t, b) = from 'meet' (-0.15 s), the 'christmas' onset, the end of the hold (word end +
    1.6 s). Used by the tree image (mmnc_tree) and the Mega Stars (mmnc_star_drop)."""
    return [(m - 0.15, t, min(e + 1.6, s.cues.duration - 0.3)) for m, _, _, t, e in LINES]


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 1.0]


# ------------------------------------------------ the item parade
# Every scene prop picks its own order from these, so neighbours never show the same thing together.
ITEMS = ["gift", "stocking", "cane", "bauble", "wreath", "snowman", "ginger", "gingerhouse", "star", "bells",
         "mistletoe", "mitten", "cocoa", "tree", "candle", "sleigh", "reindeer", "santahat", "cardinal", "train",
         "lantern", "holly", "gift3", "baubleB", "gift2", "flake", "bell", "envelope"]


def parade(s, a, b, items, *, every=2, x=None, y=None, scale=1, z=12, enter=("pop", "left", "top", "right", "fade"),
           hop=True, start=0):
    """Christmas items taking turns in [a, b): a new item every `every` bars (one bar ~2.6 s at 92 bpm), each
    entering its own way and hopping on the beats. Returns the (t0, t1, item) list."""
    c = s.cues
    bars = c.bars_in(a, b)
    marks = [a] + bars[every::every] if bars else [a]
    marks = [m for m in marks if m < b - 1.0] + [b]
    out = []
    for k, (t0, t1) in enumerate(zip(marks, marks[1:])):
        name = items[(start + k) % len(items)]
        key = art(s, name, scale)
        w, h = s.size(key)
        cx = s.W / 2 if x is None else x
        cy = (s.H - 4 - h / 2) if y is None else y
        en = enter[(start + k) % len(enter)]
        hits = c.beats_in(t0 + 0.5, t1 - 0.4)[1::2] if hop else ()
        s.show(key, t0, t1, cx, cy, enter=en, exit="fade", enter_s=0.35, exit_s=0.3, hits=hits, amp=1, z=z)
        out.append((t0, t1, name))
    return out
