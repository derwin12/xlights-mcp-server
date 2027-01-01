"""A lips-only singing face: big red lips on a transparent background, nothing else (user 2026-12-14: "create another
singing face with just the lip movements ... store that on the filesystem as blank-eo-AI etc").

    python scripts/lips_face.py OUT_DIR [--size 48x32] [--prefix blank] [--sheet SHEET.png]
        [--lip "#D81C2C" --lip-dark "#8C0C1C" --mouth "#3C0610" --teeth "#FFFAF5" --tongue "#F06E78"]

Writes <prefix>-eo-<mouth>.png and an identical <prefix>-ec-<mouth>.png for the ten xLights mouths (AI E etc FV L MBP O
rest U WQ) - no eyes, so the closed-eye set is the same picture (a face def with only open-eye images flashes red on
Auto eyes). Drawn 8x larger and reduced to LED size with hard edges (an LED is on or off). The face def should use
ImagePlacement "Scaled" (add_face_def.py does), so the lips fill any matrix or prop they are put on.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

MOUTHS = ["AI", "E", "etc", "FV", "L", "MBP", "O", "rest", "U", "WQ"]
SS = 8          # supersampling


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lips(shape, W, H, C):
    """One mouth on a W x H transparent canvas. Coordinates in units of the canvas (0..1), drawn at SS x."""
    im = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    X = lambda u: u * W * SS                                    # noqa: E731
    Y = lambda v: v * H * SS                                    # noqa: E731
    cx, cy = 0.5, 0.5
    # (half width, opening height, upper lip thickness, lower lip thickness, show: teeth_top, teeth_bottom, tongue)
    spec = {
        "rest": (0.36, 0.00, 0.14, 0.17, 0, 0, 0),
        "MBP":  (0.33, 0.00, 0.10, 0.12, 0, 0, 0),
        "etc":  (0.36, 0.10, 0.14, 0.16, 1, 0, 0),
        "AI":   (0.38, 0.42, 0.13, 0.15, 1, 0, 1),
        "E":    (0.42, 0.16, 0.12, 0.14, 1, 1, 0),
        "O":    (0.24, 0.42, 0.15, 0.17, 0, 0, 1),
        "U":    (0.18, 0.16, 0.18, 0.20, 0, 0, 0),
        "WQ":   (0.13, 0.12, 0.18, 0.20, 0, 0, 0),
        "FV":   (0.36, 0.08, 0.13, 0.16, 2, 0, 0),
        "L":    (0.34, 0.30, 0.13, 0.15, 1, 0, 2),
    }[shape]
    hw, op, up, lo, tt, tb, tg = spec
    top_y, bot_y = cy - op / 2, cy + op / 2                     # the opening
    # lips: an outer lens shape, then the dark opening cut in
    outer = [cx - hw, top_y - up, cx + hw, bot_y + lo]
    round_ = shape in ("O", "U", "WQ")
    if round_:
        d.ellipse([X(outer[0]), Y(outer[1]), X(outer[2]), Y(outer[3])], fill=C["lip"])
    else:
        # upper lip with a cupid's bow, lower lip a fuller curve
        n = 24
        pts = []
        for i in range(n + 1):                                  # upper edge, left -> right
            u = -1 + 2 * i / n
            bow = 0.05 * max(0.0, 1 - abs(abs(u) - 0.25) / 0.25) - 0.03 * max(0.0, 1 - abs(u) / 0.12)
            pts.append((X(cx + u * hw), Y(top_y - up * (1 - u * u) ** 0.5 - bow * (1 - u * u))))
        for i in range(n + 1):                                  # lower edge, right -> left
            u = 1 - 2 * i / n
            pts.append((X(cx + u * hw), Y(bot_y + lo * (1 - u * u) ** 0.6)))
        d.polygon(pts, fill=C["lip"])
        # the line between the lips / shade on the upper lip's lower edge
        d.line([(X(cx - hw * 0.95), Y(top_y)), (X(cx), Y(top_y + 0.02)), (X(cx + hw * 0.95), Y(top_y))],
               fill=C["lip_dark"], width=max(1, int(0.05 * H * SS)))
    if op > 0:
        ow = hw * (0.62 if round_ else 0.86)
        box = [X(cx - ow), Y(top_y), X(cx + ow), Y(bot_y)]
        d.ellipse(box, fill=C["mouth"])
        if tt == 1:                                             # top teeth
            d.rectangle([X(cx - ow * 0.7), Y(top_y), X(cx + ow * 0.7), Y(top_y + min(op * 0.35, 0.08))],
                        fill=C["teeth"])
        if tt == 2:                                             # FV: top teeth over the lower lip
            d.rectangle([X(cx - ow * 0.75), Y(top_y - 0.02), X(cx + ow * 0.75), Y(bot_y + 0.06)], fill=C["teeth"])
        if tb:
            d.rectangle([X(cx - ow * 0.7), Y(bot_y - min(op * 0.35, 0.07)), X(cx + ow * 0.7), Y(bot_y)],
                        fill=C["teeth"])
        if tg == 1:                                             # tongue resting low
            d.ellipse([X(cx - ow * 0.55), Y(bot_y - op * 0.4), X(cx + ow * 0.55), Y(bot_y + op * 0.1)],
                      fill=C["tongue"])
        if tg == 2:                                             # L: tongue tip up behind the top teeth
            d.ellipse([X(cx - ow * 0.3), Y(top_y + op * 0.15), X(cx + ow * 0.3), Y(bot_y)], fill=C["tongue"])
    small = im.resize((W, H), Image.LANCZOS)
    a = small.getchannel("A").point(lambda v: 255 if v >= 110 else 0)
    small.putalpha(a)
    return small


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--size", default="48x32")
    ap.add_argument("--prefix", default="blank")
    ap.add_argument("--sheet", type=Path)
    ap.add_argument("--lip", default="#D81C2C")
    ap.add_argument("--lip-dark", default="#8C0C1C")
    ap.add_argument("--mouth", default="#3C0610")
    ap.add_argument("--teeth", default="#FFFAF5")
    ap.add_argument("--tongue", default="#F06E78")
    a = ap.parse_args()
    W, H = (int(v) for v in a.size.lower().split("x"))
    C = {k: hexrgb(getattr(a, k)) + (255,) for k in ("lip", "lip_dark", "mouth", "teeth", "tongue")}
    a.out.mkdir(parents=True, exist_ok=True)
    frames = []
    for m in MOUTHS:
        im = lips(m, W, H, C)
        for eyes in ("eo", "ec"):
            im.save(a.out / f"{a.prefix}-{eyes}-{m}.png")
        frames.append(im)
    print(f"{len(MOUTHS) * 2} images in {a.out} ({W}x{H}, {a.prefix}-eo-/-ec-<mouth>.png)")
    if a.sheet:
        z = 6
        sheet = Image.new("RGB", (len(frames) * (W + 2) * z, H * z + 14), (24, 24, 30))
        dd = ImageDraw.Draw(sheet)
        for i, (m, f) in enumerate(zip(MOUTHS, frames)):
            sheet.paste(f.resize((W * z, H * z), Image.NEAREST), (i * (W + 2) * z, 0), f.resize((W * z, H * z),
                                                                                                  Image.NEAREST))
            dd.text((i * (W + 2) * z + 4, H * z + 1), m, fill=(255, 255, 0))
        sheet.save(a.sheet)


if __name__ == "__main__":
    main()
