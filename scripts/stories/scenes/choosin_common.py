"""Shared pixel art and timing for Ella Langley 'Choosin' Texas' (the user's 'Complete' sequence, 133.8 s) - the
emoji lyric icons replaced by drawn stories in the current style (user 2026-12-02: "update the images and use the
style we use now"). Scenes key off single hook words (never lyric lines): 'texas', 'choosin', 'cowboy', plus the
crystal ball, the whiskey and the dance.

Look: TEXAS - the lone star, the state outline, a cowboy hat (with a Santa trim - it is a Christmas show) and boots,
a neon dance hall, a pickup on the road at sunrise; lone-star red / white / blue with sunrise gold and Christmas green.
Song parts (Song Parts): verse 0.4-22.3, CHORUS 22.3-73.2, verse 73.2-94.5, CHORUS 94.5-128.3, outro 128.3-133.8.
"""

SPANS = [(22.3, 73.2), (94.5, 128.3)]
CHORUS = SPANS
PAL = {"R": (220, 0, 20), "r": (120, 0, 10), "W": (255, 255, 255), "w": (190, 190, 200), "N": (20, 60, 220),
       "n": (10, 25, 100), "Y": (255, 200, 30), "y": (180, 110, 0), "B": (140, 85, 40), "b": (85, 50, 25),
       "K": (20, 18, 24), "k": (70, 66, 76), "G": (20, 180, 60), "g": (0, 100, 30), "C": (245, 200, 170),
       "P": (180, 120, 255), "p": (110, 60, 180), "O": (255, 120, 0), "S": (190, 200, 220), "s": (110, 115, 140),
       "T": (210, 150, 80), "M": (255, 60, 160)}

RED, WHITE, BLUE, GOLD, GREEN = (220, 0, 20), (255, 255, 255), (20, 60, 220), (255, 200, 30), (20, 180, 60)
NIGHT, CREAM, SILVER, NEON, SUN = (4, 6, 20), (255, 232, 192), (175, 180, 200), (255, 60, 160), (255, 140, 0)
DEEP = (100, 0, 16)

ART = {
    "lonestar": """
....W....
....W....
...WWW...
WWWWWWWWW
.WWWWWWW.
..WWWWW..
..WW.WW..
.WW...WW.""",
    # the state of Texas (outline filled), the lone star on it
    "texas": """
....NNN........
....NNN........
....NNNNNNNNN..
NN..NNNNNNNNNN.
NNNNNNNNNNNNNNN
.NNNNNNNWNNNNNN
..NNNNNWWWNNNN.
...NNNNNWNNNNN.
....NNNNNNNNN..
.....NNNNNNN...
......NNNNN....
.......NNN.....
........NN.....""",
    # a cowboy hat with a Santa trim
    "hat": """
....BBB....
...BBBBB...
...BBBBB...
..WWWWWWW..
BBBBBBBBBBB
.bbbbbbbbb.""",
    "boot": """
..BB...
..BB...
..BB...
..BBy..
..BBB..
BBBBBBB
bb...bb""",
    "crystal": """
..PPP..
.PWPPP.
PPPPPPP
PPPPPPP
.PPPPP.
..PPP..
.yyyyy.
yyyyyyy""",
    # a whiskey tumbler with an ice cube
    "glass": """
w.....w
w.....w
wOOWWOw
wOOWWOw
wOyOOOw
wOOOOOw
wwwwwww""",
    "gift": """
..R.R..
...R...
GGGRGGG
GGGRGGG
RRRRRRR
GGGRGGG
GGGRGGG""",
    "snowman": """
..KKK..
..KKK..
.KKKKK.
..WWW..
.WKWKW.
..WOW..
.RRRRR.
WWWKWWW
WWWWWWW
WWWKWWW
.WWWWW.""",
    "bell": """
...y...
..YYY..
.YYYYY.
.YYYYY.
.YYYYY.
YYYYYYY
...y...""",
    "santa": """
....RW
..RRR.
.RRRR.
WWWWWW
CKCCKC
CCCCCC
WWCCWW
WWWWWW
.WWWW.""",
    "pickup": """
....RRRR......
...RwwwR......
RRRRRRRRRRRRRR
RRRRRRRRRRRRRR
.KK.......KK..
.kk.......kk..""",
    "dancer_m": """
.BBB.
BBBBB
.CCC.
.CCC.
.NWN.
NNNNN
.NNN.
.N.N.
BB.BB""",
    "dancer_f": """
.YYY.
YCCCY
.CCC.
.YCY.
.RRR.
RRRRR
RRRRR
RRRRR
.C.C.""",
    "star_s": """
.W.
WYW
.W.""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "cactus": """
..G..
..G.G
G.GGG
GGG..
..G..
..G..""",
    "tree": """
....Y....
...GGG...
..GRGGG..
..GGGYG..
.GGWGGRG.
.GYGGGGG.
GGGGRGGWG
...bb....""",
    "guitar": """
.....k
....k.
...k..
.TT...
TTTT..
TbTT..
.TT...""",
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
    return s.drawn(f"ct_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def bunting(s, w):
    """A string of red / white / blue pennants across the top."""
    def draw(d, im):
        d.line([(0, 0), (w - 1, 0)], fill=(200, 200, 210, 255))
        for k, x in enumerate(range(0, w - 2, 4)):
            col = ((220, 0, 20), (255, 255, 255), (20, 60, 220))[k % 3] + (255,)
            d.polygon([(x, 1), (x + 3, 1), (x + 1, 4)], fill=col)
    return s.drawn(f"ct_bunting{w}", w, 5, draw)


def sunrise(s, w, h):
    """A Texas sunrise: banded sky, a half sun on the horizon, a dark prairie with fence posts."""
    def draw(d, im):
        horizon = int(h * 0.7)
        for y in range(horizon):
            f = y / max(1, horizon)
            col = (int(255 * (0.25 + 0.75 * f)), int(60 + 120 * f), int(120 * (1 - f)), 255)
            d.line([(0, y), (w - 1, y)], fill=col)
        r = int(h * 0.28)
        d.ellipse([w // 2 - r, horizon - r, w // 2 + r, horizon + r], fill=(255, 210, 60, 255))
        d.rectangle([0, horizon, w - 1, h - 1], fill=(40, 25, 10, 255))
        for x in range(2, w, 7):
            d.line([(x, horizon - 2), (x, horizon)], fill=(20, 12, 5, 255))
        d.line([(0, horizon - 1), (w - 1, horizon - 1)], fill=(20, 12, 5, 255))
    return s.drawn(f"ct_sunrise{w}x{h}", w, h, draw)


def neon(s, text, col, w):
    return s.word(text, col, font=5 if w < 40 else 6, shade=(60, 0, 40))


def times(s, prefix, t0=0.0, t1=1e9, exact=False):
    return [t for w, t, _ in s.cues.words if (w == prefix if exact else w.startswith(prefix)) and t0 <= t < t1]


def first(s, prefix, t0, t1, default=None, exact=False):
    ts = times(s, prefix, t0, t1, exact)
    return ts[0] if ts else default


# the hook events - the same moments the user's emoji pictures marked (Song Parts + hook words; the three
# instrumental-break pictures keep their times): (kind, word to time it by or None, the user's time)
EVENT_PLAN = [("gift", None, 4.3), ("texas", "texas", 22.6), ("step", "step", 26.2), ("smile", "smile", 30.1),
              ("crystal", "crystal", 37.8), ("cowboy", "cowboy", 40.5), ("drink", "drink", 43.8),
              ("texas", "texas", 47.9), ("snowman", None, 54.8), ("bell", None, 59.4), ("santa", None, 62.6),
              ("texas", "texas", 73.1), ("step", "step", 76.8), ("smile", "smile", 80.7),
              ("crystal", "crystal", 88.3), ("cowboy", "cowboy", 91.1), ("drink", "drink", 94.3),
              ("texas", "texas", 98.3), ("step", "step", 105.6), ("smile", "smile", 109.7),
              ("crystal", "crystal", 117.2), ("cowboy", "cowboy", 120.0), ("drink", "drink", 123.2),
              ("texas", "texas", 127.3)]
SPRITE = {"gift": "gift", "smile": "tree", "crystal": "crystal", "cowboy": "hat", "drink": "glass",
          "snowman": "snowman", "bell": "bell", "santa": "santa", "texas": "lonestar", "step": "boot"}
OUTRO = 130.9
SUNRISE_CLIP = (65.85, 69.45)       # the user's sunrise video on the matrices - left alone


def events(s):
    """[(kind, a, b)] scene windows: from just before the word to 2.4 s after (or the next scene)."""
    ts = []
    for kind, word, t in EVENT_PLAN:
        if word:
            t = first(s, word, t - 1.0, t + 1.0, t)
        ts.append((kind, t))
    out = []
    for i, (kind, t) in enumerate(ts):
        nxt = ts[i + 1][1] - 0.4 if i + 1 < len(ts) else OUTRO - 0.4
        out.append((kind, round(t - 0.35, 2), round(min(t + 2.4, nxt), 2), t))
    return out


def fit(s, name, kmax, wmax, hmax):
    """The biggest whole-pixel scale <= kmax at which sprite `name` fits wmax x hmax."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    k = kmax
    while k > 1 and (w * k > wmax or h * k > hmax):
        k -= 1
    return k


def sized(s, name, kmax, wmax, hmax, flip=False):
    return art(s, name, fit(s, name, kmax, wmax, hmax), flip)
