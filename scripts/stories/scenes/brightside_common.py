"""Shared pixel art and timing for The Killers 'Mr. Brightside' (official video, 227 s).

The video: a Moulin-Rouge style theatre - red velvet curtains and seats, a gold-glitter star backdrop, the band in
black suits with gold waistcoats, a woman with a cloud of white curls in a mint-green dress, a rival in a dinner
jacket, burlesque dancers, a game board of jewels, and fireworks over a night city.

Song motif for the house (made to differ from the other songs): the THEATRE - red velvet curtains open and close on
the matrices, gold-glitter stars behind; a red cardinal (a Christmas bird) that leaves its gold cage; green for
jealousy against red and gold.

Scenes key off single hook words from the timed words (never quoted lyric lines - user 2026-12-02).
SPANS / chorus keys are filled in from the build's Sections (see choruses()).
"""

# the loud parts: chorus 1 + its guitar break, chorus 2 + its break, the outro ('never') - the prop scripts' "choruses"
SPANS = [(61.6, 101.3), (152.4, 191.0), (191.0, 211.6)]
# the sung choruses alone (Sections track)
CHORUS = [(61.57, 83.2), (152.37, 173.99)]
OUTRO = (191.05, 211.64)
PAL = {"R": (230, 16, 30), "r": (130, 0, 14), "Y": (255, 200, 30), "y": (190, 120, 0), "W": (255, 255, 255),
       "w": (190, 190, 200), "K": (20, 18, 24), "k": (70, 66, 76), "G": (20, 200, 60), "g": (0, 110, 35),
       "M": (70, 235, 175), "m": (20, 150, 110), "C": (250, 205, 175), "c": (210, 150, 120),
       "H": (245, 245, 240), "h": (190, 190, 200), "B": (120, 82, 50), "b": (70, 45, 30), "N": (40, 70, 220),
       "n": (14, 24, 90), "S": (180, 182, 195), "s": (100, 100, 115), "O": (255, 130, 0), "F": (255, 240, 180),
       "P": (255, 110, 160), "D": (90, 0, 20)}

RED, WHITE, GOLD, GREEN, MINT = (255, 16, 32), (255, 255, 255), (255, 192, 32), (20, 200, 60), (60, 240, 170)
CREAM, SILVER, BLUE, NIGHT, VELVET = (255, 232, 192), (175, 180, 200), (60, 100, 255), (4, 4, 16), (110, 0, 14)
DEEP, PINK, ORANGE = (90, 0, 20), (255, 110, 160), (255, 130, 0)
# names the copied generic prop scripts expect
ROSE, TEAL, AQUA, LAV = RED, MINT, (120, 255, 220), (150, 90, 255)
OPAL = (RED, GOLD, GREEN, WHITE, MINT)

ART = {
    # the gold birdcage (door on the right)
    "cage": """
.....Y.....
....YyY....
...Y.Y.Y...
..Y..Y..Y..
.Y.Y.Y.Y.Y.
.Y.Y.Y.Y.Y.
.Y.Y.Y.Y.Y.
.Y.Y.Y.Y.Y.
.Y.Y.Y.Y.Y.
.Y.Y.Y.Y.Y.
.YYYYYYYYY.
YyyyyyyyyyY""",
    # a red cardinal (faces right)
    "bird": """
...R...
..RRR..
.RRKRO.
RRRRR..
.rRRRr.
...rr..""",
    "bird_up": """
R.....R
RR.R.RR
.RRRRR.
..RKRO.
..rRr..
...r...""",
    "heart": """
.RR.RR.
RRRRRRR
RRWRRRR
.RRRRR.
..RRR..
...R...""",
    # green heart (the green-eyed one)
    "heart_g": """
.GG.GG.
GGGGGGG
GGWGGGG
.GGGGG.
..GGG..
...G...""",
    # the green heart split along a jagged crack (same 7x6 canvas, so both halves line up with heart_g)
    "heart_gL": """
.GG....
GGGG...
GGW....
.GGG...
..G....
.......""",
    "heart_gR": """
....GG.
....GGG
...GGGG
....GG.
...GG..
...G...""",
    "lips": """
..RR..RR..
.RRRRRRRR.
RRRRRRRRRR
RDDDDDDDDR
.RRRRRRRR.
..RRRRRR..""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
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
    "moon": """
..FFF..
.FFF...
FFF....
FFF....
FFF....
.FFF...
..FFF..""",
    # a yellow taxi cab (faces right)
    # side view facing right (user 2026-12-04: the old one had its wheels below the tree's edge and read as a UFO):
    # white roof sign, lit windows, black / white checker stripe, round wheels with silver hubs, headlight, tail light
    "cab": """
......WWW......
....YYYYYYY....
...YwwYYwwYY...
.YYYwwYYwwYYYY.
YYYYYYYYYYYYYYF
RKWKWKWKWKWKWKY
YYYYYYYYYYYYYYY
.YKKKYYYYYKKKY.
..KSK.....KSK..""",
    # a gold Christmas bell
    "bell": """
....y....
...YYY...
..YYYYY..
..YYWYY..
.YYYWYYY.
.YYYYYYY.
YYYYYYYYY
yyyyyyyyy
....Y....""",
    "coin": """
.YYY.
YyYyY
YYyYY
YyYyY
.YYY.""",
    "halo": """
.YYYYY.
Y.....Y
.YYYYY.""",
    # Mr. Brightside's sun
    "sun": """
......Y......
..Y...Y...Y..
...Y..Y..Y...
....YYYYY....
...YYYYYYY...
..YYYWWWYYY..
YYYYYWWWYYYYY
..YYYWWWYYY..
...YYYYYYY...
....YYYYY....
...Y..Y..Y...
..Y...Y...Y..
......Y......""",
    "question": """
.YYY.
Y...Y
...Y.
..Y..
..Y..
.....
..Y..""",
    # him: black quiff, black suit, gold waistcoat (faces right)
    "him": """
.KKK..
KKKKK.
.CCC..
.CCK..
..C...
KKWKK.
KYWYK.
KYYYK.
KYYYK.
KKKKK.
.K.K..
.K.K..
.K.K..
KK.KK.""",
    "him_s": """
.KK.
.CC.
KYYK
KYYK
.KK.
.KK.
K..K""",
    # her: a cloud of white curls, mint-green dress
    "her": """
.HHHHH..
HHHHHHH.
HHCCCHH.
HHCCCHH.
HH.C.HH.
.HMMMH..
..MMM...
..MMM...
.MMMMM..
.MMMMM..
MMMMMMM.
MMMMMMM.
MmMmMmM.
..C.C...""",
    "her_s": """
.HH.
HCCH
.HH.
.MM.
MMMM
MMMM
.CC.""",
    # the rival in a dinner jacket (faces left)
    "rival": """
..bbb.
.bbbbb
..CCC.
..kCC.
...C..
.KKWKK
.KKWKK
.KKKKK
.KKKKK
.KKKKK
..K.K.
..K.K.
..K.K.
.KK.KK""",
    "house": """
...k..........
...k..ss......
...k.sSSs.....
....sSSSSs....
...sSSSSSSs...
..sSSSSSSSSs..
.ssssssssssss.
..wwwwwwwwww..
..wYYwwwwYYw..
..wYYwwwwYYw..
..wwwwBBwwww..
..wwwwBBwwww..""",
    "tree": """
....Y....
...GGG...
..GRGGG..
..GGGYG..
.GGWGGRG.
.GYGGGGG.
GGGGRGGWG
...bb....""",
    "gift_box": """
RRRRYYRRRR
RRRRYYRRRR
RRRRYYRRRR
YYYYYYYYYY
RRRRYYRRRR
RRRRYYRRRR
RRRRYYRRRR
rrrrYYrrrr""",
    "gift_lid": """
..YY..YY..
...YYYY...
....YY....
rrrrYYrrrr
RRRRYYRRRR""",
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
    return s.drawn(f"mb_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def curtain(s, w, h, side):
    """Half a red velvet theatre curtain (w x h): vertical folds, a gold fringe at the bottom and gold tie-back
    edge on the inside. side 'L' or 'R' (the inner edge faces the middle)."""
    def draw(d, im):
        for x in range(w):
            fold = (x * 3) % 7
            col = (150 + fold * 12, 0, 14 + fold * 2) if fold < 5 else (90, 0, 12)
            d.line([(x, 0), (x, h - 1)], fill=col + (255,))
        d.line([(0, h - 1), (w - 1, h - 1)], fill=(255, 200, 30, 255))
        for x in range(0, w, 2):
            d.point((x, h - 2), fill=(255, 200, 30, 255))
        ex = w - 1 if side == "L" else 0
        d.line([(ex, 0), (ex, h - 1)], fill=(255, 200, 30, 255))
    return s.drawn(f"mb_curtain{side}{w}x{h}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9, exact=False):
    return [t for w, t, _ in s.cues.words if (w == prefix if exact else w.startswith(prefix)) and t0 <= t < t1]


def first(s, prefix, t0, t1, default=None, exact=False):
    ts = times(s, prefix, t0, t1, exact)
    return ts[0] if ts else default


def choruses(s):
    """Per loud part: a, z, its hook times, and the key names the generic prop scripts use (copied from
    Opalite / Fireball / Pretty Baby): kiss = 'jealousy', stars = 'destiny', arms = 'brightside', lightning =
    'jealousy', onyx = 'price', opal1 / sky2 = 'destiny', opal2 / sunshine = 'brightside'. The outro has no
    chorus words: its keys are its 'never's."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        nv = times(s, "never", a, z)
        jeal = first(s, "jealous", a, z, nv[0] if nv else bars[0])
        price = first(s, "price", a, z, nv[1] if len(nv) > 1 else bars[min(3, len(bars) - 1)])
        dest = first(s, "destiny", a, z, nv[2] if len(nv) > 2 else bars[len(bars) // 2])
        bright = first(s, "brightside", a, z, nv[-1] if nv else None)
        out.append(dict(a=a, z=z, jeal=jeal, price=price, destiny=dest, bright=bright, never=nv,
                        kiss=jeal, stars=dest, arms=bright, pretty=times(s, "jealous", a, z) or nv,
                        lightning=jeal, onyx=price, sky1=price + 1.0, opal1=dest, sky2=dest,
                        opal2=min((bright or dest + 2.0), z - 0.3), sunshine=bright, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
