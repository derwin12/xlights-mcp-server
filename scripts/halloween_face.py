"""Drawn Halloween singing faces (pixel art, one pixel per LED) for a 48x32 matrix - a pumpkin-king skeleton and a
carved jack-o'-lantern - in the same 10 mouths x eyes open/closed set as ghibli_face.py, so add_face_def /
set_faces / embed_faces take them unchanged.

    python scripts/halloween_face.py OUT_DIR --look skull|pumpkin --name <Name> [--size 48x32] [--sheet SHEET.png]

No black features (black = an unlit LED, see no-black-face-features): the skull's sockets are deep violet with a
green glint and its stitched grin opens onto dark plum; the pumpkin's carved eyes / nose / mouth glow candle yellow.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

MOUTHS = ["AI", "E", "etc", "FV", "L", "MBP", "O", "rest", "U", "WQ"]
# how far each mouth opens (rows) and how wide (half-width): rest / MBP closed, AI widest
OPEN = {"rest": (0, 8), "MBP": (0, 7), "etc": (1, 7), "FV": (1, 6), "E": (2, 8), "L": (2, 6),
        "AI": (4, 8), "O": (4, 4), "U": (3, 3), "WQ": (2, 2)}

BONE, BONE_D, BONE_L = (236, 240, 250), (150, 160, 190), (255, 255, 255)
SOCKET, GLINT, PLUM, STITCH = (52, 24, 84), (120, 255, 90), (90, 20, 60), (110, 110, 140)
TIE, TIE_D = (110, 100, 130), (70, 62, 90)

PUMP, PUMP_D, PUMP_L = (255, 110, 0), (200, 70, 0), (255, 160, 50)
STEM, STEM_D = (70, 150, 40), (40, 100, 25)
GLOW, GLOW_HOT = (255, 200, 40), (255, 250, 190)


def skull(shape: str, closed: bool, W: int, H: int) -> Image.Image:
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W // 2
    d.ellipse([cx - 12, 1, cx + 11, 29], fill=BONE_D)               # pale blue shade low and right
    d.ellipse([cx - 12, 0, cx + 10, 27], fill=BONE)                 # the tall round skull
    d.line([(cx - 8, 3), (cx - 4, 1)], fill=BONE_L)                 # sheen on the crown
    # eyes: big tall sockets, a green glint; closed = the socket narrows to a slanted slit
    for x0, flip in ((cx - 9, 0), (cx + 2, 1)):
        if closed:
            d.line([(x0, 14), (x0 + 6, 14)], fill=SOCKET)
            d.line([(x0 + 1, 15), (x0 + 5, 15)], fill=SOCKET)
            continue
        d.ellipse([x0, 7, x0 + 6, 17], fill=SOCKET)
        d.rectangle([x0 + (4 if flip else 2), 10, x0 + (4 if flip else 2), 11], fill=GLINT)
        d.point((x0 + (3 if flip else 1), 9), fill=BONE_L)
    d.point((cx - 1, 19), fill=SOCKET)                              # two nose slits
    d.point((cx + 1, 19), fill=SOCKET)
    d.point((cx - 1, 20), fill=SOCKET)
    # the long stitched grin, turning up at the corners
    rows, half = OPEN[shape]
    y = 23
    if rows:
        d.ellipse([cx - half, y - rows // 2, cx + half - 1, y + rows - rows // 2], fill=PLUM)
    d.line([(cx - 10, y - 2), (cx - 8, y)], fill=STITCH)
    d.line([(cx + 9, y - 2), (cx + 7, y)], fill=STITCH)
    d.line([(cx - 8, y), (cx + 7, y)], fill=STITCH)
    for x in range(cx - 7, cx + 7, 2):                              # the stitches across it
        top, bot = (y - 1, y + 1) if not rows else (y - rows // 2 - 1, y + rows - rows // 2 + 1)
        d.point((x, top), fill=STITCH)
        d.point((x, bot), fill=STITCH)
    if rows:
        d.line([(cx - 8, y), (cx - half, y)], fill=STITCH)
    # the bat bow tie under the chin (grey-violet: black would be unlit)
    by = 30
    d.polygon([(cx - 1, by), (cx - 7, by - 2), (cx - 5, by), (cx - 7, by + 1)], fill=TIE)
    d.polygon([(cx, by), (cx + 6, by - 2), (cx + 4, by), (cx + 6, by + 1)], fill=TIE)
    d.rectangle([cx - 1, by - 1, cx, by + 1], fill=TIE_D)
    return im


def pumpkin(shape: str, closed: bool, W: int, H: int) -> Image.Image:
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W // 2
    d.ellipse([cx - 17, 5, cx + 16, 31], fill=PUMP_D)               # outer lobes
    d.ellipse([cx - 11, 4, cx + 10, 31], fill=PUMP)                 # middle lobe
    d.ellipse([cx - 11, 4, cx + 10, 31], outline=PUMP_D)           # rib lines between the lobes
    d.line([(cx - 6, 7), (cx - 3, 5)], fill=PUMP_L)                 # sheen
    d.polygon([(cx - 2, 5), (cx - 1, 0), (cx + 2, 0), (cx + 1, 5)], fill=STEM)     # stem, curling right
    d.line([(cx + 2, 0), (cx + 4, 1)], fill=STEM_D)
    # carved triangle eyes glowing; closed = squinting slits (still lit)
    for x0, flip in ((cx - 11, 0), (cx + 3, 1)):
        if closed:
            d.line([(x0, 14 + flip), (x0 + 7, 15 - flip)], fill=GLOW)
            d.line([(x0 + 1, 15 + flip), (x0 + 6, 16 - flip)], fill=GLOW)
            continue
        d.polygon([(x0, 16), (x0 + 7, 16), (x0 + (5 if flip else 2), 9)], fill=GLOW)
        d.point((x0 + (5 if flip else 2), 13), fill=GLOW_HOT)
        d.point((x0 + (5 if flip else 2), 14), fill=GLOW_HOT)
    d.polygon([(cx - 2, 20), (cx + 1, 20), (cx - 1, 18)], fill=GLOW)  # nose
    # jagged carved grin: a crescent whose depth follows the mouth shape, two teeth left standing
    rows, half = OPEN[shape]
    y = 23
    w = max(half, 4) + 3
    if rows == 0:                                                   # closed: a thin lit smile line
        d.line([(cx - w, y - 2), (cx - w + 2, y), (cx + w - 3, y), (cx + w - 1, y - 2)], fill=GLOW)
        return im
    b = y + 1 + rows // 2 + 1                                       # bottom of the cut, deeper for open mouths
    d.polygon([(cx - w, y - 2), (cx - w + 3, y - 1), (cx + w - 4, y - 1), (cx + w - 1, y - 2),
               (cx + w - 3, b), (cx - w + 2, b)], fill=GLOW)
    d.line([(cx - w + 3, b - 1), (cx + w - 4, b - 1)], fill=GLOW_HOT)  # candle-hot inside edge
    for tx in (cx - 4, cx + 2):                                     # two top teeth left in the cut
        d.rectangle([tx, y - 1, tx + 1, y], fill=PUMP)
    if rows >= 2:
        d.rectangle([cx - 1, b - 1, cx, b], fill=PUMP)              # one bottom tooth
    return im


LOOKS = {"skull": skull, "pumpkin": pumpkin}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--name", required=True)
    ap.add_argument("--look", choices=sorted(LOOKS), required=True)
    ap.add_argument("--size", default="48x32")
    ap.add_argument("--sheet", type=Path)
    a = ap.parse_args()
    W, H = (int(v) for v in a.size.split("x"))
    draw = LOOKS[a.look]
    from face_transparent import transparent
    a.out.mkdir(parents=True, exist_ok=True)
    tiles = []
    for m in MOUTHS:
        for closed in (False, True):
            im = draw(m, closed, W, H)
            transparent(im).save(a.out / f"{a.name}_{m}_{'EC' if closed else 'EO'}.png")
            tiles.append(im)
    if a.sheet:
        z = 8
        sheet = Image.new("RGB", (5 * (W * z + 6), 3 * (H * z + 6)), (30, 30, 30))
        for i, im in enumerate(t for j, t in enumerate(tiles) if j % 2 == 0):
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), ((i % 5) * (W * z + 6), (i // 5) * (H * z + 6)))
        for i, im in enumerate(tiles[1:4:2]):
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), (i * (W * z + 6), 2 * (H * z + 6)))
        sheet.save(a.sheet)
    print(f"wrote {len(tiles)} images to {a.out}")


if __name__ == "__main__":
    main()
