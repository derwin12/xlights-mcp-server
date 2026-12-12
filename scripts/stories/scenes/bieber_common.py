"""Shared pixel art, colours and timing for Justin Bieber 'Megamix' (2026; YouTube FJRsZXRQNhc, 4:24).

A megamix: each song in it gets its own scene set (user 2026-12-11: "a scene set per song"), and there is no music
video on the garage (the video is a title card) - both garage doors carry a story.
  hook   the intro / 3:15 hook (every second, bigger / better / stronger, alive, fly): stopwatch, growing star,
         rocket, winged heart
  wdym   'What Do You Mean?': the ticking clock, question marks, yes / no (tick and cross), the hourglass
  waun   'Where Are U Now': night city, the phone, the map pin, marker doodles, the dolphin (the song's flute drop)
  aatw   'All Around the World': the spinning globe, the plane flying round, the hot-air balloon
  bab    'Beauty and a Beat': the pool party - disco ball, beach ball, boombox, balloons, the sun in shades
  bf     'Boyfriend': fireplace, mistletoe, the ring, a rose, shopping bags
  stl    'Somebody to Love': hearts, cupid's arrow, the love letter
Colours (all new, >= 40 RGB from every earlier song): neon pink, electric cyan, teal suit, blond gold, stage purple,
Christmas magenta-red, Christmas green, mint, plum, coral, white.
"""

import math
import random

PINK, CYAN, SUIT, BLOND = (216, 32, 164), (0, 152, 192), (4, 92, 108), (216, 192, 128)
STAGE, XRED, XGREEN, MINT = (130, 7, 200), (168, 0, 96), (40, 208, 48), (208, 240, 199)
PLUM, CORAL, WHITE = (76, 4, 64), (255, 148, 108), (255, 255, 255)
NIGHT = (8, 6, 30)
RED = (230, 20, 40)          # sprite-only red (roses, the cross, flames) - not a prop colour
YELLOW = (255, 220, 40)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Justin-Bieber-Megamix.story.json")

PAL = {"P": PINK, "p": (120, 16, 92), "C": CYAN, "c": (0, 80, 110), "T": SUIT, "B": BLOND, "b": (150, 120, 60),
       "S": STAGE, "s": (70, 4, 110), "R": XRED, "r": RED, "G": XGREEN, "g": (20, 110, 30), "M": MINT, "L": PLUM,
       "O": CORAL, "W": WHITE, "w": (190, 196, 210), "K": (90, 92, 104), "k": (44, 46, 56), "Y": YELLOW,
       "F": (255, 120, 20), "U": (30, 90, 220), "u": (10, 40, 120), "N": NIGHT, "D": (150, 90, 50),
       "d": (90, 52, 28), "H": (255, 170, 200)}

ART = {
    "qmark": """
..WWW..
.WW.WW.
.....WW
....WW.
...WW..
...WW..
.......
...WW..
...WW..
""",
    "tick": """
........G
.......GG
G.....GG.
GG...GG..
.GG.GG...
..GGG....
...G.....
""",
    "cross": """
r.....r
rr...rr
.rr.rr.
..rrr..
.rr.rr.
rr...rr
r.....r
""",
    "pin": """
..PPPPP..
.PPPPPPP.
PPPWWWPPP
PPWWWWWPP
PPWWWWWPP
PPPWWWPPP
.PPPPPPP.
.PPPPPPP.
..PPPPP..
...PPP...
...PPP...
....P....
....P....
""",
    "phone": """
.kkkkkkk.
kKKKKKKKk
kCCCCCCCk
kCMMMMCCk
kCCCCCCCk
kCCCPPPCk
kCCCCCCCk
kCMMMMCCk
kCCCCCCCk
kCCCPPPCk
kCCCCCCCk
kCCCCCCCk
kKKKKKKKk
kKKKWKKKk
.kkkkkkk.
""",
    "dolphin": """
C.......CC........
CC.....CCC........
.CCCCCCCCCCCCC....
..CCCCCCCCCCCCCC..
.CCCCCCCCCCCCWkC..
CC.MMMMMMMMMMCCCCC
C...MMMMMMMMMM....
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
    "dstar": """
.....W.....
....W.W....
WWWWW.WWWWW
.W.......W.
..W.....W..
..W..W..W..
.W..W.W..W.
WW.W...W.WW
W.........W
""",
    "dheart": """
.WW...WW.
W..W.W..W
W...W...W
W.......W
.W.....W.
..W...W..
...W.W...
....W....
""",
    "plane": """
......WW.......
W.....WWW......
WW....WWWW.....
WWWWWWWWWWWWWW.
wWCWCWCWCWWWWWW
.....WWWW......
.....WWW.......
.....WW........
""",
    "boombox": """
...kkkkkkkkkkk...
...k.........k...
PPPPPPPPPPPPPPPPP
PkkkPPPCCCPPPkkkP
kkKKkPPCCCPPkKKkk
kKwwKkPPPPPkKwwKk
kKwwKkPMMMPkKwwKk
kkKKkPPPPPPPkKKkk
PkkkPPPPPPPPPkkkP
PPPPPPPPPPPPPPPPP
""",
    "shades": """
kkkkkkkkkkkkk
.kkkkk.kkkkk.
.kkCkk.kkCkk.
..kkk...kkk..
""",
    "balloon": """
.PPP.
PPWPP
PPPPP
PPPPP
.PPP.
..P..
..w..
.w...
..w..
""",
    "ring": """
...W...
..WCW..
.WCWCW.
..WCW..
...W...
..BBB..
.B...B.
B.....B
.B...B.
..BBB..
""",
    "rose": """
..rRr..
.rRRRr.
.RrRrR.
..RRR..
...g...
.ggg...
...g...
...gg..
...g.g.
...g...
...g...
""",
    "mistletoe": """
.....b.....
...rrbrr...
..rr.r.rr..
...GGgGG...
.GGG.g.GGG.
GGG.WgW.GGG
.G..WWW..G.
""",
    "fire1": """
DDDDDDDDDDDDDDDDD
dDDDDDDDDDDDDDDDd
.ww...........ww.
.ww.kkkkkkkkk.ww.
.ww.k.......k.ww.
.ww.k...Y...k.ww.
.ww.k..YFY..k.ww.
.ww.k.YFrFY.k.ww.
.ww.k.FrYrF.k.ww.
.ww.k.DdDdD.k.ww.
wwwwwwwwwwwwwwwww
""",
    "fire2": """
DDDDDDDDDDDDDDDDD
dDDDDDDDDDDDDDDDd
.ww...........ww.
.ww.kkkkkkkkk.ww.
.ww.k..Y....k.ww.
.ww.k..YF.Y.k.ww.
.ww.k.YFY.F.k.ww.
.ww.k.FrFYFYk.ww.
.ww.k.YrrrFFk.ww.
.ww.k.DdDdD.k.ww.
wwwwwwwwwwwwwwwww
""",
    "bag": """
..k...k..
.k.....k.
.k.....k.
PPPPPPPPP
PPPPPPPPP
PPWWPWWPP
PPWWWWWPP
PPPWWWPPP
PPPPWPPPP
PPPPPPPPP
""",
    "rocket": """
....W....
...WWW...
...WCW...
..WWWWW..
..WCCCW..
..WCCCW..
..WWWWW..
..WWWWW..
..WPPPW..
.PWWWWWP.
PPWWWWWPP
PP.WWW.PP
P..YFY..P
...YFY...
....F....
""",
    "wingheart": """
W.....PP.PP.....W
WW...PPPPPPP...WW
.WWW.PPPPPPP.WWW.
..WWWPPPPPPPWWW..
...WW.PPPPP.WW...
....W..PPP..W....
........P........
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
    "arrow": """
W.W..........Y..
.W.W.........YY.
WWWWbbbbbbbbbYYY
.W.W.........YY.
W.W..........Y..
""",
    "letter": """
wwwwwwwwwww
wwWWWWWWWww
WwwWWWWWwwW
WWWwwPwwWWW
WWWWPPPWWWW
WWWWWPWWWWW
WWWWWWWWWWW
wwwwwwwwwww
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
    "note": """
..YYY
..Y.Y
..Y.Y
..Y..
YYY..
YYY..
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
    "balloonair": """
...PPPPP...
.PPCCPCCPP.
PPCCPPPCCPP
PCCPPPPPCCP
PCCPPPPPCCP
PPCCPPPCCPP
.PPCCPCCPP.
..PPCPCPP..
...PPPPP...
....w.w....
....w.w....
....DDD....
....DdD....
""",
    "icecream": """
..HHH..
.HHHHH.
.HHWHH.
.MMMMM.
MMMMMMM
.BBBBB.
.BbBbB.
..BBB..
..BbB..
...B...
""",
    "cloud": """
....www.....
..wwwwwww...
.wwwwwwwwww.
wwwwwwwwwwww
.wwwwwwwwww.
""",
    "snowflake": """
..W.W.W..
...WWW...
W..W.W..W
.WWWWWWW.
..W.W.W..
.WWWWWWW.
W..W.W..W
...WWW...
..W.W.W..
""",
}

# the little dancer, hood up (user 2026-12-11: "a pixel character that can dance like Justin ... a small appearance on the
# mega tree"): blond quiff, a cyan hoodie (rolled hood, white drawstrings), blue jeans, white sneakers; E = skin. 11x16, one pose per
# beat (flip = mirrored pose). No black features - the face is plain skin under the quiff.
PAL["E"] = (248, 200, 170)
DANCE = {
    "jd_stand": """
...CCCC....
..CBBBBC...
..CEEEEC...
..cEEEEc...
....EE.....
..CccccC...
.CCCWWCCC..
.C.CWWC.C..
.C.CCCC.C..
.E.CCCC.E..
...CCCC....
...UU.UU...
...UU.UU...
...UU.UU...
...UU.UU...
..WWW.WWW..
""",
    "jd_point": """
...CCCC...E
..CBBBBC..C
..CEEEEC.C.
..cEEEEcC..
....EE.C...
..CccccC...
.CCCWWCC...
.C.CWWC....
.C.CCCC....
.E.CCCC....
...CCCC....
...UU.UU...
...UU.UU...
...UU.UU...
...UU.UU...
..WWW.WWW..
""",
    "jd_groove": """
...........
...CCCC....
..CBBBBC...
..CEEEEC...
..cEEEEc...
E...EE...E.
CCCccccCCC.
...CWWC....
...CCCC....
...CCCC....
..UU..UU...
.UU....UU..
.UU....UU..
..UU..UU...
..UU..UU...
.WWW..WWW..
""",
    "jd_kick": """
....CCCC...
...CBBBBC..
...CEEEEC..
...cEEEEc..
.....EE....
...CccccC.E
..CCCWWCCC.
..C.CWWC...
..E.CCCC...
....CCCC...
....CCCC...
....UU.UU..
....UU..UU.
...UU....UW
...UU....WW
..WWW......
""",
    "jd_hype": """
.E......E..
.C.CCCC.C..
.CCBBBBCC..
.CCEEEECC..
..CEEEEC...
...CEEC....
...cccc....
..CCWWCC...
...CWWC....
...CCCC....
...CCCC....
...UU.UU...
...UU.UU...
..UU...UU..
..UU...UU..
.WWW...WWW.
""",
    "jd_back": """
...CCCC....
..CCCCCC...
..CCCCCC...
...CCCC....
....EE.....
..CCCCCC...
.CCCCCCCC..
.C.CCCC.C..
.C.CCCC.C..
.E.CCCC.E..
...CCCC....
...UU.UU...
...UU.UU...
...UU.UU...
...UU.UU...
..WWW.WWW..
""",
}
ART.update(DANCE)
# one bar-pair of moves (pose, mirrored); the routine loops - point both ways, groove, kick both ways, a spin, hype
ROUTINE = [("jd_stand", False), ("jd_point", False), ("jd_groove", False), ("jd_point", True),
           ("jd_kick", False), ("jd_kick", True), ("jd_back", False), ("jd_hype", False)]

# songs of the megamix, in order; part name -> song id (the colour pair comes from the part, the scenes from the song)
PARTS = [("intro", (0.0, 13.7)), ("ch1", (13.7, 40.58)), ("v1", (40.58, 61.69)), ("ch2", (61.69, 92.37)),
         ("br1", (92.37, 109.27)), ("ch3", (109.27, 143.1)), ("ch3b", (143.1, 176.77)), ("v2", (176.77, 195.53)),
         ("ch4", (195.53, 242.41)), ("ch5", (242.41, 259.28)), ("outro", (259.28, 261.0))]
SONG = {"intro": "hook", "ch1": "wdym", "v1": "waun", "ch2": "waun", "br1": "aatw", "ch3": "bab", "ch3b": "bab",
        "v2": "bf", "ch4": "hook", "ch5": "stl", "outro": "outro"}
TITLE = {"hook": ("THAT", "POWER"), "wdym": ("WHAT DO", "YOU MEAN?"), "waun": ("WHERE", "ARE U NOW"),
         "aatw": ("ALL AROUND", "THE WORLD"), "bab": ("BEAUTY", "AND A BEAT"), "bf": ("BOY", "FRIEND"),
         "stl": ("SOMEBODY", "TO LOVE"), "outro": ("JUSTIN", "BIEBER")}
COLS = {"intro": (PINK, CYAN), "ch1": (CYAN, BLOND), "v1": (STAGE, CYAN), "ch2": (PINK, MINT),
        "br1": (XGREEN, CYAN), "ch3": (CORAL, PINK), "ch3b": (PINK, BLOND), "v2": (XRED, BLOND),
        "ch4": (CYAN, PINK), "ch5": (XRED, WHITE), "outro": (STAGE, PLUM)}
# the hook runs the generic prop scripts take as --chorus
SPANS = [(13.7, 40.58), (61.69, 92.37), (143.1, 176.77), (195.53, 259.28)]


def song_parts(song):
    return [(n, ab) for n, ab in PARTS if SONG[n] == song]


def part_of(t):
    for name, (a, b) in PARTS:
        if a <= t < b:
            return name
    return "outro"


def song_of(t):
    return SONG[part_of(t)]


def runs(s=None):
    return list(SPANS)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


# ---------------------------------------------------------------- sprites

def rows_of(name):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


def _rows(name, flip, recolor):
    rows = rows_of(name)
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    return rows


def _tag(recolor):
    return "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))


def art(s, name, scale=1, flip=False, recolor=None):
    """An ART sprite; recolor = {"P": "C", ...} swaps palette letters."""
    rows = _rows(name, flip, recolor)
    w, h = len(rows[0]), len(rows)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"jb_{name}{scale}{'f' if flip else ''}{_tag(recolor)}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, fy=1.0, flip=False, recolor=None):
    """ART sprite drawn f times larger (fractional), fy times taller again (mega-tree rows sit closer)."""
    rows = _rows(name, flip, recolor)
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
    return s.drawn(f"jb_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{_tag(recolor)}", W, H, draw)


def fit(s, name, maxw, fmax=2.5, fy=1.0, flip=False, recolor=None):
    """The sprite as big as fits `maxw` LEDs wide (at most fmax times, never below 1x)."""
    return art_big(s, name, max(1.0, min(fmax, maxw / len(rows_of(name)[0]))), fy, flip, recolor)


def sky(s, key, top=NIGHT, bot=(40, 10, 70), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"jb_{key}{W}x{H}", W, H, draw)


def stars_bg(s, w, h, seed=1, n=None, base=NIGHT):
    rnd = random.Random(seed)

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=base + (255,))
        for _ in range(n or max(4, w * h // 40)):
            d.point((rnd.randrange(w), rnd.randrange(h)), fill=(200, 210, 255, 255))
    return s.drawn(f"jb_stars{w}x{h}_{seed}_{base[0]}", w, h, draw)


def water(s, w, h, phase, deep=(0, 60, 120), light=CYAN, key="w"):
    """Rolling pool water: a deep band with light crests moving by `phase` (0..1 = one wavelength)."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=deep + (255,))
        for x in range(w):
            y = round((h / 3) * (1 + math.sin((x / 6 + phase) * 2 * math.pi)) / 2)
            d.point((x, y), fill=light + (255,))
            if y + 2 < h and (x + round(phase * 12)) % 7 == 0:
                d.point((x, min(h - 1, y + 2)), fill=WHITE + (255,))
    return s.drawn(f"jb_{key}{w}x{h}_{round(phase * 100)}", w, h, draw)


def rolling(s, a, b, x, y, w, h, deep=(0, 60, 120), light=CYAN, key="w", step=0.15, z=5):
    """Water rolling for a span (a new phase every `step` s)."""
    t, k = a, 0
    while t < b - 0.05:
        q = min(b, t + step)
        s.pic(water(s, w, h, (k % 12) / 12, deep, light, key=key), t, q, x, y,
              fade_in=0.3 if k == 0 else 0, fade_out=0.3 if q >= b else 0, z=z)
        t, k = q, k + 1


def clock(s, d_px, minute, hour=0.3, face=WHITE, rim=BLOND, hand=(30, 30, 40), watch=False):
    """A round clock (d_px wide); minute / hour = hand turns 0..1 from 12 o'clock. watch: a stopwatch button."""
    top = 3 if watch else 0
    W, H = d_px, d_px + top

    def draw(d, im):
        if watch:
            d.rectangle([W // 2 - 1, 0, W // 2, 1], fill=rim + (255,))
            d.rectangle([W // 2 - 2, 2, W // 2 + 1, 2], fill=rim + (255,))
        d.ellipse([0, top, W - 1, top + d_px - 1], fill=rim + (255,))
        d.ellipse([1, top + 1, W - 2, top + d_px - 2], fill=face + (255,))
        cx, cy, r = (W - 1) / 2, top + (d_px - 1) / 2, (d_px - 2) / 2
        for k in range(12):
            if d_px >= 11 and k % 3 == 0:
                a = k / 12 * 2 * math.pi
                d.point((round(cx + math.sin(a) * (r - 1)), round(cy - math.cos(a) * (r - 1))), fill=rim + (255,))
        for turn, ln, col in ((hour, 0.5, hand), (minute, 0.85, PINK if watch else hand)):
            a = turn * 2 * math.pi
            d.line([(round(cx), round(cy)), (round(cx + math.sin(a) * r * ln), round(cy - math.cos(a) * r * ln))],
                   fill=col + (255,))
        d.point((round(cx), round(cy)), fill=PINK + (255,))
    return s.drawn(f"jb_clock{d_px}_{round(minute * 60)}_{round(hour * 12)}{'w' if watch else ''}{face[0]}", W, H,
                   draw)


def globe(s, d_px, phase):
    """The world turning (phase 0..1 = one turn): blue sea, green land scrolling across the disc."""
    land = ["....GG........GGG.......",
            "...GGGG...G..GGGGG....G.",
            "..GGGGG..GGGGGGGGGG..GG.",
            "...GGG....GGGGGGGG...G..",
            "....GG.....GGGG.GG......",
            ".....GG.....GGG.....GG..",
            "......G......GG....GGG..",
            "......GG......G.....G...",
            ".......G................"]
    LW = len(land[0])

    def draw(d, im):
        r = (d_px - 1) / 2
        for y in range(d_px):
            for x in range(d_px):
                dx, dy = (x - r) / (r + 0.5), (y - r) / (r + 0.5)
                if dx * dx + dy * dy > 1:
                    continue
                lon = math.asin(max(-1, min(1, dx / math.sqrt(max(1e-6, 1 - dy * dy))))) / math.pi + 0.5
                u = int((lon * LW / 2 + phase * LW)) % LW
                v = min(len(land) - 1, int((dy + 1) / 2 * len(land)))
                col = (40, 208, 48) if land[v][u] == "G" else (30, 90, 220)
                if dx * dx + dy * dy > 0.75:
                    col = tuple(int(c * 0.7) for c in col)
                d.point((x, y), fill=col + (255,))
    return s.drawn(f"jb_globe{d_px}_{round(phase * 100)}", d_px, d_px, draw)


def disco(s, d_px, phase):
    """A mirror ball: grey tiles, a few flashing white / coloured, changing with phase."""
    rnd = random.Random(round(phase * 100))
    cols = [(255, 255, 255), PINK, CYAN, BLOND]

    def draw(d, im):
        r = (d_px - 1) / 2
        for y in range(d_px):
            for x in range(d_px):
                if (x - r) ** 2 + (y - r) ** 2 > (r + 0.4) ** 2:
                    continue
                g = 150 if (x + y) % 2 else 110
                col = (g, g, g + 15)
                if rnd.random() < 0.12:
                    col = cols[rnd.randrange(len(cols))]
                d.point((x, y), fill=col + (255,))
    return s.drawn(f"jb_disco{d_px}_{round(phase * 100)}", d_px, d_px, draw)


def beachball(s, d_px, rot):
    """A beach ball (pink / white / cyan / gold segments) turned by rot (0..1)."""
    cols = [PINK, WHITE, CYAN, YELLOW, WHITE, XGREEN]

    def draw(d, im):
        r = (d_px - 1) / 2
        for y in range(d_px):
            for x in range(d_px):
                if (x - r) ** 2 + (y - r) ** 2 > (r + 0.4) ** 2:
                    continue
                a = (math.atan2(y - r, x - r) / (2 * math.pi) + rot) % 1.0
                col = cols[int(a * len(cols))]
                if (x - r) ** 2 + (y - r) ** 2 < 1.2:
                    col = WHITE
                d.point((x, y), fill=col + (255,))
    return s.drawn(f"jb_bball{d_px}_{round(rot * 100)}", d_px, d_px, draw)


def record(s, d_px, rot, label=PINK):
    """A spinning vinyl record: black with grooves, a coloured label with a white mark at angle rot."""
    def draw(d, im):
        r = (d_px - 1) / 2
        d.ellipse([0, 0, d_px - 1, d_px - 1], fill=(20, 20, 26, 255))
        for k in range(2, int(r) - 2, 2):
            d.ellipse([r - k, r - k, r + k, r + k], outline=(46, 46, 56, 255))
        lr = max(2, d_px // 5)
        d.ellipse([r - lr, r - lr, r + lr, r + lr], fill=label + (255,))
        a = rot * 2 * math.pi
        d.line([(round(r + math.sin(a) * (lr + 1)), round(r - math.cos(a) * (lr + 1))),
                (round(r + math.sin(a) * (r - 1)), round(r - math.cos(a) * (r - 1)))], fill=(120, 120, 140, 255))
        d.point((round(r), round(r)), fill=WHITE + (255,))
    return s.drawn(f"jb_rec{d_px}_{round(rot * 100)}{label[0]}", d_px, d_px, draw)


def eq_bars(s, w, h, levels, cols=(CYAN, PINK, WHITE), key="eq"):
    """Equalizer: len(levels) bars across w, each level 0..1 of h, coloured bottom -> top."""
    n = len(levels)

    def draw(d, im):
        bw = max(1, w // n - 1)
        for i, lv in enumerate(levels):
            x0 = i * (w // n)
            top = h - max(1, round(lv * h))
            for y in range(top, h):
                f = (h - y) / h
                col = cols[0] if f < 0.5 else cols[1] if f < 0.85 else cols[2]
                d.line([(x0, y), (x0 + bw - 1, y)], fill=col + (255,))
    tag = "".join(str(round(v * 9)) for v in levels)
    return s.drawn(f"jb_{key}{w}x{h}_{tag}{cols[0][0]}", w, h, draw)


def skyline(s, w, h, seed=4, lit=0.5, base=(20, 16, 50)):
    """A night city: dark towers with lit windows (lit = share of windows on)."""
    rnd = random.Random(seed)

    def draw(d, im):
        x = 0
        while x < w:
            bw, bh = rnd.randint(4, 8), rnd.randint(h // 3, h)
            d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=base + (255,))
            for yy in range(h - bh + 2, h - 1, 2):
                for xx in range(x + 1, x + bw - 1, 2):
                    if rnd.random() < lit:
                        d.point((xx, yy), fill=(255, 214, 120, 255) if rnd.random() < 0.8 else CYAN + (255,))
            x += bw + rnd.randint(0, 1)
    return s.drawn(f"jb_city{w}x{h}_{seed}_{round(lit * 10)}", w, h, draw)


def hourglass(s, w, h, frac, flip=False):
    """An hourglass with frac (0..1) of the sand run through."""
    def draw(d, im):
        gold, glass, sand = BLOND + (255,), (150, 190, 220, 255), YELLOW + (255,)
        d.rectangle([0, 0, w - 1, 1], fill=gold)
        d.rectangle([0, h - 2, w - 1, h - 1], fill=gold)
        mid = h // 2
        for y in range(2, h - 2):
            half = max(0, round((abs(y - mid) / (mid - 2)) * (w / 2 - 1)))
            d.point((w // 2 - half - 1, y), fill=glass)
            d.point((w // 2 + half, y), fill=glass)
        top_rows = list(range(2, mid))
        bot_rows = list(range(mid + 1, h - 2))
        n_top = round(len(top_rows) * (1 - frac))
        n_bot = round(len(bot_rows) * frac)
        for y in top_rows[len(top_rows) - n_top:]:
            half = max(0, round((abs(y - mid) / (mid - 2)) * (w / 2 - 1)))
            if half:
                d.line([(w // 2 - half, y), (w // 2 + half - 1, y)], fill=sand)
        for y in bot_rows[len(bot_rows) - n_bot:]:
            half = max(0, round((abs(y - mid) / (mid - 2)) * (w / 2 - 1)))
            if half:
                d.line([(w // 2 - half, y), (w // 2 + half - 1, y)], fill=sand)
        if 0 < frac < 1:
            d.line([(w // 2 - 1, mid - 1), (w // 2 - 1, h - 3)], fill=sand)
    return s.drawn(f"jb_hg{w}x{h}_{round(frac * 20)}", w, h, draw)
