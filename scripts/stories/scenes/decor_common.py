"""Shared pixel art and timing for Bob Rivers 'Decorations' (Twisted Christmas, a Good Vibrations parody, 2:30).

The video: a young man in a Santa hat and a tan work jacket covers his house in lights - candy-cane lamps, a Santa on
the roof, plastic reindeer, a yard full of inflatables - while the neighbours stop their cars and stare; the power
station strains, a fire crew turns up, the hazmat suit comes out, the street glows from space. A neighbour shouts at
him at three in the morning. He keeps it all up through winter and spring (a church nativity: Mary, the Wise Men,
an Easter bunny on the lawn), nuns dance on 'amen', then a party in a tree lot and Santas running on a summer beach
on the 'fa la la's; the last chorus returns to the blazing house, the garage door reads MERRY CHRISTMAS.
Never quote the lyrics: scenes key off single words from the timing data (times()).

The song's parts (sections.json) - ACTS below; `choruses(s)` returns the hook runs with the key names the copied
generic prop scripts expect.
"""

import json
import math
import random
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("decor_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]

INTRO = (0.0, 6.9)            # title card
LIGHTS = (6.9, 21.2)          # he loves the lights, the neighbours stop their cars and stare
ROOF = (21.2, 32.3)           # Santa on the roof, candy canes, reindeer everywhere
CHORUS1 = (32.3, 45.5)        # stringing up decorations: the power station strains, icicles, imported lights
CHORUS2 = (45.5, 59.0)        # fire stations, radiation, the neighbours run out of patience
NEIGHBOUR = (59.0, 65.6)      # spoken: a neighbour shouts at three in the morning
WINTER = (65.6, 88.5)         # up all winter, a tribute, past Easter
AMEN = (88.5, 94.3)           # nuns dance
MANGER = (94.3, 108.3)        # manger, wise men, nutcrackers, drummer boy
FALA = (108.3, 125.5)         # the fa-la-las: Santas on a summer beach
FINAL = (125.5, 141.4)        # the last chorus, the blazing house
OUTRO = (141.4, 150.0)        # MERRY CHRISTMAS on the garage door
ACTS = [INTRO, LIGHTS, ROOF, CHORUS1, CHORUS2, NEIGHBOUR, WINTER, AMEN, MANGER, FALA, FINAL, OUTRO]

PAL = {"R": (224, 40, 48), "r": (140, 10, 20), "G": (40, 168, 64), "g": (10, 90, 30), "Y": (224, 208, 88),
       "y": (216, 152, 48), "B": (64, 64, 216), "b": (20, 20, 90), "W": (255, 255, 255), "w": (190, 195, 210),
       "K": (16, 16, 22), "k": (70, 70, 80), "T": (72, 200, 200), "P": (248, 152, 192), "E": (250, 208, 180),
       "e": (215, 160, 132), "N": (130, 80, 40), "n": (80, 45, 20), "O": (255, 140, 30), "S": (230, 200, 140),
       "M": (150, 155, 165), "m": (95, 100, 110), "C": (150, 210, 255), "H": (165, 120, 70), "J": (175, 135, 80)}

# this song's own colours (story.json uses the same hexes; >= 42 RGB from every earlier song)
FIRE, HOLLY, BULB, TINSEL = (224, 40, 48), (40, 168, 64), (216, 152, 48), (224, 208, 88)
SURF, EASTER, NIGHTB = (72, 200, 200), (248, 152, 192), (64, 64, 216)
WHITE = (255, 255, 255)
C9 = (FIRE, HOLLY, NIGHTB, BULB, TINSEL)                  # the multicolour C9 string
NIGHT = (4, 4, 18)
SKY_TOP, SKY_BOT = (2, 2, 14), (20, 16, 60)              # the street at night
DAY_TOP, DAY_BOT = (90, 170, 230), (200, 230, 250)       # the summer beach sky
# names the copied generic prop scripts expect
RED, GREEN, GOLD, BLUE, DEEP = FIRE, HOLLY, TINSEL, NIGHTB, (110, 10, 20)
TEAL, LAV, AQUA, PINK, CYAN, PURPLE, ORANGE = SURF, EASTER, SURF, EASTER, SURF, NIGHTB, BULB
SKY, SP_ORANGE, BROWN, SEA, SUN, CORAL = NIGHTB, WHITE, (140, 85, 40), SURF, TINSEL, FIRE
ROOM_TOP, ROOM_BOT, WIN_TOP, WIN_BOT = (40, 18, 8), (110, 60, 20), SKY_TOP, SKY_BOT
OPAL = (FIRE, HOLLY, NIGHTB, BULB, WHITE)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Bob-Rivers-Decorations.story.json")

ART = {
    "santa": """
...RRR...
..RRRRRW.
.WWWWWWW.
..EKEKE..
..EEEEE..
.WWWWWWW.
..WWWWW..
RRRRRRRRR
RRRKYKRRR
.RRRRRRR.
.KK...KK.""",
    # Santa on the beach: shades, red trunks, no coat
    "santa_beach": """
...RRR...
..RRRRRW.
.WWWWWWW.
..KKKKK..
..EEEEE..
.WWWWWWW.
E.WWWWW.E
.EEEEEEE.
.EEEEEEE.
.RRRRRRR.
.EE...EE.""",
    "santa_beach2": """
...RRR...
..RRRRRW.
.WWWWWWW.
..KKKKK..
..EEEEE..
EWWWWWWWE
..WWWWW..
.EEEEEEE.
.EEEEEEE.
.RRRRRRR.
EE.....EE""",
    # the plastic light-up reindeer, red nose
    "reindeer": """
.n.n........
..n.........
..NNN.......
.RNKN.......
..NN........
..NNNNNNNNN.
..NNNNNNNNNN
..N.N...N.N.
..N.N...N.N.""",
    "cane": """
.WRW.
R...R
W...W
....R
....W
....R
....W
....R
....W
....R""",
    "bolt": """
..YYY
.YYY.
.YY..
YYYYY
..YY.
..Y..
.Y...
Y....""",
    "firetruck": """
....MMMMMMMMM...
.CC.RRRRRRRRRRR.
.CCRRRRRRRRRRRR.
RRRRRRWWWWRRRRRR
YRRRRRRRRRRRRRRR
RRRRRRRRRRRRRRRR
.KwK.......KwK..
.KKK.......KKK..""",
    "siren": """
RRR""",
    "car": """
...wwwwww.....
..wCCwCCCw....
YwwwwwwwwwwwwR
wwwwwwwwwwwwww
.KK.......KK..""",
    "bunny": """
.W...W...
.WP.WP...
.WP.WP...
.WWWWW...
WWKWKWW..
WWWPWWW..
.WWWWW...
WWWWWWWW.
WWWWWWWWW
.WW..WW..""",
    "egg_p": """
.P.
PWP
PPP
.P.""",
    "egg_t": """
.T.
TYT
TTT
.T.""",
    "egg_y": """
.Y.
YPY
YYY
.Y.""",
    "star": """
...Y...
...Y...
YYYYYYY
.YYYYY.
..YYY..
.YY.YY.
Y.....Y""",
    "manger": """
...........
...YYYYY...
..YEEEEEY..
.YYWWWWWYY.
NNNNNNNNNNN
.N.......N.
N.........N""",
    "wiseman": """
..Y.Y.Y..
..YYYYY..
..EEEEE..
..EKEKE..
..EEEEE..
..wwwww..
.BBBBBBB.
BBBBYYBBB
.BBBYYBB.
.BBBBBBB.
.BBBBBBB.
..BBBBB..""",
    "wiseman2": """
..Y.Y.Y..
..YYYYY..
..NNNNN..
..NKNKN..
..NNNNN..
.........
.RRRRRRR.
RRRRWWRRR
.RRRWWRR.
.RRRRRRR.
.RRRRRRR.
..RRRRR..""",
    "nutcracker": """
.KKK.
.KKK.
.KKK.
YYYYY
.EEE.
.KEK.
.WWW.
.WWW.
RRYRR
RRYRR
RRYRR
.BBB.
.B.B.
.K.K.""",
    "drum": """
Y.....Y
.Y...Y.
RRRRRRR
WYRYRYW
WRYRYRW
RRRRRRR""",
    "drummer": """
..nnn..
.nEEEn.
..EKE..
..EEE..
.GGGGG.
GGGGGGG
.GGGGG.
..N.N..""",
    "nun": """
..KKK..
.KKKKK.
KKWWWKK
KKEKEKK
KKEEEKK
KKWWWKK
KKKKKKK
KKKKKKK
KKKKKKK
.KKKKK.
.KK.KK.""",
    "nun_up": """
E.KKK.E
EKKKKKE
KKWWWKK
KKEKEKK
KKEEEKK
.KWWWK.
.KKKKK.
KKKKKKK
KKKKKKK
.KKKKK.
.KK.KK.""",
    # the young man stringing his lights: Santa hat, tan jacket
    "guy": """
...RRR..
..RRRRRW
.WWWWWW.
..HEEEH.
..EKEKE.
..EEEEE.
.JJWWWJJ
JJJWWWJJJ
JJJWWWJJJ
E.JJJJJ.E
..bbbbb.
..bb.bb.
..KK.KK.""",
    # the neighbour at three in the morning: nightcap, angry brows
    "neighbour": """
...BBBBW
..BBBB..
.BBBBB..
.EEEEE..
EKKEKKE.
EEKEKEE.
EEEEEEE.
EEKKKEE.
.EEEEE..
.wwwww..""",
    "moon": """
..YYY.
.YY...
YY....
YY....
YY....
.YY...
..YYY.""",
    "halo": """
.YYYYY.
Y.....Y
.YYYYY.""",
    "plug": """
.M.M.
.M.M.
KKKKK
KKKKK
.KKK.
..K..
..K..""",
    "wreath": """
..GGG..
.GRGGG.
GG...GG
GR...GG
GG...RG
.GGRGG.
..RRR..
.R.R.R.""",
    "snowman": """
..KKK..
.KKKKK.
..WWW..
.WKWKW.
..WOW..
.WWWWW.
WWWKWWW
WWWWWWW
.WWWWW.""",
    "flake": """
...W...
.W.W.W.
..WWW..
WWWCWWW
..WWW..
.W.W.W.
...W...""",
    "flake_s": """
.W.
WCW
.W.""",
    "spark": """
.Y.
YWY
.Y.""",
    "raindrop": """
C
C""",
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
    return s.drawn(f"dc_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, flip=False):
    """ART sprite drawn f times larger (fractional scale)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    W, H = round(w * f), round(h * f)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([round(x * f), round(y * f), round((x + 1) * f) - 1, round((y + 1) * f) - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"dc_{name}x{round(f * 100)}{'f' if flip else ''}", W, H, draw)


def sky(s, key, top=SKY_TOP, bot=SKY_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def house(s, w, h, lit=1.0, seed=0, key="dc_house", windows=True, garage=False):
    """A two-storey house front w x h on a transparent canvas: a gable roof outlined in C9 bulbs (lit = the share
    of bulbs on, 0..1, in a fixed random order), warm windows, a door; garage=True adds a white garage door."""
    def draw(d, im):
        rnd = random.Random(seed)
        roof_h = max(3, h * 2 // 5)
        wall = (60, 50, 70, 255)
        d.rectangle([1, roof_h, w - 2, h - 1], fill=wall)
        mid = w // 2
        d.polygon([(0, roof_h), (mid, 0), (w - 1, roof_h)], fill=(40, 30, 45, 255))
        if windows:
            ww = max(2, w // 7)
            for x in (w // 5, w - w // 5 - ww):
                d.rectangle([x, roof_h + 2, x + ww - 1, roof_h + 2 + ww - 1], fill=(250, 200, 110, 255))
        dw = max(2, w // 8)
        d.rectangle([mid - dw // 2, h - 1 - max(3, h // 4), mid - dw // 2 + dw - 1, h - 1], fill=(110, 20, 25, 255))
        if garage:
            gx0, gx1 = w - 2 - w // 3, w - 3
            d.rectangle([gx0, h - 1 - max(3, h // 4), gx1, h - 1], fill=(235, 235, 235, 255))
        pts = []                                      # bulbs along both roof slopes and the eaves
        n = max(4, w // 2)
        for i in range(n + 1):
            f = i / n
            pts.append((round(f * mid), round(roof_h - f * roof_h)))
            pts.append((round(mid + f * (w - 1 - mid)), round(f * roof_h)))
        for x in range(1, w - 1, 2):
            pts.append((x, roof_h))
        pts = list(dict.fromkeys(pts))
        order = list(range(len(pts)))
        rnd.shuffle(order)
        on = set(order[:round(lit * len(pts))])
        for i, (x, y) in enumerate(pts):
            if i in on:
                d.point((x, y), fill=C9[i % len(C9)] + (255,))
    return s.drawn(f"{key}{w}x{h}l{round(lit * 100)}s{seed}{'g' if garage else ''}{'' if windows else 'nw'}",
                   w, h, draw)


def pylon(s, w, h, key="dc_pylon"):
    """A power-line pylon: a grey lattice tower with two cross arms and hanging insulators."""
    def draw(d, im):
        c, c2 = (150, 155, 165, 255), (95, 100, 110, 255)
        mid = w // 2
        d.line([(mid, 0), (1, h - 1)], fill=c)
        d.line([(mid, 0), (w - 2, h - 1)], fill=c)
        for k, y in enumerate(range(3, h - 1, 3)):         # lattice
            x0 = mid - (mid - 1) * y / (h - 1)
            x1 = mid + (w - 2 - mid) * y / (h - 1)
            d.line([(x0, y), (x1, y)], fill=c2)
            if k % 2 == 0:
                d.line([(x0, y), (x1, y + 3)], fill=c2)
        for y, span in ((h // 5, w // 2), (h // 3, w // 2 - 1)):
            d.line([(mid - span, y), (mid + span, y)], fill=c)
            for x in (mid - span, mid + span):
                d.point((x, y + 1), fill=(200, 210, 230, 255))
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def radiation(s, r=6, key="dc_rad"):
    """The radiation trefoil: black blades on a yellow disc."""
    size = 2 * r + 1

    def draw(d, im):
        d.ellipse([0, 0, size - 1, size - 1], fill=(240, 220, 40, 255))
        for k in range(3):
            a0 = -90 + k * 120 - 30
            d.pieslice([1, 1, size - 2, size - 2], a0, a0 + 60, fill=(16, 16, 22, 255))
        d.ellipse([r - max(1, r // 4) - 1, r - max(1, r // 4) - 1, r + max(1, r // 4) + 1, r + max(1, r // 4) + 1],
                  fill=(240, 220, 40, 255))
        d.ellipse([r - max(0, r // 5), r - max(0, r // 5), r + max(0, r // 5), r + max(0, r // 5)],
                  fill=(16, 16, 22, 255))
    return s.drawn(f"{key}{r}", size, size, draw)


def earth(s, r=8, glow=0.0, key="dc_earth"):
    """The Earth from space: blue ocean, green land, and on the night side the lights of a street glowing
    (glow 0..1 - the house's decorations seen from orbit)."""
    size = 2 * r + 1

    def draw(d, im):
        rnd = random.Random(7)
        d.ellipse([0, 0, size - 1, size - 1], fill=(30, 70, 190, 255))
        for _ in range(r * 2):
            x, y = rnd.randint(1, size - 2), rnd.randint(1, size - 2)
            if (x - r) ** 2 + (y - r) ** 2 < (r - 1) ** 2:
                d.ellipse([x - 1, y - 1, x + 1, y], fill=(40, 150, 60, 255))
        for y in range(size):                          # the night side (right half) darker
            for x in range(r + 1, size):
                if (x - r) ** 2 + (y - r) ** 2 <= r * r:
                    p = im.getpixel((x, y))
                    im.putpixel((x, y), (p[0] // 3, p[1] // 3, p[2] // 3, 255))
        if glow > 0:
            for _ in range(round(glow * r * 2)):
                x, y = rnd.randint(r + 1, size - 2), rnd.randint(2, size - 3)
                if (x - r) ** 2 + (y - r) ** 2 < (r - 1) ** 2:
                    d.point((x, y), fill=(255, 220, 120, 255))
            d.point((r + r // 2, r - 1), fill=(255, 255, 255, 255))     # one house brighter than the rest
            d.point((r + r // 2 + 1, r - 1), fill=(255, 80, 60, 255))
    return s.drawn(f"{key}{r}g{round(glow * 100)}", size, size, draw)


def meter(s, w=11, h=15, key="dc_meter"):
    """The electric meter: a glass dome on a grey base with the dial disc (drawn edge-on as a bar)."""
    def draw(d, im):
        d.rectangle([1, h - 4, w - 2, h - 1], fill=(95, 100, 110, 255))
        d.ellipse([0, 0, w - 1, h - 3], fill=(150, 200, 230, 255))
        d.ellipse([1, 1, w - 2, h - 4], fill=(30, 40, 60, 255))
        for k in range(4):                                 # four small dials
            x = 2 + k * (w - 4) // 4
            d.point((x, 4), fill=(255, 255, 255, 255))
        d.line([(2, h // 2 + 1), (w - 3, h // 2 + 1)], fill=(150, 155, 165, 255))
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def disc_mark(s, key="dc_discmark"):
    return s.drawn(key, 1, 1, lambda d, im: d.point((0, 0), fill=(255, 40, 40, 255)))


def sun(s, r=5, key="dc_sun"):
    size = 2 * r + 1
    return s.drawn(f"{key}{r}", size, size, lambda d, im: (d.ellipse([0, 0, size - 1, size - 1],
                                                                       fill=(255, 220, 90, 255)),
                                                             d.ellipse([2, 2, size - 3, size - 3],
                                                                       fill=(255, 245, 180, 255))))


def palm(s, h=16, key="dc_palm"):
    w = 11

    def draw(d, im):
        for y in range(4, h):                                # trunk curving a little
            x = 5 + round(1.5 * math.sin(y / h * 2))
            d.point((x, y), fill=(150, 100, 50, 255) if y % 2 else (120, 80, 40, 255))
        x0 = 5 + round(1.5 * math.sin(4 / h * 2))
        for dx, dy in ((-5, 2), (-4, 0), (4, 0), (5, 2), (-2, -1), (2, -1)):
            d.line([(x0, 4), (x0 + dx, 4 + dy)], fill=(40, 168, 64, 255))
        d.point((x0 - 1, 5), fill=(110, 70, 30, 255))
        d.point((x0 + 1, 5), fill=(110, 70, 30, 255))
    return s.drawn(f"{key}{h}", w, h, draw)


def beach(s, key="dc_beach"):
    """Summer beach backdrop: sky, sea with a surf line, sand."""
    W, H = s.W, s.H

    def draw(d, im):
        sea_y, sand_y = H * 55 // 100, H * 72 // 100
        for y in range(sea_y):
            f = y / max(1, sea_y - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(DAY_TOP[i] + (DAY_BOT[i] - DAY_TOP[i]) * f)
                                                    for i in range(3)) + (255,))
        d.rectangle([0, sea_y, W - 1, sand_y - 1], fill=(30, 140, 170, 255))
        d.line([(0, sea_y), (W - 1, sea_y)], fill=(72, 200, 200, 255))
        for x in range(0, W, 3):
            d.point((x, sand_y - 1), fill=(255, 255, 255, 255))
        d.rectangle([0, sand_y, W - 1, H - 1], fill=(230, 200, 140, 255))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def garage_door(s, w, h, key="dc_garage"):
    """The white garage door at the end (the video's last shot): panels, a little wreath; the words go on top."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(225, 225, 230, 255))
        for y in range(h // 4, h, h // 4):
            d.line([(0, y), (w - 1, y)], fill=(170, 170, 180, 255))
        d.rectangle([0, 0, w - 1, 0], fill=(140, 140, 150, 255))
        for x in range(1, w - 1, 2):                         # icicle lights along the top
            d.point((x, 1), fill=(255, 255, 255, 255) if x % 4 == 1 else (200, 220, 255, 255))
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def bulb_string(s, w, n_on, seed=0, key="dc_string", sag=2):
    """A sagging string of C9 bulbs w wide; the first n_on bulbs (left to right) lit."""
    h = sag + 3

    def draw(d, im):
        for x in range(w):
            y = round(sag * math.sin(math.pi * (x % 12) / 12))
            d.point((x, y), fill=(30, 60, 30, 255))
        for k, x in enumerate(range(1, w, 3)):
            y = round(sag * math.sin(math.pi * (x % 12) / 12))
            col = C9[(k + seed) % len(C9)] if k < n_on else (50, 50, 55)
            d.rectangle([x, y + 1, x, y + 2], fill=col + (255,))
    return s.drawn(f"{key}{w}n{n_on}s{seed}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


DEFAULT_SPANS = [(32.3, 45.5), (45.5, 59.0), (88.5, 94.3), (108.3, 125.5), (125.5, 141.4)]


def choruses(s):
    c = s.cues
    spans = SPANS or DEFAULT_SPANS
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        deco = times(s, "decorat", a, z) or times(s, "amen", a, z) or times(s, "fa", a, z)[::2]
        stat = times(s, "station", a, z) or times(s, "radiat", a, z)
        bars = c.bars_in(a, z) or [a]
        light = deco[0] if deco else (words[0] if words else c.beat_after(a + 0.2))
        onyx = stat[0] if stat else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = stat[-1] if stat and stat[-1] > opal1 + 0.5 else (words[-1] if words and words[-1] > opal1 + 1
                                                                 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=deco, merry=stat, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=deco, happy=deco, boys=stat, snow=stat,
                        diego=stat))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 0.5]


def walker(s, keys, t0, t1, p0, p1, z=20, beats=None):
    """Move from p0 to p1 over t0..t1, switching between frames `keys` on every beat."""
    marks = [t0] + [t for t in (beats if beats is not None else s.cues.beats_in(t0 + 0.05, t1 - 0.05))] + [t1]
    span = max(1e-6, t1 - t0)

    def at(t):
        f = (t - t0) / span
        return p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(keys[i % len(keys)], a, b, *at(a), to=at(b), z=z)


def snowfall(s, t0, t1, x0, x1, *, n=10, scale=1, top=-3, bottom=None, seed=0, z=26, key="flake"):
    """Small things drifting down over x0..x1 from t0, staggered, each falling for ~3 s, until t1."""
    rnd = random.Random(seed)
    bottom = bottom if bottom is not None else s.H + 3
    flake = art(s, key, scale) if key in ART else key
    t = t0
    k = 0
    while t < t1 - 0.5:
        x = rnd.uniform(x0, x1)
        dur = rnd.uniform(2.4, 3.6)
        s.glide(flake, [(t, x, top), (min(t1, t + dur), x + rnd.uniform(-3, 3), bottom)], z=z)
        k += 1
        t += max(0.15, (t1 - t0) / max(1, n * (t1 - t0) / 3.0))
    return k


def flicker(s, keys, t0, t1, x, y, z=20, every=0.25):
    """Alternate frames every `every` s."""
    t, i = t0, 0
    while t < t1 - 0.01:
        s.pic(keys[i % len(keys)], t, min(t1, t + every), x, y, z=z)
        t += every
        i += 1


def blink_pics(s, on_key, off_key, t0, t1, x, y, z=20, seed=0):
    """The power station strains: a picture stutters between lit and dark (Normal blending treats black as see-through,
    so a black wash can't dim - swap to the dark version instead)."""
    rnd = random.Random(seed + round(t0 * 100))
    t, on = t0, True
    while t < t1 - 0.02:
        d = rnd.uniform(0.15, 0.4) if on else rnd.uniform(0.05, 0.12)
        s.pic(on_key if on else off_key, t, min(t1, t + d), x, y, z=z)
        t += d
        on = not on
