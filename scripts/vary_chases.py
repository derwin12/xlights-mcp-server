"""Vary the SingleStrand chases on arch-like rows (user 2026-11-30, Hit The Road Jack: "we always use a single strand left to
right or right to left - we could use the other options occasionally").

    python scripts/vary_chases.py SEQ.xsq [--rows "Group - Arches" "Group - Yard Boarders" "Group - Triple Arches"]
                                  [--every 3] [--pairs "Group - Triple Arches"]

Every EVERY-th chase on a row (time order) gets another Chase type from xLights' list (SingleStrand.json) instead of
Left-Right / Right-Left, cycling: Bounce from Left, From Middle, Dual Chase, To Middle, Bounce from Right,
Bounce from Middle, Bounce to Middle; every other varied one also gets 2 chases or a Head-and-Tail fade. Each row starts
the cycle at a different place, so rows that were copies (arches / yard borders) differ. --pairs rows (half-bar ping-pong
L-R / R-L) vary a whole pair at once so the back-and-forth still reads. The rest of each chase's settings and its
palette stay. Backs up as .prechases. Run check_xsq_refs.py after.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET

VARIANTS = ["Bounce from Left", "From Middle", "Dual Chase", "To Middle", "Bounce from Right", "Bounce from Middle",
            "Bounce to Middle"]
EXTRAS = [None, ("E_SLIDER_Number_Chases", "2"), None, ("E_CHOICE_Fade_Type", "Head and Tail")]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--rows", nargs="+", default=["Group - Arches", "Group - Yard Boarders", "Group - Triple Arches"])
    ap.add_argument("--every", type=int, default=3)
    ap.add_argument("--pairs", nargs="*", default=["Group - Triple Arches"])
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".prechases")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, eff = r.find("EffectDB"), r.find("ElementEffects")
    texts = [e.text or "" for e in db]
    index = {}
    for i, t in enumerate(texts):
        index.setdefault(t, i)

    def ref_for(text):
        if text not in index:
            ET.SubElement(db, "Effect").text = text
            texts.append(text)
            index[text] = len(texts) - 1
        return str(index[text])

    def setting(text, key, value):
        if re.search(rf"(^|,){key}=", text):
            return re.sub(rf"(^|,){key}=[^,]*", rf"\g<1>{key}={value}", text)
        return ",".join(sorted(text.split(",") + [f"{key}={value}"]))

    for row_no, name in enumerate(a.rows):
        row = next((x for x in eff if x.get("type") == "model" and x.get("name") == name), None)
        if row is None:
            print(f"{name}: no row, skipped")
            continue
        chases = []
        for layer in row.findall("EffectLayer"):
            for e in layer:
                if e.get("name") != "SingleStrand" or e.get("ref") is None:
                    continue
                t = texts[int(e.get("ref"))]
                if "SSEFFECT_TYPE=Chase" in t and re.search(r"Chase_Type1=(Left-Right|Right-Left)", t):
                    chases.append(e)
        chases.sort(key=lambda e: int(e.get("startTime")))
        size = 2 if name in a.pairs else 1
        groups = [chases[i:i + size] for i in range(0, len(chases), size)]
        n = 0
        for g_no, grp in enumerate(groups):
            if (g_no + row_no) % a.every != a.every - 1:
                continue
            variant = VARIANTS[(n + 2 * row_no) % len(VARIANTS)]
            extra = EXTRAS[(n + row_no) % len(EXTRAS)]
            for e in grp:
                t = setting(texts[int(e.get("ref"))], "E_CHOICE_Chase_Type1", variant)
                if extra:
                    t = setting(t, *extra)
                e.set("ref", ref_for(t))
            n += 1
        print(f"{name}: {n} of {len(groups)} {'pairs' if size == 2 else 'chases'} varied")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
