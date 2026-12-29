"""Shared pixel art, colours and timing for Justin Bieber 'Baby' (2026; YouTube pI_5YD7Q668, the 2010 video, song
trimmed to 3:28 - the upload runs on into another track).

The video: a bowling alley / mall night out (neon signs, the lanes, a strike, the escalator, a guitar sign on the
walk), Justin in front of a grey diamond backdrop, the girl he chases, a dance-off. The user asked for LOTS of
pictures: every part of the song gets its own picture set (verse 1 hearts / pre-chorus a broken heart / the 'baby'
choruses / verse 2 the ring and shopping / pre 2 pieces, the bad dream, going down / the rap's 13 candles, star,
coffee, heartbeat, playground, weekend / the 'gone' outro: the car driving away).
Sprites reuse bieber_common's helpers (art / fit / sky ...): our ART goes into its table, names start 'bb_'.
Colours: lane blue, ice cyan, lavender (his shirt), neon pink, silver, Christmas red / green, navy.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import art, art_big, fit, rows_of, sky, stars_bg, clock  # noqa: E402,F401
from song_palette import load as _load_palette  # noqa: E402

STORY = "F:/ShowFolderAI/Justin-Bieber-Baby.story.json"
PALETTE = _load_palette(STORY)

LANE, ICE, LAV, PINK = (30, 100, 255), (72, 220, 255), (168, 140, 240), (255, 60, 160)
SILVER, RED, GREEN, NAVY = (232, 240, 255), (224, 16, 42), (24, 184, 72), (20, 32, 110)
GOLD, WHITE, NIGHT = (255, 200, 60), (255, 255, 255), (6, 8, 30)

# extra palette letters for our sprites (bieber_common's PAL already has P C B S R r G g M W w K k Y F U u N D d H O L T)
BC.PAL.update({"V": LAV, "v": (100, 80, 170), "I": ICE, "A": LANE, "a": (14, 44, 140), "X": (255, 236, 150)})

ART = {
    "bb_pin": """
.WWW.
WWWWW
.WWW.
..W..
.rrr.
.WWW.
WWWWW
WWWWW
WWWWW
WWWWW
.WWW.
""",
    "bb_ball": """
..AAAAA..
.AAAAAAA.
AAAAAkAkA
AAAAAAAAA
AAAAAAkAA
AAAAAAAAA
AAAAAAAAA
.AAAAAAA.
..AAAAA..
""",
    "bb_pin2": """
..WWW..
.WWWWW.
.WWWWW.
..WWW..
..rrr..
..WWW..
..rrr..
.WWWWW.
WWWWWWW
WWWWWWW
WWWWWWW
wWWWWWw
.wWWWw.
..www..
""",
    "bb_ball2": """
...aaaaa...
..aAAAAAa..
.aAIIAAAAa.
aAIIAAkAkAa
aAIAAAAAAAa
aAAAAAAkAAa
aAAAAAAAAAa
aAAAAAAAAAa
.aAAAAAAAa.
..aAAAAAa..
...aaaaa...
""",
    "bb_guitar": """
..kk...
...k...
..kwk..
...D...
...D...
...D...
...D...
...D...
..FDF..
.FFDFF.
.FFFFF.
FFYYYFF
FFYkYFF
FFYYYFF
.FFFFF.
..FFF..
""",
    "bb_tag": """
w.......w
.w.....w.
..w...w..
...w.w...
....w....
..wwwww..
..wKKKw..
..wwwww..
..wKKKw..
..wwwww..
...www...
""",
    "bb_heart": """
.rrr...rrr.
rrrrr.rrrrr
rrWrrrrrrrr
rWrrrrrrrrr
.rrrrrrrrr.
..rrrrrrr..
...rrrrr...
....rrr....
.....r.....
""",
    "bb_cake": """
.Y..Y..Y..Y..Y.
.W..W..W..W..W.
.W..W..W..W..W.
HHHHHHHHHHHHHHH
HPHHHPHHHPHHHPH
HHHHHHHHHHHHHHH
WWWWWWWWWWWWWWW
PPPPPPPPPPPPPPP
WWWWWWWWWWWWWWW
.KKKKKKKKKKKKK.
""",
    "bb_cup": """
..w..w...
.w..w....
..w..w...
.........
WWWWWWW..
WDDDDDWWW
WDDDDDW.W
WWWWWWWWW
.WWWWW...
..WWW....
""",
    "bb_lock": """
..YYYYY..
.YY...YY.
.Y.....Y.
.Y.....Y.
YYYYYYYYY
YYYYkYYYY
YYYkkkYYY
YYYYkYYYY
YYYYkYYYY
YYYYYYYYY
""",
    "bb_down": """
..III..
..III..
..III..
..III..
IIIIIII
.IIIII.
..III..
...I...
""",
    "bb_car": """
....VVVVVV.....
...VwwVwwwV....
..VVwwVwwwVV...
VVVVVVVVVVVVVVY
VVVVVVVVVVVVVVV
.kkk.....kkk...
.kwk.....kwk...
""",
    "bb_bag": """
...k..k...
..k....k..
PPPPPPPPPP
PPPPPPPPPP
PPPWWWWPPP
PPPWPPWPPP
PPPPWWPPPP
PPPPPPPPPP
PPPPPPPPPP
""",
    "bb_gift": """
...W.W...
....W....
rrrrWrrrr
rrrrWrrrr
WWWWWWWWW
rrrrWrrrr
rrrrWrrrr
rrrrWrrrr
""",
    "bb_bulb": """
...k...
..kKk..
.rrrrr.
rrWrrrr
rWrrrrr
rrrrrrr
.rrrrr.
..rrr..
""",
    "bb_moon": """
..XXX..
.XX....
XX.....
XX.....
XX.....
.XX....
..XXX..
""",
    "bb_zz": """
WWWW.....
...W.....
..W......
.W.WWW...
WWWW.W...
....W....
...WWW...
""",
    "bb_star": """
.....Y.....
....YYY....
....YYY....
YYYYYYYYYYY
.YYYYYYYYY.
..YYYYYYY..
..YYY.YYY..
.YYY...YYY.
.YY.....YY.
""",
    "bb_cross": """
r.....r
rr...rr
.rr.rr.
..rrr..
.rr.rr.
rr...rr
r.....r
""",
    "bb_note": """
...WWWW
...WWWW
...W..W
...W..W
...W..W
.WWW.WW
WWWWWWW
.WW..W.
""",
    "bb_flake": """
...I...
.I.I.I.
..III..
IIIWIII
..III..
.I.I.I.
...I...
""",
    "bb_tree": """
....Y....
....G....
...GGG...
..GGRGG..
...GGG...
..GGGGG..
.GGIGGPG.
..GGGGG..
.GGGGGGG.
GGRGGGIGG
....D....
....D....
""",
}
BC.ART.update(ART)

# ------------------------------------------------------------------ song parts (seconds in the trimmed song)
# filled in from the lyric timing (fixed.json) - verse / pre / chorus / rap / outro
PARTS = [("intro", (0.0, 13.93)), ("v1", (13.93, 28.7)), ("pre1", (28.7, 43.49)), ("ch1", (43.49, 73.0)),
         ("v2", (73.0, 87.77)), ("pre2", (87.77, 102.56)), ("ch2", (102.56, 133.93)), ("rap", (133.93, 163.4)),
         ("ch3", (163.4, 193.0)), ("outro", (193.0, 208.8))]
KIND = {"intro": "intro", "v1": "verse", "pre1": "pre", "ch1": "chorus", "v2": "verse", "pre2": "pre",
        "ch2": "chorus", "rap": "rap", "ch3": "chorus", "outro": "outro"}
SPANS = [PARTS[3][1], PARTS[6][1], PARTS[8][1]]          # the 'baby' choruses (prop scripts' --chorus)


def part(name):
    return dict(PARTS)[name]


def part_of(t):
    for name, (a, b) in PARTS:
        if a <= t < b:
            return name
    return "outro"


def runs(s=None):
    return list(SPANS)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


# ------------------------------------------------------------------ drawn pictures

def half_heart(s, side, scale=1.0, fy=1.0, col=RED):
    """The heart split down a zig-zag crack: side 'l' or 'r' (the halves part on 'broke' / 'breaking')."""
    rows = rows_of("bb_heart")
    crack = [5, 5, 4, 4, 5, 6, 6, 5, 5]
    w, h = len(rows[0]), len(rows)
    W, H = max(1, round(w * scale)), max(1, round(h * scale * fy))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch == "." or (x < crack[y]) != (side == "l") or x == crack[y]:
                    continue
                c = WHITE if ch == "W" else col
                x0, y0 = round(x * scale), round(y * scale * fy)
                d.rectangle([x0, y0, max(x0, round((x + 1) * scale) - 1), max(y0, round((y + 1) * scale * fy) - 1)],
                            fill=c + (255,))
    return s.drawn(f"bb_half{side}{round(scale * 100)}_{round(fy * 100)}_{col[0]}", W, H, draw)


def diamonds(s, w, h, phase=0.0, key="dia"):
    """The video's backdrop: nested grey/white diamonds round the centre, the rings stepping out with `phase`."""
    cx, cy = (w - 1) / 2, (h - 1) / 2
    k = round(phase * 4) % 4

    def draw(d, im):
        for y in range(h):
            for x in range(w):
                r = abs(x - cx) / max(1, w / 2) + abs(y - cy) / max(1, h / 2)
                band = int(r * 6 - k / 4 * 1.0 + 8) % 2
                g = 150 if band else 70
                if r < 0.18:
                    g = 230
                d.point((x, y), fill=(g - 20, g - 10, g + 10, 255))
    return s.drawn(f"bb_{key}{w}x{h}_{k}", w, h, draw)


def lanes(s, w, h, n=4, key="lanes"):
    """Bowling lanes in perspective: blue wood, gutters converging to the pins' deck at the top."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(4, 10, 40, 255))
        top_w, vx = w * 0.45, w / 2
        for i in range(n + 1):
            xb = i * (w - 1) / n
            xt = vx - top_w / 2 + i * top_w / n
            d.line([(xt, 0), (xb, h - 1)], fill=(140, 200, 255, 255))
        for i in range(n):
            for y in range(2, h, 3):
                f = y / (h - 1)
                xa = vx - top_w / 2 + i * top_w / n
                xb = i * (w - 1) / n
                xm = xa + (xb - xa) * f + ((top_w / n) + ((w - 1) / n - top_w / n) * f) / 2
                d.point((round(xm), y), fill=(40, 90, 200, 255))
    return s.drawn(f"bb_{key}{w}x{h}", w, h, draw)


def escalator(s, w, h, phase, key="esc"):
    """The mall escalator: a diagonal band of steps moving down-left with `phase` (0..1), glass side, handrail."""
    k = round(phase * 4) % 4

    def draw(d, im):
        for i in range(-2, w // 3 + 3):
            x = i * 3 - k * 0.75
            y = h - 1 - (x / w) * (h - 4) - 2
            d.rectangle([round(x), round(y), round(x) + 2, round(y) + 1], fill=(170, 180, 200, 255))
            d.line([(round(x), round(y) + 2), (round(x) + 2, round(y) + 2)], fill=(60, 70, 90, 255))
        d.line([(0, h - 6), (w - 1, 0)], fill=(72, 220, 255, 255))      # neon handrail
        d.line([(0, h - 5), (w - 1, 1)], fill=(20, 80, 120, 255))
    return s.drawn(f"bb_{key}{w}x{h}_{k}", w, h, draw)


def swing(s, w, h, angle, key="swing"):
    """A playground swing set; the seat swinging to `angle` (-1..1)."""
    import math

    def draw(d, im):
        post = (230, 60, 60, 255)
        d.line([(1, h - 1), (4, 0)], fill=post)
        d.line([(w - 2, h - 1), (w - 5, 0)], fill=post)
        d.line([(4, 0), (w - 5, 0)], fill=(255, 200, 60, 255))
        L = h - 6
        for sx in (w // 2 - 2, w // 2 + 2):
            ex = sx + math.sin(angle * 0.8) * L
            ey = math.cos(angle * 0.8) * L
            d.line([(sx, 1), (ex, ey)], fill=(200, 200, 210, 255))
        ex = w / 2 + math.sin(angle * 0.8) * L
        ey = math.cos(angle * 0.8) * L
        d.rectangle([round(ex) - 3, round(ey), round(ex) + 3, round(ey) + 1], fill=(72, 220, 255, 255))
    return s.drawn(f"bb_{key}{w}x{h}_{round(angle * 10)}", w, h, draw)


def calendar(s, w, h, day, key="cal"):
    """A calendar page; `day` = 0..6, Sat / Sun circled when the weekend comes."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(240, 240, 250, 255))
        d.rectangle([0, 0, w - 1, 3], fill=(224, 16, 42, 255))
        d.point((3, 0), fill=(40, 40, 50, 255))
        d.point((w - 4, 0), fill=(40, 40, 50, 255))
        cw = (w - 2) / 7
        for i in range(7):
            x = round(1 + i * cw)
            for r in range(3):
                y = 6 + r * 3
                if y + 1 < h:
                    col = (224, 16, 42, 255) if i >= 5 else (90, 90, 110, 255)
                    d.rectangle([x, y, x + max(0, round(cw) - 2), y], fill=col)
            if i == day:
                d.rectangle([x - 1, 5, x + round(cw) - 1, h - 2], outline=(30, 100, 255, 255))
    return s.drawn(f"bb_{key}{w}x{h}_{day}", w, h, draw)


def neon(s, text, col, glow, font=5):
    """A neon sign word: bright tube colour over a dim glow behind."""
    return s.word(text, col, 1, shade=glow, off=(1, 1), font=font)


def sparkle_cols():
    return (WHITE, ICE, PINK, GOLD)


def rnd(seed):
    return random.Random(seed)


# ------------------------------------------------------------------ for the shared prop scripts (copied from chicken_*)
BLUE = LANE
MAGENTA, CYAN = PINK, ICE


def babies(s, t0=0.0, t1=1e9):
    return times(s, "baby", t0, t1)


pops = babies


def choruses(s):
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        ps = babies(s, a, z)
        mine = times(s, "mine", a, z)
        onyx = bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = mine[-1] if mine else bars[max(0, len(bars) - 2)]
        out.append(dict(a=a, z=z, words=ps, happy=ps, rounds=ps, merry=ps[::3], text=mine, lightning=ps[0] if ps else a,
                        onyx=onyx, sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None))
    return out


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for a, b in SPANS for t in (a, b)] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 0.3]


# the megamix dancer (hood up) redrawn as 2010 Justin: brown swoop instead of the hood, lavender shirt, white tee
def _kid(name):
    rows = rows_of(name)
    out = []
    for y, r in enumerate(rows):
        if y < 4:
            r = r.translate(str.maketrans({"C": "D", "c": "d", "B": "D", "b": "d"}))
            if y == 2:                                   # the fringe swept across the forehead
                r = r.replace("DEEEE", "DDEEE", 1)
        else:
            r = r.translate(str.maketrans({"C": "V", "c": "v"}))
        out.append(r)
    return "\n" + "\n".join(out) + "\n"


# the pixel boy and girl who come together on 'mine' (user 2026-12-17: draw them; the padlock was disliked)
_BOY_TOP = """
...DDDDD...
..DDDDDDD..
..DDDDEEE..
..EkEEEkE..
..EEEEEEE..
...EErEE...
....EEE....
..VVVVVVV..
.VVVVWVVVV.
.V.VVVVV.V.
.E.VVVVV.E.
...VVVVV...
...AAAAA..."""
_GIRL_TOP = """
...BBBBB...
..BBBBBBB..
.BBBEEEBBB.
.BEkEEEkEB.
.BEEEEEEEB.
.BEEErEEEB.
.BB.EEE.BB.
.BBPPPPPBB.
.BPPPWPPPB.
.E.PPPPP.E.
...PPPPP...
..PPPPPPP..
.PPPPPPPPP."""
BC.ART["bb_boy"] = _BOY_TOP + "\n...AA.AA...\n...AA.AA...\n...AA.AA...\n..WWW.WWW..\n"
BC.ART["bb_boy_w"] = _BOY_TOP + "\n...AA.AA...\n..AA...AA..\n..AA...AA..\n.WWW...WWW.\n"
BC.ART["bb_girl"] = _GIRL_TOP + "\n....E.E....\n....E.E....\n....E.E....\n...rr.rr...\n"
BC.ART["bb_girl_w"] = _GIRL_TOP + "\n....E.E....\n...E...E...\n..E.....E..\n.rr.....rr.\n"
_SBOY = [".DDDD.", "DDDEE.", ".EkEk.", ".EEEE.", "..EE..", "VVVVVV", "EVVVVE", ".VVVV.", ".AAAA.", ".A..A.", ".W..W."]
_SGIRL = [".BBBB.", "BEEEEB", "BkEkEB", "BEEEEB", "B.EE.B", "PPPPPP", "EPPPPE", "PPPPPP", "PPPPPP", ".E..E.", ".r..r."]
_SHEART = [".rr.rr.", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
BC.ART["bb_couple"] = "\n" + "\n".join(
    [("...." + h + "..") for h in _SHEART] + ["............."]
    + [b + "." + g for b, g in zip(_SBOY, _SGIRL)]) + "\n"

for _n in ("jd_stand", "jd_point", "jd_groove", "jd_kick", "jd_hype", "jd_back"):
    BC.ART["bb_" + _n[3:]] = _kid(_n)
KID_ROUTINE = [("bb_" + n[3:], f) for n, f in BC.ROUTINE]
