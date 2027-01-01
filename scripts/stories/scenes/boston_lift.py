"""Stella Lefty 'Boston' - coloured beds under the chorus chases and under the mega trees' native verses: boston_lift.py SEQ"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
import ord_lift as L  # noqa: E402
from rob_fx import WASH  # noqa: E402

L.C = C
for row in ("Group - Arches", "Group - Yard Boarders", "Group - House Outline", "Group - Floods", "Group - Spiral Trees"):
    L.BEDS.pop(row)                                                  # boston_house.py plans these rows, beds included
L.JEWEL = (C.RED, C.GREEN, C.GOLD, C.WHITE, C.RED)
L.DARK = round((C.END - C.FADE) * 1000)


def tree_beds(path):
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    beats = sorted(int(e.get("startTime")) for e in next(e for e in r.find("ElementEffects") if e.get("name") == "Beats").iter("Effect"))
    ET.SubElement(db, "Effect").text = "B_CHOICE_BufferStyle=Default," + WASH.format(hf=0, vf=0) + ",T_TEXTCTRL_Fadein=0.40,T_TEXTCTRL_Fadeout=0.40"
    ref, n = str(len(db) - 1), 0
    pool = (C.BLUE, C.ICE, C.PINE, C.BLUE)
    for row, off in (("AA Mega Super Tree", 0), ("AA Mega Tree", 1)):
        el = next(e for e in r.find("ElementEffects") if e.get("name") == row)
        lay = ET.Element("EffectLayer")
        el.insert(len(el.findall("EffectLayer")), lay)
        for a, b in ((C.P["v2"][0], 88.0),):
            a, b = (round(v * 40) * 25 for v in (a, b))
            marks = [a] + [t for t in beats if a + 1500 < t < b - 1500][::8] + [b]
            for k, (p, q) in enumerate(zip(marks, marks[1:])):
                c1, c2 = pool[(k + off) % 4], pool[(k + off + 1) % 4]
                ET.SubElement(pals, "ColorPalette").text = ("C_BUTTON_Palette1=#%02X%02X%02X,C_BUTTON_Palette2=#%02X%02X%02X,C_CHECKBOX_Palette1=1,"
                                                            "C_CHECKBOX_Palette2=1,C_SLIDER_Brightness=48" % (*c1, *c2))
                ET.SubElement(lay, "Effect", {"ref": ref, "name": "Color Wash", "startTime": str(round(p / 25) * 25),
                                              "endTime": str(round(q / 25) * 25), "palette": str(len(pals) - 1)})
                n += 1
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"tree beds: {n}")


L.main()
tree_beds(sys.argv[1])
