"""Shared pixel art and timing for Drayyix 'You Spin Me Round x Big and Chunky' (mashup, 132 s, 129 BPM).

The video is one still (the title over an orange sunset behind pine silhouettes). The vocals are will.i.am's
'Big and Chunky' (the Madagascar 2 hippo song) over 'You Spin Me Round' - so the stories are original pixel animals in
the movie's spirit (a smooth crooner hippo, his hippo girl, a lion, zebra, giraffe, penguins), the African savanna at
sunset, a spinning record and a disco ball. Christmas red / green / gold mixed in at the end.

Lyrics (hand-written, see SongWork/.../lyrics.txt):
  0.2-28.2    'I want your love' x16 (chant)
  30.1-36.8   'You spin me right round, baby, right round like a record, baby, right round, round, round'
  37.0-71.9   the verse: hippos in the wild, attitude, style, walk/talk, eat a shark, the dog barks, love every inch
  71.9-99.3   'I like them chunky, chunky x5, and plumpy, plumpy x5' (chant)
  99.3-131    'Say my name, say my name' (chant)

Hook runs (SPANS): the spin chorus, the chunky chant, the last 'say my name' run. `choruses(s)` gives Opalite's key
names for the copied generic prop scripts: lightning = the run's first word, onyx = first 'round'/'chunky'/'name',
sky1 = +1 s, opal1 = middle bar, sky2 = last word, opal2 = +1.2 s, sunshine = first 'spin' (or None).
"""

SPANS = [(28.2, 37.0), (71.9, 99.3), (112.4, 130.5)]

PAL = {"R": (230, 20, 20), "r": (130, 0, 10), "P": (255, 120, 190), "p": (200, 60, 140), "G": (20, 190, 50),
       "g": (0, 110, 30), "Y": (255, 220, 40), "y": (200, 130, 0), "W": (255, 255, 255), "w": (190, 190, 205),
       "B": (120, 75, 35), "b": (70, 40, 20), "O": (255, 120, 20), "o": (170, 70, 10), "K": (20, 18, 24),
       "k": (60, 58, 68), "S": (165, 165, 178), "s": (95, 95, 108), "H": (150, 120, 175), "h": (110, 85, 135),
       "L": (175, 150, 200), "C": (0, 220, 255), "T": (230, 180, 90), "t": (180, 120, 50), "M": (120, 70, 30),
       "N": (30, 30, 40), "V": (200, 60, 255), "E": (255, 200, 140)}

EMBER, CREAM, DEEP, GOLD = (255, 96, 16), (255, 224, 176), (192, 0, 16), (255, 192, 32)
RED, GREEN, WHITE = (255, 16, 16), (20, 210, 60), (255, 255, 255)
PINK, CYAN, PURPLE, ORANGE = (255, 0, 160), (0, 224, 255), (192, 64, 255), (255, 110, 0)
HIPPO = (150, 120, 175)
NIGHT = (8, 4, 12)
# names the copied Opalite / Hit The Road Jack / Fireball prop scripts expect
TEAL, LAV, AQUA = CYAN, PURPLE, GREEN
OPAL = (PINK, CYAN, GOLD, GREEN, WHITE)

ART = {
    # the crooner hippo (him): gold chain, faces right
    "hippo": """
..hh.....hh....
..hPh...hPh....
...HHHHHHHH....
..HHHHHHHHHH...
..HWKHHHHWKH...
..HHHHHHHHHHH..
.LLLLLLLLLLLLL.
LLLhLLLLLLhLLLL
LLLLLLLLLLLLLLL
.LLLKKKKKKKLLL.
..LLLLLLLLLLL..
.HHHYHYHYHYHHH.
HHHHHHHHHHHHHHH
HHHHHHHHHHHHHHH
HHHHHHHHHHHHHHH
.HHHHHHHHHHHHH.
.HHH..HHH..HHH.
.hhh..hhh..hhh.""",
    # his girl: pink flower behind her ear, lashes, red lips
    "hippo_girl": """
..hh.....hh.PP.
..hPh...hPhPYP.
...HHHHHHHH.PP.
..HHHHHHHHHH...
..HKWHHHHKWH...
..HHHHHHHHHHH..
.LLLLLLLLLLLLL.
LLLhLLLLLLhLLLL
LLLLLLLLLLLLLLL
.LLLLRRRRRLLLL.
..LLLLLLLLLLL..
..PPPPPPPPPPP..
.PPPPPPPPPPPPP.
HHPPPPPPPPPPPHH
.HHHHHHHHHHHHH.
.HHHHHHHHHHHHH.
..HH..HHH..HH..
..hh..hhh..hh..""",
    # her, small (the minis' finale, so the star fits above her)
    "hippo_girl_s": """
.h...hPP
.HHHHHPY
.HKHHKH.
LLLLLLL.
LLRRRLL.
.PPPPP..
PPPPPPP.
.H...H..""",
    "hippo_s": """
h...h
HHHHH
HWHWH
LLLLL
LKKKL
HHHHH
H.H.H""",
    # the chipmunk DJ (the singing face's character): pink headphones, red/green scarf, faces right
    "chipmunk": """
.SSSSSS.
SsMMMMsS
PMTMMTMP
PMKMMKMP
.MEEEEM.
.MEKKEM.
.MEWWEM.
RGRGRGR.
.MMMMM..
.MEEEM..
.M...M..""",
    # a lion (mane), zebra, giraffe and a penguin - savanna friends, all facing right
    "lion": """
..oooooo....
.oOOOOOOo...
oOTTTTTTOo..
oOTKTTKTOo..
oOTTTTTTOo..
oOTTbbTTOo..
.oOTTTTOo...
..oTTTTo....
.TTTTTTTTTt.
TTTTTTTTTTTt
TTTTTTTTTTT.
.TT.TT.TT.T.
.tt.tt.tt.t.""",
    "zebra": """
.......WK...
......WWWK..
.....WKWWW..
.....WWKWWK.
....WKWW....
WKWKWKWKWK..
KWKWKWKWKW..
WKWKWKWKWK..
.W.K..K.W...
.K.W..W.K...""",
    "giraffe": """
.......tt.
.......TTT
......TKTT
......TT..
......TT..
.....TtT..
.....TT...
.....TtT..
....TTT...
TTtTTtTT..
TtTTtTTt..
TTTtTTTT..
.T.T..T.T.
.t.t..t.t.""",
    "penguin": """
.KKK.
KWKWK
KWWWK
KYWWK
KWWWK
KWWWK
.Y.Y.""",
    # the record (4 rotation frames: the label's white mark moves round)
    "record0": """
...KKKKK...
..KkKKKkK..
.KKKKKKKKK.
KkKKRRRKKkK
KKKRRWRRKKK
KKKRRKRRKKK
KkKKRRRKKkK
.KKKKKKKKK.
..KkKKKkK..
...KKKKK...""",
    "disco": """
....S....
....S....
..wSwSw..
.SwSwSwS.
wSwSwSwSw
SwSwSwSwS
wSwSwSwSw
.SwSwSwS.
..wSwSw..""",
    "palm": """
.GG...GG..
GGgG.GgGG.
..GGgGG...
.GG.B.GG..
G...B...G.
....B.....
....B.....
....B.....
...BB.....
...B......
..BB......""",
    "pine": """
...g...
..ggg..
.ggggg.
..ggg..
.ggggg.
ggggggg
...b...""",
    "sun": """
..YYYY..
.YYYYYY.
YYYOOYYY
YYOOOOYY
YYOOOOYY
YYYOOYYY
.YYYYYY.
..YYYY..""",
    "plane": """
.........S.....
........SS.....
SSSSSSSSSSSSSS.
SNSNSNSNSNSSSSS
.SSSSSSSSSSSSS.
........SS.....
.........S.....""",
    "fin": """
....K
...KK
..KKK
.KKKK
KKKKK""",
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
    "splash": """
C...C...C
.C.C.C.C.
..CCCCC..""",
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


def record(s, k, scale=1):
    """Record frame k (0-3): the label mark turns a quarter each frame (rotations of record0)."""
    from PIL import Image
    key0 = art(s, "record0", scale)
    if k % 4 == 0:
        return key0
    rows = [r for r in ART["record0"].strip("\n").splitlines() if r.strip()]
    w, h = len(rows[0]), len(rows)

    def draw(d, im):
        src = Image.new("RGBA", (w, h))
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    src.putpixel((x, y), PAL[ch] + (255,))
        rot = src.rotate(-90 * (k % 4), expand=False)
        im.paste(rot.resize((w * scale, h * scale), Image.NEAREST), (0, 0))
    return s.drawn(f"record{k % 4}_{scale}", w * scale, h * scale, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.startswith(prefix) and t0 <= t < t1]


def choruses(s):
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        rounds = times(s, "round", a, z) + times(s, "chunky", a, z) + times(s, "name", a, z)
        spins = times(s, "spin", a, z)
        bars = c.bars_in(a, z) or [a]
        light = words[0] if words else c.beat_after(a + 0.2)
        onyx = min([t for t in rounds if t >= light] or [bars[min(2, len(bars) - 1)]])
        opal1 = bars[len(bars) // 2]
        sky2 = words[-1] if words and words[-1] > opal1 + 1 else bars[-1]
        out.append(dict(a=a, z=z, words=words, rounds=sorted(rounds), spins=spins, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=spins[0] if spins else None, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def line_starts(s, text, t0=0.0, t1=1e9):
    """Start times of a lyric line's first word, e.g. 'want' for 'I want your love'."""
    return times(s, text, t0, t1)
