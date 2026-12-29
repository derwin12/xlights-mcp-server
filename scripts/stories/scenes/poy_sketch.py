"""The Cure 'Pictures of You' - "The Cure" written out by hand with xLights' Sketch effect (the pen draws the strokes
in order as the effect plays) in the intro: TV-Right, Matrix Garage Right (first) and Matrix - 1L (see PLACES). Our own script lettering, not the
band's logo.

    python stories/scenes/poy_sketch.py SEQ                 # add / replace the Sketch effects on TV-Right
    python stories/scenes/poy_sketch.py --preview OUT.png   # draw the strokes locally (150x100, like the TV)

A sketch string (SketchEffectDrawing.cpp): paths split by '|', path parts by ';', a path starts with a point, then
'L x,y' lines (commas stored as &comma; in the effect settings) / 'Q cx,cy,x,y' / 'C c1x,c1y,c2x,c2y,x,y' curves; x, y in 0..1 with y UP (0 = bottom).
"""

import re
import sys
import xml.etree.ElementTree as ET

# strokes on a 300 x 200 design grid, y DOWN (converted on output); baseline 132, x-height 104, ascenders ~60
STROKES = [
    # T: a wavy crossbar, then the stem
    [(34, 74), ("C", (58, 56), (96, 76), (126, 60))],
    [(84, 68), ("C", (84, 96), (83, 118), (82, 132))],
    # h + e in one stroke: the loop up, back down the stem, the hump, into a looped e
    [(96, 132), ("C", (104, 104), (122, 64), (113, 58)), ("C", (104, 54), (100, 100), (101, 132)),
     ("C", (104, 110), (124, 100), (126, 114)), ("C", (127, 122), (124, 130), (132, 132)),
     ("C", (142, 134), (154, 124), (154, 116)), ("C", (154, 106), (140, 106), (137, 116)),
     ("C", (134, 128), (144, 136), (160, 128))],
    # C: a big open curve
    [(222, 76), ("C", (212, 58), (176, 60), (172, 96)), ("C", (168, 128), (196, 142), (218, 126))],
    # u r e in one stroke
    [(220, 104), ("C", (216, 122), (222, 133), (230, 132)), ("C", (238, 131), (242, 118), (244, 104)),
     ("C", (242, 118), (242, 130), (252, 132)), ("C", (258, 132), (260, 120), (260, 104)),
     ("C", (262, 112), (266, 104), (276, 106)), ("C", (272, 116), (272, 128), (282, 128)),
     ("C", (292, 128), (298, 116), (294, 110)), ("C", (290, 104), (280, 110), (282, 120)),
     ("C", (284, 132), (294, 136), (300, 130))],
]
W, H = 300.0, 200.0
X0, X1 = 28.0, 304.0           # the lettering's extent: stretched to fill 4 %..96 % of the screen width
Y0, Y1 = 50.0, 142.0


def norm(p):
    x, y = p
    nx = 0.04 + 0.92 * (x - X0) / (X1 - X0)
    ny = 0.5 + (0.86 * (Y1 - Y0) / (X1 - X0) * 1.5) * ((Y0 + Y1) / 2 - y) / (Y1 - Y0)
    return nx, ny


def sketch_def():
    paths = []
    for st in STROKES:
        parts = ["%.4f,%.4f" % norm(st[0])]
        for seg in st[1:]:
            if seg[0] == "C":
                parts.append("C" + ",".join("%.4f,%.4f" % norm(p) for p in seg[1:]))
            else:
                parts.append("L%.4f,%.4f" % norm(seg[1]))
        paths.append(";".join(parts))
    return "|".join(paths)


def preview(out, w=150, h=100, scale=4):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w * scale, h * scale), (10, 6, 24))
    d = ImageDraw.Draw(im)
    for st in STROKES:
        pts, prev = [], norm(st[0])
        pts.append(prev)
        for seg in st[1:]:
            c1, c2, p = (norm(q) for q in seg[1:])
            for k in range(1, 25):
                t = k / 24
                pts.append(tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * e
                                 for a, b, c, e in zip(prev, c1, c2, p)))
            prev = p
        d.line([(x * w * scale, (1 - y) * h * scale) for x, y in pts], fill=(245, 215, 110), width=3 * scale)
    im.save(out)


# where it plays: TV-Right through the intro; Garage Right opens the show with it before the camera rises (0.3-4.8 s);
# Matrix - 1L takes over from 5 s to the first sung word (user 2026-12-20: "put that on the garage and 1L on the intro")
PLACES = [("TV-Right", None, None, "#F5D76E", "#FF8AD8", 3, 55),
          ("Matrix Garage Right", 0.3, 4.8, "#F5D76E", "#FFFFFF", 2, 60),
          ("Matrix - 1L", 5.0, None, "#FF8AD8", "#A000E8", 1, 50)]


def add_one(r, model, t0, t1, c1, c2, thick, pct):
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    el = next(el for el in r.find("ElementEffects") if el.get("name") == model)
    layers = el.findall("EffectLayer")
    for L in layers:
        for e in [e for e in L if e.get("name") == "Sketch"]:
            L.remove(e)                                   # a re-run replaces its own
    for L in layers[1:]:
        if not len(L):
            el.remove(L)
    layers = el.findall("EffectLayer")
    a, b = round(t0 * 40) * 25, round(t1 * 40) * 25
    lay = layers[0]                                       # the top layer, if it is free for the span
    if any(int(e.get("startTime")) < b and int(e.get("endTime")) > a for e in lay):
        lay = ET.Element("EffectLayer")
        el.insert(list(el).index(layers[0]), lay)
    ET.SubElement(pals, "ColorPalette").text = (f"C_BUTTON_Palette1={c1},C_CHECKBOX_Palette1=1,"
                                                f"C_BUTTON_Palette2={c2},C_CHECKBOX_Palette2=1")
    ET.SubElement(db, "Effect").text = (
        "B_CHOICE_BufferStyle=Default,E_CHECKBOX_MotionEnabled=0,E_FILEPICKER_SketchBackground=,"
        f"E_SLIDER_DrawPercentage={pct},E_SLIDER_SketchBackgroundOpacity=48,E_SLIDER_Thickness={thick},"
        f"E_TEXTCTRL_SketchDef={sketch_def().replace(',', '&comma;')},T_TEXTCTRL_Fadein=0.20,T_TEXTCTRL_Fadeout=0.80")
    ET.SubElement(lay, "Effect", name="Sketch", startTime=str(a), endTime=str(b),
                  ref=str(len(db) - 1), palette=str(len(pals) - 1))
    lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
    print(f"{model}: 'The Cure' sketched {t0:.1f}-{t1:.1f} s")


def add(p):
    sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
    from poy_common import P
    tree = ET.parse(p)
    r = tree.getroot()
    tv = next(el for el in r.find("ElementEffects") if el.get("name") == "TV-Right")
    first = min(int(e.get("startTime")) for L in tv.findall("EffectLayer") for e in L if e.get("name") == "Text") / 1000
    end = min(first - 0.3, P["verse1"][0] - 0.3)
    for model, t0, t1, c1, c2, thick, pct in PLACES:
        add_one(r, model, t0 if t0 is not None else 1.0, t1 if t1 is not None else end, c1, c2, thick, pct)
    tree.write(p, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    if sys.argv[1] == "--preview":
        preview(sys.argv[2])
    else:
        add(sys.argv[1])
    _ = re
