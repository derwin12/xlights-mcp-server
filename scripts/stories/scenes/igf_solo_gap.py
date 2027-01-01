"""I Gotta Feeling (2026): take the will.i.am face off Matrix - 1L while Fergie sings her solo (user 2026-12-18:
"we dont need the male singer on the matrix when fergie has the solo"). The Faces effect is split around the solo
with a 0.4 s fade out / in; the backdrop wash + twinkle under it keep going.

    python scripts/stories/scenes/igf_solo_gap.py SEQ.xsq [--model "Matrix - 1L"] [--gap 60.35-73.8]
"""
import argparse
import copy
import xml.etree.ElementTree as ET


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("--model", default="Matrix - 1L")
    ap.add_argument("--gap", default="60.35-73.8")
    a = ap.parse_args()
    g0, g1 = (int(round(float(x) * 1000)) for x in a.gap.split("-"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db = r.find("EffectDB")
    el = next(e for e in r.find("ElementEffects") if e.get("name") == a.model)

    def with_fade(ref, key):
        s = db[int(ref)].text or ""
        s = ",".join(p for p in s.split(",") if not p.startswith(key + "=")) + f",{key}=0.40"
        ET.SubElement(db, "Effect").text = s.strip(",")
        return str(len(db) - 1)

    n = 0
    for lay in el.findall("EffectLayer"):
        for e in list(lay):
            s, t = int(e.get("startTime")), int(e.get("endTime"))
            if e.get("name") != "Faces" or not (s < g0 and t > g1):
                continue
            tail = copy.deepcopy(e)
            e.set("endTime", str(g0))
            e.set("ref", with_fade(e.get("ref"), "T_TEXTCTRL_Fadeout"))
            tail.set("startTime", str(g1))
            tail.set("ref", with_fade(tail.get("ref"), "T_TEXTCTRL_Fadein"))
            lay.insert(list(lay).index(e) + 1, tail)
            n += 1
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(f"{a.model}: face off {g0 / 1000:.2f}-{g1 / 1000:.2f} s ({n} Faces effect split)")


if __name__ == "__main__":
    main()
