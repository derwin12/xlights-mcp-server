"""A second drawn caricature for 'Pictures of You': hair swept back into a low bun, sunglasses pushed up on the head, big
eyes and a soft closed smile. Hand-drawn pixel art at LED size (no photo is used). hair = 'brown' (picked) or 'honey'.

    python stories/scenes/poy_bun.py SHEET.png

User 2026-12-21: 'lets go with 1 bun brown' - she replaces the blonde girl on the trees and the garage door.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import poy_common as C  # noqa: E402

HAIRS = {"honey": ((214, 160, 76), (150, 100, 46), (255, 218, 130)), "brown": ((140, 82, 50), (92, 52, 40), (206, 140, 84))}
SKIN, SHADE, BLUSH = (252, 210, 182), (228, 168, 142), (252, 164, 160)
LIP, EYE, TOP, WALL, WALL2 = (214, 80, 104), (70, 90, 130), (30, 150, 150), (74, 24, 84), (104, 40, 112)
f = lambda c: tuple(c) + (255,)                                                                 # noqa: E731


def wall(w, h):
    im = Image.new("RGBA", (w, h), f(WALL))
    d = ImageDraw.Draw(im)
    for x in range(1, w, 6):
        d.line([(x, 0), (x, h)], fill=f(WALL2))
    return im


def portrait(hair="honey", w=26, h=34):
    H, D, S = HAIRS[hair]
    im = wall(w, h)
    d = ImageDraw.Draw(im)
    P = lambda c, *pts: [d.point(p, fill=f(c)) for p in pts]                                    # noqa: E731
    d.ellipse([0, 17, 7, 24], fill=f(H))                                                        # the low bun
    d.arc([1, 18, 6, 23], 20, 250, fill=f(D))
    P(S, (2, 19), (3, 18))
    d.rectangle([10, 23, 16, 29], fill=f(SHADE))                                                # neck, top
    d.polygon([(2, 33), (5, 30), (9, 28), (17, 28), (21, 30), (24, 33)], fill=f(SKIN))
    d.polygon([(5, 33), (8, 28), (10, 31), (16, 31), (18, 28), (21, 33)], fill=f(TOP))
    d.ellipse([4, 4, 21, 22], fill=f(H))                                                        # hair, close to the head
    d.ellipse([6, 7, 20, 26], fill=f(SKIN))
    d.rectangle([4, 14, 5, 18], fill=f(SKIN))                                                   # her ear, hair tucked behind
    P(SHADE, (5, 16), (5, 17))
    d.polygon([(5, 13), (6, 8), (14, 5), (12, 8), (8, 10)], fill=f(H))                          # swept from a side parting
    d.polygon([(14, 5), (19, 8), (21, 14), (18, 9)], fill=f(H))
    d.line([(7, 9), (12, 6)], fill=f(S))
    d.line([(6, 11), (8, 9)], fill=f(D))
    d.line([(16, 6), (19, 9)], fill=f(S))
    d.line([(14, 4), (14, 6)], fill=f(D))
    for x in (6, 14):                                                                           # sunglasses on her head
        d.rectangle([x, 1, x + 6, 4], fill=f((60, 44, 130)), outline=f(C.SILVER))
        d.line([(x + 2, 2), (x + 3, 2)], fill=f(C.SKY))
    P(C.SILVER, (13, 2), (5, 4), (21, 4), (5, 5), (21, 5))
    d.line([(8, 12), (11, 11)], fill=f(D))                                                      # brows, big eyes
    d.line([(15, 11), (18, 12)], fill=f(D))
    for x in (8, 15):
        d.rectangle([x, 14, x + 3, 16], fill=f((255, 255, 255)))
        d.line([(x, 13), (x + 3, 13)], fill=f((92, 56, 84)))
        d.rectangle([x + 1, 14, x + 2, 16], fill=f(EYE))
        P((255, 255, 255), (x + 1, 14))
    d.line([(13, 17), (13, 19)], fill=f(SHADE))
    P(SHADE, (12, 19))
    P(BLUSH, (8, 19), (9, 19), (17, 19), (18, 19))
    d.line([(11, 23), (15, 23)], fill=f(LIP))                                                   # a soft closed smile
    P(LIP, (10, 22), (16, 22))
    P(SHADE, (13, 24))
    return im


# the tree poses, 14x20: h/H/g hair, shadow, sunlit; k/t/S the sunglasses; W/e eyes; l lips; v top; d shade; n skin
BASE = ["..kSttkSttk...",
        "..khhgHghhk...",
        "..hhgnnnghh...",
        "..hhnnnnnhh...",
        "..hHHnnnHHh...",
        "..nWennnWen...",
        "..nWennnWen...",
        "hhnnnndnnnn...",
        "hHhpnnnnnp....",
        "hhhnlnnnln....",
        ".h..nlllnn....",
        ".....ddd......",
        "...nvnnnvn....",
        "..nnvvvvvnn...",
        "..nnvvvvvnn...",
        "..nnvvvvvnn...",
        "..nnvvvvvnn...",
        "..nnvvvvvnn...",
        "..nnvvvvvnn...",
        "..nnvvvvvnn..."]
_ARM = {(11, 14): "n", (11, 13): "n", (12, 13): "n", (12, 12): "n", (12, 11): "n", (12, 10): "n"}
_NOLIPS = {(4, 9): "n", (8, 9): "n", (4, 10): "n", (5, 10): "n", (7, 10): "n"}
EDITS = {
    "smile": {},
    "wave": {**_ARM, (12, 9): "n", (11, 8): "n", (12, 8): "n", (13, 8): "n", (11, 7): "n", (13, 7): "n"},
    "peace": {**_ARM, (12, 9): "n", (11, 8): "n", (13, 8): "n", (11, 7): "n", (13, 7): "n"},
    "kiss": {**_NOLIPS, (6, 9): "l", (11, 3): "R", (13, 3): "R", (11, 4): "R", (12, 4): "R", (13, 4): "R", (12, 5): "R"},
    "shades": {**{(x, 0): "." for x in (2, 10)}, **{(x, 0): "h" for x in range(3, 10)}, (4, 0): "g", (2, 1): "h", (10, 1): "h",
               **{(x, y): "t" for x in (3, 4, 5, 7, 8, 9) for y in (5, 6)}, (6, 5): "k", (2, 5): "k", (10, 5): "k",
               (3, 5): "S", (7, 5): "S"},
    "laugh": {(3, 5): "n", (4, 5): "n", (8, 5): "n", (9, 5): "n", (3, 6): "H", (4, 6): "H", (8, 6): "H", (9, 6): "H",
              (4, 9): "l", (5, 9): "W", (6, 9): "W", (7, 9): "W", (8, 9): "l"},
    "cheers": {**_ARM, (12, 9): "k", (11, 8): "C", (12, 8): "C", (13, 8): "C", (11, 7): "C", (12, 7): "W", (13, 7): "C",
               (12, 5): "W", (13, 4): "W"},
    "wink": {(8, 5): "n", (9, 5): "n", (8, 6): "H", (9, 6): "H", (12, 2): "W", (11, 3): "C", (12, 3): "C", (13, 3): "C",
             (12, 4): "C"},
    "hearts": {**{(x, 14): "R" for x in (4, 5, 7, 8)}, **{(x, 15): "R" for x in range(4, 9)}, (5, 16): "R", (6, 16): "R",
               (7, 16): "R", (6, 17): "R", (4, 16): "n", (8, 16): "n"},
}


def pose(name, hair="brown", tint=None, clear=False):
    H, D, S = HAIRS[hair]
    pal = dict(C.PAL, h=H, H=D, g=S, n=SKIN, d=SHADE, p=BLUSH, e=EYE, l=LIP, v=TOP, t=(60, 44, 130), k=C.SILVER)
    rows = [list(r) for r in BASE]
    for (x, y), ch in EDITS[name].items():
        rows[y][x] = ch
    im = Image.new("RGBA", (14, 20), (0, 0, 0, 0)) if clear else wall(14, 20) if tint is None else Image.new("RGBA", (14, 20), f(C.dim(tint, 0.3)))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in pal:
                im.putpixel((x, y), f(pal[ch]))
    return im


def pose_card(s, name, tint=None):
    """A pose in a thin white frame, 16x22, for the trees."""
    return C.put(s, f"poy_bun_{name}{'' if tint is None else '%02x%02x%02x' % tuple(tint)}", frame(pose(name, "brown", tint), 1))


def figure(s, name, hat=False):
    """Her pose without a background, 14x23 (three rows of room for a party hat), for the mini matrices."""
    im = Image.new("RGBA", (14, 23), (0, 0, 0, 0))
    im.alpha_composite(pose(name, clear=True), (0, 3))
    if hat:
        d = ImageDraw.Draw(im)
        d.polygon([(3, 3), (9, 3), (6, 0)], fill=f(C.AMY))
        d.line([(4, 2), (7, 2)], fill=f(C.ROSE))
        d.point((6, 0), fill=f(C.CHAMP))
    return C.put(s, f"poy_bunfig_{name}{int(hat)}", im)


def card(s):
    """Her portrait in the polaroid frame, 30x38, for the garage door."""
    return C.put(s, "poy_bun_portrait", frame(portrait("brown"), 2))


def frame(im, edge):
    out = Image.new("RGBA", (im.width + 2 * edge, im.height + 2 * edge), (235, 235, 240, 255))
    out.paste(im, (edge, edge))
    return out


def sheet(out):
    ims = [frame(portrait("brown"), 2).resize((300, 380), 0)] + [frame(pose(n), 1).resize((128, 176), 0) for n in EDITS]
    im = Image.new("RGB", (1010, 400), (18, 18, 24))
    im.paste(ims[0].convert("RGB"), (10, 10))
    for i, p in enumerate(ims[1:]):
        im.paste(p.convert("RGB"), (330 + (i % 5) * 136, 10 + (i // 5) * 190))
    im.save(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
