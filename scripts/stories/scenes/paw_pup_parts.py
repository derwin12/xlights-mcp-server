"""Parts of the three PAW pup props in ShowFolderScott (Chase, Marshall, Rubble: Custom models, 400 nodes, no submodels).

The models have no submodels, so each node is put into a part by where it sits on the custom grid (col = x,
row = y): hat, hat badge, ears, eyes (ring + pupil), muzzle, head, chest badge, collar / vest and paws.
`parts(model, layout)` returns {part: [(x, y), ...]}; `python paw_pup_parts.py OUT.png` draws them coloured to check.
"""
import math
import sys
import xml.etree.ElementTree as ET

LAYOUT = "F:/ShowFolderScott/xlights_rgbeffects.xml"

# per pup: hat badge (cx, cy, r), hat bottom row, ear test, eyes [(cx, cy)], eye ring r, pupil r,
# muzzle box (x0, x1, y0, y1), chest badge (cx, cy, r), head bottom row, paw top row
SPEC = {
    "Chase": dict(badge=(230, 52, 48), hat=lambda x, y: y < 150 and 78 < x < 385,
                  ear=lambda x, y: y < 250 and (x < 95 or x > 365),
                  eyes=[(150, 305), (310, 305)], ring=68, pupil=30,
                  muzzle=(185, 275, 160, 405), chest=(232, 578, 42), head=432, paw=530),
    "Marshall": dict(badge=(263, 122, 50), hat=lambda x, y: y < 240 and (y < 212 or 40 < x < 500),
                     ear=lambda x, y: 245 < y < 425 and (x < 135 or x > 400),
                     eyes=[(198, 322), (340, 320)], ring=58, pupil=28,
                     muzzle=(215, 315, 355, 440), chest=(265, 495, 40), head=440, paw=525),
    "Rubble": dict(badge=(258, 72, 50), hat=lambda x, y: y < 205,
                   ear=lambda x, y: False,
                   eyes=[(172, 300), (350, 300)], ring=62, pupil=26,
                   muzzle=(200, 320, 350, 420), chest=(250, 540, 40), head=462, paw=525),
}


def nodes(model: str, layout: str = LAYOUT):
    r = ET.parse(layout).getroot()
    m = next(m for m in r.iter("model") if m.get("name") == model)
    w, h = int(m.get("CustomWidth")), int(m.get("CustomHeight"))
    pts = []
    for t in (m.get("CustomModelCompressed") or "").split(";"):
        if t:
            n, row, col = map(int, t.split(","))
            pts.append((col, row))
    return w, h, pts


def classify(model: str, x: int, y: int) -> str:
    s = SPEC[model]
    bx, by, br = s["badge"]
    if math.hypot(x - bx, y - by) < br:
        return "badge"
    if s["hat"](x, y):
        return "hat"
    if s["ear"](x, y):
        return "ear"
    for ex, ey in s["eyes"]:
        d = math.hypot(x - ex, y - ey)
        if d < s["pupil"]:
            return "pupil"
        if d < s["ring"]:
            return "eye"
    x0, x1, y0, y1 = s["muzzle"]
    if x0 < x < x1 and y0 < y < y1:
        return "muzzle"
    cx, cy, cr = s["chest"]
    if math.hypot(x - cx, y - cy) < cr:
        return "tag"
    if y >= s["paw"] and abs(x - cx) > 70:
        return "paw"
    if y < s["head"]:
        return "head"
    return "collar"


def parts(model: str, layout: str = LAYOUT):
    w, h, pts = nodes(model, layout)
    out: dict[str, list] = {}
    for x, y in pts:
        out.setdefault(classify(model, x, y), []).append((x, y))
    return w, h, out


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    col = {"badge": (255, 215, 0), "hat": (0, 80, 255), "ear": (160, 90, 40), "pupil": (0, 255, 255),
           "eye": (255, 255, 255), "muzzle": (255, 160, 200), "tag": (255, 120, 0), "paw": (0, 255, 0),
           "head": (200, 150, 90), "collar": (255, 0, 0)}
    tiles = []
    for name in SPEC:
        w, h, ps = parts(name)
        im = Image.new("RGB", (w, h))
        d = ImageDraw.Draw(im)
        for p, pts in ps.items():
            for x, y in pts:
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=col[p])
        print(name, {p: len(v) for p, v in ps.items()})
        tiles.append(im)
    o = Image.new("RGB", (sum(t.width for t in tiles) + 40, max(t.height for t in tiles)), (40, 40, 40))
    x = 0
    for t in tiles:
        o.paste(t, (x, 0))
        x += t.width + 20
    o.save(sys.argv[1])
