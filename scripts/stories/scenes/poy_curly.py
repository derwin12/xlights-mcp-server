"""A drawn caricature for 'Pictures of You': curly chin-length brown hair with sunlit strands, dark glasses, a sideways
look and a smirk, the sea behind. Pixel art at LED size, drawn by hand (no photo is used or stored).

    python stories/scenes/poy_curly.py SHEET.png      # big portrait, small portrait and the tree poses, enlarged
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from poy_common import PAL, POSES  # noqa: E402

HAIR, DEEP, SUN = (150, 88, 48), (104, 58, 40), (226, 160, 84)
SKIN, SHADE, BLUSH = (250, 204, 172), (226, 164, 134), (250, 160, 150)
GLASS, LIP, EYE, TOP = (62, 44, 110), (214, 70, 96), (96, 56, 30), (120, 60, 200)
SEA, SEA2, SKY = (20, 74, 96), (50, 124, 140), (70, 110, 150)
f = lambda c: tuple(c) + (255,)                                                                 # noqa: E731


def sea(w, h, top=0.18):
    im = Image.new("RGBA", (w, h), f(SEA))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, int(h * top)], fill=f(SKY))
    for y in range(int(h * top) + 2, h, 3):
        for x in range((y * 5) % 7 - 3, w, 9):
            d.line([(x, y), (x + 3, y)], fill=f(SEA2))
    return im


def portrait(w=26, h=34, look=1):
    """Head and shoulders, 26x34. look: 1 = eyes to the viewer's right, 0 = straight ahead."""
    im = sea(w, h)
    d = ImageDraw.Draw(im)
    P = lambda c, *pts: [d.point(p, fill=f(c)) for p in pts]                                    # noqa: E731
    # the bob: a round mass with curls sticking out, fuller on the left
    d.ellipse([3, 2, 22, 21], fill=f(HAIR))
    for x, y, r in ((3, 7, 2), (1, 11, 2), (2, 15, 2), (1, 19, 2), (4, 22, 2), (7, 3, 2), (12, 1, 2), (17, 2, 2),
                    (21, 6, 2), (23, 10, 2), (23, 14, 2), (22, 18, 2), (21, 21, 2)):
        d.ellipse([x - r + 1, y - r + 1, x + r, y + r], fill=f(HAIR))
    # neck, shoulders
    d.rectangle([10, 23, 16, 28], fill=f(SHADE))
    d.polygon([(2, 33), (5, 29), (10, 27), (16, 27), (21, 29), (24, 33)], fill=f(TOP))
    d.polygon([(9, 27), (17, 27), (13, 31)], fill=f(SKIN))
    # face
    d.ellipse([6, 6, 20, 25], fill=f(SKIN))
    d.rectangle([10, 25, 16, 26], fill=f(SHADE))
    # hair falling over the forehead, parted; shadow curls and sunlit strands
    d.polygon([(6, 12), (6, 6), (12, 4), (15, 5), (11, 7), (8, 10)], fill=f(HAIR))
    d.polygon([(15, 5), (20, 7), (21, 13), (19, 10), (17, 7)], fill=f(HAIR))
    for pts in (((5, 9), (4, 12), (5, 15)), ((3, 17), (4, 20)), ((21, 11), (22, 15)), ((9, 3), (6, 5)), ((21, 18), (20, 20)),
                ((5, 18), (6, 21))):
        d.line(pts, fill=f(DEEP))
    for pts in (((11, 2), (14, 3)), ((8, 5), (6, 8)), ((2, 10), (2, 12)), ((2, 18), (2, 20)), ((18, 3), (20, 5)), ((23, 9), (24, 11)),
                ((12, 5), (10, 6)), ((4, 14), (3, 15)), ((22, 19), (23, 20))):
        d.line(pts, fill=f(SUN))
    # one eyebrow up
    d.line([(8, 11), (11, 10)], fill=f(DEEP))
    d.line([(15, 10), (18, 10)], fill=f(DEEP))
    # glasses with the eyes looking sideways
    for x in (7, 14):
        d.rectangle([x, 12, x + 5, 16], outline=f(GLASS), fill=f((255, 255, 255)))
        d.rectangle([x + 2 + look, 13, x + 3 + look, 15], fill=f(EYE))
        P((255, 255, 255), (x + 2 + look, 13))
    P(GLASS, (13, 13), (6, 13), (20, 13))
    # nose, cheeks, the smirk (up at the right)
    d.line([(14, 17), (14, 19)], fill=f(SHADE))
    P(SHADE, (13, 19))
    P(BLUSH, (8, 19), (9, 19), (18, 19), (17, 19))
    d.line([(10, 22), (14, 22)], fill=f(LIP))
    P(LIP, (15, 22), (16, 21), (17, 20))
    P(SHADE, (12, 23), (13, 23))
    return im


# the tree poses, 14x20: the same letters as poy_common.POSE_EDITS, plus h hair, H shadow, g sunlit, G glasses
SPAL = dict(PAL, h=HAIR, H=DEEP, g=SUN, G=GLASS, n=SKIN, e=EYE, v=TOP, l=LIP, d=SHADE)
BASE = ["..hghhhh......",
        ".hhhhghhhh....",
        "hhghhhhhhhh...",
        "hghnnnnnhgh...",
        "hhnnnnnnnhh...",
        "hhHHnnnHHhh...",
        "hGWWenWWeGh...",
        "hgnGGnnGGhh...",
        "hhnnndnnnhh...",
        "ghnnnnnlnhg...",
        ".hhnlllnnh....",
        "..h.nnnn......",
        "..vvvnnvvv....",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv...",
        ".vvvvvvvvvv..."]
EDITS = {
    "wave": {(11, 14): "v", (11, 13): "v", (11, 12): "n", (12, 12): "n", (12, 11): "n", (12, 10): "n", (12, 9): "n", (11, 8): "n", (12, 8): "n", (13, 8): "n", (11, 7): "n",
             (13, 7): "n"},
    "peace": {(11, 14): "v", (11, 13): "v", (11, 12): "n", (12, 12): "n", (12, 11): "n", (12, 10): "n", (12, 9): "n", (11, 8): "n", (13, 8): "n", (11, 7): "n", (13, 7): "n"},
    "kiss": {(7, 9): "n", (4, 10): "n", (6, 10): "n", (11, 2): "R", (13, 2): "R", (11, 3): "R", (12, 3): "R", (13, 3): "R",
             (12, 4): "R"},
    "shades": {**{(x, 6): "t" for x in (2, 3, 4, 6, 7, 8)}, (5, 6): "t", (2, 6): "S", (6, 6): "S"},
    "laugh": {(2, 6): "n", (3, 6): "H", (4, 6): "n", (6, 6): "n", (7, 6): "H", (8, 6): "n", (7, 9): "n", (4, 9): "W", (5, 9): "W", (6, 9): "W"},
    "cheers": {(11, 14): "v", (11, 13): "v", (11, 12): "n", (12, 12): "n", (12, 11): "n", (12, 10): "n", (12, 9): "W", (11, 8): "C", (12, 8): "C", (13, 8): "C", (11, 7): "C",
               (12, 7): "W", (13, 7): "C", (12, 5): "W", (13, 4): "W"},
    "wink": {(6, 6): "n", (7, 6): "H", (8, 6): "H", (12, 2): "W", (11, 3): "C", (12, 3): "C", (13, 3): "C", (12, 4): "C"},
    "hearts": {(3, 14): "R", (4, 14): "R", (6, 14): "R", (7, 14): "R", (3, 15): "R", (4, 15): "R", (5, 15): "R", (6, 15): "R",
               (7, 15): "R", (4, 16): "R", (5, 16): "R", (6, 16): "R", (5, 17): "R", (2, 16): "n", (8, 16): "n", (3, 17): "n",
               (7, 17): "n"},
}


def pose(name, w=14, h=20):
    rows = [list(r) for r in BASE]
    for (x, y), ch in EDITS[name].items():
        rows[y][x] = ch
    im = sea(w, h)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in SPAL:
                im.putpixel((x + (w - 14) // 2, y), f(SPAL[ch]))
    return im


def framed(im, bottom=2):
    out = Image.new("RGBA", (im.width + 4, im.height + 2 + bottom), (235, 235, 240, 255))
    out.paste(im, (2, 2))
    return out


def sheet(out):
    from poy_common import polaroid_im
    k, j = 14, 11
    big = [polaroid_im("JUN", 30, 38, label=False, tint=(160, 0, 232), pic_name="girl"), framed(portrait())]
    im = Image.new("RGBA", (1180, 1160), (18, 18, 24, 255))
    d = ImageDraw.Draw(im)
    for i, (b, t) in enumerate(zip(big, ("now", "caricature, garage door"))):
        d.text((60 + i * 540, 14), t, fill="white")
        im.paste(b.resize((b.width * k, b.height * k), 0), (60 + i * 540, 34))
    for i, p in enumerate(POSES):
        b = framed(pose(p), 2).resize((18 * 7, 24 * 7), 0)
        x, y = 60 + (i % 8) * 138, 640
        d.text((x, y - 16), p, fill="white")
        im.paste(b, (x, y))
        im.paste(framed(pose(p)), (x + 50, y + 185))
    _ = j
    im.crop((0, 0, 1180, 860)).save(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
