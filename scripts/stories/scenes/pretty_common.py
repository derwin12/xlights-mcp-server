"""Shared pixel art and timing for Alex Sampson 'Pretty Baby' (official video, black-and-white, 202.5 s trimmed).

The video: Alex alone on a white cyclorama stage in black and white - a vintage chrome microphone on a stand, a
shaggy mop of hair, a white ribbed tank under a knit cardigan, arms spread wide, silhouettes in a spotlight, and at the
end sitting on the floor with a guitar. A love song: 'lose my balance when it comes to you', 'pretty baby / is it
crazy', 'kiss me now, drive me wild', 'we'll look up at the stars / holding you in my arms', 'your light brown eyes',
'perfect smile, five-foot you', 'keep dancing inside my head', 'lipstick on my right cheek', 'la-da-da'.

Look (made to differ from the other songs, user 2026-12-01): CANDY CANE red / white as the house motif (canes lit,
candy-stripe spirals, barber-pole poles), rose pink + gold for the love story, starry white/silver for 'the stars'.

Song parts (Sections from the build):
  0-38.1 intro / verse 1 / pre-chorus, 38.1-68.7 chorus 1, 68.7-94.8 verse 2, 94.8-125.3 chorus 2,
  125.3-136.5 bridge ('lipstick / la-da-da'), 136.5-167.1 chorus 3, 167.1-202.5 outro ('look up at the stars').
The singing face hops matrices per part: Matrix - 1L in the verses / bridge / outro, Matrix - 2R in the choruses.

`choruses(s)` uses the key names the generic prop scripts expect (copied from Opalite / Fireball): lightning = the
first 'pretty', onyx = the first 'crazy', sky1 = 1 s later, opal1 = 'kiss', sky2 = 'stars', opal2 = 1.2 s later,
sunshine = 'arms' (or None).
"""

SPANS = [(38.1, 68.7), (94.8, 125.3), (136.5, 167.1)]
FACE_1L = [(0.0, 38.13), (68.68, 94.82), (125.34, 136.48), (167.07, 202.5)]
FACE_2R = [(38.13, 68.68), (94.82, 125.34), (136.48, 167.07)]

PAL = {"R": (230, 20, 30), "r": (140, 0, 15), "P": (255, 120, 170), "p": (200, 60, 110), "G": (20, 190, 60),
       "g": (0, 110, 35), "Y": (255, 210, 40), "y": (200, 130, 0), "W": (255, 255, 255), "w": (190, 190, 205),
       "B": (120, 82, 50), "b": (80, 52, 32), "C": (250, 205, 175), "c": (215, 160, 130), "K": (24, 22, 28),
       "k": (70, 68, 78), "S": (175, 178, 190), "s": (100, 100, 115), "N": (40, 70, 220), "n": (20, 30, 110),
       "H": (150, 120, 95), "h": (95, 70, 55), "L": (160, 100, 55), "M": (90, 10, 20), "F": (255, 240, 180),
       "T": (240, 238, 230), "D": (100, 30, 60)}

RED, WHITE, PINK, ROSE, GOLD = (255, 16, 32), (255, 255, 255), (255, 120, 170), (255, 32, 128), (255, 192, 32)
GREEN, SILVER, CREAM, BLUE, LAV = (20, 200, 60), (175, 180, 200), (255, 224, 176), (90, 120, 255), (150, 90, 255)
NIGHT, DEEP = (4, 4, 14), (120, 0, 20)
# names the copied Opalite / Fireball prop scripts expect
TEAL, AQUA, OPAL = PINK, LAV, (RED, WHITE, PINK, GOLD, GREEN)

ART = {
    # the video's vintage chrome microphone on its stand
    "mic": """
..sSSs..
.sSwSwS.
.SwSwSw.
.sSwSws.
..sSSs..
...kk...
...SS...
...SS...
...SS...
...SS...
...SS...
...SS...
...SS...
...SS...
..sSSs..
.sSSSSs.""",
    # Alex: shaggy brown mop, white tank, knit cardigan, dark jeans (faces right)
    "alex": """
..bBBBb...
.bBBBBBBb.
.BBBBBBBB.
.BBBBBBBB.
.BKCCKCB..
.bCCCCCCb.
..CCMMCC..
....CC....
.HHTTTTHH.
HhHTTTTHhH
HhHTTTTHhH
CHHTTTTHHC
C.HTTTTH.C
..HHHHHH..
..nnnnnn..
..nn..nn..
..nn..nn..
..nn..nn..
.KKK..KKK.""",
    "alex_s": """
.bBb.
bBBBb
BKCKB
bCMCb
HTTTH
HTTTH
.n.n.
.n.n.""",
    # her: long light-brown hair, rose-red dress ('five-foot you') - a head shorter than him (faces left)
    "girl": """
..LLLLL...
.LLLLLLL..
.LCCCCCL..
.LKCCKCL..
.LCCCCCL..
.LLCRRCLL.
.LL.CC.LL.
.L.RRRR.L.
..RRRRRR..
.CRRRRRRC.
.C.RRRR.C.
..RRRRRR..
.RRRRRRRR.
...C..C...
..rr..rr..""",
    "girl_s": """
.LLL.
LCCCL
LKCKL
.RRR.
RRRRR
.C.C.
.r.r.""",
    "heart": """
.RR.RR.
RRRRRRR
RRWRRRR
.RRRRR.
..RRR..
...R...""",
    "heart_p": """
.PP.PP.
PPPPPPP
PPWPPPP
.PPPPP.
..PPP..
...P...""",
    "lips": """
..RR..RR..
.RRRRRRRR.
RRRRRRRRRR
RMMMMMMMMR
.RRRRRRRR.
..RRRRRR..""",
    "lipstick": """
..R.
.RR.
.RR.
SSSS
SwwS
DDDD
DDDD
DDDD
DDDD""",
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
    "cane": """
.WRRW.
RW..WR
R....W
.....R
.....W
.....R
.....W
.....R
.....W
.....R
.....W
.....R""",
    # a Christmas present (the tree's opening scene) - box and lid drawn apart so the lid can pop off
    "gift_box": """
RRRRWWRRRR
RRRRWWRRRR
RRRRWWRRRR
WWWWWWWWWW
RRRRWWRRRR
RRRRWWRRRR
RRRRWWRRRR
rrrrWWrrrr""",
    "gift_lid": """
..WW..WW..
...WWWW...
....WW....
rrrrWWrrrr
RRRRWWRRRR""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
    # 'your light brown eyes, what a view / perfect smile': her portrait in a gold heart locket (replaces the eye /
    # smile sprites - user: "they dont look appropriate")
    "locket": """
..YYYY...YYYY..
.Y....Y.Y....Y.
Y.....LLL.....Y
Y....LCCCL....Y
Y....LKCKL....Y
Y....LCCCL....Y
.Y...LCRCL...Y.
..Y..L.C.L..Y..
...Y.RRRRR.Y...
....Y.RRR.Y....
.....Y...Y.....
......Y.Y......
.......Y.......""",
    "guitar": """
..k..
.kSk.
..s..
..s..
..s..
..s..
.LLL.
LLbLL
LLKLL
LLbLL
.LbL.
LLLLL
LLLLL
.LLL.""",
    "tree": """
....Y....
...GGG...
..GRGGG..
..GGGYG..
.GGWGGRG.
.GYGGGGG.
GGGGRGGWG
...bb....""",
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
..wwwwBBwwww..""",
    "scale": """
.....S.....
SSSSSSSSSSS
S....S....S
S....S....S
RR...S...PP
RR...S...PP
.....S.....
...SSSSS...""",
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
    return s.drawn(f"pb_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def times(s, prefix, t0=0.0, t1=1e9, exact=False):
    return [t for w, t, _ in s.cues.words if (w == prefix if exact else w.startswith(prefix)) and t0 <= t < t1]


def first(s, prefix, t0, t1, default=None, exact=False):
    ts = times(s, prefix, t0, t1, exact)
    return ts[0] if ts else default


def choruses(s):
    """Per chorus: a, z, the hook word times, and the Opalite key names the prop scripts use."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        light = first(s, "pretty", a, z, c.beat_after(a + 0.2))
        onyx = first(s, "crazy", a, z, bars[min(2, len(bars) - 1)])
        kiss = first(s, "kiss", a, z, bars[len(bars) // 2])
        stars = first(s, "stars", a, z, bars[-2] if len(bars) > 2 else z - 2)
        arms = first(s, "arms", a, z)
        out.append(dict(a=a, z=z, pretty=times(s, "pretty", a, z), kiss=kiss, stars=stars, arms=arms,
                        lightning=light, onyx=onyx, sky1=onyx + 1.0, opal1=kiss, sky2=stars,
                        opal2=min(stars + 1.2, z - 0.3), sunshine=arms, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]
