"""Shared pixel art and timing for 2WEI 'Hit The Road Jack' (Official Epic Cover) stories.

The video is a single still (the 2WEI title on a film strip, black with an orange glow), so the stories come from the
lyrics: she throws Jack out - the slammed door, the suitcase, the road out of town, 'what'd you say?', 'no more'.
Look: film noir - night streets, lampposts, neon, ember orange on black, with Christmas red / green / gold in the
hooks.

The song is almost all hook, so the 'choruses' are the loud hook runs (fixed spans, checked by ear / level):
  26.5-39.5  first 'hit the road Jack' run
  89-111     'what'd you say / hit the road x3 / don't you come back'
  126.5-171  the long double hook and the 'don't you come back' chants
  182-206    the big ending (mostly instrumental, 'what'd you say / hit the road' at 198)

`choruses(s)` gives each run's hook times. For the generic prop scripts copied from Opalite / Fast Car (star, poles,
spheres, tree layers) the keys keep Opalite's names: lightning = the first 'hit', onyx = the first 'back',
sky1 = the first 'more', opal1 = the second 'jack', sky2 = the run's last word, opal2 = 1.2 s later,
sunshine = 'what'd you say' in the run (or None), sleepless = None.
"""

SPANS = [(26.5, 39.5), (89.0, 111.0), (126.5, 171.0), (182.0, 206.0)]

PAL = {"R": (230, 20, 30), "r": (130, 0, 10), "P": (255, 140, 160), "G": (20, 190, 50), "g": (0, 110, 30),
       "Y": (255, 210, 40), "y": (200, 120, 0), "W": (255, 255, 255), "w": (200, 200, 215), "B": (120, 75, 35),
       "b": (70, 40, 20), "O": (255, 110, 20), "o": (170, 60, 10), "C": (255, 215, 180), "c": (220, 160, 130),
       "K": (28, 26, 34), "k": (55, 50, 65), "S": (160, 160, 170), "s": (95, 95, 105), "N": (40, 60, 200),
       "n": (20, 30, 90), "U": (90, 150, 255), "u": (160, 200, 255), "T": (40, 40, 50), "D": (70, 45, 30),
       "H": (250, 205, 90), "M": (40, 32, 45), "V": (130, 50, 230)}

EMBER, CREAM, DEEP, GOLD = (255, 96, 16), (255, 224, 176), (192, 0, 16), (255, 192, 32)
RED, GREEN, WHITE, ICE = (255, 16, 16), (20, 210, 60), (255, 255, 255), (180, 200, 255)
BLUE, PURPLE, AMBER = (60, 90, 255), (130, 50, 230), (255, 160, 32)
NIGHT = (8, 4, 14)
# names the copied Opalite / Fast Car prop scripts expect
TEAL, PINK, LAV, AQUA = EMBER, CREAM, DEEP, GOLD
OPAL = (EMBER, GOLD, RED, GREEN, WHITE)

ART = {
    # Jack: hat, trench coat, suitcase in his right hand (faces right)
    "jack": """
...KKKK.....
..KKKKKK....
.KKKKKKKK...
...CCCC.....
...CKCC.....
...CCCC.....
....CC......
..oooooo....
.oooooooo...
.oooooooo...
.Coooooo.C..
..oooooo.BB.
..oooooo.BBB
..oooooo.BBB
...kk.kk....
...kk.kk....
...kk.kk....
..KKK.KKK...""",
    "jack_s": """
.KKK.
KKKKK
.CCC.
.ooo.
ooooo
.ooo.B
.k.kB
.k.k.""",
    # her: black finger-wave hair, rose, red dress, pointing at the road (faces left, arm out)
    "her": """
....MMMMM...
...MMMMMMMR.
...MCCCCMRR.
...MKCCKCM..
...MCCCCCM..
....CRRC....
.....CC.....
...RRRRRR...
CCCRRRRRRR..
...RRRRRRRC.
....RRRRR.C.
....RRRRR...
...RRRRRRR..
..RRRRRRRRR.
..RRRRRRRRR.
....CC.CC...
....CC.CC...
...RR...RR..""",
    "suitcase": """
...SSSS...
...S..S...
BBBBBBBBBB
BHBBBBBBHB
BBBBBBBBBB
BBYBBBBYBB
BBBBBBBBBB
BHBBBBBBHB
BBBBBBBBBB""",
    "suitcase_s": """
.SS.
BBBB
BYYB
BBBB""",
    "door_closed": """
wwwwwwwwwwwww
wDDDDDDDDDDDw
wDbbbDDDbbbDw
wDbYbDDDbYbDw
wDbbbDDDbbbDw
wDDDDDDDDDDDw
wDDDDDDDDDDDw
wDbbbbbbbbbDw
wDbDDDDDDDbDw
wDbDDDDDDYYDw
wDbDDDDDDDbDw
wDbDDDDDDDbDw
wDbbbbbbbbbDw
wDDDDDDDDDDDw
wDbbbbbbbbbDw
wDbDDDDDDDbDw
wDbDDDDDDDbDw
wDbbbbbbbbbDw
wDDDDDDDDDDDw
wwwwwwwwwwwww""",
    "door_open": """
wwwwwwwwwwwww
wYYYYYYYYYDDw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDDw
wYYYYYYYYYDDw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDYw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDDw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDbw
wYYYYYYYYYDDw
wwwwwwwwwwwww""",
    # the slammed door, half as wide as door_closed (user: the door was too big for the mega tree)
    "door_closed_n": """
wwwwwww
wDDDDDw
wDbbbDw
wDbYbDw
wDbbbDw
wDDDDDw
wDbbbDw
wDbDbDw
wDbDbDw
wDbDYDw
wDbDbDw
wDbbbDw
wDDDDDw
wDbbbDw
wDbDbDw
wDbDbDw
wDbbbDw
wDDDDDw
wDDDDDw
wwwwwww""",
    "door_open_n": """
wwwwwww
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYYw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wYYYYDw
wwwwwww""",
    "porch_light": """
.S.
SYS
.Y.""",
    "lamppost": """
.SSSSS.
SYYYYYS
.SYYYS.
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
...S...
..SSS..
.SSSSS.""",
    "bus": """
.OOOOOOOOOOOOOOOOOO.
OOuuOuuOuuOuuOuuOOuO
OOuuOuuOuuOuuOuuOOuO
OOOOOOOOOOOOOOOOOOOO
OOOOOOOOOOOOOOOOOOOY
OKKOOOOOOOOOOOOKKOOO
.KK.............KK..""",
    "taxi": """
....YKKY.....
...YYYYYYY...
..YuuuYuuuY..
YYYYYYYYYYYYY
RYYYYYYYYYYYW
.KK.......KK.""",
    "phone": """
.KKKKKKK.
KK.....KK
K.......K
..KKKKK..
.KKwKwKK.
.KKKKKKK.
.KwKwKwK.
.KKKKKKK.""",
    "clock": """
..WWWWW..
.WKKKKKW.
WKKKWKKKW
WKKKWKKKW
WKKKWWWKW
WKKKKKKKW
WKKKKKKKW
.WKKKKKW.
..WWWWW..""",
    "trumpet": """
..........YY
.........YYY
YYYYYYYYYYYY
.Y.Y.Y...YYY
..........YY""",
    "sax": """
....YY.
.....Y.
.....Y.
.....Y.
....YY.
....Y..
...YY..
..YY...
.YYY...
YYYYY..
YYYY...
.YY....""",
    "note": """
..WW
..W.
..W.
WWW.
WW..""",
    "note2": """
.WWWW
.W..W
.W..W
WW.WW
W..W.""",
    "record": """
..KKKKK..
.KkKKKkK.
KKKKKKKKK
KkKKRKKkK
KKKRWRKKK
KkKKRKKkK
KKKKKKKKK
.KkKKKkK.
..KKKKK..""",
    "glass": """
WWWWWWW
.wCCCw.
..wCw..
...G...
...w...
...w...
.wwwww.""",
    "moon": """
.WWW.
WWW..
WW...
WW...
WWW..
.WWW.""",
    "heart": """
.RR.RR.
RPRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "heart_broken": """
.RR.RR.
RPR.RRR
RRR.RRR
.RR.RR.
..R.R..
...R...""",
    "heart_s": """
RR.RR
RRRRR
.RRR.
..R..""",
    "star_s": """
..Y..
.YWY.
YYYYY
.YYY.
.Y.Y.""",
    "bubble": """
.WWWWWWWWW.
WWWWWWWWWWW
WWWWWWWWWWW
WWWWWWWWWWW
WWWWWWWWWWW
.WWWWWWWWW.
...WW......
..W........""",
    "sun": """
...OOOOO...
.OOOYYYOOO.
OOOYYYYYOOO
OOYYYYYYYOO
OYYYYYYYYYO""",
    "rooftops": """
....K..........K.......
...KKK........KKK...K..
..KKKKK.KK...KKKKK.KKK.
..KYKKKKKKK..KKYKKKKKKK
KKKKKKKYKKKKKKKKKKKKYKK
KKYKKKKKKKKKYKKKKKKKKKK""",
    "rose": """
.RR.
RrRR
RRrR
.RR.
..G.
.GG.
..G.""",
    "mic": """
.SSS.
SsSsS
SSSSS
.SSS.
..S..
..S..
..S..
..S..
..S..
..S..
.SSS.""",
    "train": """
KKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
KYYKYYKYYKKKYYKYYKYYKKKYYKYYKY
KYYKYYKYYKKKYYKYYKYYKKKYYKYYKY
KKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
.SS....SS....SS....SS....SS...""",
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


def choruses(s):
    """Per hook run: a, z, the lists of 'hit' / 'jack' / 'back' / 'more' / 'what' times, and the Opalite keys."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        hits, jacks = times(s, "hit", a, z), times(s, "jack", a, z)
        backs, mores, whats = times(s, "back", a, z), times(s, "more", a, z), times(s, "what", a, z)
        bars = c.bars_in(a, z) or [a]
        words = [t for _, t, _ in c.words if a <= t < z]
        light = hits[0] if hits and hits[0] < a + 8 else c.beat_after(a + 0.2)
        onyx = next((t for t in backs if t > light), bars[min(2, len(bars) - 1)])
        sky1 = next((t for t in mores if t > onyx), onyx + 1.0)
        opal1 = jacks[1] if len(jacks) > 1 else bars[len(bars) // 2]
        sky2 = words[-1] if words and words[-1] > opal1 else bars[-1]
        out.append(dict(a=a, z=z, hits=hits, jacks=jacks, backs=backs, mores=mores, whats=whats,
                        lightning=light, onyx=onyx, sky1=sky1, opal1=opal1, sky2=sky2,
                        opal2=min(sky2 + 1.2, z - 0.3), sunshine=whats[0] if whats else None, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    """The spans between the hook runs (intro, verses, outro): [(a, b)]."""
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
