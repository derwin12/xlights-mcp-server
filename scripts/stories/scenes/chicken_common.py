"""Shared pixel art and timing for 'Chicken Techno' (59 s techno track built on a clucking-chicken sample, ~140 BPM).

Production: E:/2023/ShowFolder3D/Chicken Techno (2026).xsq (ShowFolderAI build: Chicken-Techno.xsq). Our own
version of a house-show video of this track - nothing of that video is used; all art here is drawn.

Instrumental: the 'lyrics' are the clucks, one 'bawk' per cluck (SongWork/Chicken-Techno/fixed.json, built by
melody_pops.py from the demucs VOCALS stem - the chicken sample lives there - --rel 0.7, then pop -> bawk).
`pops(s)` (the name the copied Popcorn prop scripts use) returns the cluck times; `clucks(s)` is the same.

Parts (from the bass / drum stems, snapped to the Bars track):
  intro 0-2.75 (clucks alone), groove 2.75-6.97 (kick in), break 1 6.97-8.84, drop 1 8.84-20.0,
  break 2 20.0-22.2, drop 2 22.2-35.9 (the loudest), drop 3 35.9-46.6, break 3 46.6-48.94,
  drop 4 48.94-54.78, outro 54.78-58.8 (the track stops dead at 58.8).
Theme: a Christmas farmyard rave - hens, chicks, eggs that hatch, a red barn with a DJ hen, the coop, a rooster on
the fence. Hen white, chick yellow, comb red, beak orange, barn red, grass green, plus rave magenta / cyan.

`choruses(s)` = the four drops with the key names the copied generic prop scripts expect (as popcorn_common).
"""

import math

BPM = 140
INTRO = (0.0, 2.75)
BUILDS = [(2.75, 6.97)]
BREAKS = [(6.97, 8.84), (20.0, 22.2), (46.6, 48.94)]
DROPS = [(8.84, 20.0), (22.2, 35.9), (35.9, 46.6), (48.94, 54.78)]
OUTRO = (54.78, 58.8)
PHRASE_BARS = 8
SPANS = DROPS

PAL = {"W": (255, 255, 255), "w": (200, 200, 210), "Y": (255, 215, 30), "y": (210, 150, 10), "O": (255, 130, 10),
       "R": (235, 20, 20), "r": (150, 0, 10), "K": (15, 15, 20), "G": (30, 190, 60), "g": (0, 110, 30),
       "C": (255, 240, 205), "c": (215, 190, 150), "B": (120, 70, 30), "b": (70, 40, 20), "M": (255, 30, 190),
       "T": (30, 220, 255), "S": (165, 165, 178), "s": (95, 95, 108), "N": (30, 30, 40), "P": (40, 90, 255)}

HEN, CHICK, COMB, BEAK = (255, 255, 255), (255, 215, 30), (235, 20, 20), (255, 130, 10)
RED, GREEN, WHITE, GOLD = (255, 16, 16), (20, 210, 60), (255, 255, 255), (255, 192, 32)
MAGENTA, CYAN, BLUE = (255, 30, 190), (30, 220, 255), (40, 90, 255)
BARN, DEEP, NIGHT, STRAW = (190, 20, 20), (120, 0, 12), (6, 4, 12), (230, 190, 70)
BUTTER, CREAM, FLAME = CHICK, (255, 240, 205), BEAK
# names the copied prop scripts expect
TEAL, LAV, AQUA, PINK, PURPLE, ORANGE, SKY, SP_ORANGE = (CYAN, CREAM, WHITE, MAGENTA, (150, 60, 255), BEAK, CREAM,
                                                          BEAK)
OPAL = (CHICK, WHITE, RED, GREEN, MAGENTA)

ART = {
    # hen, side view facing right (12 x 13)
    "hen": """
.....RR.....
....RRRR....
....WWWW....
...WWWKWO...
...WWWWWOO..
...WWWWr....
..WWWWWr....
W.WWWWW.....
WWWWWWWWW...
WWWWwWWWWW..
.WWWwwWWWW..
..WWWWWWW...
....O..O....
...OO.OO....""",
    # hen pecking: head down to the ground
    "henpeck": """
............
............
............
W...........
WW.WWWWW....
WWWWWWWWWW..
WWWWwWWWWWR.
.WWWwwWWWWRR
..WWWWWWWWWW
.......WWKWO
.......rWWOO
....O..O....
...OO.OO....""",
    # chick (6 x 6)
    "chick": """
..YY..
.YYKO.
.YYYY.
YYyYYY
.YYYY.
..O.O.""",
    "chick2": """
..YY..
.YYKO.
YYYYYY
.YyyY.
.YYYY.
.O..O.""",
    "egg": """
.CC.
CCCC
CCCC
cCCC
.cc.""",
    "bigegg": """
...CCCC...
..CCCCCC..
.CCCCCCCC.
.CCCCCCCC.
CCCCCCCCCC
CCCCCCCCCC
CCCCCCCCCC
cCCCCCCCCC
.cCCCCCCC.
..ccCCCc..
....cc....""",
    # the same egg, cracked (a zigzag across the middle)
    "crackegg": """
...CCCC...
..CCCCCC..
.CCCCCCCC.
.CCCCCCCC.
CKCCKCCKCC
CCKKCKKCKC
CCCCCCCCCC
cCCCCCCCCC
.cCCCCCCC.
..ccCCCc..
....cc....""",
    # the bottom half-shell after hatching
    "shell": """
CK.K.CK.KC
CCCCCCCCCC
cCCCCCCCCC
.cCCCCCCC.
..ccCCCc..
....cc....""",
    "nest": """
.B.bB.Bb.Bb.B.
BbBBbBBbBBbBBb
.bBbBBbBbBBbB.
..bBBbBBbBBb..""",
    # rooster facing right, tail feathers (14 x 15)
    "rooster": """
.........RRR..
........RRRR..
........WWWW..
G......WWWKWO.
GG.....WWWWWOO
gGg....WWWWr..
.gGG..WWWWWr..
..gGWWWWWWW...
...WWWWWWWWW..
..WWWWWyWWWW..
..WWWWyyWWWW..
...WWWWWWWW...
.....WWWWW....
......O.O.....
.....OO.OO....""",
    "rooster_crow": """
.........RRR..
........RRRR..
........WWWW.O
G......WWWKW.O
GG.....WWWWWO.
gGg....WWWWr..
.gGG..WWWWWr..
..gGWWWWWWW...
...WWWWWWWWW..
..WWWWWyWWWW..
..WWWWyyWWWW..
...WWWWWWWW...
.....WWWWW....
......O.O.....
.....OO.OO....""",
    # hen head only, for the coop windows (6 x 6)
    "henhead": """
..RR..
.WWWW.
WWKWWO
WWWWWO
.WWr..
.WWr..""",
    "chickhead": """
.YYY..
YYKYO.
YYYYY.
.YYY..""",
    "headphones": """
.SSSSSS.
S......S
S......S
NN....NN
NN....NN""",
    "fence": """
W.....W.....W.....W.....
WWWWWWWWWWWWWWWWWWWWWWWW
W.....W.....W.....W.....
WWWWWWWWWWWWWWWWWWWWWWWW
W.....W.....W.....W.....
W.....W.....W.....W.....""",
    "feather": """
.W
WW
W.""",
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
    "minisanta": """
...RRW
.RRRR.
WWWWW.""",
    "pine": """
...g...
..ggg..
.ggggg.
..ggg..
.ggggg.
ggggggg
...b...""",
    "note": """
.KK
.K.
.K.
KK.
KK.""",
}


def art(s, name, scale=1, flip=False, recolor=None):
    """An ART map as a sprite. recolor = {char: (r, g, b)} swaps colours (e.g. a magenta disco hen)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    pal = dict(PAL, **(recolor or {}))
    tag = "".join(f"{k}{v[0]:02x}{v[1]:02x}{v[2]:02x}" for k, v in sorted((recolor or {}).items()))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in pal:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=pal[ch] + (255,))
    return s.drawn(f"ck_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


def piece(s, n, scale=1):
    """What flies through the air on a cluck: mostly eggs, every 3rd a feather (Popcorn scripts call piece())."""
    return art(s, "feather" if n % 3 == 2 else "egg", scale)


def rnd(t, salt=0):
    """Deterministic 0..1 from a time."""
    v = math.sin(t * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def clucks(s, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().startswith("bawk") and t0 <= t < t1]


pops = clucks


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().startswith(prefix) and t0 <= t < t1]


def popfly(s, t, x, y, *, up=12, spread=6, fall=None, scale=1, z=24, dur=0.9, salt=0):
    """One egg / feather: shoots up from (x, y) to a random side, then drops."""
    dx = (rnd(t, salt) - 0.5) * 2 * spread
    hgt = up * (0.7 + 0.5 * rnd(t, salt + 1))
    fall = hgt if fall is None else fall
    k = piece(s, int(rnd(t, salt + 2) * 3), scale)
    s.glide(k, [(t, x, y), (t + dur * 0.4, x + dx * 0.6, y - hgt), (t + dur, x + dx, y - hgt + fall)], z=z)


def garland(s, w, h, sag, phase=0):
    """A swag of Christmas lights across w px (red / green / gold bulbs on a dark wire)."""
    def draw(d, im):
        cols = ((230, 20, 30), (20, 200, 60), (255, 190, 30))
        for i, x in enumerate(range(0, w, 3)):
            f = x / max(1, w - 1)
            y = int(1 + sag * 4 * f * (1 - f))
            d.point((x, y), fill=(40, 60, 40, 255))
            d.rectangle([x, y + 1, x + 1, y + 2], fill=cols[(i + phase) % 3] + (255,))
    return s.drawn(f"ck_lights{w}x{h}s{sag}p{phase % 3}", w, h, draw)


def barn(s, w, h, open_=False):
    """A red barn w x h: roof, white trim, an X door (or an open dark doorway)."""
    def draw(d, im):
        roof = max(3, h // 4)
        d.polygon([(0, roof), (w // 2, 0), (w - 1, roof)], fill=(110, 10, 10, 255))
        d.rectangle([1, roof, w - 2, h - 1], fill=BARN + (255,))
        d.rectangle([1, roof, w - 2, h - 1], outline=(255, 255, 255, 255))
        dw, dh = max(4, w // 3), max(4, h // 2)
        x0, y0 = w // 2 - dw // 2, h - dh
        if open_:
            d.rectangle([x0, y0, x0 + dw - 1, h - 1], fill=(30, 15, 5, 255))
        else:
            d.rectangle([x0, y0, x0 + dw - 1, h - 1], outline=(255, 255, 255, 255))
            d.line([(x0, y0), (x0 + dw - 1, h - 1)], fill=(255, 255, 255, 255))
            d.line([(x0 + dw - 1, y0), (x0, h - 1)], fill=(255, 255, 255, 255))
        d.rectangle([w // 2 - 1, roof + 1, w // 2 + 1, roof + 3], fill=(255, 240, 160, 255))   # loft window
    return s.drawn(f"ck_barn{w}x{h}{'o' if open_ else ''}", w, h, draw)


def disco_egg(s, k, scale=1):
    """The big egg as a disco ball: a checker of rave colours that shifts with k."""
    rows = [r for r in ART["bigegg"].strip("\n").splitlines() if r.strip()]
    cols = (MAGENTA, CYAN, WHITE, CHICK)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch != ".":
                    c = cols[((x // 2) + (y // 2) + k) % 4]
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1], fill=c + (255,))
    return s.drawn(f"ck_disco{k % 4}_{scale}", 10 * scale, len(rows) * scale, draw)


def choruses(s):
    c = s.cues
    out = []
    for a, z in DROPS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        ps = clucks(s, a, z)
        onyx = bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = bars[max(0, len(bars) - 2)]
        out.append(dict(a=a, z=z, words=ps, happy=ps, rounds=ps, merry=ps[::4], lightning=a, onyx=onyx, sky1=onyx + 1.0,
                        opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3), sunshine=None, sleepless=None))
    return out


def runs(s):
    return list(DROPS)


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for a, b in DROPS for t in (a, b)] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 0.3]


from song_palette import load as _load_palette  # noqa: E402
# the song's colour story drives the shared prop scripts (copied from textme_*)
PALETTE = _load_palette("F:/ShowFolderAI/Chicken-Techno.story.json")
