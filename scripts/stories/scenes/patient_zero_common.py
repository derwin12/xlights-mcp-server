"""Shared pixel art and timing for the Patient Zero stories (tree, windows, seeds, mini matrices).

All pictures are drawn pixel art (user 2026-11-30: no emoji faces). Sprites are ASCII maps; one character = one LED.
Song hooks (seconds, ShowFolderQA/ShowFolderAI Lyrics track) are looked up with s.cues.w(); CHORUSES are the four
party -> patient zero runs, VERSES/BRIDGE the stretches between them.
"""

PAL = {"R": (230, 20, 30), "r": (140, 0, 10), "P": (255, 120, 120), "G": (20, 190, 50), "g": (0, 110, 30),
       "L": (140, 255, 120), "Y": (255, 200, 30), "y": (200, 120, 0), "W": (255, 255, 255), "w": (190, 220, 255),
       "B": (110, 70, 30), "b": (70, 40, 20), "O": (255, 120, 0), "C": (255, 225, 190), "c": (220, 170, 140),
       "N": (40, 60, 160), "n": (20, 30, 90), "K": (40, 40, 50), "S": (150, 150, 160), "s": (90, 90, 100),
       "U": (60, 140, 255), "u": (150, 200, 255), "H": (250, 205, 90), "h": (190, 135, 45), "V": (160, 60, 220)}

ART = {
    "heart": """
.RR...RR.
RPRR.RRRR
RPRRRRRRR
RRRRRRRRR
.RRRRRRR.
..RRRRr..
...RRr...
....r....""",
    "heart_s": """
RR.RR
RRRRR
.RRR.
..R..""",
    "star": """
.....Y.....
.....Y.....
....YWY....
....YYY....
YYYYYYYYYYY
.YYYYYYYYy.
..YYYYYYy..
...YYYYy...
...YYyYY...
..YYy..Yy..
.Yy.....yY.""",
    "star_s": """
..Y..
.YWY.
YYYYY
.YYY.
.Y.Y.""",
    "germ": """
.......L.......
.L.....G.....L.
..G...GGG...G..
...GGGGGGGGG...
...GgGGGGGGG...
..GGGGGLGGgGG..
..GGLGGGGGGGG..
LGGGGGGGGgGGGGL
..GGGGgGGGGLG..
..GGGGGGGGGGG..
...GGGLGGGgG...
...GGGGGGGGG...
..G...GGG...G..
.L.....G.....L.
.......L.......""",
    "germ_s": """
L.G.L
.GGG.
GGLGG
.GgG.
L.G.L""",
    "trident_s": """
R.R.R
R.R.R
RRRRR
..R..
..r..
..R..
..r..
..R..""",
    "halo_s": """
.YYYYY.
Y.....Y
.YYYYY.""",
    "flame_gold": """
..Y..
.YWY.
.YWY.
YWWWY
YOWOY
.OOO.""",
    "flame_gold2": """
.Y...
.YY..
.YWY.
YWWWY
YOWOY
.OOO.""",
    "flame_red": """
..R..
.RYR.
.RYR.
RYYYR
RrYrR
.rrr.""",
    "flame_green": """
..L..
.LGL.
.LWL.
LGWGL
GgWgG
.ggg.""",
    "flame_blue": """
..u..
.uWu.
.uWu.
uUWUu
UNWNU
.NNN.""",
    "candle": """
.WWWW.
WWWWWW
WWWwWW
WWWWWW
WWwWWW
WWWWWW
WWWWWW
WWWWWW
WwWWWW
yYYYYy
YYYYYY
.yyyy.""",
    "smoke": """
.s.
s.s
.s.""",
    "bauble_s": """
..Y..
.RRR.
RWRRR
YYYYY
RRRRr
.RRr.""",
    "potion": """
..BB..
..WW..
..ww..
.wGGw.
wGGLGw
wGLGGw
wGGGGw
.wwww.""",
    "bubble": """
L
""",
    "flake": """
.....w.....
...w.W.w...
....WWW....
.w..wWw..w.
..W..W..W..
WWWWWWWWWWW
..W..W..W..
.w..wWw..w.
....WWW....
...w.W.w...
.....w.....""",
    "flake_s": """
w.W.w
.WWW.
WWWWW
.WWW.
w.W.w""",
    "card": """
WWWWWWW
WR....W
W.RRR.W
W.RRR.W
W..R..W
W....RW
WWWWWWW""",
    "card_back": """
NNNNNNN
NuNuNuN
NNuNuNN
NuNuNuN
NNuNuNN
NuNuNuN
NNNNNNN""",
    # mini-matrix characters (12 wide x 18 tall): she has blonde bangs and a red coat, he a green coat
    "girl": """
...HHHHHH...
..HHHHHHHH..
.HHHHHHHHHH.
.HHhhhhhhHH.
.HHCCCCCCHH.
.HHCKCCKCHH.
.HHCCCCCCHH.
.HHCcRRcCHH.
.HH.CCCC.HH.
..H.WWWW.H..
...RRRRRR...
..RRRRRRRR..
.CRRRRRRRRC.
.CRRRWRRRRC.
..RRRRRRRR..
..RRRRRRRR..
...KK..KK...
...KK..KK...""",
    "boy": """
....bbbb....
..bbbbbbbb..
..bbbbbbbb..
..bCCCCCCb..
..CCCCCCCC..
..CCKCCKCC..
..CCCCCCCC..
..CCcrrcCC..
...CCCCCC...
....WWWW....
...GGGGGG...
..GGGGGGGG..
.CGGGGGGGGC.
.CGGGWGGGGC.
..GGGGGGGG..
..GGGGGGGG..
...KK..KK...
...KK..KK...""",
    "house": """
......WW......
....WWWWWW....
..WWWWWWWWWW..
WWWWWWWWWWWWWW
.RRRRRRRRRRRR.
.RRRRRRRRRRRR.
.RYYRRBBRRYYR.
.RYYRRBBRRYYR.
.RRRRRBBRRRRR.
.RRRRRBBRRRRR.""",
    "house_red": """
......WW......
....WWWWWW....
..WWWWWWWWWW..
WWWWWWWWWWWWWW
.RRRRRRRRRRRR.
.RRRRRRRRRRRR.
.RPPRRBBRRPPR.
.RPPRRBBRRPPR.
.RRRRRBBRRRRR.
.RRRRRBBRRRRR.""",
    "figure": """
.R.
CCC
.R.
RRR
.K.
K.K""",
}


def art(s, name, scale=1):
    """Embed sprite `name` (ASCII map above) as a picture; `scale` doubles pixels."""
    rows = [r for r in ART[name].strip().splitlines() if r]
    w, h = max(len(r) for r in rows), len(rows)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"{name}{scale}", w * scale, h * scale, draw)


RED, GREEN, WHITE, GOLD = (255, 20, 20), (20, 220, 60), (255, 255, 255), (255, 190, 30)
ICE, SNOW, NIGHT = (64, 160, 255), (190, 230, 255), (6, 8, 30)


def runs(s):
    """The four chorus runs (party ... last 'zero') and the stretches between them, from the Lyrics track."""
    c = s.cues
    ch = []
    for after in (10, 60, 115, 250):
        a = c.w("party", after) - 0.4 if after < 250 else c.w("devil", after) - 4.0
        z = c.w_end("zero", c.w("patient", a)) + 0.3
        while True:   # a run may repeat "patient zero"; take the last one within 6 s
            try:
                nz = c.w("zero", z)
            except KeyError:
                break
            if nz - z > 6:
                break
            z = c.w_end("zero", nz) + 0.3
        ch.append((a, z))
    return ch
