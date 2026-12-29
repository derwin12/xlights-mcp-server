"""'YOU' on the candy canes (user 2026-12-21: "i was trying to see if YOU could fit on the candy cane"): the letters stacked
down the straight stem of every cane, one 4x4 letter each - a stem is 4 columns of 14 pixels - at every sung 'pictures of
YOU'. The letters light one after the other; the rest of the cane is near-black, so they stand out.

    python stories/scenes/poy_canes.py SEQ.xsq --layout SHOW/xlights_rgbeffects.xml      # a re-run replaces its own
"""
import base64
import io
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cube_letters import pic_settings  # noqa: E402
from poy_common import CHAMP, ROSE, SKY  # noqa: E402

CANES = ["Cane-1", "Cane-2", "Cane-3", "Cane-4"]
TIMES = (27.48, 38.60, 179.03, 194.20, 212.05)
HOLD, STEP = 1.8, 0.15
LETTERS = (("Y", ROSE, ("#..#", "#..#", ".##.", ".##.")), ("O", CHAMP, (".##.", "#..#", "#..#", ".##.")),
           ("U", SKY, ("#..#", "#..#", "#..#", ".##.")))


def nodes(m):
    if m.get("CustomModelCompressed"):
        return [(int(a[2]), int(a[1])) for a in (t.split(",") for t in m.get("CustomModelCompressed").split(";"))]
    return [(x, y) for y, row in enumerate(m.get("CustomModel").split("|")[0].split(";"))
            for x, v in enumerate(row.split(",")) if v.strip()]


def png(m, n):
    """The cane with its first n letters lit."""
    pts, w, h = nodes(m), int(m.get("CustomWidth")), int(m.get("CustomHeight"))
    xs = sorted({x for x, y in pts if y > h * 0.45})
    col = {x: sorted(y for q, y in pts if q == x and y > h * 0.24) for x in xs}
    assert len(xs) == 4 and all(len(v) >= 14 for v in col.values()), "a stem of 4 columns, 14 pixels each"
    lit = {}
    for k, (_, c, rows) in enumerate(LETTERS[:n]):
        for r, row in enumerate(rows):
            for i, b in enumerate(row):
                if b == "#":
                    lit[xs[i], col[xs[i]][k * 5 + r]] = c
    # every picture pixel takes the colour of its nearest light: single pixels missed the lights in the render (v14)
    im = Image.new("RGBA", (w, h))
    for y in range(h):
        for x in range(w):
            q = min(pts, key=lambda n: (n[0] - x) ** 2 + (n[1] - y) ** 2)
            im.putpixel((x, y), lit.get(q, (1, 1, 1)) + (255,))
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def main(p, layout):
    tree = ET.parse(p)
    r = tree.getroot()
    db, pals, eff, disp, media = (r.find(k) for k in ("EffectDB", "ColorPalettes", "ElementEffects", "DisplayElements", "SequenceMedia"))
    models = {m.get("name"): m for m in ET.parse(layout).getroot().iter("model")}
    for n in [n for n in media if (n.get("path") or "").startswith("CaneLetters/")]:
        media.remove(n)
    ET.SubElement(pals, "ColorPalette").text = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1"
    pal, count = str(len(pals) - 1), 0
    for j, cane in enumerate(CANES):
        refs = []
        for n in (1, 2, 3):
            path = f"CaneLetters/{cane}_{n}.png"
            ET.SubElement(ET.SubElement(media, "Image", path=path), "Data").text = png(models[cane], n)
            st = pic_settings(path) + (",T_TEXTCTRL_Fadeout=0.30" if n == 3 else "")
            ET.SubElement(db, "Effect").text = st
            refs.append(str(len(db) - 1))
        for parent, tag in ((eff, {}), (disp, dict(collapsed="0", visible="1", active="0"))):
            if not any(e.get("name") == cane for e in parent):   # the row goes below the canes' group, so it wins
                at = next(i for i, e in enumerate(parent) if e.get("name") == "Group - Candy Canes") + 1 + j
                parent.insert(at, ET.Element("Element", dict(type="model", name=cane, **tag)))
        el = next(e for e in eff if e.get("name") == cane)
        mine = [L for L in el.findall("EffectLayer")
                if any("CaneLetters/" in (db[int(e.get("ref"))].text or "") for e in L)]
        for L in mine:
            el.remove(L)
        lay = ET.Element("EffectLayer")
        el.insert(0, lay)
        for t in TIMES:
            cuts = [t, t + STEP, t + 2 * STEP, t + HOLD]
            for ref, a, b in zip(refs, cuts, cuts[1:]):
                ET.SubElement(lay, "Effect", ref=ref, name="Pictures", startTime=str(round(a * 40) * 25),
                              endTime=str(round(b * 40) * 25), palette=pal)
                count += 1
    tree.write(p, encoding="UTF-8", xml_declaration=True)
    print(f"YOU on {len(CANES)} canes, {len(TIMES)} times: {count} effects")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[sys.argv.index("--layout") + 1])
