"""An original singing ROBOT face for the Faces effect (One More Time 2026, user 2026-12-18): a round chrome bubble
helmet with orange ear bolts and a short antenna, a dark wrap-round visor with LED eyes, and the mouth drawn as a
little LED level meter (vocoder voice) shaped per phoneme. Hi-vis collar to tie in with the worker skit.
Deliberately NOT either Daft Punk helmet (no copied visor shapes / colours) - an original robot.

Same 20 files as ghibli_face.py: <Name>_<mouth>_<EO|EC>.png, transparent surround.

    python scripts/robot_face.py OUT_DIR --name VocoBot [--size 48x32] [--sheet sheet.png]
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw

MOUTHS = ["AI", "E", "etc", "FV", "L", "MBP", "O", "rest", "U", "WQ"]
# meter column heights (7 columns, px) per mouth shape
METER = {
    "AI": [2, 4, 6, 7, 6, 4, 2], "E": [2, 3, 4, 4, 4, 3, 2], "etc": [1, 2, 3, 4, 3, 2, 1],
    "FV": [1, 2, 2, 2, 2, 2, 1], "L": [1, 3, 4, 3, 4, 3, 1], "MBP": [0, 1, 1, 1, 1, 1, 0],
    "O": [0, 3, 5, 6, 5, 3, 0], "rest": [0, 0, 1, 1, 1, 0, 0], "U": [0, 0, 3, 4, 3, 0, 0],
    "WQ": [0, 1, 3, 3, 3, 1, 0],
}
CHROME, CHROME_L, CHROME_D, CHROME_DD = (200, 206, 216), (245, 248, 255), (140, 146, 160), (90, 94, 108)
VISOR, RIM, EYE = (12, 16, 44), (40, 210, 255), (90, 235, 255)
BOLT, TIP = (255, 106, 0), (255, 40, 40)
LIME, YELLOW, PINK = (205, 255, 20), (255, 220, 0), (255, 60, 160)
STRIPE = (220, 228, 236)


def frame(shape: str, closed: bool, W=48, H=32) -> Image.Image:
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W // 2
    # antenna
    d.line([cx, 0, cx, 3], fill=CHROME_D)
    d.rectangle([cx - 1, 0, cx, 1], fill=TIP)
    # helmet: a round dome, shaded
    d.ellipse([cx - 15, 3, cx + 14, 33], fill=CHROME_D)
    d.ellipse([cx - 14, 3, cx + 13, 31], fill=CHROME)
    d.arc([cx - 12, 5, cx + 4, 20], 190, 260, fill=CHROME_L, width=2)      # highlight, top left
    # ear bolts
    for x in (cx - 17, cx + 15):
        d.rectangle([x, 14, x + 2, 19], fill=BOLT)
        d.point((x + 1, 16), fill=(255, 180, 90))
    # visor: rounded, with a cyan rim
    d.rounded_rectangle([cx - 12, 9, cx + 11, 25], radius=4, fill=VISOR, outline=RIM)
    d.line([cx - 9, 10, cx - 4, 10], fill=(70, 80, 130))                     # glint on the glass
    # eyes: LED pills, or happy ^ ^ when closed
    for ex in (cx - 7, cx + 3):
        if closed:
            d.line([ex, 14, ex + 2, 12], fill=EYE)
            d.line([ex + 2, 12, ex + 4, 14], fill=EYE)
        else:
            d.rectangle([ex, 12, ex + 3, 14], fill=EYE)
            d.point((ex, 12), fill=(220, 255, 255))
    # mouth: an LED level meter growing up and down from the centre line
    base = 20
    for i, hgt in enumerate(METER[shape]):
        x = cx - 7 + i * 2
        if hgt == 0:
            d.point((x, base), fill=(40, 60, 90))
            continue
        top, bot = base - (hgt - 1) // 2 - (hgt - 1) % 2, base + (hgt - 1) // 2
        top, bot = max(16, top), min(24, bot)
        for y in range(top, bot + 1):
            dist = abs(y - base)
            col = LIME if dist <= 1 else (YELLOW if dist == 2 else PINK)
            d.point((x, y), fill=col)
    # chin + hi-vis collar
    d.rectangle([cx - 10, 29, cx + 9, 31], fill=CHROME_DD)
    d.rectangle([cx - 13, 30, cx + 12, 31], fill=LIME)
    d.line([cx - 13, 31, cx + 12, 31], fill=STRIPE)
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--name", default="VocoBot")
    ap.add_argument("--size", default="48x32")
    ap.add_argument("--sheet", type=Path)
    a = ap.parse_args()
    W, H = (int(v) for v in a.size.split("x"))
    a.out.mkdir(parents=True, exist_ok=True)
    from face_transparent import transparent
    tiles = []
    for m in MOUTHS:
        for closed in (False, True):
            im = frame(m, closed, W, H)
            transparent(im).save(a.out / f"{a.name}_{m}_{'EC' if closed else 'EO'}.png")
            tiles.append(im)
    if a.sheet:
        z = 8
        sheet = Image.new("RGB", (5 * (W * z + 6), 4 * (H * z + 6)), (30, 30, 30))
        for i, im in enumerate(t for j, t in enumerate(tiles) if j % 2 == 0):
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), ((i % 5) * (W * z + 6), (i // 5) * (H * z + 6)))
        for i, im in enumerate(tiles[1:4:2]):
            sheet.paste(im.resize((W * z, H * z), Image.NEAREST), (i * (W * z + 6), 2 * (H * z + 6)))
        sheet.save(a.sheet)
    print(f"wrote {len(tiles)} images to {a.out}")


if __name__ == "__main__":
    main()
