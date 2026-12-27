"""Layered spiral looks for the mega trees, as a test sequence to browse in xLights and copy from.

    python spiral_looks.py SEQ.xsq "SHOW/Mega Tree Spiral Looks.xsq" [--models "AA Mega Tree,AAA Mega Super Tree"]

SEQ only supplies the file format; nothing in it changes. Layer method "Max" acts as a mask here (unlit parts go black) and Additive fills the tree: keep to Normal. LOOKS: name -> layers, top one first; each layer is
(effect, settings, colours, sparkle 0-200). Every look runs SECS seconds and is named on the timing track "Looks".
"""
import argparse
import copy
import xml.etree.ElementTree as ET
from pathlib import Path

from matrix_scenes import palette

SECS = 6
VIOLET, INDIGO, BLUE, ICE, ROSE, GOLD, AMBER, TEAL, WHITE = ("#8A50FF", "#1A0A60", "#1040FF", "#CFE4FF", "#FF2F78", "#FFC030", "#FF7A18",
                                                            "#10D0C8", "#FFFFFF")


def spiral(cols, count=2, twist=20, thick=30, move=1.0, blur=1, d3=0, blend=0, grow=0, shrink=0, mix="Normal", curve="", sparkle=0):
    s = {"E_CHECKBOX_Spirals_3D": d3, "E_CHECKBOX_Spirals_Blend": blend, "E_CHECKBOX_Spirals_Grow": grow, "E_CHECKBOX_Spirals_Shrink": shrink,
         "E_SLIDER_Spirals_Count": count, "E_SLIDER_Spirals_Rotation": twist, "E_SLIDER_Spirals_Thickness": thick,
         "E_TEXTCTRL_Spirals_Movement": move, "T_CHOICE_LayerMethod": mix}
    if blur > 1:
        s["B_SLIDER_Blur"] = blur
    if curve:                                                                # twist from one value to another over the effect
        a, b = curve
        kind = "Ramp Up/Down" if a < 0 else "Ramp"                             # a negative start swings there and back
        s["E_VALUECURVE_Spirals_Rotation"] = (f"Active=TRUE|Id=ID_VALUECURVE_Spirals_Rotation|Type={kind}|Min=-300.00|Max=300.00|"
                                              f"P1={a:.2f}|P2={b:.2f}|" + (f"P3={a:.2f}|" if a < 0 else "") + "RV=TRUE|")
    return "Spirals", s, cols, sparkle


def wash(*cols, sparkle=0):
    return "Color Wash", {"E_CHECKBOX_ColorWash_CircularPalette": 1, "E_CHECKBOX_ColorWash_HFade": 0, "E_CHECKBOX_ColorWash_VFade": 0,
                          "E_TEXTCTRL_ColorWash_Cycles": 1.0}, cols, sparkle


def twinkle(*cols, count=6, steps=40):
    return "Twinkle", {"E_CHECKBOX_Twinkle_ReRandom": 1, "E_CHECKBOX_Twinkle_Strobe": 0, "E_CHOICE_Twinkle_Style": "New Render Method",
                       "E_SLIDER_Twinkle_Count": count, "E_SLIDER_Twinkle_Steps": steps}, cols, 0


def bars(*cols, n=1, cycles=3.0, way="up", mix="Normal"):
    return "Bars", {"E_CHECKBOX_Bars_3D": 0, "E_CHECKBOX_Bars_Gradient": 1, "E_CHECKBOX_Bars_Highlight": 0, "E_CHOICE_Bars_Direction": way,
                    "E_SLIDER_Bars_BarCount": n, "E_TEXTCTRL_Bars_Cycles": cycles, "T_CHOICE_LayerMethod": mix}, cols, 0


def rings(col, n=5):
    return "Shockwave", {"B_CHOICE_BufferStyle": "Default", "E_CHECKBOX_Shockwave_Blend_Edges": 1, "E_CHECKBOX_Shockwave_Scale": 1,
                         "E_NOTEBOOK_Shockwave": "Position", "E_SLIDER_Shockwave_Accel": 0, "E_SLIDER_Shockwave_CenterX": 50,
                         "E_SLIDER_Shockwave_CenterY": 0, "E_SLIDER_Shockwave_Cycles": n, "E_SLIDER_Shockwave_End_Radius": 220,
                         "E_SLIDER_Shockwave_End_Width": 26, "E_SLIDER_Shockwave_Start_Radius": 1, "E_SLIDER_Shockwave_Start_Width": 12}, (col,), 0


def snow(col):
    return "Snowflakes", {"E_CHOICE_Falling": "Driving", "E_SLIDER_Snowflakes_Count": 9, "E_SLIDER_Snowflakes_Speed": 14,
                          "E_SLIDER_Snowflakes_Type": 1}, (col,), 0


def meteors(*cols, count=9, length=22, speed=12):
    return "Meteors", {"E_CHOICE_Meteors_Effect": "Down", "E_CHOICE_Meteors_Type": "Palette", "E_SLIDER_Meteors_Count": count,
                       "E_SLIDER_Meteors_Length": length, "E_SLIDER_Meteors_Speed": speed, "E_SLIDER_Meteors_Swirl_Intensity": 0}, cols, 0


DARK = wash("#0A0838", "#16063A")
NIGHTBLUE = ("Color Wash", dict(wash()[1], E_TEXTCTRL_ColorWash_Cycles=3.0), ("#000C86", "#0A1238"), 0)      # breathes


def front(fx):
    """Fit an effect to the half of the tree the street sees. A Color Wash with HFade then fades to black exactly at the
    tree's edges, so spirals, which reach the edges, seem to float in front of a slimmer tree. Works from the front only."""
    return (fx[0], dict(fx[1], B_CUSTOM_SubBuffer="25.00x0.00x75.00x100.00", E_CHECKBOX_ColorWash_HFade=1), *fx[2:])


# User 2026-12-26: turned down big blocks of pink, orange, teal and violet; liked the blue lattice and the aurora; wants the
# Spirals 3D box ticked so bands are not hard-edged (it shades a band from bright to dark, so give it Thickness 25 or more).
# Keep to one deep base colour that fades out at the edges, pale lines, small sparkles and plenty of dark.
# scheme: (base bright, base dim, line, soft second colour, sparkle)
SCHEMES = {"champagne": ("#0A20D8", "#06127A", "#FFD79A", "#C07A20", "#FFE6C0"),
           "ice": ("#0A20D8", "#06127A", "#D4E8FF", "#2C80FF", "#FFFFFF")}
SHADOW = "#010101"                                                           # near black: pure black would be see-through


def designs(base, dim, line, soft, spark):
    back = front(wash(base, dim))
    dust = twinkle(spark, count=2, steps=80)
    return [("Fine wrap", [spiral((line,), 1, -150, 24, 0.5, d3=1), dust, back]),
            ("Soft 3D ribbon", [spiral((line,), 1, -42, 34, 0.9, d3=1), dust, back]),
            ("Ribbon and falling light", [spiral((line,), 1, -40, 30, 0.8, d3=1), meteors(line, soft, count=4, length=16, speed=8), back]),
            ("Glitter sash", [spiral((soft,), 1, 0, 30, 0, curve=(-34, 34), d3=1, sparkle=190), spiral((SHADOW,), 1, 0, 36, 0, curve=(-34, 34)),
                              dust, back]),
            ("Soft lattice", [dust, spiral((line,), 3, 30, 22, 0.5, d3=1), spiral((soft,), 3, -30, 26, -0.5, d3=1), back]),
            ("Aurora", [spiral((line,), 1, 16, 13, 0.8, blur=5), spiral((soft,), 2, 10, 24, -0.5, blur=7), front(wash(dim, "#02061C"))])]


LOOKS = [(f"{name}, {sch}", fx) for k in range(6) for sch, c in SCHEMES.items() for name, fx in [designs(*c)[k]]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seq")
    ap.add_argument("out", type=Path)
    ap.add_argument("--models", default="AA Mega Tree,AAA Mega Super Tree")
    a = ap.parse_args()
    if a.out.exists() and "Generated by spiral_looks.py" not in a.out.read_text(encoding="utf8")[:3000]:
        raise SystemExit(f"{a.out} was not made by this script; choose another name")
    tree = ET.parse(a.seq)
    r = tree.getroot()
    h = r.find("head")
    for tag, v in (("comment", "Generated by spiral_looks.py"), ("song", ""), ("artist", ""), ("sequenceType", "Animation"), ("mediaFile", ""),
                   ("sequenceDuration", f"{SECS * len(LOOKS):.3f}")):
        h.find(tag).text = v
    db, pl, ee, de = (r.find(t) for t in ("EffectDB", "ColorPalettes", "ElementEffects", "DisplayElements"))
    for tag in ("EffectDB", "ColorPalettes", "ElementEffects", "DisplayElements", "SequenceMedia", "FaceDefinitions"):
        for c in list(r.find(tag) if r.find(tag) is not None else []):
            r.find(tag).remove(c)
    ET.SubElement(de, "Element", collapsed="0", type="timing", name="Looks", visible="1", views="", active="1")
    lay = ET.SubElement(ET.SubElement(ee, "Element", type="timing", name="Looks"), "EffectLayer")
    for k, (name, _) in enumerate(LOOKS):
        ET.SubElement(lay, "Effect", label=f"{k + 1} {name}", startTime=str(k * SECS * 1000), endTime=str((k + 1) * SECS * 1000))
    rows = []
    depth = max(len(x) for _, x in LOOKS)
    layers = [ET.Element("EffectLayer") for _ in range(depth)]
    for k, (_, fx) in enumerate(LOOKS):
        for i, (name, st, cols, sparkle) in enumerate(fx):
            st = dict(st, T_TEXTCTRL_Fadein="0.30", T_TEXTCTRL_Fadeout="0.30")
            ET.SubElement(db, "Effect").text = ",".join(f"{q}={v}" for q, v in sorted(st.items()))
            ET.SubElement(pl, "ColorPalette").text = palette(*(tuple(bytes.fromhex(c[1:])) for c in cols)) + (
                f",C_COLOURPICKERCTRL_SparklesColour=#FFFFFF,C_SLIDER_SparkleFrequency={sparkle}" if sparkle else "")
            ET.SubElement(layers[depth - len(fx) + i], "Effect", ref=str(len(db) - 1), name=name, startTime=str(k * SECS * 1000),
                          endTime=str((k + 1) * SECS * 1000), palette=str(len(pl) - 1))
    for m in a.models.split(","):
        ET.SubElement(de, "Element", collapsed="0", type="model", name=m, visible="1")
        el = ET.SubElement(ee, "Element", type="model", name=m)
        el.extend(copy.deepcopy(layers))
        rows.append(m)
    ET.indent(tree, space="    ")
    a.out.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(r, encoding="unicode"), encoding="utf8")
    print(f"{len(LOOKS)} looks, {depth} layers, on {rows}")


if __name__ == "__main__":
    main()
