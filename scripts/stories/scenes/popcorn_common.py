"""Shared pixel art and timing for Teknova 'Popcorn 2k18' (future-bass remix of the 1969 'Popcorn' tune, 232 s, 129 BPM)
and EON's 'Popcorn' remix (QA: Popcorn-2012; 257 s, 152 BPM) - SONG below picks the parts from the sequence path.

Instrumental: the 'lyrics' are the melody's staccato notes, one 'pop' per note (SongWork/.../fixed.json, built from
the lead stem's onsets - Whisper only hallucinated). So every story pops on `pops(s)`.
Parts: intro 0-14.8, drop 1 14.8-45.6, break 45.6-59.5, build 59.5-74.5, drop 2 74.5-120.5, break 120.5-134.5,
build 134.5-150, drop 3 150-209, outro 209-232.
Theme: popcorn - kernels, a pot with a rattling lid, a striped box, a microwave bag, the cinema popcorn cart, and the
old Christmas tradition of stringing popcorn-and-cranberry garland on the tree. Butter yellow, popcorn white, cinema
red, Christmas green.

`choruses(s)` = the three drops, with the key names the copied generic prop scripts expect (lightning = the drop,
onyx = 4 bars in, sky1 = +1 s, opal1 = the middle bar, sky2 = 4 bars from the end, opal2 = +1.2 s, sunshine = None,
happy = the drop's pops).
"""

import math
import sys

# Two versions share these stories; the sequence path picks the timing ('2012' / 'EON' in it -> EON's remix, the
# track of the 2012 Sparkylights house-show video; QA file Popcorn-2012, production 'EON - Popcorn (Remix)').
SONG = "2012" if any(("2012" in a or "EON" in a) for a in sys.argv[1:]) else "2k18"
if SONG == "2012":
    # EON 'Popcorn' remix (257 s, 152 BPM): quiet intro, a long build,
    # one 128 s drop (split in two at 122 s), a break, a second build, a short last drop
    BPM = 152
    INTRO = (0.0, 16.2)
    DROPS = [(44.75, 122.0), (122.0, 173.5), (224.4, 250.0)]   # drop 1 lands at 44.75 (the onset; 45.2 was late, user)
    BREAKS = [(173.5, 198.6)]
    BUILDS = [(16.2, 44.75), (198.6, 224.4)]
    OUTRO = (250.0, 257.4)
    PHRASE_BARS = 16          # shockwaves / NSR bursts: every 16 bars (8 at 152 BPM would be twice as many)
else:
    BPM = 129
    INTRO = (0.0, 14.8)
    DROPS = [(14.8, 45.6), (74.5, 120.5), (150.0, 209.0)]
    BREAKS = [(45.6, 59.5), (120.5, 134.5)]
    BUILDS = [(59.5, 74.5), (134.5, 150.0)]
    OUTRO = (209.0, 232.0)
    PHRASE_BARS = 8
SPANS = DROPS

PAL = {"R": (230, 20, 20), "r": (130, 0, 10), "G": (20, 190, 50), "g": (0, 110, 30), "Y": (255, 210, 40),
       "y": (220, 150, 20), "W": (255, 255, 255), "w": (230, 220, 190), "C": (255, 245, 210), "K": (20, 18, 24),
       "k": (70, 68, 78), "S": (165, 165, 178), "s": (95, 95, 108), "O": (255, 120, 10), "B": (60, 120, 255),
       "M": (140, 85, 40), "b": (70, 40, 20), "E": (250, 200, 160), "N": (30, 30, 40), "L": (200, 230, 255)}

BUTTER, POPWHITE, CREAM = (255, 200, 40), (255, 255, 255), (255, 240, 200)
RED, GREEN, WHITE, GOLD = (255, 16, 16), (20, 210, 60), (255, 255, 255), (255, 192, 32)
DEEP, NIGHT, FLAME = (150, 0, 16), (6, 4, 12), (255, 110, 10)
# names the copied prop scripts expect
TEAL, LAV, AQUA, PINK, CYAN, PURPLE, ORANGE, SKY, SP_ORANGE = (BUTTER, CREAM, WHITE, (255, 120, 120), CREAM,
                                                               (255, 160, 60), FLAME, CREAM, FLAME)
OPAL = (BUTTER, WHITE, RED, GREEN, CREAM)

ART = {
    "pc1": """
.WW..
WWWC.
WWyWW
.WCWW
..WW.""",
    "pc2": """
.W.W.
WWWWW
WyWCW
WWWW.
.WW..""",
    "pc3": """
..WW.
.WCWW
WWWyW
WWWW.
.W...""",
    "kernel": """
.Y.
YYY
YyY
.y.""",
    "box": """
RRWWRRWWRRW
RRWWRRWWRRW
.RWWRRWWRR.
.RWWRRWWRR.
.RWWRRWWRR.
.RWWRRWWRR.
..WWRRWWR..
..WWRRWWR..""",
    "heap": """
...W.W.W...
.WWWWyWWWW.
WWyWWCWWyWW""",
    "lid": """
....s....
.sssssss.
sssssssss""",
    "pot": """
SSSSSSSSS
kSSSSSSSk
.SSSSSSS.
.SSSSSSS.
..SSSSS..""",
    "flame": """
.O.O.O.O.
OBOBOBOBO""",
    "bag": """
RWRWRWRWR
RWRWRWRWR
RWRWRWRWR
RWWWWWWWR
RWRRRRRWR
RWWWWWWWR
RWRWRWRWR
RWRWRWRWR
RWRWRWRWR""",
    # the 1L giants (asymmetric butter spots - no pair of 'eyes')
    "bigpop": """
..WW.WW..
.WWWWWCW.
WWCWWWWWW
WWWWyWWWW
.WWWWWWCW
WWWWWWWW.
.WWyWWW..
..WWW....""",
    "bigkernel": """
..YY..
.YYYY.
YYYYYY
YYYYYY
YYYYyY
.YyyY.
..yy..
..ww..""",
    "cranberry": """
RR
Rr""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "santa": """
.......WW
....RRRWW
...RRRR..
..RRRRR..
WWWWWWWW.""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "pine": """
...g...
..ggg..
.ggggg.
..ggg..
.ggggg.
ggggggg
...b...""",
}
PIECES = ("pc1", "pc2", "pc3")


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
    return s.drawn(f"pc_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def piece(s, n, scale=1):
    return art(s, PIECES[n % 3], scale)


def rnd(t, salt=0):
    """Deterministic 0..1 from a time (so QA and production draw the same thing)."""
    v = math.sin(t * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pops(s, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().startswith("pop") and t0 <= t < t1]


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().startswith(prefix) and t0 <= t < t1]


def popfly(s, t, x, y, *, up=12, spread=6, fall=None, scale=1, z=24, dur=0.9, salt=0):
    """One popped piece: shoots up from (x, y) to a random side, then drops (fall px below the peak, default `up`)."""
    dx = (rnd(t, salt) - 0.5) * 2 * spread
    hgt = up * (0.7 + 0.5 * rnd(t, salt + 1))
    fall = hgt if fall is None else fall
    k = piece(s, int(rnd(t, salt + 2) * 3), scale)
    s.glide(k, [(t, x, y), (t + dur * 0.4, x + dx * 0.6, y - hgt), (t + dur, x + dx, y - hgt + fall)], z=z)


def garland(s, w, h, sag, phase=0):
    """A popcorn-and-cranberry garland swag across w px, sagging `sag` px: white pieces with a red berry every 3rd."""
    def draw(d, im):
        for i, x in enumerate(range(0, w, 2)):
            f = x / max(1, w - 1)
            y = int(1 + sag * 4 * f * (1 - f))
            col = (230, 20, 30) if (i + phase) % 3 == 0 else (255, 250, 230)
            d.rectangle([x, y, x + 1, y + 1], fill=col + (255,))
    return s.drawn(f"pc_garland{w}x{h}s{sag}p{phase % 3}", w, h, draw)


def stripes_bg(s, key, w, h, a=(170, 10, 20), b=(240, 230, 220), width=3):
    def draw(d, im):
        for x in range(0, w):
            d.line([(x, 0), (x, h - 1)], fill=(a if (x // width) % 2 == 0 else b) + (255,))
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def choruses(s):
    c = s.cues
    out = []
    for a, z in DROPS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        ps = pops(s, a, z)
        onyx = bars[min(4, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = bars[max(0, len(bars) - 4)]
        out.append(dict(a=a, z=z, words=ps, happy=ps, rounds=ps, lightning=a, onyx=onyx, sky1=onyx + 1.0,
                        opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3), sunshine=None, sleepless=None))
    return out


def runs(s):
    return list(DROPS)


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for a, b in DROPS for t in (a, b)] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
