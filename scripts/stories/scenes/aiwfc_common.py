"""Shared pixel art and timing for Mariah Carey 'All I Want for Christmas Is You' (Make My Wish Come True video, 243 s).

The video: a girl in red earmuffs at a toy-shop window on a night street; inside, a snow-white TOYLAND - marching toy
soldiers in red nutcracker uniforms and tall black hats, wind-up toys, a white polar bear, candy-cane dancers, Santa;
Mariah in a red Santa dress; the finale on a gold stage.

Song motif for the house (made to differ from the other songs): the TOYLAND - toy soldiers marching across the
matrices, wind-up keys turning, the WISHING STAR that crosses on 'wish'; the colour unique to this song is the
snow-white / silver toyland, building to the gold stage at the end.
Scenes key off single hook words from the timed words (never quoted lyric lines).
SPANS / CHORUS are set from the build's sections.
"""

# song parts (line timing + Genius labels): slow intro 0-54.6, verse 54.6-86, CHORUS 86-108.5, verse 108.5-139.5,
# CHORUS 139.5-153, bridge 153-176, CHORUS 176-201, outro 201-243
CHORUS = [(86.0, 108.5), (139.5, 153.0), (176.0, 201.0)]
BRIDGE = (153.0, 176.0)
OUTRO = (201.0, 242.9)
INTRO = (0.0, 54.6)
# the loud parts the generic prop scripts treat as "choruses" (the last chorus runs on through the outro)
SPANS = [(86.0, 108.5), (139.5, 153.0), (176.0, 242.9)]
PAL = {"R": (230, 16, 30), "r": (130, 0, 14), "Y": (255, 200, 40), "y": (190, 120, 0), "W": (255, 255, 255),
       "w": (190, 195, 210), "K": (20, 18, 24), "k": (70, 66, 76), "G": (20, 190, 60), "g": (0, 105, 35),
       "H": (230, 185, 115), "h": (175, 125, 65), "C": (245, 205, 175), "c": (210, 160, 130),
       "B": (130, 85, 50), "b": (80, 50, 30), "S": (195, 205, 230), "s": (120, 125, 150), "N": (40, 60, 160),
       "O": (255, 130, 0), "F": (255, 240, 180), "P": (255, 120, 170)}

RED, WHITE, GOLD, GREEN, SILVER = (255, 16, 32), (255, 255, 255), (255, 192, 64), (0, 192, 64), (192, 208, 255)
CREAM, NIGHT, DEEP, ICE = (255, 232, 192), (4, 6, 18), (100, 0, 16), (160, 200, 255)
# names the copied generic prop scripts expect
PINK, ROSE, TEAL, AQUA, LAV, MINT = (255, 120, 170), RED, SILVER, ICE, (170, 140, 255), (120, 240, 200)
OPAL = (RED, WHITE, GOLD, GREEN, SILVER)

ART = {
    # a toy soldier: tall black hat, red jacket with white cross-belts, gold buttons, black trousers
    "soldier": """
.KKK.
.KKK.
.KYK.
.KKK.
.CCC.
.CKC.
RRWRR
RWRWR
RRYRR
RWRWR
.KKK.
.K.K.
.K.K.
KK.KK""",
    "soldier_s": """
.K.
.K.
.C.
RWR
RYR
K.K""",
    # a wind-up key (the toys' keys)
    "key": """
.YY.YY.
Y..Y..Y
.YYYYY.
...Y...
...Y...
..YYY..""",
    "bear": """
.W...W.
.WWWWW.
WWKWKWW
WWWKWWW
.WRRRW.
WWWWWWW
WWWWWWW
.WW.WW.""",
    "cane": """
.RWR.
R...W
W...R
....W
....R
....W
....R
....W""",
    # the wishing star with its tail
    "wish": """
......Y..
.....YWY.
......Y..
.....W...
....W....
...w.....
..w......""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "star_s": """
.W.
WYW
.W.""",
    "stocking": """
.WWWW.
.RRRR.
.RRRR.
.RRRR.
.RRRR.
.RRRRRR
RRRRRRR
.RRRRR.""",
    "sleigh": """
R.........
RR....RRR.
RRRRRRRRR.
RRYYRRRRR.
.RRRRRRR..
Y.......Y.
.YYYYYYYY.""",
    "reindeer": """
B.B....
.B.....
.BB....
BKBBBBB
.BBBBBB
.BBBBBB
.B.B.B.
.B.B.B.""",
    "bell": """
...y...
..YYY..
.YYWYY.
.YYWYY.
YYYYYYY
yyyyyyy
...Y...""",
    "mistletoe": """
..g.g..
.GG.GG.
GGGRGGG
.G.R.G.
...R...""",
    "santa": """
...RRR...
..RRRRRW.
.WWWWWW..
.WCCCCW..
.WCKCKW..
.WWCCWW..
WWWWWWWW.
.WWWWWW..
RRWWWWRR.
RRRRRRRR.
RRRKYKRR.
RRRRRRRR.
.KK..KK..""",
    # Mariah in the red Santa dress with white fur trim
    "mariah": """
.HHHHH..
HHHHHHH.
HHCCCHH.
HHCCCHH.
HH.C.HH.
HhWWWhH.
h.RRR.h.
..RRR...
.RRRRR..
.RRRRR..
RRRRRRR.
RRRRRRR.
WWWWWWW.
..C.C...""",
    "mariah_s": """
.HH.
HCCH
.HH.
.WW.
RRRR
RRRR
WWWW""",
    # the girl in red earmuffs and a candy-stripe scarf
    "girl": """
.bbb.
RbbbR
RCCCR
.CKC.
.RWR.
.WRW.
.KKK.
.KKK.
.C.C.""",
    "gift": """
..YY..YY..
...YYYY...
RRRRYYRRRR
RRRRYYRRRR
YYYYYYYYYY
RRRRYYRRRR
RRRRYYRRRR
rrrrYYrrrr""",
    "tree": """
....Y....
...GGG...
..GRGGG..
..GGGYG..
.GGWGGRG.
.GYGGGGG.
GGGGRGGWG
...bb....""",
    "heart": """
.RR.RR.
RRRRRRR
RRWRRRR
.RRRRR.
..RRR..
...R...""",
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
    return s.drawn(f"aw_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def march(s, key, t0, t1, x0, x1, y, step=None, z=20):
    """Toy-soldier march: glide from x0 to x1, bobbing a pixel on every beat."""
    beats = [t for t in s.cues.beats_in(t0, t1)] or [t0]
    pts = [(t0, x0, y)]
    for k, t in enumerate(beats):
        f = (t - t0) / max(0.1, t1 - t0)
        pts.append((t, x0 + (x1 - x0) * f, y - (k % 2)))
    pts.append((t1, x1, y))
    s.glide(key, pts, z=z)


def times(s, prefix, t0=0.0, t1=1e9, exact=False):
    return [t for w, t, _ in s.cues.words if (w == prefix if exact else w.startswith(prefix)) and t0 <= t < t1]


def first(s, prefix, t0, t1, default=None, exact=False):
    ts = times(s, prefix, t0, t1, exact)
    return ts[0] if ts else default


def choruses(s):
    """Per loud part: a, z, hook times, and the generic prop scripts' key names: lightning = the first 'christmas',
    onyx / kiss = the first 'wish' (or 'christmas'), opal1 = the second 'christmas', stars / opal2 = the last
    'christmas', arms / sunshine = 'santa' / 'bells' (or None)."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        xm = times(s, "christmas", a, z) or [bars[min(2, len(bars) - 1)]]
        wish = first(s, "wish", a, z, xm[0] + 1.0)
        extra = first(s, "santa", a, z) or first(s, "bells", a, z)
        onyx = min(wish, xm[-1] - 0.5) if wish > xm[0] else wish
        out.append(dict(a=a, z=z, christmas=xm, wish=wish, kiss=onyx, stars=max(xm[-1], onyx + 2.0), arms=extra,
                        pretty=xm, lightning=min(xm[0], onyx - 0.6), onyx=onyx, sky1=onyx + 1.0,
                        opal1=xm[1] if len(xm) > 1 else onyx + 3, sky2=xm[-1], opal2=min(xm[-1] + 1.2, z - 0.3),
                        sunshine=extra, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
