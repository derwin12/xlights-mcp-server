"""Shared timing, colours, sprites and helpers for Random Rob 'Silent Night Shift (A Deep House Carol Medley)'
(2026; mp3 only, no video; 7:32, 108 BPM, public-domain carols).

Idea: THE NIGHT SHIFT AT THE NORTH POLE. In every house drop the elves run the present conveyor (both garage doors, no
video); each carol in between gets its own scene on every prop. Words: the mp3's own lyrics tag, timed on the vocal
stem (words.json by hand where Whisper missed lines). Colours: new for this song (>= ~40 RGB from earlier stories).
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decor_common  # noqa: E402
import gaf_common  # noqa: E402
import j5_common  # noqa: E402

ULTRA, TEAL, HOLLY, LAMP = (25, 0, 255), (0, 158, 142), (91, 229, 57), (178, 255, 102)
RASP, MAG, LILAC, EMBER = (255, 0, 102), (209, 0, 209), (255, 153, 255), (229, 119, 91)
WHITE, NIGHT, SNOW = (255, 255, 255), (6, 6, 40), (214, 226, 250)
GOLD = (255, 200, 50)          # sprite-only (rings, stars, bells) - not a prop colour
BEAT = 60 / 108
END = 446.0                    # the last note has died away (the file runs on to 451.9)

PARTS = [("jing", (0.0, 11.3)), ("deck", (11.3, 20.2)), ("joy", (20.2, 30.7)), ("rest", (30.7, 47.4)),
         ("silent", (47.4, 58.2)), ("hark", (58.2, 75.8)), ("drop1", (75.8, 92.9)), ("twelve", (92.9, 107.9)),
         ("ho", (107.9, 128.7)), ("drop2", (128.7, 138.8)), ("jolly", (138.8, 156.4)), ("drop3", (156.4, 173.6)),
         ("star", (173.6, 193.3)), ("drop4", (193.3, 207.4)), ("silent2", (207.4, 225.6)), ("auld", (225.6, 264.4)),
         ("drop5", (264.4, 300.4)), ("wenc", (300.4, 323.0)), ("angels", (323.0, 349.3)), ("deck2", (349.3, 366.9)),
         ("jing2", (366.9, 386.4)), ("drop6", (386.4, 394.0)), ("merry", (394.0, 410.4)), ("outro", (410.4, END))]
P = dict(PARTS)
DROPS = [P[k] for k in P if k.startswith("drop")] + [(410.4, 436.0)]
CH = ";".join(f"{a}-{b}" for a, b in DROPS)
COLS = {"jing": (LAMP, RASP), "deck": (HOLLY, RASP), "joy": (LILAC, ULTRA), "rest": (EMBER, TEAL),
        "silent": (ULTRA, LILAC), "hark": (LAMP, MAG), "twelve": (TEAL, LAMP), "ho": (RASP, HOLLY),
        "jolly": (EMBER, RASP), "star": (ULTRA, LAMP), "silent2": (TEAL, LILAC), "auld": (MAG, EMBER),
        "wenc": (TEAL, LILAC), "angels": (LILAC, LAMP), "deck2": (HOLLY, EMBER), "jing2": (RASP, LAMP),
        "merry": (RASP, HOLLY), "outro": (ULTRA, TEAL), "drop1": (TEAL, MAG), "drop2": (RASP, LAMP),
        "drop3": (ULTRA, HOLLY), "drop4": (MAG, LILAC), "drop5": (ULTRA, RASP), "drop6": (HOLLY, MAG)}

PAL = {"R": RASP, "r": (170, 0, 60), "G": HOLLY, "g": (30, 130, 40), "T": TEAL, "L": LAMP, "Y": GOLD, "y": (190, 130, 20),
       "W": WHITE, "w": (190, 200, 225), "S": (250, 205, 170), "N": (120, 72, 36), "n": (170, 110, 60), "U": (70, 90, 255),
       "M": MAG, "P": LILAC, "E": EMBER, "K": (95, 98, 120), "B": (60, 40, 140)}
ART = {
    "elf": """
....Y....
...GG....
..GGGG...
.RRRRRR..
.SSSSSS..
SSBSSBSS.
.SSSSSS..
..SRRS...
.GGGGGG..
GGGYYGGG.
S.GGGG.S.
..RR.RR..
..RR.RR..
.YRR.RRY.
""",
    "elf_up": """
....Y....
...GG....
..GGGG...
SRRRRRRS.
GSSSSSSG.
GSBSSBSG.
GSSSSSSG.
GGSRRSGG.
.GGGGGG..
..GYYG...
..GGGG...
..RR.RR..
.RR...RR.
.YR...RY.
""",
    "elf_l": """
....Y....
...GG....
..GGGG...
.RRRRRR..
.SSSSSS..
SSBSSBSS.
.SSSSSS.S
..SRRS.GG
SGGGGGGG.
.GGYYGG..
..GGGG...
..RRRR...
.RR.RR...
YRR..RRY.
""",
    "angel": """
....YYYY.....
.............
WW...yy...WW.
WWW.yyyy.WWW.
WWWWSSSSWWWW.
.WWWSBSBWWW..
..WWSSSSWW...
.WWWPPPPWWW..
WWWPPPPPPWWW.
.W.PSPPSP.W..
...PPPPPP....
..PPPPPPPP...
..PPPPPPPP...
.PPPPPPPPPP..
""",
    "trumpet": """
...........YY
Y.........YYY
YYYYYYYYYYYYY
Y..YyYyY..YYY
...YYYYY...YY
""",
    "hen": """
.RR.......
RWW.....W.
YWBW...WWW
.WWWWWWWWW
..WwwwWWW.
..WWwwWW..
...WWWW...
...Y..Y...
""",
    "dove": """
......WW...
.....WWW...
.WW.WWWW...
YWBWWWWWWW.
..WWWWWWWWW
...WWWW..W.
""",
    "bluebird": """
.....UU....
....UUU....
.UU.UUU....
YUWUUUUUU..
..UUTTUUUUU
...TTT..U..
""",
    "partridge": """
..N.......
.nnn......
YnWn...NN.
.nnnnnnNN.
.nEEEnnn..
..nEEnn...
...Y.Y....
""",
    "peartree": """
......G......
.....GGG.....
....GGLGG....
...GGGGGGG...
..GLGGGGLGG..
....GGGGG....
...GGGLGGG...
..GLGGGGGGG..
.GGGGGLGGLGG.
GGGGGGGGGGGGG
.....NNN.....
.....NNN.....
""",
    "ring": """
..WYYY..
.YY..YY.
YY....YY
Y......Y
Y......Y
YY....YY
.YY..yy.
..yyyy..
""",
    "sign": """
KKKKKKKKKKKKKKKKKKKKKKKKK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KBBBBBBBBBBBBBBBBBBBBBBBK
KKKKKKKKKKKKKKKKKKKKKKKKK
""",
    "page": """
..NN...
.NNNN..
.SBSS..
.SSSS..
.TTTT..
TTTTTT.
S.TT.S.
..TT...
..N.N..
""",
    "king": """
.Y..Y..Y.
.YYRYGYY.
.YYYYYYY.
.SSSSSSS.
.SBSSSBS.
.SSSSSSS.
.nnnnnnn.
..nnnnn..
RRRnnnRRR
RRWRRRWRR
RRWRRRWRR
SRWRYRWRS
.RWRRRWR.
.RWRRRWR.
.RRRRRRR.
""",
    "king2": """
.Y..Y..Y.
.YYUYMYY.
.YYYYYYY.
.nnnnnnn.
.nWnnnWn.
.nnnnnnn.
.wwwwwww.
..wwwww..
TTTwwwTTT
TTYTTTYTT
TTYTTTYTT
nTYTYTYTn
.TYTTTYT.
.TYTTTYT.
.TTTTTTT.
""",
    "pine": """
....G....
...GGG...
..WGGG...
..GGGGG..
...GGG...
..GGGWW..
.GGGGGGG.
..GGGGG..
.WWGGGGG.
GGGGGGGGG
....N....
....N....
""",
    "boot": """
WWWW...
RRRR...
RRRR...
RRRR...
RRRRRR.
KKKKKKK
""",
}
LIBS = {"j5": j5_common, "de": decor_common, "ga": gaf_common}


def art(s, name, f=1.0, fy=1.0, flip=False):
    """A sprite, f times larger (fractional ok), fy times taller again (mega trees). 'j5:gift' = another song's."""
    lib, _, nm = name.rpartition(":")
    A, pal = (LIBS[lib].ART, LIBS[lib].PAL) if lib else (ART, PAL)
    a = A[nm]
    rows = a.strip("\n").split("\n") if isinstance(a, str) else list(a)
    w, h = max(map(len, rows)), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    g = f * fy
    W, H = max(1, round(w * f)), max(1, round(h * g))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in pal:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=tuple(pal[ch])[:3] + (255,))
    return s.drawn(f"sns_{lib}{nm}_{round(f * 100)}_{round(fy * 100)}{'f' if flip else ''}", W, H, draw)


def fit(s, name, maxw, maxh=999, fmax=3.0, fy=1.0, flip=False):
    """The sprite as large as it fits into maxw x maxh."""
    w, h = s.size(art(s, name))
    return art(s, name, min(fmax, maxw / w, maxh / (h * fy)), fy, flip)


def part_of(t):
    return next((n for n, (a, b) in PARTS if a <= t < b), "outro")


def times(s, prefix, t0=0.0, t1=1e9):
    pre = (prefix,) if isinstance(prefix, str) else tuple(prefix)
    return [t for w, t, _ in s.cues.words if w.lower().strip("'\".,!?").startswith(pre) and t0 <= t < t1]


def word(s, text, col=WHITE, shade=None, scale=1, font=6):
    return s.word(text, col, scale, font=font, shade=shade)


def night_sky(s, w, h, seed=1, top=(3, 3, 30), bot=(22, 10, 78), stars=None):
    def draw(d, im):
        r = random.Random(seed)
        for y in range(h):
            k = y / max(1, h - 1)
            d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)) + (255,))
        for _ in range(stars if stars is not None else w * h // 70):
            v = r.choice((120, 170, 230))
            d.point((r.randrange(w), r.randrange(int(h * 0.7) + 1)), fill=(v, v, 255, 255))
    return s.drawn(f"sns_sky{w}x{h}_{seed}_{bot[0]}{bot[1]}{bot[2]}", w, h, draw)


def hills(s, w, h, seed=1, off=0):
    """Snow hills, w wide; the same seed joins up across the two doors with off."""
    import math

    def draw(d, im):
        for x in range(w):
            v = (math.sin((x + off) / 9 + seed) + 0.6 * math.sin((x + off) / 4.3 + seed * 2) + 1.6) / 3.2
            y = round((h - 3) * (1 - v))
            d.line([(x, y), (x, h)], fill=(150, 170, 225, 255))
            d.line([(x, y), (x, y + 1)], fill=WHITE + (255,))
    return s.drawn(f"sns_hill{w}x{h}_{seed}_{off}", w, h, draw)


def village(s, w, h, lit=1.0, seed=3):
    """A row of snow-roofed houses; a share `lit` of the windows glowing."""
    def draw(d, im):
        r = random.Random(seed)
        x = 1
        while x < w - 6:
            hw, hh = r.randint(8, 11), r.randint(max(4, h // 3), max(5, h // 2))
            col = r.choice(((96, 40, 84), (40, 66, 130), (120, 56, 50), (36, 92, 92)))
            d.rectangle([x, h - hh, x + hw, h], fill=col + (255,))
            for i in range(hw // 2 + 2):
                d.line([(x - 1 + i, h - hh - i), (x + hw + 1 - i, h - hh - i)], fill=SNOW + (255,))
            for wx in range(x + 2, x + hw - 1, 4):
                on = r.random() < lit
                d.rectangle([wx, h - hh + 2, wx + 1, h - hh + 3], fill=((255, 205, 90) if on else (46, 46, 92)) + (255,))
            x += hw + 3
    return s.drawn(f"sns_vil{w}x{h}_{round(lit * 100)}_{seed}", w, h, draw)


def garland(s, w, phase, drop=4, cols=(RASP, LAMP, ULTRA, MAG)):
    """A holly swag w wide with bulbs; phase moves the lit colours along."""
    import math

    def draw(d, im):
        for x in range(w):
            y = round(abs(math.sin(x / 24 * math.pi)) * drop)
            d.line([(x, y), (x, y + 2)], fill=((30, 130, 40) if x % 3 else HOLLY) + (255,))
            if x % 6 == 3:
                d.rectangle([x, y + 2, x + 1, y + 4], fill=cols[(x // 6 + phase) % len(cols)] + (255,))
    return s.drawn(f"sns_gar{w}_{phase % len(cols)}_{drop}", w, drop + 5, draw)


def belt(s, w, phase, h=4):
    def draw(d, im):
        d.rectangle([0, 0, w, h], fill=(70, 76, 120, 255))
        d.line([(0, 0), (w, 0)], fill=(200, 208, 235, 255))
        for x in range(-6 + phase * 2 % 6, w, 6):
            d.rectangle([x, 1, x + 1, h], fill=LAMP + (255,))
    return s.drawn(f"sns_belt{w}_{phase % 3}_{h}", w, h + 1, draw)


def candle(s, w, h, flame, frac=1.0):
    """A candle w wide; flame 0 / 1 = flicker, None = unlit."""
    def draw(d, im):
        fh = max(4, h // 4)
        top = fh + round((h - fh) * (1 - frac))
        d.rectangle([0, top, w - 1, h], fill=(250, 240, 225, 255))
        for y in range(top + 2, h, 4):
            d.line([(0, y + 1), (w - 1, y - 1)], fill=RASP + (255,))
        c = w // 2
        d.point((c, top - 1), fill=(150, 150, 170, 255))
        if flame is not None:
            x = c + flame
            d.ellipse([c - w // 2, top - fh + 1, c + w // 2, top - 2], fill=EMBER + (255,))
            d.line([(x, top - fh), (c, top - 2)], fill=(255, 230, 120, 255))
    return s.drawn(f"sns_can{w}x{h}_{flame}_{round(frac * 100)}", w, h, draw)


def clock(s, d_, mins):
    import math

    def draw(d, im):
        c = (d_ - 1) / 2
        d.ellipse([0, 0, d_ - 1, d_ - 1], fill=WHITE + (255,), outline=GOLD + (255,))
        for a, r_, col in ((mins / 720, 0.5, RASP), (mins / 60, 0.78, (40, 40, 150))):
            t = a * 2 * math.pi
            d.line([(c, c), (c + math.sin(t) * c * r_, c - math.cos(t) * c * r_)], fill=col + (255,), width=2 if d_ > 16 else 1)
    return s.drawn(f"sns_clk{d_}_{round(mins)}", d_, d_, draw)


def vtext(s, text, col, shade, gap=1, scale=1):
    """Letters stacked top to bottom (mega trees, columns)."""
    from PIL import Image
    ims = [s.images[s.word(ch, col[i % len(col)] if isinstance(col, list) else col, scale, font=6, shade=shade)]
           for i, ch in enumerate(text)]
    w, h = max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)

    def draw(d, canvas):
        y = 0
        for im in ims:
            canvas.paste(im, ((w - im.width) // 2, y))
            y += im.height + gap
    _ = Image
    name = f"sns_vt{text}{scale}_{col}_{shade}"                  # a comma in a picture name would split the settings
    return s.drawn("".join(ch if ch.isalnum() or ch == "_" else "-" for ch in name.replace(" ", "")), w, h, draw)


def choruses(s):
    """The drops, with the key names the generic mini-tree script expects."""
    out = []
    for a, z in DROPS:
        bars = s.cues.bars_in(a, z) or [a]
        m = bars[len(bars) // 2]
        out.append(dict(a=a, z=z, words=bars[::2], happy=bars[::2], rounds=bars[::2], merry=bars[::4], hits=bars[::2],
                        lightning=a, onyx=bars[min(2, len(bars) - 1)], sky1=a + 1, opal1=m, sky2=bars[-1],
                        opal2=min(bars[-1] + 1.2, z - 0.3), sunshine=None, sleepless=None))
    return out


from song_palette import load as _load  # noqa: E402
PALETTE = _load("F:/ShowFolderAI/Random-Rob-Silent-Night-Shift.story.json")
