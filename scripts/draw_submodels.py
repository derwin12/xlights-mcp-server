"""Draw a custom model's submodels as contact sheets - one panel per submodel, each line in its own colour, the rest of
the model as grey dots (user 2026-12-02: see the ornament / Showstopper spinner submodels to come up with effects).

    python scripts/draw_submodels.py "SS Spinner L" OUT_PREFIX [--layout $SHOW_PROD/xlights_rgbeffects.xml]
        [--per-page 40] [--cols 8] [--scale 4]

Writes OUT_PREFIX_1.png, _2.png ... The first panel is the whole model in node order (blue -> orange). Panel titles
give the submodel name, line count and buffer direction (h = each line is a row, v = each line is a column).
"""
from show_folders import show_path  # role -> path, see docs/show-folders.md

import argparse
import re
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

COLS = [(255, 60, 60), (60, 255, 60), (80, 140, 255), (255, 220, 0), (255, 0, 255), (0, 255, 255), (255, 140, 0),
        (200, 200, 255), (160, 255, 120), (255, 160, 200), (120, 80, 255), (255, 255, 255)]


def nodes(spec):
    out = []
    for p in spec.split(","):
        p = p.strip()
        if not p:
            continue
        if "-" in p:
            a, b = map(int, p.split("-"))
            out += list(range(a, b + 1)) if a <= b else list(range(a, b - 1, -1))
        else:
            out.append(int(p))
    return out


def model_positions(m):
    pos = {}
    if m.get("CustomModelCompressed"):
        for t in m.get("CustomModelCompressed").split(";"):
            if t:
                n, row, col = map(int, t.split(",")[:3])
                pos[n] = (col, row)
    else:                                   # CustomModel: layers '|', rows ';', cells ','
        for row, line in enumerate(m.get("CustomModel", "").split("|")[0].split(";")):
            for col, cell in enumerate(line.split(",")):
                if cell.strip():
                    pos[int(cell)] = (col, row)
    return pos


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model")
    ap.add_argument("out_prefix")
    ap.add_argument("--layout", default=None)
    ap.add_argument("--per-page", type=int, default=40)
    ap.add_argument("--cols", type=int, default=8)
    ap.add_argument("--scale", type=float, default=4)
    ap.add_argument("--match", help="only submodels whose name matches this regex")
    ap.add_argument("--skip", help="leave out submodels whose name matches this regex")
    a = ap.parse_args()
    if not a.layout:
        a.layout = f"{show_path('prod')}/xlights_rgbeffects.xml"
    r = ET.parse(a.layout).getroot()
    m = next(x for x in r.find("models") if x.get("name") == a.model)
    pos = model_positions(m)
    w = max(x for x, _ in pos.values()) + 1
    h = max(y for _, y in pos.values()) + 1
    sc = a.scale
    W, H, pad = int(w * sc) + 8, int(h * sc) + 8, 18
    panels = [("ALL (node order)", "", [sorted(pos)])]
    for s in m.findall("subModel"):
        if (a.match and not re.search(a.match, s.get("name"))) or (a.skip and re.search(a.skip, s.get("name"))):
            continue
        lines = [nodes(v) for k, v in sorted(((k, v) for k, v in s.attrib.items() if k.startswith("line")),
                                              key=lambda kv: int(kv[0][4:]))]
        panels.append((s.get("name"), "v" if s.get("layout") == "vertical" else "h", lines))
    dot = max(1, sc * 0.45)
    pages = [panels[i:i + a.per_page] for i in range(0, len(panels), a.per_page)]
    for pi, page in enumerate(pages, 1):
        rows = (len(page) + a.cols - 1) // a.cols
        img = Image.new("RGB", (a.cols * W, rows * (H + pad)), (20, 20, 20))
        d = ImageDraw.Draw(img)
        for i, (name, lay, lines) in enumerate(page):
            ox, oy = (i % a.cols) * W, (i // a.cols) * (H + pad)
            d.text((ox + 3, oy + 3), f"{name} [{len(lines)}{lay}]"[:int(W / 6)], fill=(255, 255, 255))
            for x, y in pos.values():
                d.point((ox + 4 + x * sc, oy + pad + 4 + y * sc), fill=(70, 70, 70))
            allnodes = name.startswith("ALL")
            for li, ln in enumerate(lines):
                for j, n in enumerate(ln):
                    if n not in pos:
                        continue
                    x, y = pos[n]
                    c = (int(255 * j / len(ln)), 80, 255 - int(255 * j / len(ln))) if allnodes else COLS[li % len(COLS)]
                    cx, cy = ox + 4 + x * sc, oy + pad + 4 + y * sc
                    d.ellipse([cx - dot, cy - dot, cx + dot, cy + dot], fill=c)
        out = f"{a.out_prefix}_{pi}.png"
        img.save(out)
        print(out, img.size, len(page), "panels")


if __name__ == "__main__":
    main()
