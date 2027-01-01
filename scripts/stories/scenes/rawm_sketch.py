"""Carly Rae Jepsen 'Run Away With Me' - the song title hand-written in script by xLights' Sketch effect on the front
of both mega trees through the build (user 2026-12-22: "sketch script the song ... on the tree perhaps around 40s").
One word per line, stacked down the front half of the cone (a 360 tree only shows about half its width).

Pen strokes: rawm_sketch_strokes.json, the words in the single-stroke Hershey "script simplex" font (public domain),
y up, about 10 units a line. See poy_sketch.py for the Sketch string format.

    python stories/scenes/rawm_sketch.py SEQ                      # add / replace the Sketch effects
    python stories/scenes/rawm_sketch.py --preview OUT.png        # draw it on the 32x75 tree locally
"""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS = json.loads((HERE / "rawm_sketch_strokes.json").read_text())
LINES = ["Run", "Away", "With", "Me"]
# (model, buffer w, h, colour 1, colour 2, thickness)
TREES = [("AA Mega Super Tree", 32, 75, "#FFFFFF", "#FF6FB0", 1), ("AA Mega Tree", 28, 50, "#FFFFFF", "#FF6FB0", 1)]
T0, T1, PCT = 38.6, 53.5, 70            # the pen draws for PCT % of the effect (38.6 -> ~49 s), then holds; fades out


def strokes(w, h):
    """Every stroke in 0..1 buffer space, y up. Each line fits a box ~52 % of the width (about the visible front) and
    ~21 % of the height, stretched taller than the font (letters read better tall on a tree)."""
    box_w, box_h, top = 0.52 * w, 0.21 * h, 0.97 * h
    out = []
    for i, word in enumerate(LINES):
        ss = WORDS[word]
        xs = [p[0] for s in ss for p in s]
        x0, x1 = min(xs), max(xs)
        sx = box_w / max(x1 - x0, 8.0)                          # short words (Me) don't grow past an 8-unit word
        sy = min(box_h / 10.0, sx * 2.6)
        base = top - (i + 1) * box_h - i * 0.02 * h + 0.25 * box_h   # descenders dip into the gap below
        cx = w / 2 - (x1 - x0) * sx / 2
        for s in ss:
            out.append([((cx + (x - x0) * sx) / w, (base + y * sy) / h) for x, y in s])
    return out


def sketch_def(w, h):
    paths = []
    for st in strokes(w, h):
        keep = [st[0]] + [p for k, p in enumerate(st[1:-1], 1) if k % 2 == 0] + [st[-1]]   # every other point is plenty
        paths.append(";".join(["%.4f,%.4f" % keep[0]] + ["L%.4f,%.4f" % p for p in keep[1:]]))
    return "|".join(paths)


def preview(out, w=32, h=75, scale=8):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w * scale, h * scale), (10, 6, 24))
    d = ImageDraw.Draw(im)
    for st in strokes(w, h):
        d.line([(x * w * scale, (1 - y) * h * scale) for x, y in st], fill=(255, 255, 255), width=round(1.4 * scale))
    im.resize((w, h), Image.BOX).resize((w * 6, h * 6), Image.NEAREST).save(out)


def add_one(r, model, w, h, c1, c2, thick):
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    el = next(el for el in r.find("ElementEffects") if el.get("name") == model)
    layers = el.findall("EffectLayer")
    for L in layers:
        for e in [e for e in L if e.get("name") == "Sketch"]:
            L.remove(e)                                         # a re-run replaces its own
    a, b = round(T0 * 40) * 25, round(T1 * 40) * 25
    lay = ET.Element("EffectLayer")                             # its own top layer: the tree's shaders sit below
    el.insert(list(el).index(layers[0]), lay)
    ET.SubElement(pals, "ColorPalette").text = (f"C_BUTTON_Palette1={c1},C_CHECKBOX_Palette1=1,"
                                                f"C_BUTTON_Palette2={c2},C_CHECKBOX_Palette2=1")
    ET.SubElement(db, "Effect").text = (
        "B_CHOICE_BufferStyle=Default,E_CHECKBOX_MotionEnabled=0,E_FILEPICKER_SketchBackground=,"
        f"E_SLIDER_DrawPercentage={PCT},E_SLIDER_SketchBackgroundOpacity=48,E_SLIDER_Thickness={thick},"
        f"E_TEXTCTRL_SketchDef={sketch_def(w, h).replace(',', '&comma;')},T_TEXTCTRL_Fadein=0.30,T_TEXTCTRL_Fadeout=1.50")
    ET.SubElement(lay, "Effect", name="Sketch", startTime=str(a), endTime=str(b),
                  ref=str(len(db) - 1), palette=str(len(pals) - 1))
    for L in el.findall("EffectLayer")[1:]:
        if not len(L):
            el.remove(L)
    print(f"{model}: title sketched {T0:.1f}-{T1:.1f} s")


def add(p):
    tree = ET.parse(p)
    r = tree.getroot()
    for t in TREES:
        add_one(r, *t)
    tree.write(p, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    if sys.argv[1] == "--preview":
        preview(sys.argv[2])
    else:
        add(sys.argv[1])
