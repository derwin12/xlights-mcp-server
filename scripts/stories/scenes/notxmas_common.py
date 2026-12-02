"""Shared pixel art and timing for Carly Rae Jepsen 'It's Not Christmas Till Somebody Cries' (official video, 174 s).

The video: a family Christmas dinner that comes apart - red damask wallpaper, a lit Christmas tree, Santa, relatives
in Christmas sweaters, everybody tearing up; Carly with pastel-pink waves in a red velvet dress with a white lace
collar; and the opening and closing shots inside a SNOW GLOBE.

Song motif for the house (made to differ from the other songs): the SNOW GLOBE - scenes inside a glass globe with
snow swirling, shaken on the hook; blue TEARDROPS for the crying; the colour unique to this song is her pink.
Scenes key off single hook words from the timed words (never quoted lyric lines - user 2026-12-02).
SPANS / CHORUS are set from the build's sections.
"""

# song parts (from the line timing; user-checked sections.json): intro 0-16.5, verse 16.5-28.1, CHORUS 28.1-64.5,
# verse 64.5-88, CHORUS 88-113.5, bridge 113.5-129.5, verse 129.5-141, CHORUS 141-153.5, outro 153.5-174.2
CHORUS = [(28.1, 64.5), (88.0, 113.5), (141.0, 153.5)]
BRIDGE = (113.5, 129.5)
OUTRO = (153.5, 174.2)
# the loud parts the generic prop scripts treat as "choruses": the 3 choruses, the last one running on to the end
SPANS = [(28.1, 64.5), (88.0, 113.5), (141.0, 174.2)]
PAL = {"R": (230, 16, 30), "r": (130, 0, 14), "Y": (255, 200, 40), "y": (190, 120, 0), "W": (255, 255, 255),
       "w": (190, 195, 210), "K": (20, 18, 24), "k": (70, 66, 76), "G": (20, 190, 60), "g": (0, 105, 35),
       "P": (245, 165, 185), "p": (205, 120, 145), "C": (252, 212, 192), "c": (215, 165, 145),
       "B": (120, 82, 50), "b": (70, 45, 30), "U": (90, 170, 255), "u": (30, 90, 200), "S": (180, 182, 195),
       "s": (100, 100, 115), "O": (255, 130, 0), "F": (255, 240, 180), "N": (40, 60, 160), "n": (14, 24, 90)}

RED, WHITE, GOLD, GREEN, PINK = (255, 16, 32), (255, 255, 255), (255, 192, 64), (0, 208, 64), (255, 112, 176)
ICE, CREAM, SILVER, NIGHT, DEEP = (128, 200, 255), (255, 232, 192), (175, 180, 200), (4, 6, 18), (100, 0, 16)
TEAR = (60, 150, 255)
# names the copied generic prop scripts expect
ROSE, TEAL, AQUA, LAV, MINT = PINK, ICE, ICE, (170, 120, 255), (120, 240, 200)
OPAL = (RED, WHITE, GREEN, PINK, GOLD)

ART = {
    "tear": """
..U..
..U..
.UUU.
UUWUU
UUUUU
.uUu.""",
    "tear_s": """
.U.
UWU
.u.""",
    # Carly: pastel-pink waves, red velvet dress with a white lace collar
    "carly": """
.PPPPP..
PPPPPPP.
PPCCCPP.
PPCCCPP.
Pp.C.pP.
.pWWWp..
..RWR...
..RRR...
.RRRRR..
.RRRRR..
RRRRRRR.
RRRRRRR.
rRrRrRr.
..C.C...""",
    "carly_s": """
.PP.
PCCP
.PP.
.WW.
RRRR
RRRR
.CC.""",
    # Santa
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
    # a relative in a green Christmas sweater
    "uncle": """
.bbbb.
bbbbbb
.CCCC.
.CKKC.
..CC..
GGGGGG
GWGGWG
GGGGGG
GGWWGG
GGGGGG
.NN.NN
.NN.NN
.KK.KK""",
    "grandma": """
.SSSS.
SSSSSS
.CCCC.
.CKKC.
..CC..
RRRRRR
RWRRWR
RRRRRR
.RRRR.
.RRRR.
RRRRRR
.C..C.""",
    "tree": """
....Y....
...GGG...
..GRGGG..
..GGGYG..
.GGWGGRG.
.GYGGGGG.
GGGGRGGWG
...bb....""",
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
    "gift": """
..WW..WW..
...WWWW...
RRRRWWRRRR
RRRRWWRRRR
WWWWWWWWWW
RRRRWWRRRR
RRRRWWRRRR
rrrrWWrrrr""",
    "stocking": """
.WWWW.
.RRRR.
.RRRR.
.RRRR.
.RRRR.
.RRRRRR
RRRRRRR
.RRRRR.""",
    "heart": """
.RR.RR.
RRRRRRR
RRWRRRR
.RRRRR.
..RRR..
...R...""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
    "candle": """
..Y..
.YOY.
..Y..
.WWW.
.WWW.
.WWW.
.WWW.
yyyyy""",
    "snowman": """
..KKK..
.KKKKK.
..WWW..
.WKWKW.
.WWOWW.
..WWW..
.WWWWW.
WWWKWWW
WWWWWWW
.WWKWW.
..WWW..""",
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
..wwwwRRwwww..
..wwwwRRwwww..""",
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
    return s.drawn(f"nx_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def globe(s, d_px):
    """A snow globe: a glass sphere (light outline, faint blue-white inside) on a red / gold base; d_px across."""
    r = d_px // 2
    h = d_px + max(3, d_px // 6)

    def draw(dr, im):
        dr.ellipse([0, 0, d_px - 1, d_px - 1], fill=(20, 30, 60, 255), outline=(200, 225, 255, 255))
        dr.arc([2, 2, d_px - 3, d_px - 3], 200, 260, fill=(255, 255, 255, 255))     # glass shine
        bh = h - d_px + 2
        dr.rectangle([r // 3, d_px - 2, d_px - 1 - r // 3, d_px - 2 + bh - 1], fill=(170, 10, 30, 255))
        dr.line([(r // 3, d_px - 2), (d_px - 1 - r // 3, d_px - 2)], fill=(255, 200, 40, 255))
        dr.line([(r // 3, h - 1), (d_px - 1 - r // 3, h - 1)], fill=(255, 200, 40, 255))
    return s.drawn(f"nx_globe{d_px}", d_px, h, draw)


def table(s, w):
    """The family dinner table: a white cloth, red runner, plates, two candles."""
    def draw(d, im):
        d.rectangle([0, 3, w - 1, 6], fill=(240, 236, 228, 255))
        d.line([(0, 4), (w - 1, 4)], fill=(170, 10, 30, 255))
        for x in range(3, w - 3, 6):
            d.ellipse([x, 2, x + 3, 3], fill=(255, 255, 255, 255))
        for x in (w // 3, 2 * w // 3):
            d.line([(x, 0), (x, 2)], fill=(255, 240, 200, 255))
            d.point((x, 0), fill=(255, 160, 0, 255))
        d.line([(1, 7), (1, 9)], fill=(110, 70, 40, 255))
        d.line([(w - 2, 7), (w - 2, 9)], fill=(110, 70, 40, 255))
    return s.drawn(f"nx_table{w}", w, 10, draw)


def times(s, prefix, t0=0.0, t1=1e9, exact=False):
    return [t for w, t, _ in s.cues.words if (w == prefix if exact else w.startswith(prefix)) and t0 <= t < t1]


def first(s, prefix, t0, t1, default=None, exact=False):
    ts = times(s, prefix, t0, t1, exact)
    return ts[0] if ts else default


def choruses(s):
    """Per loud part: a, z, hook times, and the key names the generic prop scripts use: lightning = the first
    'christmas', onyx / kiss = the first 'cries', opal1 = the second 'cries', stars / opal2 = the last 'cries',
    arms / sunshine = 'tears' (or None)."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        cr = times(s, "cries", a, z) or [bars[min(2, len(bars) - 1)]]
        xm = first(s, "christmas", a, z, a + 0.2)
        tears = first(s, "tears", a, z)
        onyx = cr[0]
        out.append(dict(a=a, z=z, cries=cr, christmas=times(s, "christmas", a, z), tears=tears,
                        kiss=onyx, stars=cr[-1] if cr[-1] > onyx + 2 else min(onyx + 6, z - 1), arms=tears,
                        pretty=cr, lightning=min(xm, onyx - 0.5), onyx=onyx, sky1=onyx + 1.0,
                        opal1=cr[1] if len(cr) > 1 else onyx + 3, sky2=cr[-1], opal2=min(cr[-1] + 1.2, z - 0.3),
                        sunshine=tears, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
