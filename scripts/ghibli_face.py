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
    "2wei_blond": {"HAIR": (245, 235, 200), "HAIR_D": (200, 185, 140), "HAIR_L": (255, 255, 240), "BLUSH": (245, 150, 130),
                   "LIP": (200, 100, 95), "LIP_D": (150, 70, 65), "IRIS": (100, 150, 200)},
    "2wei_dark": {"HAIR": (45, 32, 28), "HAIR_D": (28, 20, 18), "HAIR_L": (80, 60, 50), "BLUSH": (235, 150, 130),
                  "LIP": (195, 95, 90), "LIP_D": (145, 65, 60), "IRIS": (110, 80, 50)},
    "2wei_singer": {"SKIN": (170, 110, 78), "SKIN_D": (135, 82, 56), "BLUSH": (200, 105, 90),
                    "HAIR": (75, 52, 46), "HAIR_D": (48, 33, 30), "HAIR_L": (140, 105, 95),
                    "LIP": (225, 55, 65), "LIP_D": (160, 25, 40), "IRIS": (90, 55, 35), "LASH": (20, 12, 12)},
    "noir": {"HAIR": (40, 32, 45), "HAIR_D": (18, 14, 22), "HAIR_L": (110, 95, 130), "LIP": (190, 0, 25),
             "LIP_D": (120, 0, 15), "IRIS": (150, 90, 40), "SKIN": (250, 210, 185), "SKIN_D": (215, 160, 140)},
    "chipmunk": {"SKIN": (170, 110, 60), "SKIN_D": (125, 75, 40), "BLUSH": (235, 150, 120),
              "HAIR": (170, 110, 60), "HAIR_D": (125, 75, 40), "HAIR_L": (230, 190, 140),
              "LIP": (110, 50, 35), "LIP_D": (80, 35, 25), "MOUTH": (90, 20, 25), "TONGUE": (240, 110, 120),
              "IRIS": (60, 40, 25), "LASH": (40, 25, 15)},
    "hippo": {"SKIN": (150, 120, 175), "SKIN_D": (110, 85, 135), "BLUSH": (230, 140, 170),
              "HAIR": (150, 120, 175), "HAIR_D": (110, 85, 135), "HAIR_L": (200, 180, 220),
              "LIP": (95, 60, 110), "LIP_D": (70, 40, 85), "MOUTH": (120, 20, 40), "TONGUE": (240, 120, 150),
              "IRIS": (70, 45, 30), "LASH": (40, 25, 50)},
    "alex": {"SKIN": (250, 205, 175), "SKIN_D": (215, 160, 130), "BLUSH": (240, 150, 135),
             "HAIR": (120, 82, 50), "HAIR_D": (80, 52, 32), "HAIR_L": (175, 130, 85),
             "LIP": (205, 105, 100), "LIP_D": (155, 70, 70), "IRIS": (90, 130, 170), "LASH": (40, 25, 15)},
    "alex2": {"SKIN": (250, 210, 185), "SKIN_D": (220, 165, 140), "BLUSH": (240, 155, 140),
              "HAIR": (95, 62, 38), "HAIR_D": (60, 38, 24), "HAIR_L": (165, 120, 75),
              "LIP": (210, 120, 115), "LIP_D": (160, 80, 80), "IRIS": (110, 140, 165), "LASH": (40, 25, 15)},
    "pitbull": {"SKIN": (225, 170, 130), "SKIN_D": (185, 130, 95), "BLUSH": (215, 140, 110),
                "HAIR": (45, 35, 30), "HAIR_D": (30, 22, 20), "HAIR_L": (255, 235, 215),
                "LIP": (175, 95, 85), "LIP_D": (130, 65, 60), "IRIS": (90, 60, 35), "LASH": (30, 20, 15)},
    "brandon2": {"SKIN": (248, 208, 182), "SKIN_D": (215, 165, 140), "BLUSH": (238, 150, 135),
                 "HAIR": (38, 30, 28), "HAIR_D": (20, 16, 15), "HAIR_L": (95, 80, 75),
                 "LIP": (200, 105, 100), "LIP_D": (150, 70, 70), "IRIS": (95, 75, 55), "LASH": (25, 18, 15)},
    "brandon": {"SKIN": (248, 208, 182), "SKIN_D": (215, 165, 140), "BLUSH": (238, 150, 135),
                "HAIR": (38, 30, 28), "HAIR_D": (20, 16, 15), "HAIR_L": (95, 80, 75),
                "LIP": (200, 105, 100), "LIP_D": (150, 70, 70), "IRIS": (95, 75, 55), "LASH": (25, 18, 15)},
    "carly": {"SKIN": (252, 214, 196), "SKIN_D": (222, 170, 150), "BLUSH": (245, 150, 150),
              "HAIR": (240, 175, 185), "HAIR_D": (205, 125, 145), "HAIR_L": (255, 225, 220),
              "LIP": (215, 70, 90), "LIP_D": (160, 40, 60), "IRIS": (90, 140, 180), "LASH": (40, 25, 25)},
    "mariah": {"SKIN": (245, 205, 175), "SKIN_D": (210, 160, 130), "BLUSH": (240, 150, 140),
               "HAIR": (225, 180, 110), "HAIR_D": (175, 125, 65), "HAIR_L": (255, 230, 170),
               "LIP": (205, 80, 90), "LIP_D": (150, 45, 60), "IRIS": (110, 80, 50), "LASH": (40, 25, 15)},
    "jason": {"SKIN": (248, 205, 178), "SKIN_D": (212, 160, 132), "BLUSH": (238, 150, 130),
              "HAIR": (125, 90, 60), "HAIR_D": (85, 60, 40), "HAIR_L": (170, 130, 90),
              "LIP": (200, 110, 100), "LIP_D": (150, 75, 70), "IRIS": (110, 140, 160), "LASH": (40, 28, 20)},
    "kristen": {"SKIN": (252, 212, 190), "SKIN_D": (220, 168, 145), "BLUSH": (245, 150, 145),
                "HAIR": (245, 228, 185), "HAIR_D": (205, 180, 130), "HAIR_L": (255, 250, 230),
                "LIP": (215, 75, 85), "LIP_D": (160, 45, 55), "IRIS": (70, 150, 90), "LASH": (40, 28, 20)},
    "snc": {"SKIN": (245, 205, 178), "SKIN_D": (210, 158, 132), "BLUSH": (235, 150, 130),
            "HAIR": (45, 32, 26), "HAIR_D": (25, 18, 15), "HAIR_L": (100, 78, 62),
            "LIP": (195, 105, 95), "LIP_D": (145, 70, 65), "IRIS": (90, 65, 45), "LASH": (25, 18, 15)},
    "cowboy": {"SKIN": (245, 200, 165), "SKIN_D": (205, 150, 115), "BLUSH": (235, 145, 120),
               "HAIR": (110, 75, 45), "HAIR_D": (75, 50, 30), "HAIR_L": (150, 110, 70),
               "LIP": (190, 95, 85), "LIP_D": (140, 60, 55), "IRIS": (85, 65, 45), "LASH": (35, 22, 15)},
}
LOOK = "classic"


def carly_extras(im: Image.Image):
    """Carly Rae Jepsen 'It's Not Christmas Till Somebody Cries' video: soft pastel-pink waves to the shoulders, a red
    velvet dress with a white lace collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x in (cx - 16, cx - 12, cx + 11, cx + 15):        # waves turning at the ends
        d.point((x, 29), fill=HAIR_D)
        d.point((x, 30), fill=HAIR)
    for x, y in ((cx - 14, 18), (cx + 13, 18), (cx - 15, 24), (cx + 14, 24), (cx - 6, 3), (cx + 4, 2)):
        d.point((x, y), fill=HAIR_L)                       # soft highlights
    dress, lace = (170, 10, 30), (250, 248, 240)
    d.rectangle([cx - 11, 31, cx + 10, 31], fill=dress)   # red velvet dress
    for x in range(cx - 7, cx + 7):                        # white lace collar, scalloped
        d.point((x, 30), fill=lace)
        if x % 2 == 0:
            d.point((x, 31), fill=lace)


def mariah_extras(im: Image.Image):
    """Mariah Carey 'All I Want for Christmas Is You' (Make My Wish Come True video): long honey-blonde waves with
    lighter ends, a red Santa dress with a white fur collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x, y in ((cx - 15, 16), (cx + 14, 16), (cx - 16, 22), (cx + 15, 22), (cx - 15, 28), (cx + 14, 28),
                 (cx - 7, 2), (cx + 3, 1), (cx - 12, 9), (cx + 11, 9)):
        d.point((x, y), fill=HAIR_L)                       # golden highlights in the waves
    for x in (cx - 16, cx - 13, cx + 12, cx + 15):         # waves curling at the ends
        d.point((x, 30), fill=HAIR_D)
        d.point((x, 31), fill=HAIR_L)
    dress, fur = (200, 10, 30), (250, 250, 248)
    d.rectangle([cx - 10, 31, cx + 9, 31], fill=dress)     # red Santa dress
    d.rectangle([cx - 8, 30, cx + 7, 30], fill=fur)       # white fur collar
    d.point((cx - 9, 31), fill=fur)
    d.point((cx + 8, 31), fill=fur)


def kristen_extras(im: Image.Image):
    """Kristen Bell's doll in 'Text Me Merry Christmas': long platinum-blonde waves, green eyes, a red plaid sweater
    with a fluffy white fur collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x, y in ((cx - 15, 17), (cx + 14, 17), (cx - 16, 23), (cx + 15, 23), (cx - 6, 2), (cx + 4, 1),
                 (cx - 12, 10), (cx + 11, 10)):
        d.point((x, y), fill=HAIR_L)                       # pale shine in the waves
    for x in (cx - 16, cx - 13, cx + 12, cx + 15):         # ends curling
        d.point((x, 30), fill=HAIR_D)
    red, dark, fur = (200, 20, 35), (110, 10, 20), (250, 250, 248)
    d.rectangle([cx - 10, 31, cx + 9, 31], fill=red)       # plaid sweater
    for x in range(cx - 10, cx + 10, 3):
        d.point((x, 31), fill=dark)
    d.rectangle([cx - 9, 29, cx + 8, 30], fill=fur)        # fluffy fur collar
    for x in (cx - 10, cx + 9):
        d.point((x, 30), fill=fur)
    for x in range(cx - 8, cx + 8, 4):
        d.point((x, 29), fill=(225, 225, 230))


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


def cowboy_extras(im: Image.Image):
    """The Beat Farmers 'Happy Boy' video singer: a tan cowboy hat with a dark band over shoulder-length brown hair,
    a moustache and stubble, a brown duster collar over a blue plaid shirt."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 0, cx + 15, 10], fill=(0, 0, 0))          # clear the base's crown for the hat
    hat, hat_d, band = (190, 140, 85), (140, 95, 55), (60, 35, 20)
    d.rectangle([cx - 9, 1, cx + 8, 8], fill=hat)                     # crown
    d.line([(cx - 1, 1), (cx, 1)], fill=hat_d)                        # crown dent
    d.line([(cx - 7, 0), (cx + 6, 0)], fill=hat)
    d.rectangle([cx - 9, 7, cx + 8, 8], fill=band)                    # hat band
    d.rectangle([cx - 16, 9, cx + 15, 10], fill=hat)                  # wide brim, curled up at the ends
    d.point((cx - 16, 8), fill=hat)
    d.point((cx + 15, 8), fill=hat)
    d.line([(cx - 15, 11), (cx + 14, 11)], fill=hat_d)                # brim shadow
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)                 # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    tash = (95, 62, 38)
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=tash)                   # moustache
    d.point((cx - 5, 23), fill=tash)
    d.point((cx + 4, 23), fill=tash)
    for x, y in ((cx - 8, 24), (cx + 7, 24), (cx - 6, 27), (cx + 5, 27), (cx - 2, 29), (cx + 1, 29),
                 (cx - 9, 21), (cx + 8, 21)):
        d.point((x, y), fill=SKIN_D)                                  # stubble
    d.point((cx, 20), fill=SKIN_D)                                    # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    coat, shirt, shirt_l = (110, 70, 40), (50, 80, 150), (120, 150, 200)
    d.rectangle([cx - 12, 31, cx + 11, 31], fill=coat)                # duster collar
    for x in range(cx - 4, cx + 4):                                   # blue plaid shirt in the V
        d.point((x, 31), fill=shirt_l if x % 2 else shirt)


def man_extras(im: Image.Image, beard, quiff, collar, collar2=None):
    """2WEI (the duo's press photo): short hair swept up (quiff rows), a trimmed beard, the shirt / jacket collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))      # clear the base's crown / long-hair corners
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=beard)           # the base's side locks become beard
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=beard)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)             # forehead (no bangs)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.ellipse([cx - 11, 1 - quiff, cx + 10, 13], fill=HAIR)       # short hair, swept up
    d.rectangle([cx - 11, 6, cx + 10, 8], fill=HAIR)
    d.rectangle([cx - 11, 8, cx - 10, 15], fill=HAIR_D)           # sideburns
    d.rectangle([cx + 9, 8, cx + 10, 15], fill=HAIR_D)
    for x in (cx - 6, cx - 1, cx + 4):
        d.line([(x, 2 - quiff), (x + 2, 5)], fill=HAIR_L)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=HAIR_D)             # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=HAIR_D)
    d.ellipse([cx - 10, 19, cx + 9, 31], fill=beard)              # trimmed beard on the jaw
    d.rectangle([cx - 8, 19, cx + 7, 21], fill=SKIN)
    d.rectangle([cx - 5, 22, cx + 4, 27], fill=SKIN)               # skin round the mouth, moustache line
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=beard)
    d.point((cx, 20), fill=SKIN_D)
    d.point((cx - 1, 21), fill=SKIN_D)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=collar)
    if collar2:                                                   # jacket lapels over the tee
        d.line([(cx - 13, 30), (cx - 6, 31)], fill=collar2)
        d.line([(cx + 12, 30), (cx + 5, 31)], fill=collar2)


def singer_extras(im: Image.Image):
    """2WEI 'Hit The Road Jack' singer (her Genius photo): big shoulder-length black curls with a full curly fringe,
    long silver drop earrings, a silver sequin top."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x, y in ((cx - 16, 6), (cx + 15, 6), (cx - 17, 14), (cx + 16, 14), (cx - 17, 21), (cx + 16, 21),
                 (cx - 16, 27), (cx + 15, 27), (cx - 13, 0), (cx + 12, 0)):       # curls puff the outline out
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=HAIR_D)
    for x, y in ((cx - 14, 8), (cx + 13, 9), (cx - 15, 17), (cx + 14, 18), (cx - 14, 25), (cx + 13, 26),
                 (cx - 8, 2), (cx + 6, 1), (cx - 1, 3)):                          # curl highlights
        d.point((x, y), fill=HAIR_L)
        d.point((x + 1, y + 1), fill=HAIR)
    for x in (cx - 9, cx - 5, cx - 1, cx + 3, cx + 7):                            # curly fringe tips
        d.point((x, 12), fill=HAIR)
        d.point((x + 1, 13), fill=HAIR_D)
    mass = Image.new("L", im.size, 0)                                              # one big mass of curls behind
    ImageDraw.Draw(mass).ellipse([cx - 17, -2, cx + 16, 31], fill=255)             # her (only where it's still black)
    px, mk = im.load(), mass.load()
    for y in range(im.height):
        for x in range(im.width):
            if mk[x, y] and px[x, y] == (0, 0, 0):
                px[x, y] = HAIR_D
    silver = (225, 225, 235)
    for x in (cx - 11, cx + 10):                                                  # drop earrings
        d.line([(x, 21), (x, 27)], fill=silver)
        d.point((x - 1, 26), fill=silver)
        d.point((x + 1, 26), fill=silver)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=(170, 170, 185))                 # sequin top
    for x in range(cx - 12, cx + 12, 3):
        d.point((x, 31), fill=(255, 255, 255))
    d.line([(cx - 13, 30), (cx - 7, 31)], fill=(190, 190, 205))
    d.line([(cx + 12, 30), (cx + 6, 31)], fill=(190, 190, 205))


def noir_extras(im: Image.Image):
    """2WEI 'Hit The Road Jack' (no video to copy): a 1940s noir jazz singer - glossy black finger waves swept to one
    side instead of bangs, a red rose over her left ear, pearl necklace, black dress."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 20, cx - 11, 31], fill=(0, 0, 0))      # shoulder-length, rolled under
    d.rectangle([cx + 10, 20, cx + 15, 31], fill=(0, 0, 0))
    d.ellipse([cx - 15, 14, cx - 9, 23], fill=HAIR_D)
    d.ellipse([cx + 8, 14, cx + 14, 23], fill=HAIR_D)
    d.rectangle([cx - 11, 10, cx + 10, 12], fill=SKIN)           # forehead: no bangs, a deep side part
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)            # (the base crown's tip reaches row 14)
    d.ellipse([cx - 12, 0, cx + 11, 10], fill=HAIR)
    d.polygon([(cx - 12, 5), (cx + 2, 5), (cx - 4, 11), (cx - 11, 13)], fill=HAIR)   # wave swept over her right brow
    for x, y in ((cx - 8, 3), (cx - 4, 2), (cx + 1, 3), (cx + 6, 4), (cx - 9, 8), (cx - 5, 7)):  # finger-wave shine
        d.line([(x, y), (x + 2, y + 1)], fill=HAIR_L)
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)            # one arched brow shows
    rose, rose_d = (230, 20, 40), (140, 0, 20)
    d.ellipse([cx + 8, 4, cx + 13, 9], fill=rose)                # the rose
    d.point((cx + 10, 6), fill=rose_d); d.point((cx + 11, 7), fill=rose_d)
    d.point((cx + 13, 10), fill=(20, 120, 40)); d.point((cx + 12, 10), fill=(20, 120, 40))
    d.rectangle([cx - 12, 31, cx + 11, 31], fill=(20, 15, 25))   # black dress
    for x in range(cx - 5, cx + 5, 2):                           # pearls
        d.point((x, 30 if abs(x - cx + 0.5) > 3 else 31), fill=(245, 240, 230))


def alex_extras(im: Image.Image):
    """Alex Sampson 'Pretty Baby' video: a shaggy brown mop - a heavy fringe swept to his left over the brows, hair
    over the ears down to the jaw, nothing long below it - clean-shaven, a white ribbed tank under a knit cardigan."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 22, cx - 11, 31], fill=(0, 0, 0))      # no long hair below the jaw
    d.rectangle([cx + 10, 22, cx + 15, 31], fill=(0, 0, 0))
    d.ellipse([cx - 14, 8, cx - 9, 23], fill=HAIR_D)              # mop over the ears
    d.ellipse([cx + 8, 8, cx + 13, 23], fill=HAIR_D)
    d.rectangle([cx - 11, 10, cx + 10, 14], fill=SKIN)            # forehead, then the fringe over it
    d.ellipse([cx - 14, -1, cx + 13, 12], fill=HAIR)              # shaggy crown
    d.polygon([(cx - 12, 6), (cx + 11, 5), (cx + 9, 11), (cx + 2, 12), (cx - 6, 11), (cx - 11, 13)], fill=HAIR)
    for x, y in ((cx - 9, 12), (cx - 3, 13), (cx + 4, 12), (cx + 8, 12)):    # ragged fringe tips
        d.point((x, y), fill=HAIR)
    for x, y in ((cx - 7, 2), (cx - 2, 1), (cx + 3, 2), (cx + 7, 4), (cx - 10, 6)):   # swept strands, shine
        d.line([(x, y), (x + 3, y + 3)], fill=HAIR_L)
    for x, y in ((cx - 13, 14), (cx + 12, 15), (cx - 12, 19), (cx + 11, 20)):
        d.point((x, y), fill=HAIR)
    d.line([(cx - 7, 13), (cx - 4, 14)], fill=HAIR_D)             # brows under the fringe
    d.line([(cx + 3, 14), (cx + 6, 13)], fill=HAIR_D)
    tank, knit, knit_d = (240, 238, 230), (150, 120, 95), (95, 70, 55)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=knit)            # cardigan
    for x in range(cx - 13, cx + 13, 2):
        d.point((x, 31), fill=knit_d)
    d.rectangle([cx - 5, 30, cx + 4, 31], fill=tank)              # white tank at the neck
    d.line([(cx - 13, 30), (cx - 6, 31)], fill=knit)
    d.line([(cx + 12, 30), (cx + 5, 31)], fill=knit)


def brandon_extras(im: Image.Image):
    """The Killers 'Mr. Brightside' video: dark hair slicked back and up into a neat quiff, short at the sides,
    clean-shaven; a black suit over a white shirt and dark tie, the gold waistcoat showing at the collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))      # clear the base's crown / long-hair corners
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)          # jaw line instead of side locks
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)             # forehead (no bangs)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.ellipse([cx - 11, -1, cx + 10, 12], fill=HAIR)              # slicked-back hair with a quiff
    d.ellipse([cx - 9, -3, cx + 6, 6], fill=HAIR)
    d.rectangle([cx - 11, 6, cx + 10, 8], fill=HAIR)
    d.rectangle([cx - 11, 8, cx - 10, 14], fill=HAIR_D)           # short sides / sideburns
    d.rectangle([cx + 9, 8, cx + 10, 14], fill=HAIR_D)
    for x in (cx - 6, cx - 2, cx + 2):                            # combed-back shine
        d.line([(x, -1), (x + 4, 5)], fill=HAIR_L)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=HAIR_D)             # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=HAIR_D)
    suit, shirt, vest, tie = (22, 20, 26), (245, 245, 240), (230, 180, 40), (60, 15, 20)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=suit)            # black jacket
    d.line([(cx - 13, 30), (cx - 6, 31)], fill=suit)
    d.line([(cx + 12, 30), (cx + 5, 31)], fill=suit)
    d.rectangle([cx - 5, 30, cx + 4, 31], fill=vest)              # gold waistcoat
    d.rectangle([cx - 2, 29, cx + 1, 31], fill=shirt)             # white shirt, dark tie
    d.line([(cx - 0.5, 30), (cx - 0.5, 31)], fill=tie)


def snc_extras(im: Image.Image):
    """The man in Straight No Chaser's 'Text Me Merry Christmas' video: dark slicked-back hair, a black suit over a
    white shirt and a red tie (Brandon's cut without the gold waistcoat)."""
    brandon_extras(im)
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    suit, shirt, tie = (22, 20, 26), (245, 245, 240), (215, 20, 35)
    d.rectangle([cx - 5, 30, cx + 4, 31], fill=suit)
    d.rectangle([cx - 2, 29, cx + 1, 31], fill=shirt)
    d.rectangle([cx - 1, 30, cx, 31], fill=tie)


def brandon2_extras(im: Image.Image):
    """'brandon' plus the user's cartoon still of him (2026-12-02): a taller swept-up quiff, a dark lock falling
    over the forehead, heavier straight brows."""
    brandon_extras(im)
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 10, -5, cx + 8, 5], fill=HAIR)                # taller quiff
    for x in (cx - 5, cx - 1, cx + 3):
        d.line([(x, -3), (x + 3, 3)], fill=HAIR_L)
    d.polygon([(cx - 3, 6), (cx + 1, 6), (cx - 2, 11), (cx - 4, 10)], fill=HAIR)   # forelock over the brow
    d.point((cx - 3, 11), fill=HAIR_D)
    d.rectangle([cx - 8, 10, cx - 4, 11], fill=HAIR_D)            # heavier straight brows
    d.rectangle([cx + 3, 10, cx + 7, 11], fill=HAIR_D)


def alex2_extras(im: Image.Image):
    """Alex Sampson from the 'Blurry Vision' EP cover (colour photo, rotated upright): dark-brown wavy hair with
    lighter tips swept up and back, a loose lock falling across his right brow, wavy sides over the tops of the ears,
    clean-shaven, a sage-green knit polo collar and a thin silver chain."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 14, cx - 11, 31], fill=(0, 0, 0))       # no long hair below the ears
    d.rectangle([cx + 10, 14, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 9], fill=(0, 0, 0))         # clear the base crown
    d.rectangle([cx - 11, 8, cx + 10, 14], fill=SKIN)             # forehead
    d.ellipse([cx - 13, 16, cx - 10, 21], fill=SKIN_D)            # ears
    d.ellipse([cx + 9, 16, cx + 12, 21], fill=SKIN_D)
    d.ellipse([cx - 12, -1, cx + 11, 10], fill=HAIR)              # swept-up top
    for x, y in ((cx - 12, 4), (cx + 11, 3), (cx - 7, 0), (cx + 5, 0), (cx - 1, -1)):   # waves break the outline
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=HAIR)
    # ragged hairline: wavy tufts hanging at uneven lengths (no straight edge)
    for x0, y1 in ((cx - 12, 17), (cx - 10, 12), (cx - 2, 10), (cx + 1, 11), (cx + 4, 10), (cx + 7, 12), (cx + 9, 17)):
        d.rectangle([x0, 8, x0 + 2, y1], fill=HAIR if abs(x0 - cx) < 9 else HAIR_D)
    d.polygon([(cx - 8, 6), (cx - 1, 7), (cx - 5, 12), (cx - 9, 15), (cx - 10, 11)], fill=HAIR)   # the loose lock
    d.line([(cx - 3, 8), (cx - 8, 14)], fill=HAIR_L)
    for x, y in ((cx - 8, 2), (cx - 3, 0), (cx + 2, 1), (cx + 6, 3), (cx + 4, 6), (cx - 10, 7)):    # light tips
        d.line([(x, y), (x + 2, y + 1)], fill=HAIR_L)
    d.point((cx + 10, 16), fill=HAIR_L)
    d.point((cx - 11, 16), fill=HAIR_L)
    d.line([(cx + 3, 13), (cx + 6, 13)], fill=HAIR_D)             # the brow that shows under the lock
    sage, sage_d, silver = (135, 160, 120), (95, 120, 85), (215, 215, 225)
    d.rectangle([cx - 13, 30, cx + 12, 31], fill=sage)            # knit polo, open collar
    for x in range(cx - 12, cx + 12, 2):
        d.point((x, 31), fill=sage_d)
    d.polygon([(cx - 4, 29), (cx + 3, 29), (cx, 31)], fill=SKIN)  # open neck
    d.line([(cx - 3, 29), (cx, 31)], fill=silver)                 # chain
    d.line([(cx + 3, 29), (cx, 31)], fill=silver)


def pitbull_extras(im: Image.Image):
    """Pitbull 'Fireball' video: shaved bald head with a shine, short dark beard on the jaw, white dinner jacket
    with black lapels and a black bow tie."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))         # start over: no hair at all
    d.ellipse([cx - 11, 6, cx + 10, 31], fill=SKIN_D)              # face + jaw
    d.ellipse([cx - 11, 5, cx + 10, 29], fill=SKIN)
    d.ellipse([cx - 12, 0, cx + 11, 20], fill=SKIN)                # round shaved skull
    d.ellipse([cx - 13, 14, cx - 10, 19], fill=SKIN_D)             # ears
    d.ellipse([cx + 9, 14, cx + 12, 19], fill=SKIN_D)
    d.line([(cx - 6, 2), (cx - 2, 1)], fill=HAIR_L)                # scalp shine
    d.point((cx - 7, 3), fill=HAIR_L)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=HAIR)                # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=HAIR)
    d.ellipse([cx - 10, 19, cx + 9, 31], fill=HAIR_D)              # short beard on the jaw
    d.rectangle([cx - 8, 19, cx + 7, 21], fill=SKIN)
    d.rectangle([cx - 5, 22, cx + 4, 27], fill=SKIN)
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=HAIR)               # moustache
    d.rectangle([cx - 2, 28, cx + 1, 29], fill=HAIR)               # chin beard
    d.point((cx, 20), fill=SKIN_D)                                 # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    for x in (cx - 8, cx + 5):                                     # cheeks
        d.point((x + 1, 20), fill=BLUSH)
    jacket, lapel, bow = (245, 245, 240), (20, 20, 24), (10, 10, 12)
    d.rectangle([cx - 15, 30, cx + 14, 31], fill=jacket)          # white dinner jacket
    d.line([(cx - 6, 30), (cx - 3, 31)], fill=lapel)
    d.line([(cx + 5, 30), (cx + 2, 31)], fill=lapel)
    d.rectangle([cx - 3, 30, cx + 2, 31], fill=(255, 255, 255))    # shirt
    d.polygon([(cx - 3, 29), (cx - 3, 31), (cx, 30), (cx + 2, 31), (cx + 2, 29), (cx, 30)], fill=bow)  # bow tie


def chipmunk_extras(im: Image.Image):
    """'You Spin Me Round x Big and Chunky' (the sped-up chipmunk version): an original chipmunk DJ - brown head, cream
    muzzle and forehead stripe, round ears, buck teeth, big DJ headphones (silver band, pink cups) and a red / green
    Christmas scarf."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))
    for ex in (cx - 12, cx + 8):                                   # round ears
        d.ellipse([ex, 1, ex + 4, 6], fill=SKIN_D)
        d.ellipse([ex + 1, 2, ex + 3, 5], fill=BLUSH)
    d.ellipse([cx - 12, 3, cx + 11, 29], fill=SKIN)                # head
    d.ellipse([cx - 8, 15, cx + 7, 29], fill=HAIR_L)               # cream muzzle
    for dx in (-1, 0):                                             # cream stripe up the forehead, dark edges
        d.line([(cx + dx, 4), (cx + dx, 12)], fill=HAIR_L)
    d.line([(cx - 2, 5), (cx - 2, 12)], fill=SKIN_D)
    d.line([(cx + 1, 5), (cx + 1, 12)], fill=SKIN_D)
    band, cup, cup_d = (200, 200, 215), (255, 60, 170), (170, 20, 110)
    d.arc([cx - 14, 0, cx + 13, 30], 180, 360, fill=band)          # headphone band over the head
    for x0 in (cx - 15, cx + 11):                                  # ear cups
        d.rectangle([x0, 12, x0 + 3, 19], fill=cup)
        d.line([(x0 + (3 if x0 < cx else 0), 13), (x0 + (3 if x0 < cx else 0), 18)], fill=cup_d)
    d.rectangle([cx - 2, 20, cx + 1, 21], fill=(40, 20, 15))       # nose
    red, green = (220, 20, 30), (20, 170, 60)
    for k, x in enumerate(range(cx - 14, cx + 14, 3)):             # striped Christmas scarf
        d.rectangle([x, 30, x + 2, 31], fill=(red, green)[k % 2])
    d.rectangle([cx + 6, 28, cx + 8, 31], fill=red)                # the scarf's tail


def hippo_extras(im: Image.Image):
    """'You Spin Me Round x Big and Chunky' (the Madagascar 2 song): an original smooth crooner hippo - lavender-grey
    head, round ears, a wide snout with nostrils (the mouth sits in it), a gold chain."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))
    for ex in (cx - 11, cx + 8):                                   # round ears with pink insides
        d.ellipse([ex, 0, ex + 4, 5], fill=SKIN_D)
        d.ellipse([ex + 1, 1, ex + 3, 4], fill=BLUSH)
    d.ellipse([cx - 11, 2, cx + 10, 22], fill=SKIN)                # head
    d.ellipse([cx - 15, 14, cx + 14, 31], fill=SKIN_D)             # wide snout
    d.ellipse([cx - 14, 14, cx + 13, 30], fill=(175, 150, 200))   # lighter muzzle
    d.line([(cx - 5, 5), (cx + 4, 5)], fill=HAIR_L)                # forehead shine
    for nx in (cx - 4, cx + 2):                                    # nostrils, between the eyes and the mouth
        d.rectangle([nx, 20, nx + 1, 21], fill=LIP_D)
    for x0 in (cx - 12, cx + 9):                                   # cheeks
        d.rectangle([x0, 22, x0 + 2, 22], fill=BLUSH)
    gold, gold_d = (255, 200, 40), (190, 130, 0)
    for k, x in enumerate(range(cx - 12, cx + 12, 2)):             # gold chain
        d.point((x, 31), fill=(gold, gold_d)[k % 2])


def jason_extras(im: Image.Image):
    """Jason Mraz 'Snow in San Diego' lyric video: a brown-and-cream herringbone tweed newsboy cap pulled low and
    puffed out to one side, short light-brown hair at the sides, clean-shaven, a dark green shirt open at the neck."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))      # clear the base's crown / long-hair corners
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)          # jaw line instead of side locks
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 9, cx + 10, 12], fill=SKIN)             # forehead (no bangs)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 11, 9, cx - 10, 15], fill=HAIR)             # short sides under the cap
    d.rectangle([cx + 9, 9, cx + 10, 15], fill=HAIR)
    d.point((cx - 11, 16), fill=HAIR_D)
    d.point((cx + 10, 16), fill=HAIR_D)
    tweed, tweed_d, cream = (125, 95, 65), (75, 55, 38), (215, 195, 160)
    d.ellipse([cx - 14, -1, cx + 15, 10], fill=tweed)             # puffy newsboy crown, fuller to his left
    d.ellipse([cx - 4, -2, cx + 16, 8], fill=tweed)
    d.rectangle([cx - 13, 6, cx + 12, 9], fill=tweed)
    for y in range(0, 9):                                         # herringbone: cream / dark zig-zag rows
        for x in range(cx - 14, cx + 16):
            if im.getpixel((x, y)) == tweed:
                k = (x + (y if (x // 4) % 2 else -y)) % 6
                if k == 0 and y % 2 == 0:
                    d.point((x, y), fill=cream)
                elif k == 3:
                    d.point((x, y), fill=tweed_d)
    for x, y in ((cx - 9, 1), (cx - 3, 0), (cx + 6, 0), (cx + 11, 2)):   # soft shine on the puffed crown
        d.point((x, y), fill=(165, 130, 95))
    d.point((cx + 3, 0), fill=tweed_d)                            # button on top
    d.rectangle([cx - 13, 9, cx + 11, 10], fill=tweed_d)          # short brim, low over the brows
    d.line([(cx - 10, 11), (cx + 8, 11)], fill=(170, 125, 100))   # brim shadow on the forehead
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)             # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    shirt, shirt_d = (20, 70, 40), (10, 45, 25)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=shirt)           # dark green shirt
    d.line([(cx - 13, 30), (cx - 5, 31)], fill=shirt)
    d.line([(cx + 12, 30), (cx + 4, 31)], fill=shirt)
    d.line([(cx - 5, 30), (cx - 2, 31)], fill=shirt_d)            # open collar, skin in the V
    d.line([(cx + 4, 30), (cx + 1, 31)], fill=shirt_d)
    d.rectangle([cx - 1, 30, cx, 31], fill=SKIN_D)


def frame(shape: str, closed: bool, W=48, H=32) -> Image.Image:
    im = base(W, H)
    if LOOK == "chipmunk":
        chipmunk_extras(im)
    elif LOOK == "hippo":
        hippo_extras(im)
    elif LOOK == "pitbull":
        pitbull_extras(im)
    elif LOOK == "alex":
        alex_extras(im)
    elif LOOK == "alex2":
        alex2_extras(im)
    elif LOOK == "brandon":
        brandon_extras(im)
    elif LOOK == "brandon2":
        brandon2_extras(im)
    elif LOOK == "opalite":
        opalite_extras(im)
    elif LOOK == "carly":
        carly_extras(im)
    elif LOOK == "mariah":
        mariah_extras(im)
    elif LOOK == "snc":
        snc_extras(im)
    elif LOOK == "kristen":
        kristen_extras(im)
    elif LOOK == "cowboy":
        cowboy_extras(im)
    elif LOOK == "luke":
        luke_extras(im)
    elif LOOK == "jason":
        jason_extras(im)
    elif LOOK == "noir":
        noir_extras(im)
    elif LOOK == "2wei_singer":
        singer_extras(im)
    elif LOOK == "2wei_blond":
        man_extras(im, beard=(200, 160, 110), quiff=1, collar=(190, 165, 120))       # beige sweater
    elif LOOK == "2wei_dark":
        man_extras(im, beard=(60, 42, 34), quiff=0, collar=(20, 20, 24), collar2=(60, 60, 70))  # leather jacket
    eyes(im, closed)
    mouth(im, shape)
    if LOOK == "chipmunk":                                             # buck teeth under the nose, always showing
        d = ImageDraw.Draw(im)
        cx = im.width // 2
        d.rectangle([cx - 2, 23, cx + 1, 24], fill=(255, 255, 245))
        d.line([(cx - 0.5, 23), (cx - 0.5, 24)], fill=(200, 200, 190))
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
            from face_transparent import transparent   # black surround -> alpha 0 (user 2026-12-04)
            transparent(im).save(a.out / f"{a.name}_{m}_{'EC' if closed else 'EO'}.png")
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
