"""'That Time Of Year' - coloured beds under the chorus chases (ord_lift.py with this song's parts and colours): adv_lift.py SEQ"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402
import ord_lift as L  # noqa: E402

L.C = C
L.JEWEL = (C.EMBER, C.SKY, C.LIME, C.ORCHID, C.STRAW)
L.DARK = round((C.END - C.FADE) * 1000)
L.main()


def tree_beds(path):
    """v2: a two-tone glow under the mega trees' native effects (the cone was black between the scenes)."""
    import xml.etree.ElementTree as ET
    from rob_fx import WASH
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    beats = sorted(int(e.get("startTime")) for e in next(e for e in r.find("ElementEffects") if e.get("name") == "Beats").iter("Effect"))
    ET.SubElement(db, "Effect").text = "B_CHOICE_BufferStyle=Default," + WASH.format(hf=0, vf=0) + ",T_TEXTCTRL_Fadein=0.40,T_TEXTCTRL_Fadeout=0.40"
    ref, n = str(len(db) - 1), 0
    pool = (C.SKY, C.PLUM, C.SPRUCE, C.ORCHID, C.EMBER, C.LIME)
    for row, off in (("AA Mega Super Tree", 0), ("AA Mega Tree", 3)):
        el = next(e for e in r.find("ElementEffects") if e.get("name") == row)
        lay = ET.Element("EffectLayer")
        el.insert(len(el.findall("EffectLayer")), lay)
        for i, part in enumerate(("intro", "ride", "v1", "v2", "v3", "t2", "v4")):
            a, b = (round(v * 40) * 25 for v in C.P[part])
            marks = [a] + [t for t in beats if a + 1500 < t < b - 1500][::8] + [b]
            k_ = 34 if part == "intro" else 60 if part in C.LOUD else 48
            for k, (p, q) in enumerate(zip(marks, marks[1:])):
                c1, c2 = pool[(i + k + off) % 6], pool[(i + k + off + 1) % 6]
                ET.SubElement(pals, "ColorPalette").text = (f"C_BUTTON_Palette1=#{c1[0]:02X}{c1[1]:02X}{c1[2]:02X},C_BUTTON_Palette2=#{c2[0]:02X}{c2[1]:02X}{c2[2]:02X},"
                                                            f"C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=1,C_SLIDER_Brightness={k_}")
                ET.SubElement(lay, "Effect", {"ref": ref, "name": "Color Wash", "startTime": str(round(p / 25) * 25), "endTime": str(round(q / 25) * 25),
                                              "palette": str(len(pals) - 1)})
                n += 1
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"tree beds: {n}")


tree_beds(sys.argv[1])
