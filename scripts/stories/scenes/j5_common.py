"""Shared pixel art, colours and timing for The Jackson 5 'Santa Claus Is Coming To Town' (2026 animated video,
song 23.85-163 s of the video -> 139.15 s).

The video: a puppet Santa at the fireplace, then a cartoon night - the sleigh and reindeer over a violet starry sky,
families at home, kids in parkas, Santa's list book, a kid on a bike, the city street where presents change hands,
the sleigh over the frozen lake and pine forest, a rooftop concert with the band and a crowd of elves, glittery
purple / blue backdrops behind the singers. Winter colours sampled from the video (user 2026-12-08: "use the colors
from the video ... nice winter colors"): night indigo, royal blue, winter blue, ice periwinkle, snow white, violet,
Santa red, a little magenta - no gold, no green in the palette.
Singers: the cartoon kid (lead, verses - Matrix - 1L, J5Kid) and the puppet Santa (the title lines - Matrix - 2R,
J5Santa), tracks "Lyrics - Kid" / "Lyrics - Santa".

Song parts (Genius + the phrases):
  intro 0-6.8 / hook 0 6.8-12.9 / verse 1 12.9-19.7 (watch out) / chorus 1 19.7-32.2 / verse 2 32.2-39.3 (the list)
  / chorus 2 39.3-51.5 / bridge 51.5-64.3 (sees you sleeping) / verse 1b 64.3-71 / chorus 3 71-83.5 / break 83.5-91.3
  / chorus 4 91.3-101.7 / verse 3 101.7-117.3 (the toys) / chorus 5 117.3-128.5 / last chorus 128.5-137.6 / end.

`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = [(6.8, 12.9), (19.7, 32.2), (39.3, 51.5), (71.0, 83.5), (91.3, 101.7),
                                    (117.3, 128.5), (128.5, 137.6)]
DEFAULT_SPANS = SPANS

INTRO = (0.0, 6.8)
HOOK0 = (6.8, 12.9)
VERSE1 = (12.9, 19.7)
CHORUS1 = (19.7, 32.2)
VERSE2 = (32.2, 39.3)
CHORUS2 = (39.3, 51.5)
BRIDGE = (51.5, 64.3)
VERSE1B = (64.3, 71.0)
CHORUS3 = (71.0, 83.5)
BREAK = (83.5, 91.3)        # the generic prop scripts' "instrumental" slot
CHORUS4 = (91.3, 101.7)
VERSE3 = (101.7, 117.3)
CHORUS5 = (117.3, 128.5)
FINAL = (128.5, 137.6)
OUTRO = (137.6, 139.15)
PARTS = [("intro", INTRO), ("hook0", HOOK0), ("verse1", VERSE1), ("chorus1", CHORUS1), ("verse2", VERSE2),
         ("chorus2", CHORUS2), ("bridge", BRIDGE), ("verse1b", VERSE1B), ("chorus3", CHORUS3), ("break", BREAK),
         ("chorus4", CHORUS4), ("verse3", VERSE3), ("chorus5", CHORUS5), ("final", FINAL), ("outro", OUTRO)]

# the video's winter colours (story.json uses the same hexes)
NIGHT, ROYAL, WINTER, ICEP = (64, 216, 255), (60, 120, 255), (80, 168, 255), (192, 220, 255)
VIOL, SANTA, MAGEN = (168, 96, 255), (255, 40, 64), (255, 72, 192)
# user 2026-12-08 after v2: "brighter with brighter colors rather than all the dark blues and purples" - the
# video's hues at full brightness; the deep indigo became an icy cyan (NIGHT keeps its name for the copied scripts)
WHITE, SNOW = (255, 255, 255), (246, 249, 255)
# names the copied prop scripts expect
COAT, PINEG, GOLDB, SPOT, BOKEH, ROSE, MARQUEE = SANTA, WINTER, ICEP, WINTER, VIOL, MAGEN, ICEP
RED, GREEN, GOLD, BLUE, DEEP, ICE, TEAL, LAV, PINK = SANTA, WINTER, ICEP, WINTER, NIGHT, SNOW, ICEP, VIOL, MAGEN
AMBER, INDIGO, NEONY, PINE, STEEL, VIOLET = ICEP, NIGHT, ICEP, ROYAL, WINTER, VIOL
NEON, BEER, WHISKEY, STAGE, DENIM, BOTTLE = SANTA, ICEP, ICEP, NIGHT, WINTER, ROYAL

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Jackson5-Santa-Claus-Is-Coming-To-Town.story.json")

# sprite letters: objects keep their own colours (green pines, brown reindeer), the light-show colours are the video's
PAL = {"R": SANTA, "r": (140, 14, 30), "G": (40, 150, 80), "g": (16, 92, 50), "Y": (250, 214, 90), "y": (190, 140, 40),
       "W": SNOW, "w": ICEP, "B": WINTER, "b": ROYAL, "N": (40, 60, 170), "n": (24, 30, 110),
       "P": MAGEN, "V": VIOL, "O": (236, 132, 44), "T": (180, 110, 60), "t": (120, 70, 36), "S": (205, 125, 72),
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
    "santasleigh": """
.....................t.t.....t.t..
......................t.......t...
..RRR................TTT.....TTT..
.RRRRW.............ttTTTR..ttTTTR.
.WSSW............tt..TT....tTT....
.WWWW..........tt.TTTTTT...TTTTT..
RRWWRRRR.....tt...TTTTTT...TTTTT..
RRRRRRRRRRttt.....T....T...T...T..
RRRRRRRRRR........T....T...T...T..
.rrrrrrrr.........................
..Y....Y..........................
YYYYYYYYYY........................
""",
    "book": """
WWWWWWW.WWWWWWW
WKKKKKW.WKKKKKW
WWWWWWW.WWWWWWW
WKKKKWW.WKKKKWW
WWWWWWW.WWWWWWW
WKKKKKW.WKKKKKW
WWWWWWW.WWWWWWW
WKKKWWW.WKKKKWW
WWWWWWW.WWWWWWW
rrrrrrrRrrrrrrr
""",
    "moon": """
...YYYY.
..YYY...
.YYY....
YYYY....
YYYY....
YYYY....
.YYY....
..YYY...
...YYYY.
""",
    "zzz": """
WWWW......
..W.......
.W....WWW.
WWWW...W..
......WWW.
""",
    "horn": """
Y.........
YY........
YYYYYYYYYY
YY........
Y.........
""",
    "drum": """
.W.....W.
..W...W..
WWWWWWWWW
RWRWRWRWR
RRWRWRWRR
RWRWRWRWR
WWWWWWWWW
""",
    "doll": """
..YYYY..
.YSSSSY.
.YSKSKY.
.YSSSSY.
..PPPP..
.PPPPPP.
PPPPPPPP
..S..S..
""",
    "elephant": """
...MMMMMM..
..MMMMMMMM.
MMMKMMMMMM.
M.MMMMMMMM.
M.MMMMMMMM.
M..M.M.M.M.
""",
    "boat": """
....W.....
....WW....
....WWW...
....WWWW..
....K.....
RRRRRRRRRR
.RRRRRRRR.
..bbbbbb..
""",
    "toycar": """
..BBBBB....
.BWWBWWB...
BBBBBBBBBBB
BBBBBBBBBBB
.KK....KK..
.KK....KK..
""",
    "northpole": """
WWWWWWWWWWWW
WRRWRWRRWRWW
WRWRWRRWRRWW
WWWWWWWWWWWW
.....RW.....
.....WR.....
.....RW.....
.....WR.....
.....RW.....
""",
    "pine": """
....G....
...GGG...
..GGGGG..
...GGG...
..GGWGG..
.GGGGGGG.
..GGGGG..
.GGGWGGG.
GGGGGGGGG
....t....
....t....
""",
    "eye": """
..WWWWW..
.WWBBBWW.
WWBBKBBWW
.WWBBBWW.
..WWWWW..
""",
    "house": """
.....RR.....
....RRRR....
...RRRRRR...
..RRRRRRRR..
.RRRRRRRRRR.
RRRRRRRRRRRR
.WWWWWWWWWW.
.WYYWWWWYYW.
.WYYWttWYYW.
.WWWWttWWWW.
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
    return s.drawn(f"j5_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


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
    return s.drawn(f"j5_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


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


def bulbs(s, key, w=None, colors=(SANTA, WINTER, ICEP, VIOL, MAGEN)):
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
    dot = s.drawn(f"j5_dot{color[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=color + (255,)))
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
    """Hook runs; 'santa' / 'town' word times under every key name the copied prop scripts read."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        santa = times(s, "santa", a, z)
        town = times(s, "town", a, z)
        bars = c.bars_in(a, z) or [a]
        light = santa[0] if santa else (words[0] if words else c.beat_after(a + 0.2))
        onyx = town[0] if town else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = town[-1] if town and town[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=town, merry=town, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=santa, happy=santa, boys=town, snow=town,
                        diego=town, thunder=town, strike=town, low=town, drink=town,
                        frosty=santa, thump=town, santa=santa, town=town, kiss=light, stars=sky2, arms=None))
    return out


def lines(s):
    """Every title line: (a, b) from its first 'santa' to the end of its 'town' (+0.6 s hold)."""
    out = []
    for t in times(s, "town"):
        ss = [x for x in times(s, "santa") if t - 3.2 < x < t]
        if ss:
            out.append((ss[-1] - 0.1, min(t + 1.2, s.cues.duration - 0.3), t))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 1.0]
