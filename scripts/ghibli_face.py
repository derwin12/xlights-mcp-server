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
    if globals().get("LOOK") in ("gene", "metal", "cure", "cure_flat"):   # a man's smiling eyes: a catch light, no lashes
        for x0 in (cx - 8, cx + 4):
            if closed:
                d.line([(x0 - 1, 16), (x0, 15), (x0 + 3, 15), (x0 + 4, 16)], fill=LASH)
                continue
            d.rectangle([x0, 14, x0 + 3, 17], fill=(250, 246, 240))    # white of the eye
            d.rectangle([x0 + 1, 14, x0 + 2, 17], fill=IRIS if LOOK == "cure_flat" else (96, 64, 40))   # iris
            d.point((x0 + 1, 15), fill=SHINE)
            d.line([(x0, 13), (x0 + 3, 13)], fill=SKIN_D)              # upper lid
        return
    if globals().get("LOOK") == "curly":      # round white cartoon eyes, brown pupils looking up a little
        for x0 in (cx - 8, cx + 4):
            if closed:
                d.line([(x0 - 1, 16), (x0, 15), (x0 + 3, 15), (x0 + 4, 16)], fill=LASH)
                continue
            # user 2026-12-08: the first big pure-white eyes were "too white and prominent" - smaller, a soft
            # off-white, the brown pupil filling most of the eye
            d.ellipse([x0, 14, x0 + 3, 18], fill=EYE)
            d.rectangle([x0 + 1, 15, x0 + 2, 17], fill=IRIS)
            d.point((x0 + 1, 15), fill=(205, 190, 175))
        return
    if globals().get("LOOK") == "santa":      # small kind dark eyes with a catch light under the white brows
        for x0 in (cx - 7, cx + 4):
            if closed:
                d.line([(x0 - 1, 13), (x0, 12), (x0 + 2, 12), (x0 + 3, 13)], fill=EYE)
                continue
            d.ellipse([x0, 11, x0 + 2, 14], fill=EYE)
            d.point((x0 + 1, 12), fill=SHINE)
        return
    if globals().get("LOOK") == "frosty":      # round coal eyes with a catch light; closed = a happy coal arc
        for x0 in (cx - 8, cx + 4):
            if closed:
                d.line([(x0 - 1, 16), (x0, 15), (x0 + 3, 15), (x0 + 4, 16)], fill=EYE)
                continue
            d.ellipse([x0, 13, x0 + 3, 17], fill=EYE)
            d.rectangle([x0 + 1, 14, x0 + 1, 15], fill=(255, 255, 255))   # a clear catch light: friendly, not hollow
            d.point((x0 + 2, 14), fill=(255, 255, 255))
        return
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
    if globals().get("LOOK") == "gene" and shape == "rest":     # his famous big toothy grin
        d.line([(cx - 5, y - 1), (cx + 4, y - 1)], fill=LIP_D)
        d.rectangle([cx - 4, y, cx + 3, y + 1], fill=TEETH)
        d.line([(cx - 3, y + 2), (cx + 2, y + 2)], fill=LIP)
        d.point((cx - 5, y - 2), fill=SKIN_D)                   # smile lines
        d.point((cx + 4, y - 2), fill=SKIN_D)
        return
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
    "violetshades": {"SKIN": (246, 192, 160), "SKIN_D": (204, 140, 114), "BLUSH": (238, 160, 134),
                     "HAIR": (92, 54, 38), "HAIR_D": (62, 36, 30), "HAIR_L": (156, 98, 66),
                     "LIP": (204, 104, 98), "LIP_D": (150, 66, 66), "IRIS": (90, 140, 210), "LASH": (60, 34, 44)},
    "snowsinger": {"SKIN": (252, 208, 180), "SKIN_D": (214, 158, 132), "BLUSH": (246, 140, 128),
                   "HAIR": (124, 80, 48), "HAIR_D": (84, 52, 36), "HAIR_L": (196, 142, 88),
                   "LIP": (206, 92, 92), "LIP_D": (150, 58, 62), "IRIS": (80, 150, 200), "LASH": (52, 32, 26)},
    "stella": {"SKIN": (250, 206, 176), "SKIN_D": (208, 154, 128), "BLUSH": (240, 146, 130),
               "HAIR": (100, 64, 52), "HAIR_D": (64, 40, 38), "HAIR_L": (156, 106, 82),
               "LIP": (206, 84, 84), "LIP_D": (150, 50, 54), "IRIS": (110, 84, 60), "LASH": (48, 30, 30)},
    "sienna": {"SKIN": (250, 206, 180), "SKIN_D": (212, 156, 134), "BLUSH": (240, 146, 138),
               "HAIR": (104, 62, 46), "HAIR_D": (66, 38, 32), "HAIR_L": (164, 106, 78),
               "LIP": (206, 78, 88), "LIP_D": (150, 46, 58), "IRIS": (92, 120, 170), "LASH": (44, 28, 34)},
    "dreamer": {"SKIN": (246, 202, 172), "SKIN_D": (208, 154, 126), "BLUSH": (238, 146, 128),
                "HAIR": (128, 78, 50), "HAIR_D": (88, 50, 34), "HAIR_L": (190, 130, 86),
                "LIP": (196, 98, 92), "LIP_D": (146, 62, 60), "IRIS": (70, 130, 170), "LASH": (50, 30, 24)},
    "nightshift": {"SKIN": (250, 208, 182), "SKIN_D": (216, 160, 136), "BLUSH": (244, 140, 140),
                   "HAIR": (150, 66, 60), "HAIR_D": (104, 40, 46), "HAIR_L": (205, 112, 84),
                   "LIP": (225, 60, 90), "LIP_D": (165, 30, 60), "IRIS": (40, 130, 150), "LASH": (70, 30, 34)},
    "nick": {"SKIN": (244, 200, 170), "SKIN_D": (206, 150, 120), "BLUSH": (236, 146, 126),
             "HAIR": (92, 62, 44), "HAIR_D": (66, 44, 32), "HAIR_L": (130, 92, 64),
             "LIP": (198, 106, 96), "LIP_D": (148, 70, 62), "IRIS": (120, 90, 60), "LASH": (78, 52, 36)},
    "joe": {"SKIN": (240, 196, 164), "SKIN_D": (202, 146, 114), "BLUSH": (232, 142, 120),
            "HAIR": (84, 58, 42), "HAIR_D": (60, 40, 30), "HAIR_L": (124, 88, 62),
            "LIP": (196, 104, 94), "LIP_D": (146, 68, 60), "IRIS": (110, 84, 58), "LASH": (74, 50, 34)},
    "justin": {"SKIN": (250, 210, 184), "SKIN_D": (216, 164, 138), "BLUSH": (240, 150, 134),
               "HAIR": (240, 214, 140), "HAIR_D": (196, 158, 86), "HAIR_L": (255, 244, 200),
               "LIP": (205, 110, 100), "LIP_D": (155, 72, 66), "IRIS": (90, 140, 175), "LASH": (90, 62, 40)},
    "jc": {"SKIN": (246, 204, 176), "SKIN_D": (210, 156, 128), "BLUSH": (238, 148, 130),
           "HAIR": (120, 82, 52), "HAIR_D": (86, 58, 36), "HAIR_L": (165, 120, 80),
           "LIP": (200, 106, 96), "LIP_D": (150, 70, 64), "IRIS": (110, 85, 60), "LASH": (80, 54, 34)},
    "frosty": {"SKIN": (246, 249, 255), "SKIN_D": (176, 200, 228), "BLUSH": (240, 140, 160),
               "EYE": (40, 42, 58), "IRIS": (70, 74, 90), "LASH": (40, 42, 58),
               "LIP": (206, 54, 84), "LIP_D": (150, 30, 56), "MOUTH": (120, 24, 44), "TEETH": (240, 120, 140),
               "TONGUE": (240, 120, 140)},     # user 2026-12-07: black coal mouth / hat read as a scary skull on LEDs
    "classic": {},
    "cure": {"SKIN": (250, 240, 236), "SKIN_D": (206, 192, 204), "BLUSH": (250, 228, 228),
             "HAIR": (58, 50, 78), "HAIR_D": (34, 28, 48), "HAIR_L": (112, 100, 146),
             "LIP": (222, 28, 58), "LIP_D": (160, 14, 40), "MOUTH": (96, 10, 26), "IRIS": (70, 110, 170),
             "LASH": (40, 30, 56)},
    "cure_flat": {"SKIN": (250, 228, 200), "SKIN_D": (220, 186, 156), "BLUSH": (250, 228, 200),
                  "HAIR": (52, 42, 96), "HAIR_D": (34, 26, 66), "HAIR_L": (118, 104, 182),
                  "LIP": (230, 30, 50), "LIP_D": (170, 14, 36), "MOUTH": (100, 10, 28), "IRIS": (80, 130, 200),
                  "LASH": (40, 30, 70)},
    "glam": {"SKIN": (250, 250, 252), "SKIN_D": (196, 204, 222), "BLUSH": (250, 250, 252),
             "HAIR": (36, 30, 44), "HAIR_D": (18, 14, 24), "HAIR_L": (84, 76, 104),
             "LIP": (214, 20, 36), "LIP_D": (150, 10, 24), "MOUTH": (90, 10, 20), "IRIS": (60, 120, 200),
             "LASH": (20, 16, 26)},
    "metal": {"SKIN": (240, 200, 172), "SKIN_D": (200, 150, 122), "BLUSH": (232, 146, 128),
              "HAIR": (44, 36, 40), "HAIR_D": (24, 20, 24), "HAIR_L": (96, 84, 96),
              "LIP": (190, 100, 96), "LIP_D": (140, 66, 62), "IRIS": (110, 80, 140), "LASH": (30, 24, 28)},
    "opalite": {"HAIR": (150, 85, 45), "HAIR_D": (95, 50, 25), "HAIR_L": (205, 135, 80)},
    "rescue": {"SKIN": (226, 176, 140), "SKIN_D": (190, 136, 104), "BLUSH": (235, 140, 120),
              "HAIR": (62, 40, 30), "HAIR_D": (40, 26, 20), "HAIR_L": (100, 68, 50),
              "LIP": (205, 105, 95), "LIP_D": (150, 70, 65), "IRIS": (70, 160, 90), "LASH": (40, 26, 18)},
    "babybieber": {"SKIN": (250, 212, 186), "SKIN_D": (216, 166, 138), "BLUSH": (242, 150, 134),
               "HAIR": (128, 84, 46), "HAIR_D": (84, 52, 28), "HAIR_L": (178, 126, 72),
               "LIP": (208, 116, 108), "LIP_D": (158, 78, 70), "IRIS": (130, 96, 60), "LASH": (70, 46, 28)},
    "bieber": {"SKIN": (248, 208, 182), "SKIN_D": (212, 162, 134), "BLUSH": (238, 150, 132),
               "HAIR": (236, 210, 150), "HAIR_D": (190, 150, 90), "HAIR_L": (255, 246, 214),
               "LIP": (205, 112, 104), "LIP_D": (155, 74, 68), "IRIS": (120, 92, 60), "LASH": (96, 70, 44)},
    "worker": {"SKIN": (236, 186, 150), "SKIN_D": (196, 140, 106), "BLUSH": (235, 145, 120),
               "HAIR": (90, 60, 40), "HAIR_D": (60, 40, 26), "HAIR_L": (130, 90, 60),
               "LIP": (200, 95, 85), "LIP_D": (150, 62, 56), "IRIS": (80, 110, 150)},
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
    "warren": {"SKIN": (250, 208, 178), "SKIN_D": (212, 158, 130), "BLUSH": (240, 148, 130),
               "HAIR": (134, 92, 56), "HAIR_D": (92, 60, 36), "HAIR_L": (190, 142, 92),
               "LIP": (208, 108, 100), "LIP_D": (156, 72, 68), "IRIS": (100, 140, 160), "LASH": (52, 34, 22)},
    "warren2": {"SKIN": (252, 210, 180), "SKIN_D": (218, 164, 134), "BLUSH": (244, 164, 142),
                "HAIR": (158, 108, 58), "HAIR_D": (104, 68, 36), "HAIR_L": (218, 168, 100),
                "LIP": (214, 122, 112), "LIP_D": (156, 72, 68), "IRIS": (96, 146, 186), "LASH": (70, 46, 28)},
    "warren2red": {"SKIN": (252, 210, 180), "SKIN_D": (218, 164, 134), "BLUSH": (244, 164, 142),
                "HAIR": (158, 108, 58), "HAIR_D": (104, 68, 36), "HAIR_L": (218, 168, 100),
                "LIP": (214, 122, 112), "LIP_D": (156, 72, 68), "IRIS": (96, 146, 186), "LASH": (70, 46, 28)},
    "alex2": {"SKIN": (250, 210, 185), "SKIN_D": (220, 165, 140), "BLUSH": (240, 155, 140),
              "HAIR": (95, 62, 38), "HAIR_D": (60, 38, 24), "HAIR_L": (165, 120, 75),
              "LIP": (210, 120, 115), "LIP_D": (160, 80, 80), "IRIS": (110, 140, 165), "LASH": (40, 25, 15)},
    "pitbull": {"SKIN": (225, 170, 130), "SKIN_D": (185, 130, 95), "BLUSH": (215, 140, 110),
                "HAIR": (45, 35, 30), "HAIR_D": (30, 22, 20), "HAIR_L": (255, 235, 215),
                "LIP": (175, 95, 85), "LIP_D": (130, 65, 60), "IRIS": (90, 60, 35), "LASH": (30, 20, 15)},
    "will": {"SKIN": (140, 90, 60), "SKIN_D": (104, 64, 40), "BLUSH": (140, 90, 60),
             "HAIR": (30, 22, 18), "HAIR_D": (18, 13, 10), "HAIR_L": (70, 55, 45),
             "LIP": (120, 66, 56), "LIP_D": (90, 46, 40), "IRIS": (60, 38, 24), "LASH": (20, 14, 10)},
    "cupid": {"SKIN": (170, 106, 66), "SKIN_D": (126, 76, 46), "BLUSH": (170, 106, 66),
              "HAIR": (70, 48, 38), "HAIR_D": (56, 38, 30), "HAIR_L": (140, 240, 140), "EYE": (60, 40, 30),
              "LIP": (190, 84, 76), "LIP_D": (140, 56, 52), "IRIS": (90, 58, 36), "LASH": (60, 40, 30)},
    "flo": {"SKIN": (150, 96, 62), "SKIN_D": (112, 68, 42), "BLUSH": (150, 96, 62),
            "HAIR": (36, 24, 18), "HAIR_D": (24, 16, 12), "HAIR_L": (210, 170, 135),
            "LIP": (130, 70, 60), "LIP_D": (96, 48, 42), "IRIS": (70, 45, 28), "LASH": (24, 16, 12)},
    "brandon2": {"SKIN": (248, 208, 182), "SKIN_D": (215, 165, 140), "BLUSH": (238, 150, 135),
                 "HAIR": (38, 30, 28), "HAIR_D": (20, 16, 15), "HAIR_L": (95, 80, 75),
                 "LIP": (200, 105, 100), "LIP_D": (150, 70, 70), "IRIS": (95, 75, 55), "LASH": (25, 18, 15)},
    "brandon": {"SKIN": (248, 208, 182), "SKIN_D": (215, 165, 140), "BLUSH": (238, 150, 135),
                "HAIR": (38, 30, 28), "HAIR_D": (20, 16, 15), "HAIR_L": (95, 80, 75),
                "LIP": (200, 105, 100), "LIP_D": (150, 70, 70), "IRIS": (95, 75, 55), "LASH": (25, 18, 15)},
    "carly": {"SKIN": (252, 214, 196), "SKIN_D": (222, 170, 150), "BLUSH": (245, 150, 150),
              "HAIR": (240, 175, 185), "HAIR_D": (205, 125, 145), "HAIR_L": (255, 225, 220),
              "LIP": (215, 70, 90), "LIP_D": (160, 40, 60), "IRIS": (90, 140, 180), "LASH": (40, 25, 25)},
    "carlyrun": {"SKIN": (252, 216, 198), "SKIN_D": (222, 172, 152), "BLUSH": (240, 150, 145),
                 "HAIR": (120, 78, 48), "HAIR_D": (82, 52, 32), "HAIR_L": (172, 120, 78),
                 "LIP": (210, 110, 110), "LIP_D": (160, 72, 76), "IRIS": (110, 160, 200), "LASH": (40, 26, 20)},
    "mariah": {"SKIN": (245, 205, 175), "SKIN_D": (210, 160, 130), "BLUSH": (240, 150, 140),
               "HAIR": (225, 180, 110), "HAIR_D": (175, 125, 65), "HAIR_L": (255, 230, 170),
               "LIP": (205, 80, 90), "LIP_D": (150, 45, 60), "IRIS": (110, 80, 50), "LASH": (40, 25, 15)},
    "jason": {"SKIN": (248, 205, 178), "SKIN_D": (212, 160, 132), "BLUSH": (238, 150, 130),
              "HAIR": (125, 90, 60), "HAIR_D": (85, 60, 40), "HAIR_L": (170, 130, 90),
              "LIP": (200, 110, 100), "LIP_D": (150, 75, 70), "IRIS": (110, 140, 160), "LASH": (40, 28, 20)},
    "kristen": {"SKIN": (252, 212, 190), "SKIN_D": (220, 168, 145), "BLUSH": (245, 150, 145),
                "HAIR": (245, 228, 185), "HAIR_D": (205, 180, 130), "HAIR_L": (255, 250, 230),
                "LIP": (215, 75, 85), "LIP_D": (160, 45, 55), "IRIS": (70, 150, 90), "LASH": (40, 28, 20)},
    "anna": {"SKIN": (252, 214, 192), "SKIN_D": (222, 170, 148), "BLUSH": (245, 145, 140),
             "HAIR": (170, 88, 48), "HAIR_D": (118, 56, 28), "HAIR_L": (212, 138, 88),
             "LIP": (215, 85, 95), "LIP_D": (160, 50, 60), "IRIS": (40, 160, 165), "LASH": (60, 30, 20)},
    "snc": {"SKIN": (245, 205, 178), "SKIN_D": (210, 158, 132), "BLUSH": (235, 150, 130),
            "HAIR": (45, 32, 26), "HAIR_D": (25, 18, 15), "HAIR_L": (100, 78, 62),
            "LIP": (195, 105, 95), "LIP_D": (145, 70, 65), "IRIS": (90, 65, 45), "LASH": (25, 18, 15)},
    "decor": {"SKIN": (250, 208, 180), "SKIN_D": (215, 160, 132), "BLUSH": (240, 150, 132),
              "HAIR": (165, 120, 70), "HAIR_D": (110, 75, 40), "HAIR_L": (210, 170, 110),
              "LIP": (200, 108, 98), "LIP_D": (150, 72, 66), "IRIS": (95, 130, 160), "LASH": (40, 28, 18)},
    "garth": {"SKIN": (245, 198, 170), "SKIN_D": (208, 152, 122), "BLUSH": (235, 148, 128),
              "HAIR": (95, 68, 45), "HAIR_D": (62, 44, 30), "HAIR_L": (130, 95, 65),
              "LIP": (192, 100, 92), "LIP_D": (142, 64, 58), "IRIS": (80, 120, 165), "LASH": (35, 24, 18)},
    "gene": {"SKIN": (246, 204, 172), "SKIN_D": (210, 156, 124), "BLUSH": (238, 150, 130),
             "HAIR": (92, 62, 40), "HAIR_D": (64, 42, 28), "HAIR_L": (128, 92, 62),
             "LIP": (196, 92, 88), "LIP_D": (146, 60, 58), "IRIS": (90, 120, 150), "LASH": (52, 36, 26)},
    "kirstin": {"SKIN": (238, 190, 160), "SKIN_D": (200, 145, 115), "BLUSH": (235, 140, 125),
                "HAIR": (190, 140, 80), "HAIR_D": (120, 80, 40), "HAIR_L": (240, 205, 140),
                "LIP": (200, 70, 80), "LIP_D": (150, 40, 50), "IRIS": (95, 65, 40), "LASH": (40, 26, 18)},
    "scott": {"SKIN": (248, 206, 180), "SKIN_D": (214, 162, 136), "BLUSH": (238, 150, 132),
              "HAIR": (220, 190, 120), "HAIR_D": (160, 125, 70), "HAIR_L": (250, 235, 180),
              "LIP": (196, 100, 92), "LIP_D": (146, 66, 60), "IRIS": (90, 135, 175), "LASH": (70, 50, 30)},
    "cowboy": {"SKIN": (245, 200, 165), "SKIN_D": (205, 150, 115), "BLUSH": (235, 145, 120),
               "HAIR": (110, 75, 45), "HAIR_D": (75, 50, 30), "HAIR_L": (150, 110, 70),
               "LIP": (190, 95, 85), "LIP_D": (140, 60, 55), "IRIS": (85, 65, 45), "LASH": (35, 22, 15)},
    "santa": {"SKIN": (160, 100, 62), "SKIN_D": (120, 72, 44), "BLUSH": (190, 110, 78),
              "HAIR": (238, 238, 244), "HAIR_D": (196, 198, 212), "HAIR_L": (255, 255, 255),
              "LIP": (205, 62, 66), "LIP_D": (150, 40, 44), "MOUTH": (120, 30, 36), "TONGUE": (232, 112, 122),
              "EYE": (64, 44, 32), "IRIS": (110, 74, 44), "LASH": (238, 238, 244)},
    "curly": {"SKIN": (205, 125, 72), "SKIN_D": (165, 92, 52), "BLUSH": (220, 112, 84),
              "HAIR": (78, 58, 54), "HAIR_D": (52, 38, 36), "HAIR_L": (140, 112, 104),
              "LIP": (175, 62, 52), "LIP_D": (125, 40, 36), "MOUTH": (112, 26, 32), "TONGUE": (236, 112, 122),
              "EYE": (150, 128, 112), "IRIS": (70, 44, 30), "LASH": (60, 44, 40)},
    "sia": {"SKIN": (250, 212, 190), "SKIN_D": (218, 166, 142), "BLUSH": (245, 145, 150),
            "HAIR": (250, 244, 222), "HAIR_D": (205, 196, 170), "HAIR_L": (255, 255, 248),
            "LIP": (215, 30, 55), "LIP_D": (150, 15, 35), "IRIS": (90, 130, 170), "LASH": (40, 28, 24)},
    "babylon": {"SKIN": (176, 108, 64), "SKIN_D": (132, 78, 44), "BLUSH": (204, 112, 80),
                "HAIR": (110, 70, 50), "HAIR_D": (74, 46, 34), "HAIR_L": (168, 120, 84),
                "LIP": (196, 70, 70), "LIP_D": (140, 44, 44), "MOUTH": (112, 26, 32), "TONGUE": (236, 112, 122),
                "EYE": (150, 128, 112), "IRIS": (70, 44, 30), "LASH": (96, 60, 44)},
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


def carlyrun_extras(im: Image.Image):
    """Carly Rae Jepsen, 'Run Away With Me' (the user's photo, 2026-12-22): long straight chestnut hair with a full
    fringe and lighter strands, blue-grey eyes, a soft rose lip, a dark top (charcoal - black is an unlit LED) with a
    big gold chain necklace."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x, y in ((cx - 14, 17), (cx + 13, 17), (cx - 15, 23), (cx + 14, 23), (cx - 13, 28), (cx + 12, 28),
                 (cx - 6, 3), (cx + 4, 2)):
        d.point((x, y), fill=HAIR_L)                       # lighter strands in the long straight hair
    top, gold, gold_l = (70, 66, 80), (205, 160, 60), (250, 215, 120)
    d.rectangle([cx - 11, 31, cx + 10, 31], fill=top)      # dark top
    d.point((cx - 4, 30), fill=gold)                       # gold chain links round the neck
    d.point((cx + 3, 30), fill=gold)
    for x in (cx - 3, cx - 1, cx + 1):
        d.point((x, 31), fill=gold_l)
    for x in (cx - 2, cx, cx + 2):
        d.point((x, 31), fill=gold)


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


def sia_extras(im: Image.Image):
    """Sia, 'Round and Round' (2018, Target holiday campaign; the YouTube video is one still of her in Christmas
    wrapping paper): her two-tone wig - a platinum bob cut at the jaw with the black half on her left, blunt bangs - a
    big red-and-white striped bow on top, and a red wrapping-paper neckline."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    blk, blk_l = (28, 24, 30), (80, 74, 86)
    for y in range(25, 32):                                # bob: the long hair stops at the jaw
        for x in list(range(cx - 16, cx - 9)) + list(range(cx + 9, cx + 16)):
            if 0 <= x < im.width:
                d.point((x, y), fill=(0, 0, 0))
    d.rectangle([cx - 12, 23, cx - 10, 24], fill=HAIR_D)   # the bob's ends curl in under the jaw
    d.rectangle([cx + 9, 23, cx + 11, 24], fill=HAIR_D)
    for y in range(0, 25):                                 # black half of the wig (her left = image right)
        for x in range(cx + 1, cx + 16):
            if 0 <= x < im.width and im.getpixel((x, y)) in (HAIR, HAIR_D, HAIR_L):
                d.point((x, y), fill=blk if im.getpixel((x, y)) != HAIR_L else blk_l)
    d.line([(cx + 4, 2), (cx + 7, 5)], fill=blk_l)          # sheen on the black side
    red, white, dark = (220, 20, 40), (255, 255, 255), (140, 8, 24)
    bx = cx - 6                                                         # big bow, perched on the blonde side
    d.polygon([(bx - 1, 3), (bx - 7, 0), (bx - 7, 6)], fill=red)
    d.polygon([(bx + 1, 3), (bx + 7, 0), (bx + 7, 6)], fill=red)
    for x in (bx - 5, bx - 3, bx + 3, bx + 5):                          # wrapping-paper stripes
        d.line([(x, 1), (x, 5)], fill=white)
    d.rectangle([bx - 1, 2, bx + 1, 4], fill=dark)                       # knot
    d.rectangle([cx - 9, 31, cx + 8, 31], fill=red)                      # red wrapping-paper neckline
    for x in range(cx - 8, cx + 8, 3):
        d.point((x, 31), fill=white)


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


def anna_extras(im: Image.Image):
    """Anna in the 'Do You Want to Build a Snowman?' sing-along (film clip): strawberry-blonde hair in two plaited
    braids falling in front of the shoulders, a fringe swept to one side with her platinum streak, freckles, a dark
    green bodice."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    edge = lambda x: 12 - 4 * (x - (cx - 11)) / 21         # fringe line: low on the left, high on the right
    for x in range(cx - 9, cx + 8):                        # side-swept fringe: open the forehead under the slope
        e = round(edge(x))
        for y in range(e + 1, 13):
            d.point((x, y), fill=SKIN)
        d.point((x, e + 1), fill=SKIN_D)                   # soft shadow under the fringe
    for x0 in (cx - 9, cx - 3, cx + 3):                    # strands sweeping down to the left
        d.line([(x0 + 4, 3), (x0, round(edge(x0)) - 1)], fill=HAIR_L)
    streak = (250, 238, 220)                               # the platinum streak from Elsa's ice
    d.line([(cx - 4, 0), (cx - 8, round(edge(cx - 8)))], fill=streak)
    d.line([(cx - 3, 0), (cx - 7, round(edge(cx - 7)))], fill=streak)
    for x0 in (cx - 14, cx + 10):                          # two braids, plaits alternating light / dark
        for y in range(16, 32):
            d.rectangle([x0, y, x0 + 3, y], fill=HAIR if (y // 2) % 2 else HAIR_D)
            d.point((x0 + (y % 4 if y % 4 < 4 else 0), y), fill=HAIR_L)
        d.rectangle([x0, 29, x0 + 3, 29], fill=(30, 110, 70))   # a green tie near the end
    for x, y in ((cx - 7, 21), (cx - 5, 22), (cx - 6, 20), (cx + 4, 21), (cx + 6, 22), (cx + 5, 20)):
        d.point((x, y), fill=(205, 125, 95))               # freckles over the cheeks
    green, dark = (20, 90, 55), (10, 55, 35)
    d.rectangle([cx - 9, 31, cx + 8, 31], fill=green)      # green bodice
    d.line([(cx - 3, 30), (cx + 2, 30)], fill=SKIN_D)
    d.point((cx - 1, 31), fill=dark)
    d.point((cx, 31), fill=dark)


def nightshift_extras(im: Image.Image):
    """The night-shift singer for 'Silent Night Shift' (no video: an invented character): long auburn hair, a green elf
    beanie with a raspberry cuff, big magenta headphones, a teal scarf."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    green, green_d, cuff = (70, 200, 60), (40, 140, 44), (255, 40, 110)
    d.ellipse([cx - 12, -5, cx + 11, 12], fill=green)                  # beanie
    d.rectangle([cx - 9, 9, cx + 8, 15], fill=SKIN)                   # forehead under the cuff
    for x in range(cx - 10, cx + 10):                                  # a fringe parted in the middle
        d.line([(x, 9), (x, 9 + min(3, abs(x - cx) // 3))], fill=HAIR if x % 3 else HAIR_L)
    d.rectangle([cx - 12, 6, cx + 11, 8], fill=cuff)
    for x in range(cx - 10, cx + 11, 4):                               # knit ribs
        d.line([(x, 1), (x, 5)], fill=green_d)
        d.line([(x, 6), (x, 8)], fill=(205, 20, 80))
    d.line([(cx - 13, 6), (cx - 9, 1)], fill=(230, 120, 240))          # headphone band over the beanie
    d.line([(cx - 9, 1), (cx + 8, 1)], fill=(230, 120, 240))
    d.line([(cx + 8, 1), (cx + 12, 6)], fill=(230, 120, 240))
    for x0 in (cx - 16, cx + 11):                                      # ear cups
        d.rounded_rectangle([x0, 11, x0 + 4, 20], 2, fill=(215, 30, 215))
        d.line([(x0 + 2, 13), (x0 + 2, 18)], fill=(255, 190, 255))
    d.rectangle([cx - 10, 30, cx + 9, 31], fill=(0, 158, 142))         # scarf
    for x in range(cx - 9, cx + 10, 4):
        d.point((x, 31), fill=(180, 255, 235))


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


def rescue_extras(im: Image.Image):
    """An original rescue-team kid (PAW Patrol Theme song, 2026-12-10): a yellow rescue helmet with a sky-blue paw-print
    patch, dark curls at the temples, green eyes, an orange rescue jacket with a reflective stripe. No black."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 0, cx + 15, 12], fill=(0, 0, 0))          # clear the base's crown / bangs for the helmet
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))         # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 10, 9, cx + 9, 14], fill=SKIN)                # forehead
    hel, hel_d, hel_l = (250, 200, 30), (190, 140, 10), (255, 240, 150)
    d.rectangle([cx - 10, 11, cx + 9, 15], fill=SKIN)               # forehead under the brim
    d.ellipse([cx - 12, 0, cx + 11, 14], fill=hel)                  # dome
    d.rectangle([cx - 12, 7, cx + 11, 9], fill=hel)
    d.rectangle([cx - 10, 11, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 14, 9, cx + 13, 10], fill=hel_d)              # brim
    d.line([(cx - 1, 0), (cx - 1, 8)], fill=hel_d)                  # centre ridge
    d.line([(cx - 8, 2), (cx - 10, 7)], fill=hel_l)                 # shine
    pat = (54, 168, 216)
    d.rectangle([cx + 3, 3, cx + 8, 8], fill=pat)                   # paw-print patch
    for x, y in ((cx + 4, 4), (cx + 7, 4)):
        d.point((x, y), fill=(255, 255, 255))
    d.rectangle([cx + 5, 6, cx + 6, 7], fill=(255, 255, 255))
    for x, y in ((cx - 11, 12), (cx - 11, 14), (cx - 10, 13), (cx + 10, 12), (cx + 10, 14), (cx + 9, 13)):
        d.point((x, y), fill=HAIR)                                  # curls under the brim
    d.rectangle([cx - 11, 15, cx - 10, 17], fill=HAIR_D)
    d.rectangle([cx + 9, 15, cx + 10, 17], fill=HAIR_D)
    d.line([(cx - 7, 13), (cx - 4, 13)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 13), (cx + 6, 13)], fill=HAIR_D)
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    jac, jac_d = (240, 110, 30), (170, 70, 15)
    d.rectangle([cx - 13, 30, cx + 12, 31], fill=jac)               # orange jacket
    d.line([(cx - 13, 31), (cx + 12, 31)], fill=jac_d)
    d.line([(cx - 12, 30), (cx - 7, 30)], fill=(220, 230, 235))     # reflective stripe
    d.line([(cx + 6, 30), (cx + 11, 30)], fill=(220, 230, 235))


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


def worker_extras(im: Image.Image):
    """One More Time (2026): the dancing construction worker - orange hard hat (dome, brim, ridge), short hair,
    clean-shaven, blue work shirt collar under a hi-vis vest."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 11, 10, cx + 10, 12], fill=SKIN)              # forehead under the hat
    d.line([(cx - 10, 13), (cx + 9, 13)], fill=SKIN)
    for x in range(cx - 10, cx + 10):                               # the hair crown's bottom edge between the eyes
        if im.getpixel((x, 14))[:3] == HAIR:
            d.point((x, 14), fill=SKIN)
    d.rectangle([cx - 11, 10, cx - 10, 16], fill=HAIR_D)            # short sideburns
    d.rectangle([cx + 9, 10, cx + 10, 16], fill=HAIR_D)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    hat, hat_d, hat_l = (255, 128, 0), (200, 88, 0), (255, 190, 80)
    d.rectangle([cx - 16, 0, cx + 15, 9], fill=(0, 0, 0))
    d.pieslice([cx - 12, 0, cx + 11, 18], 180, 360, fill=hat)        # dome
    d.rectangle([cx - 15, 8, cx + 14, 10], fill=hat_d)              # brim all round
    d.line([(cx - 1, 1), (cx - 1, 7)], fill=hat_l)                  # ridge
    d.line([(cx, 1), (cx, 7)], fill=hat_l)
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    shirt, vest, stripe = (48, 96, 200), (205, 255, 20), (220, 228, 236)
    d.rectangle([cx - 12, 30, cx + 11, 31], fill=shirt)             # collar
    d.rectangle([cx - 12, 30, cx - 7, 31], fill=vest)               # vest straps
    d.rectangle([cx + 6, 30, cx + 11, 31], fill=vest)
    d.point((cx - 9, 31), fill=stripe)
    d.point((cx + 8, 31), fill=stripe)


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


def garth_extras(im: Image.Image):
    """Garth Brooks in 'The Thunder Rolls' video: a black felt cowboy hat (rim-lit blue by the stage rain), short brown
    hair at the temples, clean-shaven, a blue denim shirt collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))          # clear the base's crown / bangs for the hat
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))         # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 10, 10, cx + 9, 13], fill=SKIN)               # forehead under the brim
    hat, hat_l, rim = (38, 38, 50), (80, 84, 110), (92, 142, 224)
    for y, (l, r) in enumerate([(-5, 4), (-6, 5), (-7, 6), (-7, 6), (-8, 7), (-8, 7), (-8, 7)], start=1):
        d.line([(cx + l, y), (cx + r, y)], fill=hat)                # crown, narrower at the top
    d.point((cx - 1, 1), fill=(0, 0, 0))                            # cattleman crease: a dip in the top
    d.point((cx, 1), fill=(0, 0, 0))
    d.line([(cx - 3, 2), (cx - 3, 4)], fill=(20, 20, 28))           # side pinches
    d.line([(cx + 2, 2), (cx + 2, 4)], fill=(20, 20, 28))
    d.line([(cx - 7, 3), (cx - 7, 6)], fill=hat_l)                  # rim light on the crown edge
    d.line([(cx - 8, 7), (cx + 7, 7)], fill=(20, 20, 28))           # band
    d.rectangle([cx - 14, 8, cx + 13, 9], fill=hat)                 # wide brim, ends curled up
    for x, y in ((cx - 15, 7), (cx - 16, 6), (cx - 16, 5), (cx + 14, 7), (cx + 15, 6), (cx + 15, 5)):
        d.point((x, y), fill=hat)
    d.line([(cx - 14, 8), (cx - 4, 8)], fill=rim)                   # blue rim light on the left of the brim
    d.point((cx - 15, 7), fill=rim)
    d.point((cx - 16, 6), fill=rim)
    d.line([(cx - 15, 10), (cx + 14, 10)], fill=SKIN_D)             # brim shadow on the brow
    d.rectangle([cx - 11, 11, cx - 10, 16], fill=HAIR_D)            # short sideburns
    d.rectangle([cx + 9, 11, cx + 10, 16], fill=HAIR_D)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    shirt, shirt_l = (60, 95, 160), (110, 150, 210)
    d.rectangle([cx - 12, 31, cx + 11, 31], fill=shirt)             # denim shirt
    d.point((cx - 3, 30), fill=shirt_l)                             # collar points
    d.point((cx + 2, 30), fill=shirt_l)


def gene_extras(im: Image.Image):
    """Gene Autry, the singing cowboy, from his Christmas photo (user 2026-12-07, heavens-gates.com Frosty page): a pale
    cream cowboy hat with a pinched crown, dark slicked hair at the temples, clean-shaven with a big toothy grin; outfit
    from the user's cartoon of him (Instagram): a red western shirt with white scroll piping, white collar edges and a
    knotted navy neckerchief. No black (an unlit LED)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))          # clear the base's crown / bangs for the hat
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))         # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 9, 10, cx + 8, 15], fill=SKIN)                # forehead under the brim (covers the base crown)
    hat, hat_d, hat_l = (236, 222, 190), (178, 162, 130), (250, 244, 226)     # cream felt
    for y, (l, r) in enumerate([(-4, 3), (-6, 5), (-7, 6), (-7, 6), (-8, 7), (-8, 7)], start=0):
        d.line([(cx + l, y), (cx + r, y)], fill=hat)                # tall crown
    d.line([(cx - 1, 0), (cx, 0)], fill=hat_d)                      # the centre dent on top
    d.line([(cx - 6, 2), (cx - 6, 4)], fill=hat_l)                  # light on the left of the crown
    d.line([(cx - 8, 5), (cx + 7, 5)], fill=hat_d)                  # thin band
    d.rectangle([cx - 14, 6, cx + 13, 7], fill=hat)                 # wide brim, rolled up at the sides
    for x, y in ((cx - 15, 5), (cx - 15, 6), (cx - 16, 4), (cx - 16, 5),       # short, thick upturned ends
                 (cx + 14, 5), (cx + 14, 6), (cx + 15, 4), (cx + 15, 5)):
        d.point((x, y), fill=hat)
    d.line([(cx - 13, 8), (cx + 12, 8)], fill=hat_d)                # underside of the brim
    d.line([(cx - 11, 9), (cx + 10, 9)], fill=SKIN_D)               # brim shadow on the brow
    d.rectangle([cx - 10, 11, cx - 10, 25], fill=SKIN_D)            # no side locks: the jaw edge
    d.rectangle([cx + 9, 11, cx + 9, 25], fill=SKIN_D)
    d.rectangle([cx - 11, 10, cx - 10, 14], fill=HAIR)              # short dark hair at the temples
    d.rectangle([cx + 9, 10, cx + 10, 14], fill=HAIR)
    d.rectangle([cx - 11, 15, cx - 11, 25], fill=(0, 0, 0))
    d.rectangle([cx + 10, 15, cx + 10, 25], fill=(0, 0, 0))
    d.line([(cx - 8, 11), (cx - 4, 11)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 11), (cx + 7, 11)], fill=HAIR_D)
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    red, red_d, white, navy, navy_l = (206, 40, 52), (150, 26, 38), (246, 242, 230), (36, 56, 130), (70, 96, 170)
    d.rectangle([cx - 16, 29, cx + 15, 31], fill=red)                # red western shirt
    d.line([(cx - 4, 28), (cx - 1, 31)], fill=white)                 # collar edges
    d.line([(cx + 3, 28), (cx, 31)], fill=white)
    d.point((cx - 5, 29), fill=red_d)
    d.point((cx + 4, 29), fill=red_d)
    for x0, sgn in ((cx - 13, 1), (cx + 12, -1)):                    # white scroll piping on the yoke
        d.point((x0, 30), fill=white)
        d.point((x0 + sgn, 29), fill=white)
        d.point((x0 + 2 * sgn, 30), fill=white)
        d.point((x0 + 3 * sgn, 31), fill=white)
        d.point((x0 + 4 * sgn, 30), fill=white)
    d.rectangle([cx - 2, 28, cx + 1, 29], fill=navy)                 # knotted navy neckerchief
    d.polygon([(cx - 2, 30), (cx + 1, 30), (cx, 31), (cx - 1, 31)], fill=navy)
    d.point((cx - 1, 28), fill=navy_l)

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


def warren_extras(im: Image.Image):
    """Alex Warren in the 'Ordinary' video: short curly brown hair, a close reddish-brown beard, the cream denim
    jacket (collar, a button) over a cream tee."""
    man_extras(im, beard=(150, 96, 62), quiff=1, collar=(236, 226, 196))
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for k, x in enumerate(range(cx - 10, cx + 10, 3)):               # curls: a bumpy crown with lit tops
        y = (5, 3, 1, 0, 1, 3, 5)[k]
        d.ellipse([x, y, x + 3, y + 3], fill=HAIR if k % 2 else HAIR_D)
        d.point((x + 1, y + 1), fill=HAIR_L)
    d.rectangle([cx - 9, 8, cx + 8, 14], fill=SKIN)                  # forehead under the curls
    for x in (cx - 8, cx - 4, cx + 1, cx + 5):                       # curl ends over the hair line
        d.line([(x, 8), (x + 1, 8)], fill=HAIR_D)
    d.line([(cx - 8, 10), (cx - 4, 10)], fill=HAIR_D)                # brows
    d.line([(cx + 3, 10), (cx + 7, 10)], fill=HAIR_D)
    d.polygon([(cx - 14, 31), (cx - 9, 28), (cx - 5, 31)], fill=(236, 226, 196))    # jacket collar points
    d.polygon([(cx + 13, 31), (cx + 8, 28), (cx + 4, 31)], fill=(236, 226, 196))
    d.line([(cx - 9, 28), (cx - 5, 31)], fill=(190, 176, 142))
    d.line([(cx + 8, 28), (cx + 4, 31)], fill=(190, 176, 142))


def warren2_extras(im: Image.Image, top=(236, 226, 196), top_d=(190, 176, 142)):
    """Alex Warren, second try (user 2026-12-23, against a press photo): loose golden-brown curls standing up off the
    head, ears showing, a slimmer jaw and a short sandy beard that lets the skin through instead of a solid one."""
    im.paste((0, 0, 0, 0), (0, 0, im.width, im.height))
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    beard, thin = (142, 90, 50), (184, 128, 86)                    # a shade darker (user: it vanished on the house)
    d.rectangle([cx - 4, 26, cx + 3, 31], fill=SKIN_D)                                       # neck
    d.polygon([(cx - 15, 31), (cx - 10, 29), (cx - 5, 28), (cx + 4, 28), (cx + 9, 29), (cx + 14, 31)], fill=top)
    d.line([(cx - 5, 28), (cx - 1, 31)], fill=top_d)
    d.line([(cx + 4, 28), (cx, 31)], fill=top_d)
    for x in (cx - 11, cx + 9):                                                             # ears
        d.rectangle([x, 14, x + 1, 18], fill=SKIN_D)
    half = {**{y: 9 for y in range(6, 22)}, 22: 9, 23: 8, 24: 8, 25: 7, 26: 7, 27: 6, 28: 5, 29: 3}
    for y, h in half.items():
        d.line([(cx - h, y), (cx + h - 1, y)], fill=SKIN)
        if y >= 18:                                                                         # the beard follows the jaw
            w = 1 if y < 21 else 2 if y < 27 else h
            for sx in (-1, 1):
                a = cx - h if sx < 0 else cx + h - 1
                for j in range(w):
                    d.point((a - sx * j, y), fill=beard if j < w - 1 or y >= 28 else thin)
    d.line([(cx - 4, 21), (cx + 3, 21)], fill=thin)                                         # moustache
    d.line([(cx - 5, 22), (cx - 5, 26)], fill=thin)
    d.line([(cx + 4, 22), (cx + 4, 26)], fill=thin)
    d.line([(cx - 1, 19), (cx, 19)], fill=SKIN_D)                                           # nose
    d.point((cx, 18), fill=SKIN_D)
    d.rectangle([cx - 10, 7, cx - 9, 12], fill=HAIR_D)                                      # short sides
    d.rectangle([cx + 8, 7, cx + 9, 12], fill=HAIR_D)
    d.rectangle([cx - 9, 3, cx + 8, 7], fill=HAIR_D)
    curls = ((-11, 5), (-7, 5), (-3, 4), (1, 5), (4, 4), (7, 5), (-10, 2), (-6, 1), (-1, 1), (3, 1), (6, 2), (-3, -1), (1, -1))
    for k, (x, y) in enumerate(curls):                                                      # each curl: dark rim, lit top
        d.ellipse([cx + x, y, cx + x + 4, y + 4], fill=HAIR)
        d.arc([cx + x, y, cx + x + 4, y + 4], 190, 290, fill=HAIR_L)
        d.arc([cx + x, y, cx + x + 4, y + 4], 20, 110, fill=HAIR_D)
    for x in (cx - 8, cx + 4):
        d.line([(x, 11), (x + 3, 11)], fill=HAIR_D)                                         # brows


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


def decor_extras(im: Image.Image):
    """Bob Rivers 'Decorations' video: the young man stringing up his lights - sandy-brown hair under a red Santa hat
    (white fur band, the tip flopped to the right with a white pompom), clean-shaven, a tan canvas work jacket over a
    white tank top."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))      # clear the base's crown / long-hair corners
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)          # jaw line instead of side locks
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)             # forehead
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 11, 8, cx - 10, 14], fill=HAIR)             # hair showing under the hat at the sides
    d.rectangle([cx + 9, 8, cx + 10, 14], fill=HAIR)
    d.line([(cx - 9, 9), (cx - 6, 10)], fill=HAIR_L)              # a few strands on the forehead
    d.line([(cx + 5, 9), (cx + 8, 10)], fill=HAIR_L)
    red, red_d, fur, fur_d = (215, 25, 35), (150, 10, 20), (250, 250, 245), (205, 205, 200)
    d.ellipse([cx - 11, -5, cx + 10, 8], fill=red)                # the hat's crown
    d.polygon([(cx + 2, 0), (cx + 13, 1), (cx + 15, 8), (cx + 9, 5)], fill=red)   # tip flopped to the right
    d.line([(cx + 3, 1), (cx + 12, 2)], fill=red_d)
    d.line([(cx - 6, 1), (cx - 3, 5)], fill=red_d)                # a fold
    d.rectangle([cx - 12, 6, cx + 11, 8], fill=fur)               # white fur band
    for x in range(cx - 11, cx + 11, 3):
        d.point((x, 8), fill=fur_d)
    d.ellipse([cx + 12, 7, cx + 16, 11], fill=fur)                # pompom
    d.point((cx + 15, 10), fill=fur_d)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=HAIR_D)             # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=HAIR_D)
    jacket, jacket_d, tank = (175, 135, 80), (125, 90, 50), (245, 245, 240)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=jacket)          # tan work jacket
    d.line([(cx - 13, 30), (cx - 6, 31)], fill=jacket_d)
    d.line([(cx + 12, 30), (cx + 5, 31)], fill=jacket_d)
    d.rectangle([cx - 4, 30, cx + 3, 31], fill=tank)              # white tank top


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


def will_extras(im: Image.Image):
    """I Gotta Feeling (2026): the lead singer getting ready in the video - close-cropped black hair with a sharp
    hairline, a short goatee + moustache, black tank-top straps over bare shoulders and a thin neon-green chain."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))         # no long hair
    d.ellipse([cx - 11, 6, cx + 10, 31], fill=SKIN_D)              # face + jaw
    d.ellipse([cx - 11, 5, cx + 10, 29], fill=SKIN)
    d.ellipse([cx - 12, 0, cx + 11, 14], fill=HAIR)                # close crop
    d.ellipse([cx - 10, 6, cx + 9, 20], fill=SKIN)                 # forehead, sharp hairline
    d.rectangle([cx - 11, 8, cx - 10, 14], fill=HAIR_D)            # temples
    d.rectangle([cx + 9, 8, cx + 10, 14], fill=HAIR_D)
    d.line([(cx - 5, 1), (cx + 2, 1)], fill=HAIR_L)                # a little sheen on the crop
    d.ellipse([cx - 13, 14, cx - 10, 19], fill=SKIN_D)             # ears
    d.ellipse([cx + 9, 14, cx + 12, 19], fill=SKIN_D)
    d.line([(cx - 7, 12), (cx - 3, 11)], fill=HAIR_D)              # brows
    d.line([(cx + 2, 11), (cx + 6, 12)], fill=HAIR_D)
    d.point((cx, 20), fill=SKIN_D)                                 # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=HAIR)                # moustache
    d.line([(cx - 5, 23), (cx - 5, 25)], fill=HAIR)
    d.line([(cx + 4, 23), (cx + 4, 25)], fill=HAIR)
    d.rectangle([cx - 3, 27, cx + 2, 29], fill=HAIR)               # goatee
    d.line([(cx - 2, 30), (cx + 1, 30)], fill=HAIR_D)
    tank, tank_l = (22, 22, 26), (60, 60, 70)
    d.rectangle([cx - 16, 30, cx + 15, 31], fill=SKIN_D)           # shoulders
    d.rectangle([cx - 11, 30, cx - 8, 31], fill=tank)              # tank-top straps
    d.rectangle([cx + 7, 30, cx + 10, 31], fill=tank)
    d.rectangle([cx - 7, 31, cx + 6, 31], fill=tank)
    d.line([(cx - 11, 30), (cx - 8, 30)], fill=tank_l)
    d.line([(cx + 7, 30), (cx + 10, 30)], fill=tank_l)
    for x in range(cx - 5, cx + 5):                                # neon-green chain
        d.point((x, 30), fill=(57, 255, 20) if x % 2 else (24, 150, 10))


def cupid_extras(im: Image.Image):
    """'Cupid Shuffle' video: the bright green cap with a white badge, short goatee, green polo and a thin gold chain."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))         # no long hair
    d.ellipse([cx - 11, 6, cx + 10, 31], fill=SKIN_D)              # face + jaw
    d.ellipse([cx - 11, 5, cx + 10, 29], fill=SKIN)
    d.ellipse([cx - 13, 14, cx - 10, 19], fill=SKIN_D)             # ears
    d.ellipse([cx + 9, 14, cx + 12, 19], fill=SKIN_D)
    cap, cap_d, cap_l = (20, 191, 20), (10, 130, 24), HAIR_L
    d.ellipse([cx - 12, -1, cx + 11, 17], fill=cap)                # cap crown
    d.rectangle([cx - 10, 11, cx + 9, 18], fill=SKIN)
    d.rectangle([cx - 13, 8, cx + 12, 10], fill=cap_d)             # the brim, straight on
    d.line([(cx - 11, 8), (cx + 10, 8)], fill=cap_l)
    d.rectangle([cx - 2, 3, cx + 1, 6], fill=(255, 255, 255))      # badge
    d.line([(cx - 8, 12), (cx - 4, 12)], fill=HAIR)                # brows
    d.line([(cx + 3, 12), (cx + 7, 12)], fill=HAIR)
    d.point((cx, 20), fill=SKIN_D)                                 # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=HAIR)                # moustache
    d.rectangle([cx - 3, 28, cx + 2, 29], fill=HAIR)               # goatee
    d.rectangle([cx - 17, 30, cx + 16, 31], fill=cap)              # polo
    d.line([(cx - 5, 30), (cx + 4, 30)], fill=(255, 200, 40))      # chain


def flo_extras(im: Image.Image):
    """Flo Rida 'My House' video: shaved head with a shine, thin moustache and chin strap, white robe collar and a
    heavy gold chain (the sunglasses go on after the eyes: flo_glasses)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([0, 0, im.width - 1, 31], fill=(0, 0, 0))         # no hair
    d.ellipse([cx - 11, 6, cx + 10, 31], fill=SKIN_D)              # face + jaw
    d.ellipse([cx - 11, 5, cx + 10, 29], fill=SKIN)
    d.ellipse([cx - 12, 0, cx + 11, 20], fill=SKIN)                # round shaved skull
    d.ellipse([cx - 13, 14, cx - 10, 19], fill=SKIN_D)             # ears
    d.ellipse([cx + 9, 14, cx + 12, 19], fill=SKIN_D)
    d.line([(cx - 6, 2), (cx - 2, 1)], fill=HAIR_L)                # scalp shine
    d.point((cx - 7, 3), fill=HAIR_L)
    d.point((cx, 20), fill=SKIN_D)                                 # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.line([(cx - 4, 22), (cx + 3, 22)], fill=HAIR)               # thin moustache
    d.line([(cx - 9, 22), (cx - 4, 29)], fill=HAIR_D)              # chin strap
    d.line([(cx + 8, 22), (cx + 3, 29)], fill=HAIR_D)
    d.line([(cx - 3, 29), (cx + 2, 29)], fill=HAIR_D)
    robe, gold, gold_d = (250, 250, 248), (255, 200, 40), (190, 130, 20)
    d.rectangle([cx - 16, 30, cx + 15, 31], fill=robe)            # white robe
    d.rectangle([cx - 5, 30, cx + 4, 31], fill=SKIN_D)             # open collar
    for x in range(cx - 6, cx + 6):                                # gold chain
        d.point((x, 31 if abs(x - cx + 0.5) < 4 else 30), fill=gold if x % 2 else gold_d)


def flo_glasses(im: Image.Image):
    """Black wraparound sunglasses with a white glint (drawn over the eyes)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    lens = (12, 12, 16)
    d.rounded_rectangle([cx - 10, 12, cx - 2, 19], 2, fill=lens)
    d.rounded_rectangle([cx + 1, 12, cx + 9, 19], 2, fill=lens)
    d.line([(cx - 2, 13), (cx + 1, 13)], fill=lens)
    d.line([(cx - 11, 13), (cx - 10, 13)], fill=lens)
    d.line([(cx + 9, 13), (cx + 10, 13)], fill=lens)
    d.line([(cx - 8, 13), (cx - 6, 13)], fill=(230, 240, 255))       # glints
    d.point((cx + 3, 13), fill=(230, 240, 255))
    d.point((cx + 4, 13), fill=(150, 170, 200))


def frosty_extras(im: Image.Image):
    """Gene Autry 'Frosty The Snowman' (the 2026 animated video): Frosty himself sings - a round snow head with a pale
    blue shadow, pink cheeks, a little carrot nose, his black top hat with a holly sprig (two leaves, red berries) and
    the red-and-white striped scarf."""
    d = ImageDraw.Draw(im)
    W = im.width
    cx = W // 2
    d.rectangle([0, 0, W - 1, im.height - 1], fill=(0, 0, 0))
    d.ellipse([cx - 12, 7, cx + 11, 31], fill=SKIN_D)              # snow head, blue shade low and right
    d.ellipse([cx - 12, 6, cx + 10, 29], fill=SKIN)
    hat, band = (72, 74, 94), (110, 112, 134)                       # charcoal grey: black is an unlit LED
    d.rectangle([cx - 8, 0, cx + 7, 7], fill=hat)                  # crown
    d.line([(cx - 6, 1), (cx - 6, 5)], fill=band)                  # a soft sheen on the crown
    d.rectangle([cx - 13, 8, cx + 12, 9], fill=hat)                # brim
    d.line([(cx - 8, 6), (cx + 7, 6)], fill=band)                  # hat band
    leaf, leaf_d, berry = (48, 138, 96), (24, 90, 60), (206, 54, 84)
    d.polygon([(cx + 2, 5), (cx + 5, 3), (cx + 7, 4), (cx + 4, 6)], fill=leaf)      # holly sprig on the band
    d.polygon([(cx + 2, 5), (cx + 0, 2), (cx - 1, 3), (cx + 1, 6)], fill=leaf_d)
    for bx, by in ((cx + 2, 6), (cx + 3, 5), (cx + 1, 5)):
        d.point((bx, by), fill=berry)
    for x0 in (cx - 10, cx + 6):                                   # round pink cheeks
        d.rectangle([x0, 20, x0 + 2, 21], fill=BLUSH)
    carrot, carrot_d = (240, 130, 40), (190, 90, 20)
    d.rectangle([cx - 1, 20, cx + 1, 21], fill=carrot)             # small carrot nose, pointing right
    d.point((cx + 2, 21), fill=carrot_d)
    red, white = (206, 54, 84), (246, 249, 255)
    for k, x in enumerate(range(cx - 14, cx + 14, 2)):            # striped scarf round the neck
        d.rectangle([x, 29, x + 1, 31], fill=(red, white)[k % 2])
    d.rectangle([cx + 7, 27, cx + 9, 31], fill=red)                # the scarf's tail
    d.point((cx + 8, 29), fill=white)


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



def kirstin_extras(im: Image.Image):
    """Kirstin of Pentatonix in 'Meet Me Next Christmas': a big halo of honey-blonde corkscrew curls, darker roots,
    gold hoop earrings, a black off-shoulder top."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    for x0, y0 in ((cx - 18, 10), (cx + 13, 10), (cx - 18, 18), (cx + 13, 18), (cx - 17, 25), (cx + 12, 25),
                   (cx - 14, 0), (cx + 9, 0)):
        d.ellipse([x0, y0, x0 + 5, y0 + 6], fill=HAIR)     # volume: curls puff out past the base hair
    for x in range(cx - 17, cx + 17, 3):                   # corkscrew texture: light / dark dots
        for y in range(1, 31, 3):
            px = (x + (y % 2), y)
            if (abs(x - cx) > 11 or y < 7) and 0 <= px[0] < im.width and im.getpixel(px)[:3] == HAIR:
                d.point(px, fill=HAIR_L if (x + y) % 2 else HAIR_D)
    d.ellipse([cx - 12, 19, cx - 11, 21], outline=(235, 190, 60))   # gold hoops
    d.ellipse([cx + 10, 19, cx + 11, 21], outline=(235, 190, 60))
    top = (24, 22, 28)
    d.rectangle([cx - 11, 31, cx + 10, 31], fill=top)      # black off-shoulder top, bare shoulders above it
    d.rectangle([cx - 9, 29, cx + 8, 30], fill=SKIN)


def scott_extras(im: Image.Image):
    """Scott of Pentatonix in 'Meet Me Next Christmas': blond hair swept up and back, short sides, light stubble,
    a grey suit over a black tee."""
    brandon_extras(im)
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 9, 7, cx + 8, 12], fill=SKIN)        # open forehead: the hair is swept up, no fringe
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=HAIR_D)      # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=HAIR_D)
    d.ellipse([cx - 9, -4, cx + 8, 4], fill=HAIR)          # taller swept-up top
    for x in (cx - 6, cx - 2, cx + 2, cx + 5):
        d.line([(x, -2), (x + 3, 4)], fill=HAIR_L)
    stub = (200, 160, 125)
    for x in range(cx - 7, cx + 7, 2):                     # light stubble along the jaw
        d.point((x, 27), fill=stub)
    d.point((cx - 9, 25), fill=stub)
    d.point((cx + 8, 25), fill=stub)
    suit, suit_d, tee = (130, 132, 140), (90, 92, 100), (24, 22, 28)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=suit)
    d.line([(cx - 13, 30), (cx - 6, 31)], fill=suit_d)
    d.line([(cx + 12, 30), (cx + 5, 31)], fill=suit_d)
    d.rectangle([cx - 4, 30, cx + 3, 31], fill=tee)

def santa_extras(im: Image.Image):
    """Jackson 5 'Santa Claus Is Coming To Town' (the 2026 video): the puppet Santa sings - brown felt face, a puffy
    red velvet cap, bushy white brows, a big round nose, a huge white fur beard and moustache."""
    d = ImageDraw.Draw(im)
    W = im.width
    cx = W // 2
    d.rectangle([0, 0, W - 1, im.height - 1], fill=(0, 0, 0))
    d.ellipse([cx - 11, 4, cx + 10, 26], fill=SKIN_D)                  # felt face
    d.ellipse([cx - 11, 3, cx + 10, 24], fill=SKIN)
    d.ellipse([cx - 14, 8, cx - 10, 14], fill=SKIN_D)                  # ears
    d.ellipse([cx + 9, 8, cx + 13, 14], fill=SKIN_D)
    red, red_d, red_l = (212, 32, 56), (150, 16, 36), (240, 96, 104)
    d.ellipse([cx - 13, -4, cx + 12, 8], fill=red_d)                   # puffy velvet cap
    d.ellipse([cx - 12, -5, cx + 11, 6], fill=red)
    for x, y in ((cx - 8, 0), (cx - 1, -1), (cx + 5, 1), (cx - 4, 3)):  # velvet folds
        d.line([(x, y), (x + 2, y + 1)], fill=red_l)
    d.line([(cx - 11, 7), (cx + 10, 7)], fill=(232, 232, 240))         # white fur trim
    d.ellipse([cx - 16, 18, cx + 15, 34], fill=HAIR_D)                 # the big beard, shade below
    d.ellipse([cx - 16, 16, cx + 15, 32], fill=HAIR)
    d.rectangle([cx - 13, 15, cx - 10, 22], fill=HAIR)                 # sideburns down the cheeks
    d.rectangle([cx + 9, 15, cx + 12, 22], fill=HAIR)
    for x, y in ((cx - 12, 21), (cx + 10, 22), (cx - 7, 28), (cx + 5, 28), (cx - 1, 30), (cx - 13, 26), (cx + 12, 26)):
        d.point((x, y), fill=HAIR_L)                                   # fur tufts
        d.point((x + 1, y + 1), fill=HAIR_D)
    d.ellipse([cx - 5, 21, cx + 4, 28], fill=(96, 52, 34))             # mouth hollow in the beard
    d.ellipse([cx - 10, 18, cx - 1, 22], fill=HAIR)                    # moustache, two curls
    d.ellipse([cx, 18, cx + 9, 22], fill=HAIR)
    d.point((cx - 10, 21), fill=HAIR_D)
    d.point((cx + 9, 21), fill=HAIR_D)
    d.line([(cx - 9, 9), (cx - 3, 9)], fill=HAIR)                      # bushy white brows
    d.line([(cx - 8, 10), (cx - 4, 10)], fill=HAIR_D)
    d.line([(cx + 2, 9), (cx + 8, 9)], fill=HAIR)
    d.line([(cx + 3, 10), (cx + 7, 10)], fill=HAIR_D)
    d.ellipse([cx - 3, 14, cx + 2, 19], fill=(182, 116, 76))           # big round nose with a shine
    d.point((cx - 1, 15), fill=(224, 166, 126))


def curly_extras(im: Image.Image):
    """Jackson 5 'Santa Claus Is Coming To Town' (the 2026 video): the cartoon kid with the big spiky curls - brown
    skin, round cartoon eyes, the red shirt with an open collar."""
    d = ImageDraw.Draw(im)
    W = im.width
    cx = W // 2
    d.rectangle([0, 0, W - 1, im.height - 1], fill=(0, 0, 0))
    d.ellipse([cx - 17, -3, cx + 16, 20], fill=HAIR_D)                 # the big curl mass
    import math
    for k in range(13):                                                # spiky curls round the top
        a = math.pi * (1.05 + 0.9 * k / 12)
        x0, y0 = cx + 14 * math.cos(a), 9 + 12 * math.sin(a)
        x1, y1 = cx + 21 * math.cos(a), 9 + 16 * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=HAIR_D, width=2)
        d.point((round(x1), round(y1)), fill=HAIR)
    for x, y in ((cx - 10, 2), (cx - 3, 0), (cx + 5, 1), (cx + 11, 5), (cx - 13, 8)):
        d.arc([x - 2, y - 2, x + 2, y + 2], 180, 360, fill=HAIR_L)     # curl highlights
    d.ellipse([cx - 13, 12, cx - 9, 19], fill=SKIN_D)                  # ears
    d.ellipse([cx + 8, 12, cx + 12, 19], fill=SKIN_D)
    d.ellipse([cx - 11, 6, cx + 10, 30], fill=SKIN_D)                  # face
    d.ellipse([cx - 11, 5, cx + 10, 28], fill=SKIN)
    d.ellipse([cx - 11, 3, cx + 10, 11], fill=HAIR_D)                  # curly fringe
    for x in (cx - 8, cx - 4, cx, cx + 4, cx + 8):
        d.point((x, 11), fill=HAIR_D)
        d.point((x + 1, 12), fill=HAIR)
    d.line([(cx - 8, 12), (cx - 4, 12)], fill=LASH)                    # brows
    d.line([(cx + 3, 12), (cx + 7, 12)], fill=LASH)
    for x0 in (cx - 9, cx + 6):
        d.point((x0, 21), fill=BLUSH)
        d.point((x0 + 1, 21), fill=BLUSH)
    d.point((cx, 20), fill=SKIN_D)                                     # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    red, red_d = (214, 40, 56), (156, 22, 38)
    d.polygon([(cx - 16, 31), (cx - 6, 28), (cx - 1, 31)], fill=red)   # red shirt, open collar points
    d.polygon([(cx + 15, 31), (cx + 5, 28), (cx, 31)], fill=red)
    d.line([(cx - 6, 28), (cx - 2, 31)], fill=red_d)
    d.line([(cx + 5, 28), (cx + 1, 31)], fill=red_d)
    d.rectangle([cx - 2, 29, cx + 1, 31], fill=SKIN_D)


def justin_extras(im: Image.Image):
    """*NSYNC 'Merry Christmas, Happy Holidays' video: Justin's frosted blond tight curls, clean-shaven, the bright
    orange ski jacket with a dark stripe on the collar."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))      # no long hair
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)          # jaw line
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 10, 12, cx - 10, 24], fill=SKIN)            # cover the base's side locks (read as long hair)
    d.rectangle([cx + 9, 12, cx + 9, 24], fill=SKIN)
    d.ellipse([cx - 12, -1, cx + 11, 11], fill=HAIR_D)            # short curly crop
    d.rectangle([cx - 12, 5, cx + 11, 8], fill=HAIR_D)
    import random
    rnd = random.Random(7)
    for y in range(0, 10):                                        # tight frosted curls: little loops, tips lighter
        for x in range(cx - 11, cx + 12):
            if (x - cx) ** 2 / 144 + (y - 5) ** 2 / 36 <= 1.0 and rnd.random() < 0.55:
                d.point((x, y), fill=HAIR_L if y < 5 and rnd.random() < 0.6 else HAIR)
    for x in range(cx - 10, cx + 10, 3):                          # curls breaking the hairline
        d.point((x + rnd.randint(0, 1), 9), fill=HAIR)
    d.rectangle([cx - 11, 8, cx - 10, 13], fill=HAIR_D)           # short sides
    d.rectangle([cx + 9, 8, cx + 10, 13], fill=HAIR_D)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=LASH)               # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=LASH)
    orange, orange_d, stripe = (255, 120, 20), (205, 80, 10), (70, 50, 60)
    d.polygon([(cx - 16, 31), (cx - 5, 27), (cx - 1, 31)], fill=orange)    # jacket collar points
    d.polygon([(cx + 15, 31), (cx + 4, 27), (cx, 31)], fill=orange)
    d.line([(cx - 5, 27), (cx - 2, 31)], fill=stripe)
    d.line([(cx + 4, 27), (cx + 1, 31)], fill=stripe)
    d.line([(cx - 16, 31), (cx - 6, 28)], fill=orange_d)
    d.line([(cx + 15, 31), (cx + 5, 28)], fill=orange_d)


def jc_extras(im: Image.Image):
    """*NSYNC 'Merry Christmas, Happy Holidays' video: JC - short brown hair under a red Santa hat with a white fur
    band and the bobble falling to one side, the red parka collar zipped up."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 10, 12, cx - 10, 24], fill=SKIN)            # cover the base's side locks (read as long hair)
    d.rectangle([cx + 9, 12, cx + 9, 24], fill=SKIN)
    d.rectangle([cx - 11, 8, cx - 10, 13], fill=HAIR)             # short brown sideburns under the hat
    d.rectangle([cx + 9, 8, cx + 10, 13], fill=HAIR)
    for x in (cx - 8, cx - 5, cx + 4, cx + 7):                    # a few locks on the forehead
        d.line([(x, 9), (x + 1, 10)], fill=HAIR_L)
    red, red_d, fur = (235, 30, 40), (170, 16, 28), (250, 250, 250)
    d.polygon([(cx - 12, 6), (cx - 4, -1), (cx + 6, -1), (cx + 16, 4), (cx + 11, 6)], fill=red)   # hat, flopping right
    d.line([(cx - 4, 0), (cx + 12, 4)], fill=red_d)
    d.ellipse([cx + 13, 2, cx + 18, 7], fill=fur)                 # bobble
    d.rectangle([cx - 13, 5, cx + 12, 8], fill=fur)               # fur band
    for x in range(cx - 13, cx + 13, 3):
        d.point((x, 8), fill=(215, 220, 230))
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=LASH)               # brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=LASH)
    d.rectangle([cx - 14, 29, cx + 13, 31], fill=red)              # red parka, zipped collar
    d.rectangle([cx - 8, 28, cx + 7, 28], fill=red_d)
    d.line([(cx - 0.5, 29), (cx - 0.5, 31)], fill=(200, 200, 210))


def babybieber_extras(im: Image.Image):
    """Justin Bieber 'Baby' video (2010), younger look: the famous swoop - thick chestnut-brown hair, a heavy fringe
    combed across to his right down to the brows, covering the ears; a lavender button shirt (open collar, white tee)
    under a denim jacket, a silver chain with a dog tag. Head and shoulders."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    _short_face(d, cx)
    # rounder, younger jaw: soften the chin corners
    d.ellipse([cx - 10, 6, cx + 9, 29], fill=SKIN_D)
    d.ellipse([cx - 10, 5, cx + 9, 28], fill=SKIN)
    for x0 in (cx - 9, cx + 5):                                    # rosy cheeks back on the redrawn face
        d.rectangle([x0, 20, x0 + 2, 20], fill=BLUSH)
        d.point((x0 + 1, 21), fill=BLUSH)
    d.point((cx, 20), fill=SKIN_D)
    d.point((cx - 1, 21), fill=SKIN_D)
    # the helmet of hair: crown, down over the ears
    d.ellipse([cx - 14, -2, cx + 13, 12], fill=HAIR_D)
    d.rectangle([cx - 14, 7, cx - 10, 19], fill=HAIR_D)               # over the ears
    d.rectangle([cx + 9, 7, cx + 13, 19], fill=HAIR_D)
    d.ellipse([cx - 13, -1, cx + 12, 11], fill=HAIR)
    # the sweep: the fringe falls from his left (viewer's right) across to his right, lowest over his right eye
    d.polygon([(cx + 12, 5), (cx + 9, 9), (cx + 4, 10), (cx - 2, 10), (cx - 7, 11), (cx - 11, 12), (cx - 13, 13),
               (cx - 13, 6)], fill=HAIR)
    for x0, x1, y1, c in ((cx + 9, cx + 3, 9, HAIR_L), (cx + 5, cx - 2, 9, HAIR_D), (cx + 2, cx - 6, 10, HAIR_L),
                          (cx - 1, cx - 9, 10, HAIR_D), (cx - 4, cx - 12, 12, HAIR_L), (cx + 11, cx + 7, 6, HAIR_D)):
        d.line([(x0, 2), (x1, y1)], fill=c)                           # long strands sweeping right-to-left
    d.line([(cx - 6, 1), (cx + 4, 1)], fill=HAIR_L)                   # shine across the crown
    d.point((cx - 13, 14), fill=HAIR)                                # flick at the tip of the swoop
    d.line([(cx - 10, 13), (cx - 6, 12)], fill=SKIN_D)                # soft shadow under the fringe tip
    d.rectangle([cx - 13, 14, cx - 11, 20], fill=HAIR)               # side hair down past the ears
    d.rectangle([cx + 10, 14, cx + 12, 20], fill=HAIR)
    d.line([(cx - 12, 15), (cx - 12, 20)], fill=HAIR_D)
    d.line([(cx + 11, 15), (cx + 11, 20)], fill=HAIR_D)
    # shoulders: denim jacket, lavender shirt collar, white tee, chain + dog tag
    denim, denim_d, denim_l = (70, 104, 150), (44, 68, 104), (110, 146, 190)
    shirt, shirt_d, tee = (160, 140, 210), (118, 100, 170), (240, 240, 246)
    d.rectangle([cx - 3, 27, cx + 2, 29], fill=SKIN_D)                # neck
    d.polygon([(cx - 19, 31), (cx - 17, 29), (cx - 9, 28), (cx + 8, 28), (cx + 16, 29), (cx + 18, 31)], fill=denim)
    d.polygon([(cx - 7, 28), (cx - 4, 28), (cx - 2, 31), (cx - 6, 31)], fill=shirt)   # shirt collar points
    d.polygon([(cx + 6, 28), (cx + 3, 28), (cx + 1, 31), (cx + 5, 31)], fill=shirt)
    d.rectangle([cx - 1, 30, cx, 31], fill=tee)                       # white tee at the open collar
    d.line([(cx - 8, 28), (cx - 7, 31)], fill=denim_l)                # jacket lapel edges + seams
    d.line([(cx + 7, 28), (cx + 6, 31)], fill=denim_l)
    d.line([(cx - 15, 30), (cx - 13, 31)], fill=denim_d)
    d.line([(cx + 14, 30), (cx + 12, 31)], fill=denim_d)
    d.point((cx - 2, 29), fill=(200, 204, 214))                       # silver chain + dog tag
    d.point((cx + 1, 29), fill=(200, 204, 214))
    d.point((cx - 1, 30), fill=(232, 236, 244))


def bieber_extras(im: Image.Image):
    """Justin Bieber megamix: short bleached-blond hair swept up into a quiff, clean-shaven, a teal hoodie (hood down,
    white drawstrings) - the title card's teal suit became his usual hoodie (user 2026-12-11)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    _short_face(d, cx)
    d.ellipse([cx - 12, 2, cx + 11, 12], fill=HAIR_D)              # short faded crop, crown lower on the left
    d.rectangle([cx - 12, 7, cx + 11, 8], fill=HAIR_D)
    d.polygon([(cx - 10, 8), (cx - 9, 4), (cx - 5, 2), (cx + 1, 0), (cx + 7, 0), (cx + 10, 2), (cx + 10, 6),
               (cx + 6, 8)], fill=HAIR)                           # the quiff, lifting to the right
    for k, x in enumerate(range(cx - 8, cx + 7, 2)):              # strands combed up and over to the right
        y0 = 7 if x < cx + 6 else 6
        d.line([(x, y0), (x + 3, max(0, 3 - (x - cx + 8) // 5))], fill=HAIR_L if k % 2 else HAIR)
    d.line([(cx + 1, 0), (cx + 7, 0)], fill=HAIR_L)
    d.line([(cx - 10, 8), (cx + 6, 8)], fill=HAIR_D)               # shadow under the quiff
    d.rectangle([cx - 9, 9, cx + 8, 12], fill=SKIN)                # open forehead
    d.rectangle([cx - 11, 8, cx - 10, 13], fill=HAIR_D)           # faded sides
    d.rectangle([cx + 9, 8, cx + 10, 13], fill=HAIR_D)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=(150, 120, 70))      # light brows
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=(150, 120, 70))
    # a hoodie, hood down (user 2026-12-11: "justin is usually wearing a hoodie"): the body across the shoulders, the
    # hood bunched up round the neck as a thick darker collar, two white drawstrings with aglets
    hood, hood_d, hood_l, string = (4, 120, 140), (2, 80, 96), (40, 160, 180), (245, 245, 250)
    d.polygon([(cx - 16, 31), (cx - 14, 28), (cx - 8, 26), (cx + 7, 26), (cx + 13, 28), (cx + 15, 31)], fill=hood)
    d.polygon([(cx - 11, 28), (cx - 8, 26), (cx - 4, 27), (cx, 28), (cx + 3, 27), (cx + 7, 26), (cx + 10, 28),
               (cx + 6, 30), (cx, 31), (cx - 7, 30)], fill=hood_d)          # the hood rolled round the neck
    d.line([(cx - 8, 26), (cx - 4, 28), (cx, 29), (cx + 3, 28), (cx + 7, 26)], fill=hood_l)  # its rim
    # hood UP (user 2026-12-11: "put the hoodie with the hood up"): a cap over the quiff and sides framing the face;
    # a blond fringe still peeks out under the hood's rim so it reads as him
    d.rounded_rectangle([cx - 15, -1, cx + 14, 7], radius=5, fill=hood)          # over the top of the head
    d.rectangle([cx - 16, 4, cx - 12, 31], fill=hood)                          # sides down to the shoulders
    d.rectangle([cx + 11, 4, cx + 15, 31], fill=hood)
    d.rectangle([cx - 14, 2, cx - 12, 29], fill=hood_d)                        # shadowed inside of the hood
    d.rectangle([cx + 11, 2, cx + 13, 29], fill=hood_d)
    d.line([(cx - 11, 5), (cx - 8, 3), (cx + 7, 3), (cx + 10, 5)], fill=hood_l)   # the hood's rim
    d.line([(cx - 11, 5), (cx - 11, 8)], fill=hood_l)
    d.line([(cx + 10, 5), (cx + 10, 8)], fill=hood_l)
    d.rectangle([cx - 10, 4, cx + 9, 7], fill=HAIR)                            # fringe under the rim
    for k, x in enumerate(range(cx - 9, cx + 9, 2)):
        d.line([(x, 4), (x + 1, 7)], fill=HAIR_L if k % 2 else HAIR_D)
    d.line([(cx - 10, 8), (cx + 9, 8)], fill=HAIR_D)
    for x in (cx - 3, cx + 2):                                       # drawstrings
        d.line([(x, 29), (x, 30)], fill=string)
        d.point((x, 31), fill=(200, 200, 210))
    d.line([(cx - 14, 31), (cx - 13, 29)], fill=hood_d)              # shoulder seams
    d.line([(cx + 13, 31), (cx + 12, 29)], fill=hood_d)


def _short_face(d, cx):
    """Clear the base's long hair and close the face's sides (as justin/jc)."""
    d.rectangle([cx - 16, 12, cx - 11, 31], fill=(0, 0, 0))
    d.rectangle([cx + 10, 12, cx + 15, 31], fill=(0, 0, 0))
    d.rectangle([cx - 16, 0, cx + 15, 11], fill=(0, 0, 0))
    d.rectangle([cx - 11, 12, cx - 11, 24], fill=SKIN_D)
    d.rectangle([cx + 10, 12, cx + 10, 24], fill=SKIN_D)
    d.rectangle([cx - 11, 8, cx + 10, 12], fill=SKIN)
    d.rectangle([cx - 10, 13, cx + 9, 14], fill=SKIN)
    d.rectangle([cx - 10, 12, cx - 10, 24], fill=SKIN)
    d.rectangle([cx + 9, 12, cx + 9, 24], fill=SKIN)


def nick_extras(im: Image.Image):
    """Jonas Brothers 'Coming Home This Christmas' video: Nick - short dark-brown crop brushed up at the front, a
    light stubble shadow, the camel double-breasted overcoat over a dark shirt (no black: dark slate)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    _short_face(d, cx)
    import random
    rnd = random.Random(5)
    d.ellipse([cx - 11, 1, cx + 10, 13], fill=HAIR_D)             # neat short crop, textured not striped
    d.rectangle([cx - 10, 9, cx + 9, 13], fill=SKIN)              # forehead below the hairline
    for y in range(1, 9):
        for x in range(cx - 10, cx + 10):
            if (x - cx) ** 2 / 110 + (y - 6) ** 2 / 30 <= 1.0 and rnd.random() < 0.45:
                d.point((x, y), fill=HAIR_L if y < 4 and rnd.random() < 0.5 else HAIR)
    for x in range(cx - 4, cx + 6):                               # the quiff brushed up at the front
        d.point((x, 1 if x < cx + 3 else 2), fill=HAIR)
    d.rectangle([cx - 11, 8, cx - 11, 13], fill=HAIR_D)           # short tidy sides
    d.rectangle([cx + 10, 8, cx + 10, 13], fill=HAIR_D)
    d.line([(cx - 7, 11), (cx - 3, 11)], fill=LASH)               # strong straight brows
    d.line([(cx + 2, 11), (cx + 6, 11)], fill=LASH)
    stub = tuple(max(0, v - 34) for v in SKIN_D)
    for x in range(cx - 9, cx + 9, 2):                            # stubble along the jaw
        d.point((x, 25 + (1 if abs(x - cx) < 5 else 0)), fill=stub)
    camel, camel_d, shirt = (206, 140, 78), (160, 102, 52), (52, 60, 72)
    d.polygon([(cx - 4, 27), (cx + 3, 27), (cx, 31)], fill=shirt)          # dark shirt collar
    d.polygon([(cx - 16, 31), (cx - 5, 26), (cx - 1, 31)], fill=camel)    # coat lapels
    d.polygon([(cx + 15, 31), (cx + 4, 26), (cx, 31)], fill=camel)
    d.line([(cx - 5, 26), (cx - 2, 31)], fill=camel_d)
    d.line([(cx + 4, 26), (cx + 1, 31)], fill=camel_d)


def joe_extras(im: Image.Image):
    """Jonas Brothers 'Coming Home This Christmas' video: Joe - shaggy dark hair with a fringe to the brows and over
    the ears, moustache and short beard, the brown jacket with the cream shearling collar over a red plaid shirt."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    _short_face(d, cx)
    import random
    rnd = random.Random(11)
    d.ellipse([cx - 13, -1, cx + 12, 12], fill=HAIR_D)            # shaggy mop
    d.rectangle([cx - 13, 5, cx + 12, 7], fill=HAIR_D)
    for x in range(cx - 10, cx + 11):                             # fringe swept across to his left: long on the
        drop = 5 + round(5 * (x - cx + 10) / 20)                  # right brow, forehead showing on the other side
        d.line([(x, 1), (x, drop + rnd.randint(0, 1))], fill=HAIR if (x // 2) % 2 else HAIR_D)
    for x in range(cx - 8, cx + 9, 3):
        d.line([(x, 2), (x + 2, 4)], fill=HAIR_L)                 # sweep strands
    d.rectangle([cx - 13, 8, cx - 10, 17], fill=HAIR_D)           # over the ears
    d.rectangle([cx + 9, 8, cx + 12, 17], fill=HAIR_D)
    d.line([(cx - 7, 11), (cx - 4, 11)], fill=LASH)
    d.line([(cx + 3, 11), (cx + 6, 11)], fill=LASH)
    beard = tuple(max(0, v + 14) for v in HAIR)
    d.line([(cx - 4, 21), (cx + 3, 21)], fill=beard)              # moustache over the mouth row
    for y in range(24, 28):                                       # short beard round the jaw, mouth left clear
        w = 9 - (y - 24) * 2
        for x in range(cx - w, cx + w):
            if abs(x - cx + 0.5) > 3.5 or y >= 26:
                d.point((x, y), fill=beard if (x + y) % 3 else HAIR)
    jacket, fleece, plaid = (128, 82, 48), (236, 222, 196), (190, 40, 40)
    d.rectangle([cx - 15, 29, cx + 14, 31], fill=jacket)
    d.polygon([(cx - 15, 29), (cx - 6, 27), (cx - 2, 31)], fill=fleece)   # shearling collar
    d.polygon([(cx + 14, 29), (cx + 5, 27), (cx + 1, 31)], fill=fleece)
    d.rectangle([cx - 1, 28, cx, 31], fill=plaid)


def babylon_extras(im: Image.Image):
    """Boney M. 'Rivers of Babylon' (the 1978 video): the lead singer before the blue stage backdrop - long thin
    braids with gold beads falling past the shoulders, gold glitter on the cheekbones, a gold sequin neckline. Skin
    and braids are kept bright enough to light (black = an unlit LED)."""
    d = ImageDraw.Draw(im)
    W = im.width
    cx = W // 2
    gold, gold_d = (240, 200, 60), (180, 140, 30)
    d.rectangle([0, 0, W - 1, im.height - 1], fill=(0, 0, 0))
    d.ellipse([cx - 13, -1, cx + 12, 20], fill=HAIR_D)                 # crown, braids pulled back
    for k, x in enumerate(range(cx - 16, cx + 16)):                    # the braids: thin strands to the bottom
        if cx - 10 <= x <= cx + 9:
            continue
        top = 6 if abs(x - cx) < 14 else 9
        col = HAIR_L if k % 2 else HAIR
        d.line([(x, top), (x, 30)], fill=col)
        if k % 2 == 0:
            d.point((x, 31 - (k % 3)), fill=gold)                      # a bead at the end of each braid
    for x in range(cx - 11, cx + 11, 2):                               # parted rows across the crown
        d.line([(x, 1), (cx + (x - cx) // 2, 6)], fill=HAIR_L)
    d.ellipse([cx - 10, 5, cx + 9, 31], fill=SKIN_D)                   # face
    d.ellipse([cx - 10, 4, cx + 9, 29], fill=SKIN)
    d.ellipse([cx - 9, 3, cx + 8, 8], fill=HAIR_D)                     # hairline
    d.line([(cx - 8, 12), (cx - 4, 11)], fill=LASH)                    # brows
    d.line([(cx + 3, 11), (cx + 7, 12)], fill=LASH)
    for x, y in ((cx - 9, 18), (cx - 8, 20), (cx + 7, 18), (cx + 6, 20), (cx - 7, 17), (cx + 5, 17)):
        d.point((x, y), fill=gold)                                     # gold glitter on the cheekbones
    d.point((cx, 20), fill=SKIN_D)                                     # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.rectangle([cx - 3, 29, cx + 2, 31], fill=SKIN_D)                 # neck
    d.polygon([(cx - 12, 31), (cx - 5, 29), (cx + 4, 29), (cx + 11, 31)], fill=gold)   # sequin neckline
    for x in range(cx - 10, cx + 10, 3):
        d.point((x, 31), fill=gold_d)


def metal_extras(im: Image.Image):
    """There I Ruined It 'Deck the Halls (War Pigs)': a doom-metal singer - long straight dark hair parted in the
    middle (no bangs), a black collar, a small Santa hat for the Christmas half of the mashup."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 12, 2, cx + 11, 16], fill=HAIR)                 # crown
    d.polygon([(cx - 1, 5), (cx - 8, 10), (cx + 7, 10), (cx, 5)], fill=SKIN)   # forehead under the centre part
    d.rectangle([cx - 8, 10, cx + 7, 13], fill=SKIN)
    d.rectangle([cx - 11, 9, cx - 9, 27], fill=HAIR)                # straight hair hanging past the cheeks
    d.rectangle([cx + 8, 9, cx + 10, 27], fill=HAIR)
    d.line([(cx - 9, 10), (cx - 9, 26)], fill=HAIR_L)
    d.line([(cx + 8, 10), (cx + 8, 26)], fill=HAIR_L)
    for x in (cx - 13, cx + 12):
        d.line([(x, 12), (x, 31)], fill=HAIR)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    d.rectangle([cx - 13, 31, cx + 12, 31], fill=(20, 20, 26))       # black shirt
    red, white = (210, 24, 36), (245, 245, 245)                     # Santa hat, tipped over to one side
    d.polygon([(cx - 9, 3), (cx + 8, 3), (cx + 14, 1), (cx + 3, 0)], fill=red)
    d.rectangle([cx - 10, 3, cx + 9, 4], fill=white)
    d.rectangle([cx + 14, 0, cx + 16, 2], fill=white)


def stella_extras(im: Image.Image):
    """Stella Lefty in the 'Boston' video: long dark hair parted in the middle, no fringe, a cream striped shirt open at
    the neck."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 13, 0, cx + 12, 16], fill=HAIR)
    d.polygon([(cx - 1, 4), (cx - 9, 11), (cx + 8, 11), (cx, 4)], fill=SKIN)       # centre parting
    d.rectangle([cx - 9, 11, cx + 8, 17], fill=SKIN)
    for x0, x1 in ((cx - 14, cx - 10), (cx + 9, cx + 13)):                         # long hair past the shoulders
        d.rectangle([x0, 9, x1, 31], fill=HAIR)
    for x, y0 in ((cx - 15, 15), (cx + 14, 15)):
        d.line([(x, y0), (x, 31)], fill=HAIR_D)
    for x in (cx - 12, cx + 11):
        d.line([(x, 8), (x, 28)], fill=HAIR_L)
    d.line([(cx - 5, 2), (cx - 9, 7)], fill=HAIR_L)
    d.line([(cx + 4, 2), (cx + 8, 7)], fill=HAIR_L)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)                              # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    for sg, x in ((-1, cx - 4), (1, cx + 3)):                                      # open shirt collar
        for i in range(6):
            d.line([(x + sg * i, 31 - min(1, i // 2)), (x + sg * i, 31)], fill=(250, 236, 206) if i % 2 == 0 else (190, 176, 150))


def sienna_extras(im: Image.Image):
    """SIENNA SPIRO in the 'The End Of The World' video: a dark 1960s bouffant with swept bangs and flipped ends,
    sparkling drop earrings, bare shoulders over a ruffled dress (slate, not black: black is unlit)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 14, -3, cx + 13, 13], fill=HAIR)                 # the high rounded crown
    d.rectangle([cx - 9, 12, cx + 8, 14], fill=SKIN)                 # clear the base fringe
    d.polygon([(cx - 6, 12), (cx - 3, 8), (cx + 2, 12)], fill=SKIN)  # forehead showing where the bangs part
    d.line([(cx - 3, 7), (cx - 10, 13)], fill=HAIR_D)                # bangs swept to both sides
    d.line([(cx - 2, 7), (cx + 9, 13)], fill=HAIR_D)
    for x in (cx - 8, cx + 1, cx + 6):
        d.line([(x, 1), (x + 3, 4)], fill=HAIR_L)
    for sgn, x in ((-1, cx - 16), (1, cx + 15)):                     # ends flipping outward
        d.line([(x - sgn, 26), (x, 28)], fill=HAIR)
        d.point((x + sgn, 27), fill=HAIR_L)
    d.rectangle([cx - 9, 29, cx + 8, 31], fill=SKIN)                 # bare shoulders
    d.line([(cx - 3, 29), (cx + 2, 29)], fill=SKIN_D)
    for x in range(cx - 14, cx + 14, 2):                             # ruffled neckline
        d.point((x, 30 if abs(x - cx) > 9 else 31), fill=(112, 116, 170))
        d.point((x + 1, 31), fill=(76, 80, 128))
    for x in (cx - 11, cx + 10):                                     # drop earrings
        d.point((x, 20), fill=(255, 255, 255))
        d.line([(x, 21), (x, 23)], fill=(170, 215, 255))


def snowsinger_extras(im: Image.Image):
    """U2 'New Year's Day' (2026-12-30): a singer out in the snow - short brown hair blown up and to one side by the
    wind, a big turned-up coat collar (slate blue, never black: black is an unlit pixel) and a crimson scarf. Our own character."""
    im.paste((0, 0, 0, 0), (0, 0, im.width, im.height))
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    coat, coat_l, scarf, scarf_l = (62, 84, 150), (112, 142, 214), (214, 26, 48), (255, 96, 96)
    d.rectangle([cx - 4, 26, cx + 3, 31], fill=SKIN_D)                                       # neck
    for x in (cx - 11, cx + 9):                                                             # ears
        d.rectangle([x, 14, x + 1, 18], fill=SKIN_D)
    half = {**{y: 9 for y in range(6, 22)}, 22: 9, 23: 8, 24: 8, 25: 7, 26: 7, 27: 6, 28: 5, 29: 3}
    for y, h in half.items():
        d.line([(cx - h, y), (cx + h - 1, y)], fill=SKIN)
    for x in (cx - 8, cx + 6):                                                              # cold cheeks
        d.rectangle([x, 21, x + 1, 22], fill=BLUSH)
    d.line([(cx - 1, 19), (cx, 19)], fill=SKIN_D)                                           # nose
    d.point((cx, 18), fill=SKIN_D)
    for sx in (-1, 1):                                                                      # turned-up collar beside the jaw
        a = cx + (sx * 9 if sx > 0 else -10)
        d.polygon([(a, 31), (a + sx * 9, 31), (a + sx * 7, 22), (a + sx * 3, 20), (a, 25)], fill=coat)
        d.line([(a + sx * 3, 20), (a, 25), (a, 31)], fill=coat_l)
    d.rectangle([cx - 8, 29, cx + 7, 31], fill=scarf)
    d.line([(cx - 8, 29), (cx + 7, 29)], fill=scarf_l)
    d.rectangle([cx - 11, 7, cx - 9, 14], fill=HAIR)                                        # sides
    d.rectangle([cx + 8, 7, cx + 10, 14], fill=HAIR)
    d.ellipse([cx - 11, 1, cx + 10, 13], fill=HAIR)
    d.polygon([(cx - 8, 12), (cx - 6, 9), (cx + 4, 8), (cx + 8, 12), (cx + 7, 14), (cx - 8, 14)], fill=SKIN)
    for x, y, u, v in ((-9, 6, -6, -1), (-5, 4, -1, -2), (0, 4, 6, -2), (5, 5, 12, 0), (8, 8, 15, 5)):   # tufts, the wind from the left
        d.polygon([(cx + x - 2, y + 3), (cx + x + 3, y + 3), (cx + u, v)], fill=HAIR)
        d.line([(cx + x, y + 1), (cx + u, v)], fill=HAIR_L)
    for x in (cx - 6, cx - 1, cx + 5):                                                      # strands over the brow
        d.line([(x, 6), (x + 3, 10)], fill=HAIR_D)
    for x in (cx - 8, cx + 4):
        d.line([(x, 11), (x + 3, 11)], fill=HAIR_D)                                         # brows


def violetshades_extras(im: Image.Image):
    """U2 'New Year's Day' v3 (user 2026-12-30, a style picture: "this might be better for the singing face"): a drawn rock singer -
    dark hair swept up and back, stubble, ear studs, a dark jacket (slate, black is an unlit pixel); the violet wraparound
    glasses go on after the eyes (violet_glasses)."""
    im.paste((0, 0, 0, 0), (0, 0, im.width, im.height))
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    coat, coat_l, stub = (58, 62, 96), (110, 118, 170), (196, 138, 112)
    d.rectangle([cx - 5, 26, cx + 4, 31], fill=SKIN_D)                                       # neck
    for x in (cx - 12, cx + 10):                                                            # ears
        d.rectangle([x, 14, x + 1, 19], fill=SKIN_D)
    half = {**{y: 10 for y in range(5, 22)}, 22: 10, 23: 9, 24: 9, 25: 8, 26: 8, 27: 7, 28: 6, 29: 4}
    for y, h in half.items():
        d.line([(cx - h, y), (cx + h - 1, y)], fill=SKIN)
    for y in range(21, 30):                                                                 # stubble along the jaw and chin
        h = half[y]
        for x in range(cx - h, cx + h):
            if (x - (cx - h) < 3 or (cx + h - 1) - x < 3 or y >= 28) and (x + y) % 2 == 0:
                d.point((x, y), fill=stub)
    d.line([(cx - 1, 20), (cx + 1, 20)], fill=SKIN_D)                                       # nose
    d.point((cx - 12, 20), fill=(255, 226, 120))                                            # ear studs
    d.point((cx + 11, 20), fill=(255, 255, 255))
    for sx in (-1, 1):                                                                      # jacket and lapels
        a = cx + (6 if sx > 0 else -7)
        d.polygon([(a, 31), (a + sx * 16, 31), (a + sx * 13, 28), (a + sx * 3, 25)], fill=coat)
        d.line([(a + sx * 3, 25), (a, 31)], fill=coat_l)
    d.rectangle([cx - 12, 6, cx - 10, 13], fill=HAIR)                                       # short sides
    d.rectangle([cx + 9, 6, cx + 11, 13], fill=HAIR)
    d.polygon([(cx - 12, 8), (cx - 11, 3), (cx - 7, 0), (cx + 5, 0), (cx + 10, 3), (cx + 11, 8), (cx + 8, 6), (cx + 3, 5), (cx - 5, 5), (cx - 9, 7)], fill=HAIR)
    for x, u in ((-8, -8), (-5, -5), (-2, -1), (1, 3), (4, 7), (7, 9)):                     # combed up and back
        d.line([(cx + x, 5), (cx + u, 1)], fill=HAIR_L)
    for x in (-6, 0, 5):
        d.line([(cx + x, 5), (cx + x, 2)], fill=HAIR_D)


def violet_glasses(im: Image.Image, closed: bool):
    """One-piece violet wraparound lens over the eyes, see-through, with a pale rim, a glint and round side studs."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    lens = (176, 84, 240)
    px = im.load()
    for y in range(11, 20):
        for x in range(cx - 11, cx + 11):
            if y >= 18 and abs(x - cx + .5) < 3 or y == 19 and (x < cx - 9 or x > cx + 8):   # nose notch, round corners
                continue
            r, g, b = px[x, y][:3]
            k = .62
            px[x, y] = (*(round(v * (1 - k) + w * k) for v, w in zip((r, g, b), lens)), 255)
    d.line([(cx - 11, 11), (cx + 10, 11)], fill=(236, 206, 255))
    d.line([(cx - 1, 17), (cx, 17)], fill=(236, 206, 255))
    d.line([(cx + 4, 13), (cx + 6, 13)], fill=(255, 255, 255))
    d.line([(cx - 9, 13), (cx - 8, 13)], fill=(255, 255, 255))
    for x in (cx - 12, cx + 10):
        d.rectangle([x, 13, x + 1, 15], fill=(210, 216, 236))


def dreamer_extras(im: Image.Image):
    """Aerosmith 'Dream On' (2026-12-19): a 1970s rock singer - long shaggy brown hair parted in the middle, a fuchsia
    headband with a trailing scarf, aqua beads. Our own drawn character."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 13, 1, cx + 12, 16], fill=HAIR)                 # crown
    d.polygon([(cx - 1, 5), (cx - 8, 10), (cx + 7, 10), (cx, 5)], fill=SKIN)
    d.rectangle([cx - 8, 10, cx + 7, 15], fill=SKIN)                # no fringe over the eyes
    for x0, x1 in ((cx - 13, cx - 9), (cx + 8, cx + 12)):            # shaggy hair past the shoulders
        d.rectangle([x0, 9, x1, 31], fill=HAIR)
    for x, y0 in ((cx - 14, 14), (cx + 13, 14), (cx - 15, 20), (cx + 14, 20)):
        d.line([(x, y0), (x, 31)], fill=HAIR_D)
    for x in (cx - 11, cx + 10):
        d.line([(x, 10), (x, 30)], fill=HAIR_L)
    band = (242, 53, 236)
    d.rectangle([cx - 11, 7, cx + 10, 8], fill=band)                # headband, scarf end on one side
    d.line([(cx + 12, 8), (cx + 14, 22)], fill=band, width=2)
    d.point((cx - 6, 7), fill=(245, 255, 102))
    d.point((cx + 1, 7), fill=(245, 255, 102))
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    for x in range(cx - 8, cx + 8, 2):
        d.point((x, 31), fill=(56, 255, 235))                       # beads


def cure_extras(im: Image.Image):
    """The Cure 'Pictures of You' (2026-12-20, the 1989 TV performance): a wild, teased crown of dark hair in chunky
    tufts, a ragged fringe, a pale face, smoky violet shadow round the eyes, red lips, a dark mohair jumper. Drawn,
    our own."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.rectangle([cx - 16, 0, cx + 15, 31], fill=(0, 0, 0))          # start over: no long straight hair
    d.ellipse([cx - 16, -2, cx + 15, 18], fill=HAIR)                # big teased crown
    d.rectangle([cx - 15, 8, cx - 10, 23], fill=HAIR)               # messy sides to the jaw
    d.rectangle([cx + 9, 8, cx + 14, 23], fill=HAIR)
    for pts in (((cx - 16, 8), (cx - 20, 2), (cx - 12, 3)), ((cx - 11, 2), (cx - 12, -3), (cx - 5, 0)),
                ((cx - 3, 0), (cx + 1, -4), (cx + 3, 0)), ((cx + 5, 0), (cx + 11, -3), (cx + 10, 3)),
                ((cx + 12, 3), (cx + 19, 2), (cx + 15, 9)), ((cx - 15, 18), (cx - 19, 24), (cx - 12, 22)),
                ((cx + 14, 18), (cx + 18, 24), (cx + 11, 22))):
        d.polygon(pts, fill=HAIR)                                    # chunky tufts
    for x0, y0, x1, y1 in ((cx - 12, 2, cx - 8, 6), (cx - 2, 0, cx - 1, 5), (cx + 5, 1, cx + 8, 5),
                           (cx - 14, 10, cx - 13, 19), (cx + 12, 10, cx + 13, 19)):
        d.line([(x0, y0), (x1, y1)], fill=HAIR_L)                   # lighter strands catch the stage light
    d.ellipse([cx - 10, 7, cx + 9, 30], fill=SKIN_D)                # pale face
    d.ellipse([cx - 10, 6, cx + 9, 28], fill=SKIN)
    d.rectangle([cx - 10, 6, cx + 9, 10], fill=HAIR)                 # ragged fringe
    for x in (cx - 8, cx - 5, cx - 1, cx + 2, cx + 6):
        d.line([(x, 11), (x + 1, 11)], fill=HAIR)
    d.line([(cx - 6, 7), (cx - 4, 10)], fill=HAIR_L)
    d.line([(cx + 3, 7), (cx + 4, 10)], fill=HAIR_L)
    shadow = (168, 128, 186)
    for x0 in (cx - 9, cx + 3):                                      # smoky shadow round the eyes
        d.rectangle([x0, 13, x0 + 5, 18], fill=shadow)
        d.rectangle([x0 + 1, 12, x0 + 4, 19], fill=shadow)
    d.point((cx, 21), fill=SKIN_D)
    d.point((cx - 1, 22), fill=SKIN_D)
    jumper = (96, 80, 110)
    d.rectangle([cx - 15, 29, cx + 14, 31], fill=jumper)            # dark mohair jumper
    d.rectangle([cx - 3, 29, cx + 2, 30], fill=SKIN_D)
    for x in range(cx - 14, cx + 14, 3):
        d.point((x, 30), fill=(130, 112, 146))


def cure_flat_extras(im: Image.Image):
    """The Cure 'Pictures of You', user 2026-12-20: a flat, angular poster-style portrait - a wild spiky crown of dark
    hair fanning out to the matrix edges, a fringe swept across one eye, a pale faceted face, smoky violet eye
    shadow, red lips, a pearl necklace on a dark top. Drawn, our own. Hair is deep indigo, not black (unlit LEDs)."""
    import math
    d = ImageDraw.Draw(im)
    W, H = im.size
    cx, cy = W // 2, 12
    d.rectangle([0, 0, W - 1, H - 1], fill=(0, 0, 0))
    d.ellipse([cx - 16, -3, cx + 16, 27], fill=HAIR)                 # the mass of hair
    # spikes fanning out all round, uneven lengths (the poster's wild crown)
    lens = (9, 6, 11, 7, 10, 5, 12, 8, 10, 6, 13, 7, 9, 11, 6, 10, 8, 12, 7, 9)
    for k, ang in enumerate(range(-40, 221, 13)):
        a = math.radians(ang)
        r0x, r0y = 15, 13
        L = lens[k % len(lens)]
        bx1, by1 = cx + r0x * math.cos(a - 0.16), cy - r0y * math.sin(a - 0.16)
        bx2, by2 = cx + r0x * math.cos(a + 0.16), cy - r0y * math.sin(a + 0.16)
        tx, ty = cx + (r0x + L) * math.cos(a + 0.12), cy - (r0y + L * 0.8) * math.sin(a + 0.12)
        d.polygon([(bx1, by1), (bx2, by2), (tx, ty)], fill=HAIR if k % 3 else HAIR_D)
        if k % 4 == 1:                                               # a few lit edges so the shape reads
            d.line([(bx2, by2), (tx, ty)], fill=HAIR_L)
    # dark top and the pearl necklace
    top = (70, 44, 104)
    d.polygon([(cx - 15, H), (cx - 9, H - 4), (cx + 9, H - 4), (cx + 15, H)], fill=top)
    d.rectangle([cx - 3, 26, cx + 2, H - 3], fill=SKIN_D)            # neck
    d.polygon([(cx - 6, H - 4), (cx + 5, H - 4), (cx, H)], fill=SKIN_D)  # the V of the neckline
    for k, (x, y) in enumerate(((cx - 6, H - 4), (cx - 5, H - 3), (cx - 4, H - 3), (cx - 3, H - 2), (cx - 2, H - 2),
                                (cx - 1, H - 2), (cx, H - 2), (cx + 1, H - 2), (cx + 2, H - 3), (cx + 3, H - 3),
                                (cx + 4, H - 4))):
        d.point((x, y), fill=(245, 242, 236) if k % 2 == 0 else (150, 110, 190))   # pearls + violet beads
    # the face: flat planes, a cool shade down the right side
    face = [(cx - 8, 8), (cx + 7, 8), (cx + 9, 16), (cx + 7, 23), (cx + 3, 28), (cx - 4, 28), (cx - 8, 23), (cx - 10, 16)]
    d.polygon(face, fill=SKIN)
    d.polygon([(cx + 4, 8), (cx + 7, 8), (cx + 9, 16), (cx + 7, 23), (cx + 3, 28), (cx + 2, 27), (cx + 5, 21),
               (cx + 6, 14)], fill=SKIN_D)
    d.polygon([(cx - 10, 16), (cx - 8, 23), (cx - 6, 25), (cx - 8, 17)], fill=SKIN_D)
    # smoky shadow over the eyes
    shadow = (160, 118, 176)
    for x0 in (cx - 9, cx + 3):
        d.rectangle([x0, 11, x0 + 5, 13], fill=shadow)
    # the swept fringe: one big sheet from the left, sharp strands down across the right eye
    d.polygon([(cx - 11, 5), (cx + 8, 5), (cx + 2, 9), (cx - 5, 12), (cx - 10, 14)], fill=HAIR)
    d.polygon([(cx + 1, 6), (cx + 4, 6), (cx + 9, 19), (cx + 8, 19)], fill=HAIR)
    d.line([(cx + 3, 7), (cx + 7, 16)], fill=HAIR_L)
    # nose: a flat shaded wedge with a warm tip
    d.polygon([(cx, 17), (cx + 1, 21), (cx - 1, 21)], fill=SKIN_D)
    d.point((cx, 21), fill=(236, 160, 140))


def glam_extras(im: Image.Image):
    """KISS 'Rock And Roll All Nite' (2026-12-13): Snow, the singer of our own Christmas glam band - white face paint,
    big teased black hair, an ice-blue snowflake on one cheek, a silver collar. Original make-up, no band likeness."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    d.ellipse([cx - 17, -2, cx + 16, 14], fill=HAIR)                # big teased crown
    d.rectangle([cx - 17, 6, cx - 11, 31], fill=HAIR)               # volume falling past the shoulders
    d.rectangle([cx + 10, 6, cx + 16, 31], fill=HAIR)
    for x in (cx - 15, cx - 13, cx + 12, cx + 14):
        d.line([(x, 8), (x, 30)], fill=HAIR_L if x in (cx - 13, cx + 12) else HAIR_D)
    d.line([(cx - 8, 1), (cx - 3, 4)], fill=HAIR_L)
    d.line([(cx + 4, 1), (cx + 8, 4)], fill=HAIR_L)
    d.ellipse([cx - 10, 7, cx + 9, 29], fill=SKIN)                  # the painted face under the hair line
    d.rectangle([cx - 10, 7, cx + 9, 10], fill=HAIR)                # straight fringe
    d.line([(cx - 9, 11), (cx + 8, 11)], fill=SKIN_D)
    d.line([(cx - 7, 12), (cx - 4, 12)], fill=HAIR_D)               # brows
    d.line([(cx + 3, 12), (cx + 6, 12)], fill=HAIR_D)
    ice = (110, 190, 255)                                           # snowflake on his right cheek (viewer's left)
    fx, fy = cx - 7, 21
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1), (-2, -2), (2, 2), (-2, 2), (2, -2)):
        d.point((fx + dx, fy + dy), fill=ice)
    d.point((cx, 20), fill=SKIN_D)                                  # nose
    d.point((cx - 1, 21), fill=SKIN_D)
    d.rectangle([cx - 13, 30, cx + 12, 31], fill=(200, 205, 220))   # silver collar
    d.line([(cx - 3, 30), (cx + 2, 30)], fill=(110, 190, 255))


def metal_glasses(im: Image.Image):
    """Round violet glasses over the eyes (drawn after them, so the eyes show through)."""
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    rim = (176, 32, 232)
    for x0 in (cx - 8, cx + 4):
        d.ellipse([x0 - 2, 12, x0 + 5, 20], outline=rim)
    d.line([(cx - 2, 15), (cx + 1, 15)], fill=rim)
    d.line([(cx - 11, 15), (cx - 10, 15)], fill=rim)
    d.line([(cx + 9, 15), (cx + 10, 15)], fill=rim)


def frame(shape: str, closed: bool, W=48, H=32) -> Image.Image:
    im = base(W, H)
    if LOOK == "chipmunk":
        chipmunk_extras(im)
    elif LOOK == "santa":
        santa_extras(im)
    elif LOOK == "curly":
        curly_extras(im)
    elif LOOK == "babylon":
        babylon_extras(im)
    elif LOOK == "justin":
        justin_extras(im)
    elif LOOK == "nick":
        nick_extras(im)
    elif LOOK == "joe":
        joe_extras(im)
    elif LOOK == "jc":
        jc_extras(im)
    elif LOOK == "frosty":
        frosty_extras(im)
    elif LOOK == "cupid":
        cupid_extras(im)
    elif LOOK == "hippo":
        hippo_extras(im)
    elif LOOK == "pitbull":
        pitbull_extras(im)
    elif LOOK == "alex":
        alex_extras(im)
    elif LOOK == "alex2":
        alex2_extras(im)
    elif LOOK == "warren":
        warren_extras(im)
    elif LOOK == "warren2":
        warren2_extras(im)
    elif LOOK == "warren2red":
        warren2_extras(im, (206, 40, 32), (140, 20, 22))                      # the red knit from the photo
    elif LOOK == "brandon":
        brandon_extras(im)
    elif LOOK == "brandon2":
        brandon2_extras(im)
    elif LOOK == "opalite":
        opalite_extras(im)
    elif LOOK == "carly":
        carly_extras(im)
    elif LOOK == "carlyrun":
        carlyrun_extras(im)
    elif LOOK == "mariah":
        mariah_extras(im)
    elif LOOK == "snc":
        snc_extras(im)
    elif LOOK == "decor":
        decor_extras(im)
    elif LOOK == "kristen":
        kristen_extras(im)
    elif LOOK == "sia":
        sia_extras(im)
    elif LOOK == "kirstin":
        kirstin_extras(im)
    elif LOOK == "scott":
        scott_extras(im)
    elif LOOK == "anna":
        anna_extras(im)
    elif LOOK == "cowboy":
        cowboy_extras(im)
    elif LOOK == "garth":
        garth_extras(im)
    elif LOOK == "gene":
        gene_extras(im)
    elif LOOK == "luke":
        luke_extras(im)
    elif LOOK == "worker":
        worker_extras(im)
    elif LOOK == "rescue":
        rescue_extras(im)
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
    elif LOOK == "bieber":
        bieber_extras(im)
    elif LOOK == "babybieber":
        babybieber_extras(im)
    elif LOOK == "metal":
        metal_extras(im)
    elif LOOK == "glam":
        glam_extras(im)
    elif LOOK == "sienna":
        sienna_extras(im)
    elif LOOK == "stella":
        stella_extras(im)
    elif LOOK == "cure":
        cure_extras(im)
    elif LOOK == "cure_flat":
        cure_flat_extras(im)
    elif LOOK == "snowsinger":
        snowsinger_extras(im)
    elif LOOK == "violetshades":
        violetshades_extras(im)
    elif LOOK == "dreamer":
        dreamer_extras(im)
    elif LOOK == "flo":
        flo_extras(im)
    elif LOOK == "will":
        will_extras(im)
    elif LOOK == "nightshift":
        nightshift_extras(im)
    eyes(im, closed)
    if LOOK == "flo":
        flo_glasses(im)
    if LOOK == "metal":
        metal_glasses(im)
    elif LOOK == "violetshades":
        violet_glasses(im, closed)
    if LOOK == "cure_flat" and not closed:                             # heavy smoky lids over the top of each eye
        d = ImageDraw.Draw(im)
        cx = im.width // 2
        for x0 in (cx - 8, cx + 4):
            d.rectangle([x0, 13, x0 + 3, 14], fill=(160, 118, 176))
            d.line([(x0 - 1, 15), (x0 + 4, 15)], fill=LASH)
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
