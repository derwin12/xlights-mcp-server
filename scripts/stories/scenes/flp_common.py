"""Shared pixel art and timing for Garth Brooks 'Friends In Low Places' (the 1990 promo video, played inside a cartoon
TV in the YouTube copy - the garage matrix crops to the screen).

The video: Garth in a black hat on a blue / violet-lit stage, the band, a crowd with raised glasses, a piano.
The song: he crashes her black-tie party in boots, toasts with champagne, then heads down to the Oasis bar where
the whiskey and beer flow. Scenes echo the honky-tonk: boots, bow tie, champagne, beer mugs, a whiskey bottle, the
OASIS neon sign, saloon doors, a jukebox - objects, not people.

Song parts: intro 0-6.9, verse 6.9-43.4, chorus 43.4-76.5, instrumental 76.5-96.8, verse 96.8-132.6, then three
choruses 132.6-165.5, 167-200.5, 203-end (223.2; the video edit stops on the tag).
`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("flp_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]
DEFAULT_SPANS = [(43.4, 76.5), (132.6, 165.5), (167.0, 200.5), (203.0, 222.6)]

INTRO = (0.0, 6.9)
VERSE1 = (6.9, 43.4)       # boots at the black-tie party, the champagne toast
CHORUS1 = (43.4, 76.5)
BREAK = (76.5, 96.8)       # instrumental: the band (guitar, piano)
VERSE2 = (96.8, 132.6)     # he shows himself to the door
FINAL = (132.6, 223.2)     # the Oasis: whiskey, beer, the jukebox

# this song's own colours (story.json uses the same hexes; >= 40 RGB from every earlier song)
WHISKEY, BEER, NEON, STAGE = (174, 90, 36), (216, 180, 6), (252, 54, 162), (84, 42, 252)
DENIM, BOTTLE, WHITE = (66, 108, 162), (30, 120, 60), (255, 255, 255)
NIGHT = (8, 4, 20)
BAR_TOP, BAR_BOT = (20, 8, 40), (60, 30, 14)            # a dim bar: violet ceiling, wood-brown floor
# names the copied prop scripts expect
RED, GREEN, GOLD, BLUE, DEEP, ICE, TEAL, LAV, PINK = NEON, BOTTLE, BEER, DENIM, STAGE, (200, 220, 255), DENIM, \
    (150, 120, 250), NEON
AMBER, INDIGO, NEONY, PINE, STEEL, VIOLET = BEER, STAGE, BEER, BOTTLE, DENIM, (150, 120, 250)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Garth-Brooks-Friends-In-Low-Places.story.json")

PAL = {"W": (255, 255, 255), "K": (10, 10, 18), "k": (70, 72, 88),
       "N": (140, 84, 40), "n": (84, 48, 20), "T": (200, 156, 100), "t": (130, 96, 56),
       "A": WHISKEY, "a": (110, 54, 18), "Y": BEER, "y": (140, 112, 4), "F": (255, 246, 214),
       "P": NEON, "p": (150, 24, 96), "S": STAGE, "s": (44, 20, 140), "D": DENIM, "d": (36, 60, 96),
       "G": BOTTLE, "g": (14, 70, 34), "M": (190, 190, 205), "m": (110, 110, 125),
       "C": (190, 225, 255), "c": (110, 140, 175), "R": (230, 30, 40), "L": (255, 236, 170)}

ART = {
    # a cowboy boot, toe to the right
    "boot": """
..nNNNNn......
..NNAANN......
..NNNNNN......
..NAANAN......
..NNNNNN......
..NNAANN......
..NNNNNN......
..NNNNNNN.....
..NNNNNNNNN...
..NNNNNNNNNNN.
..NNNNNNNNNNNN
..nnnnnnnnnnnn
..nn..........""",
    # a beer mug with a foam head
    "mug": """
.FFFFFFF...
FFFFFFFFF..
FYYYYYYYF..
.YYyYYYY.MM
.YYyYYYY..M
.YYyYYYY..M
.YYyYYYY..M
.YYyYYYY..M
.YYyYYYY.MM
.YYYYYYY...
.MMMMMMM...""",
    # a whiskey bottle, amber inside green glass, cream label
    "bottle": """
..nn..
..gg..
..gg..
..gg..
.gGGg.
gGAAGg
gAAAAg
gFFFFg
gFnnFg
gFFFFg
gAAAAg
gAAAAg
gAAAAg
.gggg.""",
    # a champagne glass
    "glass": """
C.......C
C.......C
.CYYYYYC.
.CYFYYYC.
..CYYYC..
...CYC...
....C....
....C....
....C....
....C....
..CCCCC..""",
    # a tan cowboy hat
    "hat": """
.....TTTTT.....
....TTtTTTT....
....TTTTTTT....
....nnnnnnn....
.TTTTTTTTTTTTT.
TT...........TT""",
    # the black-tie affair's bow tie (drawn white so it shows)
    "bowtie": """
WW.....WW
WWWW.WWWW
WWWWWWWWW
WWWW.WWWW
WW.....WW""",
    # swinging saloon doors
    "doors": """
.NNNNN..NNNNN.
NnNnNn..nNnNnN
NNNNNN..NNNNNN
NnNnNn..nNnNnN
NNNNNN..NNNNNN
NnNnNn..nNnNnN
NNNNNN..NNNNNN
.NNNNN..NNNNN.""",
    # a jukebox: neon arch, amber window, records, speaker grille
    "jukebox": """
...PPPPPPP...
..PPYYYYYPP..
.PPY.....YPP.
.PY..k.k..YP.
PPY.kMkMk.YPP
PY..k.k.k..YP
PY.........YP
PYAAAAAAAAAYP
PYAnAnAnAnAYP
PYAAAAAAAAAYP
PY.........YP
PYSSSSSSSSSYP
PYSsSsSsSsSYP
PPPPPPPPPPPPP""",
    "heart": """
.PP.PP.
PPPPPPP
PPPPPPP
.PPPPP.
..PPP..
...P...""",
    "note": """
...WW
...WW
...W.
...W.
.WWW.
WWWW.
.WW..""",
    "star": """
..Y..
.YYY.
YYYYY
.YYY.
Y...Y""",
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
    return s.drawn(f"flp_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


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
                    x0, y0 = round(x * f), round(y * f)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * f) - 1)],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"flp_{name}x{round(f * 100)}{'f' if flip else ''}", W, H, draw)


def sky(s, key, top=BAR_TOP, bot=BAR_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def choruses(s):
    c = s.cues
    spans = SPANS or DEFAULT_SPANS
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        low = times(s, "low", a, z)
        drink = times(s, "whiskey", a, z) + times(s, "beer", a, z)
        bars = c.bars_in(a, z) or [a]
        light = low[0] if low else (words[0] if words else c.beat_after(a + 0.2))
        onyx = drink[0] if drink else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = low[-1] if low and low[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=low, merry=low, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=low, happy=low, boys=drink, snow=drink,
                        diego=low, thunder=low, strike=drink, low=low, drink=drink))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def amp(s, a, b, x, beats=(), z=6):
    """A guitar amp stack standing on the floor at x (the electric solo - user 2026-12-06: the break is electric
    guitar, not piano): a head with knobs and a red power light on a speaker cabinet; the speakers pulse on the beats."""
    def draw(d, im):
        d.rectangle([0, 0, 9, 3], fill=(24, 24, 28, 255))                     # head
        for kx in (2, 4, 6):
            d.point((kx, 1), fill=(220, 220, 230, 255))
        d.point((8, 1), fill=(255, 40, 40, 255))
        d.rectangle([0, 4, 9, 14], fill=(18, 18, 22, 255))                    # cabinet
        for yy in range(5, 14):
            for xx in range(1, 9):
                if (xx + yy) % 2 == 0:
                    d.point((xx, yy), fill=(70, 70, 80, 255))                 # grille cloth
        d.line([(0, 4), (9, 4)], fill=(150, 150, 160, 255))
    img = s.drawn("flp_amp", 10, 15, draw)
    y = s.H - 7.5
    s.pic(img, a, b, x, y, fade_in=0.4, fade_out=0.4, z=z)
    for t in beats:
        s.ring(t, x, y + 2, (150, 120, 250), r=6, width=1, dur=0.3, z=z + 1)


CROWD_DOWN = [".........", ".........", "...HHH...", "...HHH...", "...HHH...", "..BBBBB..", ".BBBBBBB.",
              ".BBBBBBB.", ".BBBBBBB.", ".BBBBBBB.", ".BBBBBBB."]
CROWD_UP = [".......MM", ".......MM", "...HHH.A.", "...HHH.A.", "...HHH.A.", "..BBBBBA.", ".BBBBBBB.",
            ".BBBBBBB.", ".BBBBBBB.", ".BBBBBBB.", ".BBBBBBB."]
CROWD_SHIRTS = ((120, 70, 160), (60, 100, 150), (140, 80, 50), (40, 110, 70))


def crowd(s, a, b, n, raise_at=(), hold=1.2, z=8):
    """The sing-along crowd (user 2026-12-06, the last chorus): n people along the bottom, head and shoulders, swaying
    a pixel on the beats (neighbours out of step); on each time in raise_at every mug goes up for `hold` seconds."""
    def sprite(k, up):
        rows = CROWD_UP if up else CROWD_DOWN
        cols = {"H": (200, 150, 110), "B": CROWD_SHIRTS[k % 4], "A": CROWD_SHIRTS[k % 4], "M": BEER}

        def draw(d, im):
            for y, row in enumerate(rows):
                for x, ch in enumerate(row):
                    if ch in cols:
                        d.point((x, y), fill=cols[ch] + (255,))
        return s.drawn(f"flp_crowd{k % 4}{'u' if up else 'd'}", 9, 11, draw)
    beats = [t for t in s.cues.beats_in(a, b)]
    marks = sorted(set([a] + beats + [t for r in raise_at for t in (r, r + hold)] + [b]))
    marks = [t for t in marks if a <= t <= b]
    gap = s.W / n
    for i, (t0, t1) in enumerate(zip(marks, marks[1:])):
        if t1 - t0 < 0.02:
            continue
        up = any(r <= t0 < r + hold for r in raise_at)
        nb = sum(1 for bt in beats if bt <= t0)
        for k in range(n):
            x = gap * (k + 0.5) + (1 if (nb + k) % 2 else -1) * 0.5
            s.pic(sprite(k, up), t0, t1, x, s.H - 5.5, z=z + (k % 2))
