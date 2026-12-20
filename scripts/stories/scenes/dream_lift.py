"""Aerosmith 'Dream On' v3 (user 2026-12-19: all four recommendations) - run after the prop / house passes, before the
whole-house step:  python dream_lift.py SEQ.xsq

  1. Drops stay bright: a neon bed that pulses on the beat UNDER the chases of the arches, borders, house outline / H / V,
     triple arches and flat trees (fullest in the last chorus). Every row starts the colour cycle at another place.
  2. The quiet parts of the yard rows at 80 % brightness, so the drops have somewhere to go.
  3. The radio sign (its effects sit on submodel rows, outside the whole-house group) goes dark in the blackouts and
     with the end fade.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
from rob_fx import ON  # noqa: E402

NEON = (C.FUCH, C.AQUA, C.TANG, C.ACID, C.VIO, C.SUN)
BEDS = {"Group - Arches": 0, "Group - Yard Boarders": 3, "Group - House Outline": 1, "Group - House Horizontals": 1,
        "Group - House Verticals": 4, "Group - Triple Arches": 2, "FlatTree-1": 4, "FlatTree-2": 4, "FlatTree-3": 0,
        "FlatTree-4": 0, "FlatTree-5": 3, "FlatTree-6": 3}
YARD = re.compile(r"^(Group - (?!Column)|FlatTree-|Lg |Md |MediumPresent|Pole \d|Eaves|Mega |Spiral X)")
SIGN, QUIET, END_DARK = "Radio_EFL", 80, 260.5


def main():
    path = sys.argv[1]
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    rows = {e.get("name"): e for e in r.find("ElementEffects") if e.get("type") == "model"}
    beats = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Beats")
    beats = sorted(int(e.get("startTime")) for e in beats.iter("Effect"))
    loud = [(n, int(a * 1000), int(b * 1000)) for n, (a, b) in C.PARTS if n in C.LOUD]
    cache = {}

    def ref(parent, tag, text):
        if (tag, text) not in cache:
            ET.SubElement(parent, tag).text = text
            cache[tag, text] = str(len(parent) - 1)
        return cache[tag, text]

    dimmed = 0                                                                    # 2. quiet parts
    for name, el in rows.items():
        if not YARD.match(name):
            continue
        for e in el.iter("Effect"):
            mid = (int(e.get("startTime")) + int(e.get("endTime"))) / 2
            if e.get("palette") is None or any(a <= mid < b for _, a, b in loud):
                continue
            t = re.sub(r",?C_SLIDER_Brightness=\d+", "", pals[int(e.get("palette"))].text or "")
            e.set("palette", ref(pals, "ColorPalette", f"{t},C_SLIDER_Brightness={QUIET}"))
            dimmed += 1

    beds = 0                                                                      # 1. beds in the drops
    for name, off in BEDS.items():
        el = rows.get(name)
        if el is None:
            print("no row", name)
            continue
        busy = sorted((int(e.get("startTime")), int(e.get("endTime"))) for L in el.findall("EffectLayer") for e in L)
        layer = ET.Element("EffectLayer")
        el.insert(len(el.findall("EffectLayer")), layer)
        for part, a, b in loud:
            on, offv = (85, 45) if part == "drop3" else (65, 30)
            marks = [a] + [t for t in beats if a + 120 < t < b - 120] + [b]
            for k in range(0, len(marks) - 1):
                p, q = marks[k], marks[k + 1]
                if "House" in name and not any(x < q + 400 and y > p - 400 for x, y in busy):
                    continue                                                      # outline and H / V take turns
                col = NEON[(k // 2 + off) % 6]
                pal = f"C_BUTTON_Palette1=#{col[0]:02X}{col[1]:02X}{col[2]:02X},C_CHECKBOX_Palette1=1,C_SLIDER_Brightness=100"
                ET.SubElement(layer, "Effect", {
                    "ref": ref(db, "Effect", ON.format(a=on, b=offv)), "name": "On", "startTime": str(round(p / 25) * 25),
                    "endTime": str(round(q / 25) * 25), "palette": ref(pals, "ColorPalette", pal)})
                beds += 1

    cuts = 0                                                                      # 3. the sign
    dark = [(round((t - s) * 40) * 25, round(t * 40) * 25) for t, s in C.BLACKOUTS.items()] + [(int(END_DARK * 1000), 10 ** 9)]
    for L in list(rows[SIGN].iter("EffectLayer")) + list(rows[SIGN].iter("SubModelEffectLayer")):
        for e in list(L):
            if e.tag != "Effect":
                continue
            a, b = int(e.get("startTime")), int(e.get("endTime"))
            spans = [(a, b)]
            for x, y in dark:
                spans = [s for p, q in spans for s in ((p, min(q, x)), (max(p, y), q)) if s[1] > s[0]]
            if spans == [(a, b)]:
                continue
            at = list(L).index(e)
            L.remove(e)
            for k, (p, q) in enumerate(spans):
                n = ET.Element("Effect", {**e.attrib, "startTime": str(p), "endTime": str(q)})
                n.attrib.pop("id", None)
                L.insert(at + k, n)
            cuts += 1
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"lift: {beds} neon beds, {dimmed} quiet effects at {QUIET} %, {cuts} sign effects cut")


if __name__ == "__main__":
    main()
