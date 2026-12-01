"""Hand-drawn Ghibli-style pixel singing face (blonde bangs, red lips) for a 48x32 matrix.

    python scripts/ghibli_face.py OUT_DIR [--sheet SHEET.png] [--size 48x32] [--look opalite --name OpaliteTaylor]

Writes the xLights face images <Name>_<mouth>_EO.png / _EC.png (mouths AI E etc FV L MBP O rest U WQ, eyes open/closed)
at LED size, so each pixel is one LED. Soft palette: peach skin with a darker jaw shade, big dark eyes with two catch
lights, rosy cheeks, straight-cut blonde bangs and long wavy hair, red lips.

--look opalite: her look in the 'Opalite' video - wavy chestnut-brown hair with bangs, curls at the ends, an opal
(teal/pink) hair clip and the red dress's neckline.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

SKIN, SKIN_D, BLUSH = (255, 205, 170), (230, 160, 130), (255, 130, 130)
HAIR, HAIR_D, HAIR_L = (245, 200, 90), (190, 135, 45), (255, 235, 150)
EYE, IRIS, SHINE, LASH = (40, 30, 60), (80, 110, 200), (255, 255, 255), (60, 30, 20)
LIP, LIP_D, MOUTH, TEETH, TONGUE = (220, 30, 50), (150, 10, 30), (90, 10, 20), (255, 250, 245), (240, 110, 120)
MOUTHS = ["AI", "E", "etc", "FV", "L", "MBP", "O", "rest", "U", "WQ"]


def base(W=48, H=32) -> Image.Image:
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W // 2
    # long hair behind the face, falling past the jaw in waves
    d.ellipse([cx - 15, 0, cx + 14, 30], fill=HAIR_D)
    d.rectangle([cx - 15, 14, cx - 10, 31], fill=HAIR_D)
    d.rectangle([cx + 9, 14, cx + 14, 31], fill=HAIR_D)
    for x in (cx - 13, cx + 11):   # soft vertical strands in the long hair
        d.line([(x, 14), (x, 30)], fill=HAIR)
        d.line([(x + 1, 18), (x + 1, 28)], fill=HAIR_L)
    # face: a soft oval with a darker jaw edge
    d.ellipse([cx - 10, 4, cx + 9, 31], fill=SKIN_D)
    d.ellipse([cx - 10, 3, cx + 9, 29], fill=SKIN)
    # neck shadow
    d.rectangle([cx - 3, 30, cx + 2, 31], fill=SKIN_D)
    # crown + straight-cut bangs (her signature), with highlight strands
    d.ellipse([cx - 12, 0, cx + 11, 14], fill=HAIR)
    d.rectangle([cx - 11, 6, cx + 10, 11], fill=HAIR)
    for x in (cx - 7, cx - 2, cx + 4):     # a few longer strands in the fringe
        d.point((x, 12), fill=HAIR)
    d.line([(cx - 9, 12), (cx + 8, 12)], fill=SKIN_D)       # soft shadow the fringe casts on the forehead
    for x in (cx - 7, cx - 2, cx + 4):
        d.point((x, 11), fill=HAIR)
    d.line([(cx - 6, 2), (cx - 2, 6)], fill=HAIR_L)
    d.line([(cx + 3, 2), (cx + 6, 5)], fill=HAIR_L)
    d.point((cx - 8, 4), fill=HAIR_L)
    # side locks framing the cheeks
    d.rectangle([cx - 11, 10, cx - 10, 24], fill=HAIR)
    d.rectangle([cx + 9, 10, cx + 10, 24], fill=HAIR)
    # cheeks
    for x0 in (cx - 9, cx + 5):
        d.rectangle([x0, 20, x0 + 2, 20], fill=BLUSH)
        d.point((x0 + 1, 21), fill=BLUSH)
    # nose: a tiny shadow
    d.point((cx, 20), fill=SKIN_D)
    d.point((cx - 1, 21), fill=SKIN_D)
    return im


def eyes(im: Image.Image, closed: bool):
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x0 in (cx - 8, cx + 4):
        # brows hide under the bangs (Ghibli fringe); eyes are tall soft ovals
        if closed:     # happy closed eyes: an upward arc with lashes
            d.line([(x0 - 1, 17), (x0, 16), (x0 + 3, 16), (x0 + 4, 17)], fill=LASH)
            continue
        d.rectangle([x0, 13, x0 + 3, 19], fill=EYE)            # tall dark eye
        d.point((x0, 13), fill=SKIN)                           # rounded top/bottom corners
        d.point((x0 + 3, 13), fill=SKIN)
        d.point((x0, 19), fill=SKIN)
        d.point((x0 + 3, 19), fill=SKIN)
        d.rectangle([x0 + 1, 16, x0 + 2, 18], fill=IRIS)       # lower iris glow
        d.rectangle([x0, 14, x0 + 1, 15], fill=SHINE)          # big catch light
        d.point((x0 + 3, 17), fill=SHINE)                      # small catch light
        d.line([(x0 - 1, 12), (x0 + 4, 12)], fill=LASH)        # lash line above
        d.point((x0 - 1, 13) if x0 < cx else (x0 + 4, 13), fill=LASH)  # outer lash flick


def mouth(im: Image.Image, shape: str):
    d = ImageDraw.Draw(im)
    cx, y = im.width // 2, 24
    if shape == "rest":                    # gentle closed smile
        d.line([(cx - 3, y), (cx - 2, y + 1), (cx + 1, y + 1), (cx + 2, y)], fill=LIP)
    elif shape == "MBP":                   # lips pressed
        d.line([(cx - 3, y), (cx + 2, y)], fill=LIP)
        d.line([(cx - 2, y + 1), (cx + 1, y + 1)], fill=LIP_D)
    elif shape == "etc":                   # slightly open
        d.rectangle([cx - 3, y, cx + 2, y + 1], fill=LIP)
        d.line([(cx - 2, y + 1), (cx + 1, y + 1)], fill=MOUTH)
    elif shape == "AI":                    # wide open
        d.rectangle([cx - 4, y - 1, cx + 3, y + 3], fill=LIP)
        d.rectangle([cx - 3, y, cx + 2, y + 2], fill=MOUTH)
        d.line([(cx - 2, y), (cx + 1, y)], fill=TEETH)
        d.line([(cx - 2, y + 2), (cx + 1, y + 2)], fill=TONGUE)
    elif shape == "E":                     # wide, teeth showing
        d.rectangle([cx - 4, y - 1, cx + 3, y + 2], fill=LIP)
        d.rectangle([cx - 3, y, cx + 2, y + 1], fill=TEETH)
        d.line([(cx - 3, y + 1), (cx + 2, y + 1)], fill=MOUTH)
    elif shape == "O":                     # round
        d.ellipse([cx - 3, y - 1, cx + 2, y + 3], fill=LIP)
        d.rectangle([cx - 1, y, cx, y + 2], fill=MOUTH)
        d.point((cx - 2, y + 1), fill=MOUTH)
        d.point((cx + 1, y + 1), fill=MOUTH)
    elif shape == "U":                     # small pucker
        d.rectangle([cx - 2, y - 1, cx + 1, y + 2], fill=LIP)
        d.rectangle([cx - 1, y, cx, y + 1], fill=MOUTH)
    elif shape == "WQ":                    # tight round
        d.rectangle([cx - 1, y - 1, cx, y + 2], fill=LIP)
        d.point((cx - 2, y), fill=LIP)
        d.point((cx + 1, y), fill=LIP)
        d.point((cx, y + 1), fill=MOUTH)
    elif shape == "FV":                    # top teeth on lower lip
        d.rectangle([cx - 3, y - 1, cx + 2, y + 1], fill=LIP)
        d.line([(cx - 2, y), (cx + 1, y)], fill=TEETH)
    elif shape == "L":                     # open, tongue up
        d.rectangle([cx - 3, y - 1, cx + 2, y + 2], fill=LIP)
        d.rectangle([cx - 2, y, cx + 1, y + 1], fill=MOUTH)
        d.line([(cx - 1, y), (cx, y)], fill=TONGUE)


LOOKS = {
    "classic": {},
    "opalite": {"HAIR": (150, 85, 45), "HAIR_D": (95, 50, 25), "HAIR_L": (205, 135, 80)},
    "luke": {"HAIR": (70, 45, 30), "HAIR_D": (50, 32, 22), "HAIR_L": (105, 70, 45), "BLUSH": (240, 150, 130),
             "LIP": (200, 90, 90), "LIP_D": (150, 60, 60), "IRIS": (90, 120, 160)},
}
LOOK = "classic"


def opalite_extras(im: Image.Image):
    """Curls at the hair's ends, an opal clip over her right temple, the red dress at the neckline."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x in (cx - 16, cx - 12, cx + 11, cx + 15):        # curls kicking out at the ends
        d.point((x, 29), fill=HAIR_D)
        d.point((x, 30), fill=HAIR)
    for x, y in ((cx - 14, 22), (cx + 13, 22), (cx - 14, 26), (cx + 13, 26)):   # wave highlights
        d.point((x, y), fill=HAIR_L)
    clip = [(32, 224, 208), (255, 96, 176), (176, 128, 255), (255, 255, 255)]
    for i, (x, y) in enumerate(((cx + 6, 3), (cx + 7, 3), (cx + 6, 4), (cx + 7, 4))):
        d.point((x, y), fill=clip[i])
    d.rectangle([cx - 8, 30, cx - 4, 31], fill=(200, 20, 40))     # red dress
    d.rectangle([cx + 3, 30, cx + 7, 31], fill=(200, 20, 40))
    d.line([(cx - 4, 31), (cx + 3, 31)], fill=(200, 20, 40))


def luke_extras(im: Image.Image):
    """Luke Combs live: short dark hair under a purple cap, full dark beard, black shirt collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 11, 10, cx + 10, 12], fill=SKIN)              # forehead under the cap (no bangs)
    d.line([(cx - 10, 13), (cx + 9, 13)], fill=SKIN)
    d.rectangle([cx - 11, 10, cx - 10, 16], fill=HAIR_D)            # short sideburns
    d.rectangle([cx + 9, 10, cx + 10, 16], fill=HAIR_D)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    cap, cap_d = (110, 50, 170), (70, 30, 120)
    d.ellipse([cx - 12, 0, cx + 11, 14], fill=cap)                  # crown
    d.rectangle([cx - 12, 6, cx + 11, 9], fill=cap)
    d.rectangle([cx - 14, 8, cx + 13, 9], fill=cap_d)               # brim
    d.line([(cx - 3, 1), (cx + 2, 1)], fill=(150, 90, 210))         # highlight
    beard, beard_l = (70, 45, 30), (105, 70, 45)
    d.ellipse([cx - 10, 17, cx + 9, 31], fill=beard)                # full beard over the jaw
    d.rectangle([cx - 10, 17, cx + 9, 21], fill=beard)
    d.rectangle([cx - 8, 17, cx + 7, 20], fill=SKIN)                # cheeks above the beard line
    for x, y in ((cx - 7, 25), (cx + 6, 25), (cx - 4, 29), (cx + 3, 29)):
        d.point((x, y), fill=beard_l)
    d.rectangle([cx - 5, 22, cx + 4, 27], fill=beard)               # moustache / chin around the mouth
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.rectangle([cx - 12, 31, cx + 11, 31], fill=(25, 25, 30))      # black shirt


def frame(shape: str, closed: bool, W=48, H=32) -> Image.Image:
    im = base(W, H)
    if LOOK == "opalite":
        opalite_extras(im)
    elif LOOK == "luke":
        luke_extras(im)
    eyes(im, closed)
    mouth(im, shape)
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--name", default="GhibliTaylor")
    ap.add_argument("--size", default="48x32")
    ap.add_argument("--sheet", type=Path)
    ap.add_argument("--look", choices=sorted(LOOKS), default="classic")
    a = ap.parse_args()
    global LOOK
    LOOK = a.look
    globals().update(LOOKS[a.look])
    W, H = (int(v) for v in a.size.split("x"))
    a.out.mkdir(parents=True, exist_ok=True)
    tiles = []
    for m in MOUTHS:
        for closed in (False, True):
            im = frame(m, closed, W, H)
            im.save(a.out / f"{a.name}_{m}_{'EC' if closed else 'EO'}.png")
            tiles.append(im)
    if a.sheet:
        z = 8
        sheet = Image.new("RGB", (5 * (W * z + 6), 4 * (H * z + 6)), (30, 30, 30))
        for i, im in enumerate(t for j, t in enumerate(tiles) if j % 2 == 0):      # eyes open, 10 mouths
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), ((i % 5) * (W * z + 6), (i // 5) * (H * z + 6)))
        for i, im in enumerate(tiles[1:4:2]):                                       # two closed-eye samples
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), (i * (W * z + 6), 2 * (H * z + 6)))
        sheet.save(a.sheet)
    print(f"wrote {len(tiles)} images to {a.out}")


if __name__ == "__main__":
    main()
