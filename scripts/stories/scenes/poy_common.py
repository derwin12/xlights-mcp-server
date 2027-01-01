"""Shared timing, colours and pixel art for The Cure 'Pictures of You' (2026; the 1989 TV performance on Matrix Garage
Left), built for a NEW YEAR'S display.

Idea: A YEAR IN PICTURES. A camera flashes and the year's photographs come out one by one - a polaroid for every month
(snowman, heart, shamrock, umbrella, flower, sun, ice cream, sailboat, apple, pumpkin, leaf, Christmas tree) - while a
clock creeps toward midnight. The last chorus is the last minutes of the year: the clock strikes twelve, a 10..1
countdown, HAPPY NEW YEAR 2027 and fireworks across the whole house. Colours: the video's Top of the Pops neon
(amethyst, neon rose, indigo, ruby, sky) with New Year's champagne gold and a frost mint.
"""

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

AMY, ROSE, INDI, RUBY = (160, 0, 232), (255, 138, 216), (58, 0, 192), (232, 0, 122)
CHAMP, SKY, FROST = (245, 215, 110), (96, 184, 255), (138, 216, 186)
WHITE, GOLD_D, SILVER = (255, 255, 255), (190, 150, 50), (196, 200, 220)
YEAR = "2027"
STORY = "F:/ShowFolderAI/The-Cure-Pictures-Of-You.story.json"

# ------------------------------------------------------------------------------- timing (117 BPM, bars of ~2.05 s)
END = 245.85
PARTS = [("intro", (0.0, 22.8)), ("verse1", (22.8, 46.6)), ("inst1", (46.6, 56.5)), ("verse2", (56.5, 78.8)),
         ("verse3", (78.8, 101.4)), ("inst2", (101.4, 112.5)), ("verse4", (112.5, 134.4)), ("verse5", (134.4, 156.9)),
         ("bridge", (156.9, 179.3)), ("inst3", (179.3, 190.4)), ("verse6", (190.4, 212.0)), ("count", (212.0, 224.51)),
         ("newyear", (224.51, END))]
P = dict(PARTS)
LOUD = ("inst2", "bridge", "verse6", "count", "newyear")
MIDNIGHT = 224.51                     # the bar where the cymbals open up after the last word
COUNT = [214.44, 215.39, 216.34, 217.37, 218.41, 219.45, 220.5, 221.46, 222.42, 223.47]     # 10..1, two beats each
CH = "101.4-112.5;156.9-179.3;190.4-245.8"
COLS = {"intro": (INDI, SKY), "verse1": (SKY, AMY), "inst1": (FROST, INDI), "verse2": (ROSE, SKY), "verse3": (AMY, CHAMP),
        "inst2": (ROSE, SKY), "verse4": (CHAMP, AMY), "verse5": (FROST, ROSE), "bridge": (RUBY, CHAMP), "inst3": (SKY, AMY),
        "verse6": (CHAMP, ROSE), "count": (WHITE, CHAMP), "newyear": (CHAMP, WHITE)}
# when each month's photograph comes out (the twelfth, December, just before the bridge)
MONTH_AT = {"JAN": 22.8, "FEB": 34.3, "MAR": 46.6, "APR": 56.5, "MAY": 63.4, "JUN": 69.4, "JUL": 78.8, "AUG": 86.0,
            "SEP": 94.3, "OCT": 112.5, "NOV": 123.4, "DEC": 134.4}


def part_of(t):
    return next((nm for nm, (a, b) in PARTS if a <= t < b), "newyear")


def dim(c, k):
    return tuple(int(v * k) for v in c)


# ------------------------------------------------------------------------------- pixel art (ASCII maps)
PAL = {"W": WHITE, "C": CHAMP, "c": GOLD_D, "R": ROSE, "M": RUBY, "A": AMY, "I": INDI, "S": SKY, "F": FROST,
       "K": (120, 122, 146), "k": SILVER, "G": (50, 175, 80), "g": (30, 110, 50), "B": (150, 92, 52), "O": (255, 140, 30),
       "Y": (255, 228, 60), "r": (232, 36, 44), "p": (255, 190, 200), "b": (60, 110, 230), "n": (235, 200, 150),
       "h": (84, 46, 104), "H": (130, 84, 150), "t": (60, 40, 120)}
ART = {
    "snowman": """
.....KKKK.....
.....KKKK.....
....KKKKKK....
....WWWWWW....
...WWSWWSWW...
...WWWWOOOW...
....WWWWWW....
...MMMMMMMM...
..WWWWWWMWWW..
.WWWWWWWMWWWW.
.WWWWWSWWWWWW.
.WWWWWWWWWWWW.
.WWWWWSWWWWWW.
..WWWWWWWWWW..
...WWWWWWWW...
""",
    "girl": """
....KtttKtttK...
...cYKKKKKKKYc..
..cYYYYYYYYYYYc.
..YYYYYnnnnYYYY.
.cYYYnnnnnnnnYY.
YYcYnnnnnnnnnnY.
YYYYnbbnnnbbnnY.
YYcYnnnnnnnnnnY.
.YYYpnnnnnnnpnY.
..YYnnnnnnnnnn..
...Ynnnnnnnnn...
....nnprrrpn....
.....nnnnnn.....
......nnnn......
...IIInnnnIII...
..IIIIIIIIIIII..
.IIIIIIIIIIIIII.
""",
    "girl_s": """
..KttKttK..
.cYYYYYYYc.
.YYYnnnYYY.
YYYnnnnnnY.
YYnbnnnbnY.
YYpnnnnnpY.
.YnnnnnnnY.
..nnprpnn..
...nnnnn...
..IInnnII..
.IIIIIIIII.
""",
    "rainfig": """
....hhh....
...hHhhh...
..hhhhhhh..
..hhnnnhh..
..hnnnnnh..
..hnnnnnh..
...nnnnn...
....nnn....
...AAAAA...
..AAAAAAA..
..AAAIAAA..
.nAAAIAAAn.
.nAAAIAAAn.
..IIIIIII..
..AAIAIAA..
..AAIAIAA..
.AAAIAIAAA.
.AAAAAAAAA.
...tt.tt...
...tt.tt...
...tt.tt...
...tt.tt...
..ttt.ttt..
""",
    "heart": """
.MMM...MMM.
MMRMM.MMMMM
MRMMMMMMMMM
MMMMMMMMMMM
.MMMMMMMMM.
..MMMMMMM..
...MMMMM...
....MMM....
.....M.....
""",
    "shamrock": """
...GGG.GGG...
..GGGGGGGGG..
..GGGGgGGGG..
GGG.GGgGG.GGG
GGGGGgggGGGGG
GGGGGGgGGGGGG
.GGGG.g.GGGG.
......g......
.....g.......
....g........
""",
    "umbrella": """
......M......
...MMMRMMM...
.MMRRMMMRRMM.
MMMMMMMMMMMMM
M..M..M..M..M
......k......
.S....k...S..
......k......
...S..k.S....
......k......
....k.k......
.....k.......
""",
    "flower": """
....RRR....
..RRRRRRR..
.RRRYYYRRR.
.RRYYYYYRR.
.RRRYYYRRR.
..RRRRRRR..
....RRR....
.....G.....
..GG.G.....
...GGG.GG..
.....GGG...
.....G.....
""",
    "sun": """
......Y......
.Y....Y....Y.
..Y.......Y..
....YYYYY....
...YYCCCYY...
...YCCCCCY...
YY.YCCCCCY.YY
...YCCCCCY...
...YYCCCYY...
....YYYYY....
..Y.......Y..
.Y....Y....Y.
......Y......
""",
    "icecream": """
...RRRR...
..RRRRRR..
..RWRRRR..
.FFFFFFFF.
.FFWFFFFF.
.FFFFFFFF.
..CCCCCC..
..CcCcCC..
...CCcC...
...CcCC...
....CC....
....C.....
""",
    "sailboat": """
......k.......
......kW......
......kWW.....
......kWWW....
......kWWWW...
.....RkWWWWW..
....RRkWWWWWW.
...RRRkWWWWWW.
......k.......
.BBBBBBBBBBBB.
..BBBBBBBBBB..
SSS.SS.SSS.SSS
.SSSSSSSSSSSS.
""",
    "apple": """
.....g...
....g.G..
...gGGG..
.rrr.rrr.
rrWrrrrrr
rWrrrrrrr
rrrrrrrrr
rrrrrrrrr
.rrrrrrr.
..rr.rr..
""",
    "pumpkin": """
......g......
.....gg......
..OOOOOOOOO..
.OOYOOOOOOOO.
OOYOOOOOOOOOO
OOOYYOOOYYOOO
OOOOOOOOOOOOO
OOOOYYYYYOOOO
.OOOOYOYOOOO.
..OOOOOOOOO..
""",
    "leaf": """
......O......
...O..OO..O..
...OOOOOOOO..
.O..OOcOOO..O
.OOOOOcOOOOO.
..OOOOcOOOO..
OOOOOOcOOOOOO
.OOOOOcOOOOO.
...OOOcOOO...
....OOcOO....
......c......
......c......
""",
    "xtree": """
......Y......
.....YYY.....
......G......
.....GGG.....
....GGMGG....
...GGGGGGG...
....GGGGS....
...GGSGGGGG..
..GGGGGGGMGG.
...GGGGGGGG..
..GMGGGGGGGG.
.GGGGGGSGGGGG
......B......
......B......
""",
    "camera": """
...KKKK.........
.KKKKKKKKKKKKKK.
KkkkkkkkkkkkkWWK
KkKKkkKKKKkkkWWK
KkKKkKSSSSKkkkkK
KkkkKSSbbSSKkkkK
KkkkKSbWbbSKkkkK
KkkkKSbbbbSKkkkK
KkkkKSSbbSSKkkkK
KkkkkKSSSSKkkkkK
KkkkkkKKKKkkkkkK
.KKKKKKKKKKKKKK.
""",
    "bottle": """
...CC...
...CC...
...CC...
...gg...
..gggg..
.gggggg.
.gCCCCg.
.gCWCCg.
.gCCCCg.
.gggggg.
.gggggg.
.gggggg.
.gggggg.
.gggggg.
""",
    "glass": """
C.....C
CWC.CCC
CCCWCCC
CCCCCCC
.CCCCC.
..CCC..
...k...
...k...
...k...
..kkk..
""",
    "hat": """
.....Y.....
....YRY....
.....A.....
....AAR....
....ARR....
...AARAA...
...ARRAA...
..AAAARRA..
..ARRAAAA..
.CCCCCCCCC.
""",
    "flake": """
.....W.....
...S.W.S...
....SWS....
.S...W...S.
..S..W..S..
WWWWWWWWWWW
..S..W..S..
.S...W...S.
....SWS....
...S.W.S...
.....W.....
""",
    "flake2": """
.W...S...W.
..W..S..W..
...W.S.W...
....WSW....
.....W.....
SSSSWWWSSSS
.....W.....
....WSW....
...W.S.W...
..W..S..W..
.W...S...W.
""",
    "note": """
...SSSSS
...SSSSS
...S...S
...S...S
...S...S
.SSS.SSS
SSSS.SSS
.SS...S.
""",
}
MONTHS = [("JAN", "snowman", SKY), ("FEB", "heart", ROSE), ("MAR", "shamrock", FROST), ("APR", "umbrella", SKY),
          ("MAY", "flower", ROSE), ("JUN", "sun", CHAMP), ("JUL", "icecream", ROSE), ("AUG", "sailboat", SKY),
          ("SEP", "apple", FROST), ("OCT", "pumpkin", CHAMP), ("NOV", "leaf", CHAMP), ("DEC", "xtree", FROST)]


def art_im(name, f=1.0, flip=False):
    rows = ART[name].strip("\n").split("\n")
    w, h = max(map(len, rows)), len(rows)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in PAL:
                im.putpixel((x, y), tuple(PAL[ch]) + (255,))
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if f != 1.0:
        im = im.resize((max(1, round(w * f)), max(1, round(h * f))), Image.NEAREST)
    return im


def put(s, name, im):
    return s.drawn(name, im.width, im.height, lambda d, cv: cv.paste(im, (0, 0)))


def art(s, name, f=1.0, flip=False):
    im = art_im(name, f, flip)
    return put(s, f"poy_{name}_{im.width}x{im.height}{'f' if flip else ''}", im)


def fit(s, name, maxw, maxh=999, fmax=3.0, flip=False):
    im = art_im(name)
    f = max(1, int(min(fmax, maxw / im.width, maxh / im.height)))       # whole-pixel scales keep the art crisp
    return art(s, name, f, flip)


# ------------------------------------------------------------------------------- drawn props
def polaroid_im(month, w, h, label=True, tint=None, pic_name=None):
    """A polaroid: white frame (wider at the bottom, with the month written there), a coloured sky inside, the
    month's picture in the middle."""
    from matrix_scenes import text_image
    lab, name, sky = next(m for m in MONTHS if m[0] == month)
    sky = tint or sky
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    bot = 7 if label and h >= 24 else 2
    d.rectangle([0, 0, w - 1, h - 1], fill=(235, 235, 240, 255))
    iw, ih = w - 4, h - 2 - bot
    dark = tuple(int(v * 0.30) for v in sky)
    d.rectangle([2, 2, w - 3, 2 + ih - 1], fill=dark + (255,))
    if pic_name == "photo":                         # the user's photo: a 1-px frame, the photo fills the rest
        im.alpha_composite(photo_im(w - 2, h - 2), (1, 1))
        return im
    if pic_name == "girl" and (iw - 2 < 16 or ih - 2 < 17):
        pic_name = "girl_s"                         # small frames: the 11-px portrait keeps her eyes
    pic = art_im(pic_name or name)
    f = max(1, int(min((iw - 2) / pic.width, (ih - 2) / pic.height)))
    pic = pic.resize((pic.width * f, pic.height * f), Image.NEAREST) if f > 1 else pic
    if pic.width > iw - 1 or pic.height > ih - 1:
        pic.thumbnail((iw - 1, ih - 1), Image.NEAREST)
    im.alpha_composite(pic, (2 + (iw - pic.width) // 2, 2 + (ih - pic.height) // 2))
    if label and bot == 7:
        t = text_image(lab, (90, 80, 120), font=5)
        im.alpha_composite(t, ((w - t.width) // 2, h - bot + 1))
    return im


PHOTO = "F:/ShowFolderAI/SongWork/The-Cure-Pictures-Of-You/her_photo.png"   # the user's own picture (not in the repo)
PHOTO_CROP = (110, 0, 750, 880)                     # head and shoulders
HEAD = (120, 40, 720, 800)                          # her head (ellipse in the photo)


def photo_im(w, h):
    """The photo at LED size, as a duotone in the song's colours: shadows deep violet (black would be unlit LEDs),
    highlights soft pink-white."""
    from PIL import ImageOps, ImageFilter
    full = Image.open(PHOTO).convert("L")
    m = Image.new("L", full.size, 0)                # her head + shoulders stay, the pale wall goes dark
    ImageDraw.Draw(m).ellipse(HEAD, fill=255)
    ImageDraw.Draw(m).rectangle([0, 700, full.width, full.height], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(25))
    full = Image.composite(full, Image.new("L", full.size, 20), m)
    src = full.crop(PHOTO_CROP)
    cw, ch = src.size                               # crop to the frame's aspect around the face
    if cw / ch > w / h:
        nw = round(ch * w / h); src = src.crop(((cw - nw) // 2, 0, (cw - nw) // 2 + nw, ch))
    else:
        nh = round(cw * h / w); src = src.crop((0, 0, cw, nh))
    src = ImageOps.autocontrast(src, cutoff=2).resize((w, h), Image.LANCZOS).filter(ImageFilter.SHARPEN)
    lo, hi = (62, 14, 96), (255, 226, 246)
    out = Image.new("RGBA", (w, h))
    for y in range(h):
        for x in range(w):
            v = (src.getpixel((x, y)) / 255) ** 0.85
            out.putpixel((x, y), tuple(round(a + (b - a) * v) for a, b in zip(lo, hi)) + (255,))
    return out


def polaroid(s, month, w, h, label=True, tint=None, pic_name=None):
    """pic_name: another ART picture in the frame (the sung title shows 'girl', a generic blonde girl - user)."""
    return put(s, f"poy_pol_{month}_{w}x{h}{'' if label else 'n'}{pic_name or ''}",
               polaroid_im(month, w, h, label, tint, pic_name))


def clock_im(r, minutes, face=(250, 246, 230), rim=CHAMP, hand=(70, 40, 120)):
    """A round clock of radius r; `minutes` past 11:00 (60 = midnight)."""
    n = 2 * r + 1
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, n - 1, n - 1], fill=rim + (255,))
    d.ellipse([2, 2, n - 3, n - 3], fill=face + (255,))
    for k in range(12):
        a = math.radians(k * 30)
        x, y = r + (r - 3.5) * math.sin(a), r - (r - 3.5) * math.cos(a)
        d.point((round(x), round(y)), fill=(RUBY if k % 3 == 0 else (150, 140, 170)) + (255,))
    hour = 11 + minutes / 60
    for ang, ln, wd in ((hour * 30, 0.5, 2), (minutes * 6, 0.8, 1)):
        a = math.radians(ang)
        d.line([(r, r), (r + (r - 2) * ln * math.sin(a), r - (r - 2) * ln * math.cos(a))], fill=hand + (255,), width=wd)
    d.point((r, r), fill=RUBY + (255,))
    return im


def clock(s, r, minutes, **kw):
    m = round(minutes * 2) / 2
    return put(s, f"poy_clock_{r}_{m:g}", clock_im(r, m, **kw))


def discoball_im(r, phase=0):
    """A mirror ball: silver tiles with a few lit in the palette, the lit ones moving with `phase`."""
    n = 2 * r + 1
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    cols = (WHITE, ROSE, SKY, CHAMP, AMY)
    for y in range(n):
        for x in range(n):
            dx, dy = x - r, y - r
            if dx * dx + dy * dy <= r * r + r * 0.6:
                k = (x // 2 + y // 2 * 3 + phase) % 7
                base = (150, 154, 178) if (x // 2 + y // 2) % 2 else (205, 208, 228)
                im.putpixel((x, y), (cols[k % 5] if k < 2 else base) + (255,))
    return im


def discoball(s, r, phase=0):
    return put(s, f"poy_disco_{r}_{phase % 7}", discoball_im(r, phase))


def title(s, text, c1, c2, scale=1, font=6):
    key = s.word(text, c1, scale=scale, shade=c2, font=font)
    return key


def vtext(s, text, cols, shade, scale=1, gap=1):
    """Letters stacked vertically (for the round trees and the columns)."""
    from matrix_scenes import text_image
    ims = [text_image(ch, cols[k % len(cols)], shade, (scale, 0), 6, scale) for k, ch in enumerate(text)]
    w = max(i.width for i in ims)
    h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y = 0
    for i in ims:
        im.alpha_composite(i, ((w - i.width) // 2, y))
        y += i.height + gap
    return put(s, f"poy_v_{text}_{scale}_{'%02x%02x%02x' % tuple(cols[0])}", im)


def steps(c, a, b, div=1):
    """(start, end) per beat (div=1) / half beat (div=2) / bar (div=0.25) between a and b."""
    bs = c.beats_in(a, b)
    if div == 0.25:
        bs = c.bars_in(a, b)
    pts = [a] + [t for t in bs if t > a + 0.05]
    if div == 2:
        pts = sorted(set(pts + [(p + q) / 2 for p, q in zip(pts, pts[1:])]))
    return list(zip(pts, pts[1:] + [b]))


def times(s, prefix, t0=0.0, t1=1e9):
    return [st for w, st, _ in s.cues.words if w.startswith(prefix) and t0 <= st < t1]


# ------------------------------------------------------------------------------- raw effects
def fx(s, name, t0, t1, settings, colors, z=0, fade=(0, 0), buf=""):
    """A native effect on a story's row (settings: 'K=V,K=V' string)."""
    from matrix_scenes import Fx, palette, snap
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def fireworks(s, t0, t1, colors, n=40, ex=16, z=14, fade=(0, 0.8)):
    from chx_fx import FIREWORKS
    fx(s, "Fireworks", t0, t1, FIREWORKS.format(n=n, ex=ex), colors, z, fade)


def flash(s, t, color=WHITE, z=60, dur=0.35):
    """A camera flash: the whole matrix white, fading out fast."""
    s.wash(t, t + dur, color, z=z, fade_out=dur * 0.8)


def lights_im(w, k):
    """A string of fairy lights across the top (w wide, 4 tall), bulbs in the palette; k shifts which are bright."""
    im = Image.new("RGBA", (w, 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cols = (ROSE, CHAMP, SKY, AMY, FROST)
    for x in range(w):
        y = round(1 + 0.8 * math.sin(x / w * math.pi * 3))
        d.point((x, y), fill=(70, 90, 70, 255))
    for i, x in enumerate(range(2, w - 1, 5)):
        y = round(1 + 0.8 * math.sin(x / w * math.pi * 3))
        c = cols[i % 5] if (i + k) % 3 else dim(cols[i % 5], 0.35)
        d.rectangle([x, y + 1, x, y + 2], fill=c + (255,))
    return im


# ------------------------------------------------------------------------------- her poses (user 2026-12-20, 3:15)
POSES = ("wave", "peace", "kiss", "shades", "laugh", "cheers", "wink", "hearts")


BASE_POSE = ["..KttKttK.....",
             ".cYYYYYYYc....",
             ".YYYnnnYYY....",
             "YYYnnnnnnY....",
             "YYnbnnnbnY....",
             "YYpnnnnnpY....",
             ".YnnnnnnnY....",
             "..nnprpnn.....",
             "...nnnnn......",
             "....nnn.......",
             "..IIInnnIII...",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII..",
             ".IIIIIIIIIII.."]
# per pose: {(x, y): palette letter} drawn over BASE_POSE ('R' rose, 'C' champagne, 'W' white, 'M' ruby, 'S' sky)
POSE_EDITS = {
    "wave":   {(12, 10): "n", (12, 9): "n", (12, 8): "n", (12, 6): "n", (13, 6): "n", (12, 7): "n", (13, 7): "n",
               (11, 5): "n", (13, 4): "W"},
    "peace":  {(12, 10): "n", (12, 9): "n", (12, 8): "n", (11, 7): "n", (13, 7): "n", (11, 6): "n", (13, 6): "n"},
    "kiss":   {(7, 7): "n", (8, 7): "n", (8, 8): "n", (9, 9): "n", (10, 10): "n", (11, 3): "R", (13, 3): "R",
               (11, 4): "R", (12, 4): "R", (13, 4): "R", (12, 5): "R"},
    "shades": {(2, 4): "t", (3, 4): "t", (4, 4): "t", (5, 4): "K", (6, 4): "t", (7, 4): "t", (8, 4): "t",
               (2, 0): "Y", (3, 0): "Y", (4, 0): "Y", (5, 0): "Y", (6, 0): "Y", (7, 0): "Y", (8, 0): "Y"},
    "laugh":  {(3, 4): "c", (7, 4): "c", (4, 7): "r", (5, 7): "r", (6, 7): "r", (5, 8): "M"},
    "cheers": {(12, 10): "n", (12, 9): "n", (12, 8): "n", (13, 8): "n", (12, 7): "W", (12, 6): "C", (13, 6): "C",
               (12, 5): "C", (13, 5): "C", (13, 3): "W", (12, 2): "W"},
    "wink":   {(7, 4): "c", (6, 4): "n", (8, 4): "n", (11, 3): "W", (12, 2): "C", (12, 4): "C", (13, 3): "C",
               (11, 3): "C"},
    "hearts": {(4, 13): "n", (5, 12): "n", (6, 13): "n", (7, 12): "n", (8, 13): "n", (4, 14): "n", (8, 14): "n",
               (5, 15): "n", (7, 15): "n", (6, 16): "n", (5, 13): "R", (7, 13): "R", (5, 14): "R", (6, 14): "R",
               (7, 14): "R", (6, 15): "R"},
}


def pose_im(pose, w=14, h=20):
    """The drawn blonde girl (after the user's photo: swept-back hair, bun, sunglasses on her head) from the waist up,
    in one of POSES - pixel art at LED size for a polaroid on the tree."""
    rows = [list(r) for r in BASE_POSE]
    for (x, y), ch in POSE_EDITS[pose].items():
        rows[y][x] = ch
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ox = (w - 14) // 2
    for y, row in enumerate(rows[:h]):
        for x, ch in enumerate(row):
            if ch in PAL:
                im.putpixel((ox + x, y), tuple(PAL[ch]) + (255,))
    return im


def pose_polaroid(s, pose, w=16, h=22, tint=SKY):
    """A pose in a thin white frame on a dark sky."""
    im = Image.new("RGBA", (w, h), (235, 235, 240, 255))
    ImageDraw.Draw(im).rectangle([1, 1, w - 2, h - 2], fill=tuple(int(v * 0.25) for v in tint) + (255,))
    im.alpha_composite(pose_im(pose, w - 2, h - 2), (1, 1))
    return put(s, f"poy_pose_{pose}_{w}x{h}", im)


# ------------------------------------------------------------------------------- the guitarist (user 2026-12-21, 1:48)
GW, GH = 50, 42


def guitarist_im(arm=0, sway=0, chord=0, tap=False, lit=False):
    """A mellow player in the band's style: big messy plum hair, long violet coat, eyes down on a sunburst guitar.
    arm 0-2 = the strumming hand above / on / below the strings; sway -1..1 = the head; chord 0-1 = the fretting hand;
    tap = the front foot lifted; lit = the strings ring."""
    hair, shine, skin, skin2 = (112, 58, 150), (176, 112, 214), (246, 200, 168), (214, 156, 130)
    coat, coat2, shirt, trs, boot = (96, 70, 226), (66, 44, 170), ROSE, (92, 104, 170), SILVER
    burst, amber, wood = (206, 74, 30), (255, 184, 64), (176, 104, 54)
    im = Image.new("RGBA", (GW, GH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = lambda c: tuple(c) + (255,)                                                             # noqa: E731
    # legs and boots, the front foot taps
    d.line([(21, 30), (20, 38)], fill=f(trs), width=4)
    d.line([(27, 30), (30, 37 if tap else 38)], fill=f(trs), width=4)
    d.rectangle([16, 39, 22, 41], fill=f(boot))
    d.polygon([(28, 39), (35, 36), (36, 38), (30, 41)] if tap else [(28, 39), (35, 39), (35, 41), (28, 41)], fill=f(boot))
    # coat, open over the shirt
    d.polygon([(19, 17), (29, 17), (32, 34), (28, 34), (25, 28), (21, 34), (15, 34)], fill=f(coat))
    d.polygon([(22, 17), (27, 17), (26, 26), (22, 26)], fill=f(shirt))
    d.line([(21, 17), (21, 26)], fill=f(coat2))
    d.line([(28, 17), (28, 28)], fill=f(coat2))
    # head: neck, hair mass with spikes, face, fringe
    hx = 25 + sway
    d.rectangle([23, 14, 26, 17], fill=f(skin2))
    d.ellipse([hx - 9, 1, hx + 8, 15], fill=f(hair))
    for x, y in ((-9, 4), (-10, 9), (-9, 13), (-7, 16), (-6, 1), (-2, 0), (3, 0), (7, 2), (9, 6), (9, 11), (7, 14), (-8, 15)):
        d.rectangle([hx + x, y, hx + x + 1, y + 1], fill=f(hair))
    d.rectangle([hx - 4, 6, hx + 4, 14], fill=f(skin))
    d.rectangle([hx - 3, 15, hx + 3, 15], fill=f(skin2))
    for x, y, h in ((-4, 6, 2), (-3, 6, 1), (-2, 6, 3), (0, 6, 1), (1, 6, 2), (3, 6, 1), (4, 6, 3)):
        d.line([(hx + x, y), (hx + x, y + h)], fill=f(hair))
    for p in (((-6, 4), (-3, 2)), ((0, 2), (4, 3)), ((-7, 8), (-6, 11)), ((6, 6), (7, 9))):
        d.line([(hx + a, b) for a, b in p], fill=f(shine))
    d.line([(hx - 3, 10), (hx - 2, 10)], fill=f((96, 60, 120)))                                 # eyes down on the strings
    d.line([(hx + 2, 10), (hx + 3, 10)], fill=f((96, 60, 120)))
    d.point((hx, 11), fill=f(skin2))
    d.line([(hx - 1, 13), (hx + 1, 13)], fill=f((220, 60, 90)))
    # the guitar: strap, neck to the upper right, sunburst body
    d.line([(20, 18), (28, 25)], fill=f(CHAMP))
    d.line([(22, 27), (44, 17)], fill=f(wood), width=3)
    d.polygon([(43, 14), (48, 12), (49, 16), (45, 19)], fill=f(burst))
    for x, y in ((44, 13), (47, 11), (46, 19), (49, 17)):
        d.point((x, y), fill=f(WHITE))
    d.ellipse([7, 22, 20, 35], fill=f(burst))
    d.ellipse([15, 21, 26, 32], fill=f(burst))
    d.ellipse([10, 25, 18, 32], fill=f(amber))
    d.ellipse([16, 24, 23, 29], fill=f(amber))
    d.line([(12, 26), (12, 32)], fill=f((120, 60, 40)))                                         # bridge
    d.line([(13, 31), (44, 17)], fill=f(WHITE if lit else (238, 214, 170)))                     # strings
    # fretting arm to the neck
    fx_, fy_ = ((36, 21), (32, 23))[chord]
    d.line([(30, 19), (33, 28), (fx_, fy_ + 2)], fill=f(coat), width=3)
    d.rectangle([fx_ - 1, fy_ - 2, fx_ + 1, fy_ + 1], fill=f(skin))
    # strumming arm: the elbow stays out, the hand swings over the strings
    ex, ey = 11, 23 - (1 if arm == 0 else 0)
    px, py_ = ((19, 24), (18, 28), (17, 32))[arm]
    d.line([(19, 19), (ex, ey)], fill=f(coat), width=4)
    d.line([(ex, ey), (px - 2, py_)], fill=f(coat2), width=3)
    d.rectangle([px - 1, py_ - 1, px + 1, py_ + 1], fill=f(skin))
    return im


def guitarist(s, *a):
    return put(s, "poy_guitarist_" + "".join(str(int(v)) for v in a), guitarist_im(*a))


# ------------------------------------------------------------------------------- pictures breaking (user 2026-12-21)
def _shards(w, h, n, rnd):
    """n random seed points -> which shard every pixel of a w x h picture belongs to."""
    pts = [(rnd.uniform(0, w), rnd.uniform(0, h)) for _ in range(n)]
    return pts, [[min(range(n), key=lambda i: (x - pts[i][0]) ** 2 + (y - pts[i][1]) ** 2) for x in range(w)] for y in range(h)]


def shatter(s, name, pics, t_crack, t_break, t_end, z=20, shards=9):
    """Pictures crack, then break apart like glass. pics = [(image key, centre x, y)]. From t_crack the cracks spread over
    them in three steps; at t_break the shards fly out, turn and fall off the bottom before t_end (50 ms frames)."""
    import random
    rnd = random.Random(name)
    W, H = s.W, s.H
    parts, full, cracks = [], Image.new("RGBA", (W, H), (0, 0, 0, 0)), []
    for key, cx, cy in pics:
        im = s.images[key].convert("RGBA")
        w, h = im.size
        x0, y0 = round(cx - w / 2), round(cy - h / 2)
        full.alpha_composite(im, (max(0, x0), max(0, y0)), (max(0, -x0), max(0, -y0)))
        pts, own = _shards(w, h, shards, rnd)
        for y in range(h):
            for x in range(w):
                if (x + 1 < w and own[y][x] != own[y][x + 1]) or (y + 1 < h and own[y][x] != own[y + 1][x]):
                    light = sum(im.getpixel((x, y))[:3]) > 420
                    cracks.append((math.hypot(x - w * 0.55, y - h * 0.4) / math.hypot(w, h), x0 + x, y0 + y,
                                   (70, 30, 130, 255) if light else (255, 255, 255, 255)))
        for i, (sx, sy) in enumerate(pts):
            piece = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            for y in range(h):
                for x in range(w):
                    if own[y][x] == i:
                        piece.putpixel((x, y), im.getpixel((x, y)))
            box = piece.getbbox()
            if box:
                parts.append((piece.crop(box), x0 + (box[0] + box[2]) / 2, y0 + (box[1] + box[3]) / 2,
                              (sx - w / 2) / w * 34 + rnd.uniform(-5, 5), (sy - h / 2) / h * 22 - rnd.uniform(4, 14),
                              rnd.uniform(-200, 200)))
    step = (t_break - t_crack) / 3
    for k in range(3):
        im = full.copy()
        for r, x, y, c in cracks:
            if r <= (0.22, 0.42, 9)[k] and 0 <= x < W and 0 <= y < H:
                im.putpixel((x, y), c)
        s.pic(put(s, f"poy_{name}_crack{k}", im), t_crack + k * step, t_crack + (k + 1) * step, W / 2, H / 2, z=z)
    n = int((t_end - t_break) / 0.05)
    for k in range(n):
        t = (k + 1) * 0.05
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for p, x, y, vx, vy, spin in parts:
            q = p.rotate(spin * t, expand=True, resample=Image.NEAREST)
            px, py = round(x + vx * t - q.width / 2), round(y + vy * t + 30 * t * t - q.height / 2)
            if px < W and py < H and px + q.width > 0 and py + q.height > 0:
                layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                layer.paste(q, (px, py))
                im.alpha_composite(layer)
        if im.getbbox() is None:
            break
        s.pic(put(s, f"poy_{name}_fly{k}", im), t_break + k * 0.05, t_break + (k + 1) * 0.05, W / 2, H / 2, z=z)


def guitarist_tall_im(arm=0, sway=0, chord=0, tap=False, lit=False, fy=1.0):
    """The guitarist on the round trees (18x34), drawn after the pose of the user's reference (2026-12-21): head bowed, long
    dark hair, sleeveless denim vest, wide stance, a red guitar slung low with the neck about 30 degrees up (the first
    drawing's guitar was "too vertical"). arm 0-2 = strumming hand, sway = the head, chord = fretting hand, tap = foot."""
    hair, shine, skin, skin2 = (112, 62, 44), (176, 108, 74), (246, 196, 160), (206, 146, 116)
    vest, vest2, tee, trs = (112, 170, 240), (62, 108, 196), (70, 40, 120), (66, 60, 150)
    red, red2, neck = (240, 24, 40), (150, 10, 40), (226, 190, 150)
    im = Image.new("RGBA", (18, 34), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = lambda c: tuple(c) + (255,)                                                             # noqa: E731
    d.line([(7, 23), (4, 31)], fill=f(trs), width=3)                                            # a wide stance
    d.line([(11, 23), (14, 30 if tap else 31)], fill=f(trs), width=3)
    d.rectangle([2, 32, 5, 33], fill=f(SILVER))
    d.rectangle([13, 31 if tap else 32, 16, 32 if tap else 33], fill=f(SILVER))
    d.polygon([(5, 13), (12, 13), (13, 16), (12, 23), (6, 23), (4, 16)], fill=f(vest))          # the vest over a dark shirt
    d.polygon([(7, 13), (10, 13), (9, 17), (8, 17)], fill=f(tee))
    d.line([(9, 17), (9, 22)], fill=f(vest2))
    d.point([(6, 17), (7, 17), (11, 17), (12, 17)], fill=f(vest2))
    hx = 8 + sway                                                                               # the head, bowed
    d.ellipse([hx - 5, 0, hx + 5, 9], fill=f(hair))
    d.rectangle([hx - 5, 5, hx - 3, 13], fill=f(hair))
    d.rectangle([hx + 3, 5, hx + 5, 14], fill=f(hair))
    d.point([(hx - 6, 7), (hx - 6, 10), (hx + 6, 8), (hx + 6, 12), (hx - 4, 14), (hx + 4, 15), (hx - 3, 0), (hx + 3, 0)], fill=f(hair))
    for p in (((-2, 1), (1, 1)), ((-4, 5), (-4, 8)), ((4, 6), (4, 11)), ((2, 2), (3, 3))):
        d.line([(hx + a, b) for a, b in p], fill=f(shine))
    d.rectangle([hx - 2, 4, hx + 2, 11], fill=f(skin))
    d.line([(hx - 1, 12), (hx + 1, 12)], fill=f(skin2))
    d.line([(hx - 2, 7), (hx - 1, 7)], fill=f((96, 50, 70)))                                    # eyes down on the strings
    d.line([(hx + 1, 7), (hx + 2, 7)], fill=f((96, 50, 70)))
    d.point((hx, 8), fill=f(skin2))
    d.line([(hx - 1, 10), (hx + 1, 10)], fill=f((206, 80, 90)))
    ny = lambda x: round(25 - (x - 7) * 0.62)                                                   # noqa: E731  the neck's line
    d.line([(13, 14), (15, 18), (14, 21)], fill=f(skin2), width=2)                              # bare arm to the neck
    d.ellipse([0, 22, 7, 31], fill=f(red))                                                      # the body, low on the hip
    d.rectangle([5, 22, 8, 25], fill=f(red))
    d.line([(3, 30), (6, 29)], fill=f(red2))
    d.line([(6, 28), (8, 27)], fill=f(red2))
    d.rectangle([4, 25, 5, 27], fill=f(SILVER))
    for x in range(7, 16):
        d.line([(x, ny(x)), (x, ny(x) + 1)], fill=f(neck))
    d.polygon([(15, 18), (17, 16), (17, 19), (15, 21)], fill=f(red))
    d.point([(15, 17), (16, 16)], fill=f(WHITE))
    if lit:
        for x in range(2, 16):                                                                  # the strings ring
            d.point((x, ny(x)), fill=f(WHITE))
    hx2 = (13, 11)[chord]
    d.rectangle([hx2, ny(hx2) - 1, hx2 + 1, ny(hx2) + 1], fill=f(skin))
    py_ = (24, 26, 28)[arm]
    d.line([(4, 14), (2, 19), (2, py_ - 2)], fill=f(skin2), width=2)                            # bare strumming arm
    d.rectangle([1, py_ - 1, 3, py_], fill=f(skin))
    return im if fy == 1.0 else im.resize((18, round(34 * fy)), Image.NEAREST)


def guitarist_tall(s, *a, fy=1.0, lum=8):
    """lum 1-8 = how bright, in eighths: his slow fade in and out over many short pictures."""
    im = guitarist_tall_im(*a, fy=fy)
    if lum < 8:
        r, g, b, al = im.split()
        im = Image.merge("RGBA", [ch.point(lambda v: v * lum // 8) for ch in (r, g, b)] + [al])
    name = f"poy_guittall{im.height}_" + "".join(str(int(v)) for v in a) + (f"_l{lum}" if lum < 8 else "")
    return put(s, name, im)