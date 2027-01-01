"""Pip the snowman's singing face, 48x32: 10 mouths x eyes open / closed.  python adv_face.py OUT_DIR [SHEET.png]"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402

MOUTHS = {"AI": (5.2, 3.6), "E": (6, 2.2), "etc": (4, 1.8), "FV": (4.4, 1.1), "L": (4.4, 2.8), "MBP": (4.2, 0), "O": (3, 3.4),
          "rest": (0, 0), "U": (2, 2.2), "WQ": (1.7, 1.7)}
INK = (24, 40, 120)


def face(m, closed):
    w, h = MOUTHS[m]

    def draw(p):
        p.dot(24, 18, 15.6, C.WHITE, 13.6)
        p.box(9, 29, 39, 33, C.PLUM, 1.5)
        for x in (13, 20, 27, 34):
            p.box(x, 29, x + 2.4, 33, C.STRAW)
        p.poly([(10, 9), (13, 2), (35, 2), (38, 9)], C.LIME)
        for x in (17, 23, 29):
            p.box(x, 2, x + 2, 7, C.SPRUCE)
        p.box(8.6, 6.4, 39.4, 10, C.STRAW, 1.6)
        p.dot(24, 1.6, 2.6, C.ORCHID)
        for sg in (-1, 1):
            x = 24 + sg * 6
            if closed:
                p.arc(x, 14, 2.4, 10, 170, INK, 1.2)
            else:
                p.dot(x, 14.6, 2.1, INK, 2.7)
                p.dot(x - .8, 13.6, .8, C.WHITE)
            p.dot(24 + sg * 10.6, 19.6, 2, C.SALMON, 1.5)
        p.dot(24, 18.2, 1.9, C.EMBER, 1.7)
        y = 23.8
        if m == "rest":
            p.arc(24, 20.4, 5, 30, 150, INK, 1.2)
        elif m == "MBP":
            p.line([(24 - w, y), (24 + w, y)], INK, 1.3)
        else:
            p.dot(24, y, w, (150, 10, 50), h)
            if m in ("AI", "E", "L", "etc"):
                p.box(24 - w * .55, y - h, 24 + w * .55, y - h + 1.2, C.WHITE)
            if m in ("AI", "L"):
                p.dot(24, y + h * .5, w * .5, C.EMBER, h * .42)
    return C.big(48, 32, draw, U=32)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (5 * 245, 4 * 165), (30, 20, 60))
    for i, m in enumerate(MOUTHS):
        for j, closed in enumerate((False, True)):
            im = face(m, closed)
            im.save(out / f"PipSnowman_{m}_{'EC' if closed else 'EO'}.png")
            z = im.resize((240, 160), Image.NEAREST)
            sheet.paste(z, ((i % 5) * 245, (i // 5 + 2 * j) * 165), z)
    if len(sys.argv) > 2:
        sheet.save(sys.argv[2])
