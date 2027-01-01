"""Alex Warren 'Ordinary' - lift the choruses (v2): python ord_lift.py SEQ.xsq, after the prop / house passes, before
the whole-house step. In the first review the hooks were no brighter than the verses. Under the chases of each yard and
house row goes a jewel-coloured bed that swells on every second beat (fullest in the bridge and the last chorus), each
row starting the colour cycle at another place so the yard is never one colour. The radio sign fades out with the house.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
from rob_fx import ON  # noqa: E402

BEDS = {"Group - Arches": 0, "Group - Yard Boarders": 3, "Group - House Outline": 1, "Group - Triple Arches": 2, "FlatTree-1": 4,
        "FlatTree-2": 4, "FlatTree-3": 0, "FlatTree-4": 0, "FlatTree-5": 3, "FlatTree-6": 3, "Group - Floods": 2, "Eaves - Icicles": 3,
        "Group - Pixel Tree": 1, "Group - Spiral Trees": 2}
JEWEL = (C.GOLD, C.PERI, C.ROSE, C.TEAL, C.CREAM)
SIGN, DARK = "Radio_EFL", round((C.END - C.FADE) * 1000)


def main():
    path = sys.argv[1]
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    rows = {e.get("name"): e for e in r.find("ElementEffects") if e.get("type") == "model"}
    beats = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Beats")
    beats = sorted(int(e.get("startTime")) for e in beats.iter("Effect"))
    cache, n, cuts = {}, 0, 0

    def ref(parent, tag, text):
        if (tag, text) not in cache:
            ET.SubElement(parent, tag).text = text
            cache[tag, text] = str(len(parent) - 1)
        return cache[tag, text]

    for name, off in BEDS.items():
        el = rows.get(name)
        if el is None:
            print("no row", name)
            continue
        layer = ET.Element("EffectLayer")
        el.insert(len(el.findall("EffectLayer")), layer)                          # the last layer = under everything
        for part, (a, b) in C.PARTS:
            if part not in C.LOUD:
                continue
            a, b = round(a * 40) * 25, round(b * 40) * 25
            big = part in ("bridge", "final")
            hi, lo = (100, 60) if big else (80, 42)
            if "House" in name:
                hi, lo = (100, 65) if big else (90, 55)
            if "Floods" in name:
                hi, lo = 55, 45
            if "Icicles" in name:
                hi, lo = 45, 25
            marks = [a] + [t for t in beats if a + 120 < t < b - 120][1::2] + [b]
            for k, (p, q) in enumerate(zip(marks, marks[1:])):
                c = JEWEL[(k // 2 + off) % 5]
                pal = f"C_BUTTON_Palette1=#{c[0]:02X}{c[1]:02X}{c[2]:02X},C_CHECKBOX_Palette1=1,C_SLIDER_Brightness=100"
                ET.SubElement(layer, "Effect", {"ref": ref(db, "Effect", ON.format(a=hi, b=lo)), "name": "On",
                                                "startTime": str(round(p / 25) * 25), "endTime": str(round(q / 25) * 25),
                                                "palette": ref(pals, "ColorPalette", pal)})
                n += 1
    if SIGN in rows:
        for L in list(rows[SIGN].iter("EffectLayer")) + list(rows[SIGN].iter("SubModelEffectLayer")):
            for e in [x for x in L if x.tag == "Effect" and int(x.get("endTime")) > DARK]:
                cuts += 1
                if int(e.get("startTime")) >= DARK:
                    L.remove(e)
                else:
                    e.set("endTime", str(round(DARK / 25) * 25))
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"lift: {n} chorus beds, {cuts} sign effects end with the fade")


if __name__ == "__main__":
    main()
