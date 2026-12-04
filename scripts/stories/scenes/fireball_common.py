"""Shared pixel art and timing for Pitbull 'Fireball' ft. John Ryan (official video, 242 s, 123 BPM).

The video: a black-and-white 1940s speakeasy - a FIREBALL poster on a brick wall, a vintage car's headlights in the
alley, Pitbull in a white dinner jacket, flapper dancers, a guitar band, chandeliers - which turns fiery red / gold in
the second half (the club on fire), and ends with the car in the rain. Lyrics: 'like the roof on fire', 'I was born in
a flame', 'I'm on fire', 'we're taking it down / bringing it back', 'I'm a fireball'.
Look: noir silver / white / amber spotlight in the verses, fire red / orange / gold + Christmas green in the hooks.

Hook runs (from the aligned lyrics, the loud parts):
  29.8-46.8    'I'm a fireball' + the first drop
  61.0-108.9   'walk this way / born in a flame / I'm on fire' + the drop
  123.4-171.6  the same again
  187.2-226.1  'bringing it back' + the last drop

`choruses(s)` gives each run's word times; the generic prop scripts copied from Opalite / Hit The Road Jack (star,
poles, spheres, tree layers) use Opalite's key names: lightning = the first 'fire' word, onyx = the first 'fireball',
sky1 = 1 s later, opal1 = the middle bar, sky2 = the run's last word, opal2 = 1.2 s later, sunshine = 'walk' (or None).
"""

SPANS = [(29.8, 46.8), (61.0, 108.9), (123.4, 171.6), (187.2, 226.1)]

PAL = {"R": (230, 20, 20), "r": (130, 0, 10), "P": (255, 140, 160), "G": (20, 190, 50), "g": (0, 110, 30),
       "Y": (255, 220, 40), "y": (200, 130, 0), "W": (255, 255, 255), "w": (190, 190, 205), "B": (120, 75, 35),
       "b": (70, 40, 20), "O": (255, 110, 10), "o": (170, 60, 10), "C": (230, 175, 135), "c": (190, 130, 95),
       "K": (24, 22, 28), "k": (60, 58, 68), "S": (165, 165, 178), "s": (95, 95, 108), "N": (40, 60, 200),
       "M": (40, 30, 28), "H": (250, 205, 90), "F": (255, 240, 170), "D": (90, 20, 10)}

EMBER, CREAM, DEEP, GOLD = (255, 96, 16), (255, 224, 176), (192, 0, 16), (255, 192, 32)
RED, GREEN, WHITE, SILVER = (255, 16, 16), (20, 210, 60), (255, 255, 255), (170, 175, 190)
AMBER, ORANGE, BLUE = (255, 160, 32), (255, 110, 0), (60, 90, 255)
NIGHT = (6, 4, 10)
# names the copied Opalite / Hit The Road Jack prop scripts expect
TEAL, PINK, LAV, AQUA = ORANGE, GOLD, RED, GREEN
OPAL = (ORANGE, GOLD, RED, GREEN, WHITE)

ART = {
    # the fireball: white-hot core, gold, orange, red rim (two frames to flicker)
    "fireball": """
...rRRr...
..RROORR..
.RROYYORR.
rROYFFYORr
ROYFWWFYOR
ROYFWWFYOR
rROYFFYORr
.RROYYORR.
..RROORR..
...rRRr...""",
    "fireball2": """
....RRr...
.rRROORR..
.RROYYOORr
rROYFFYYOR
ROYFWWFYOR
ROYFWWFYOr
RROYFFYORr
.RROYYORR.
..rROORR..
...rRR....""",
    # a comet tail to trail under a rising fireball
    "tail": """
.RYR.
.ROR.
.RYR.
..O..
.ROR.
..R..
..O..
..r..
..R..
..r..""",
    "flame": """
..R..
..RR.
.ROR.
.ROOR
ROYOR
ROYYR
.RYR.""",
    "flame2": """
...R.
..RR.
.ROR.
ROOR.
ROYOR
RYYOR
.RYR.""",
    # Pitbull: bald, shades, white dinner jacket, black bow tie and trousers (faces right)
    "pit": """
...CCCC...
..CCCCCC..
..KKCKKC..
..CCCCCC..
...cMMc...
....CC....
.WWWKKWWW.
WWWWKKWWWW
WWWWWWWWWW
CWWWWWWWWC
CWWWWWWWWC
..WWWWWW..
..KKKKKK..
..KK..KK..
..KK..KK..
..KK..KK..
.KKK..KKK.""",
    "pit_s": """
.CCC.
.KCK.
.CMC.
WWKWW
WWWWW
.K.K.
.K.K.""",
    # flapper dancer: black bob, gold headband with a feather, silver fringe dress (faces left)
    "dancer": """
.....W....
...YYW....
..MMMMMM..
..MCCCCM..
..MKCCKM..
..MCRRCM..
....CC....
...SSSS...
CCSSSSSSCC
...SSSS...
...SwSw...
..SSSSSS..
..wSwSwS..
..SwSwSw..
...C..C...
...C..C...
..KK..KK..""",
    "dancer_s": """
.YY.
MMMM
MCCM
.SS.
SSSS
SwSw
.C.C""",
    # the 1940s sedan from the alley, side view (faces right)
    "car": """
.....kkkkkkkk.........
....kSSSSSSSSk........
...kSwwwwSwwwwSk......
..kSSwwwwSwwwwSSkkk...
kSSSSSSSSSSSSSSSSSSSk.
kSSSSSSSSSSSSSSSSSSSSY
SSWWWWWWWWWWWWWWWWWWSY
kSSKKKSSSSSSSSSKKKSSSk
...KkK.........KkK....
...KKK.........KKK....""",
    # the car coming at you down the alley: two headlights, grille
    "car_front": """
..kkkkkkkkkk..
.kSwwwwwwwwSk.
kSSwwwwwwwwSSk
kSSSSSSSSSSSSk
FWYSSwwwwSSYWF
WWFSSwSSwSSFWW
kSSSSwwwwSSSSk
SSSSSSSSSSSSSS
KK..........KK""",
    "guitar": """
..k..
.kSk.
..s..
..s..
..s..
..s..
..s..
..s..
.BBB.
BBbBB
BBKBB
BBbBB
.BbB.
BBBBB
BBBBB
.BBB.""",
    "chandelier": """
......S......
......S......
.Y....S....Y.
.F..YYSYY..F.
SSSSSSSSSSSSS
.SSSSSSSSSSS.
..F.F.F.F.F..
..w.w.w.w.w..""",
    "shot": """
w.....w
w.....w
wYYYYYw
wYYYYYw
wYYYYYw
.wwwww.""",
    "martini": """
wwwwwwwww
.wYYYYYw.
..wYYYw..
...wYw...
....w....
....w....
....w....
..wwwww..""",
    "mic": """
.sSs.
SsSsS
.sSs.
..S..
..S..
..S..
..S..
..S..
.SSS.""",
    # the FIREBALL poster from the brick wall (frame, the car, red title)
    "poster": """
yyyyyyyyyyyy
yKKKKKKKKKKy
yKRRRRRRRRKy
yKROOOOOORKy
yKKKKKKKKKKy
yKCCKKKKCCKy
yKwwwwwwwwKy
ywSSSSSSSSwy
yKKkKKKKkKKy
yyyyyyyyyyyy""",
    # a little house whose roof burns ('like the roof on fire')
    "house": """
......ss......
.....sSSs.....
....sSSSSs....
...sSSSSSSs...
..sSSSSSSSSs..
.ssssssssssss.
..wwwwwwwwww..
..wYYwwwwYYw..
..wYYwwwwYYw..
..wwwwBBwwww..
..wwwwBBwwww..
..wwwwBBwwww..""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "santa": """
.......WW
....RRRWW
...RRRR..
..RRRRR..
WWWWWWWW.""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
    "brick": """
oDDDoDDD
oDDDoDDD
oooooooo
DDoDDDoD
DDoDDDoD
oooooooo""",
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
    return s.drawn(f"{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.startswith(prefix) and t0 <= t < t1]


def fire_words(s, t0=0.0, t1=1e9):
    """'fire' / 'fireball' / 'flame' times."""
    return [t for w, t, _ in s.cues.words if (w.startswith("fire") or w.startswith("flame")) and t0 <= t < t1]


def choruses(s):
    """Per hook run: a, z, the 'fireball' / 'fire' / 'flame' / 'walk' times, and the Opalite keys."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        balls, fires = times(s, "fireball", a, z), fire_words(s, a, z)
        flames, walks = times(s, "flame", a, z), times(s, "walk", a, z)
        bars = c.bars_in(a, z) or [a]
        words = [t for _, t, _ in c.words if a <= t < z]
        light = fires[0] if fires else c.beat_after(a + 0.2)
        onyx = next((t for t in balls if t >= light), bars[min(2, len(bars) - 1)])
        sky1 = onyx + 1.0
        opal1 = bars[len(bars) // 2]
        sky2 = words[-1] if words and words[-1] > opal1 + 1 else bars[-1]
        out.append(dict(a=a, z=z, balls=balls, fires=fires, flames=flames, walks=walks,
                        lightning=light, onyx=onyx, sky1=sky1, opal1=opal1, sky2=sky2,
                        opal2=min(sky2 + 1.2, z - 0.3), sunshine=walks[0] if walks else None, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    """The spans between the hook runs (intro, verses, bridge, outro): [(a, b)]."""
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def drops(s):
    """The instrumental 'fireball' drops (after the sung 'fireball'): [(a, b)]."""
    return [(31.3, 44.6), (93.5, 108.0), (154.4, 171.5), (201.6, 217.4), (218.4, 225.9)]
