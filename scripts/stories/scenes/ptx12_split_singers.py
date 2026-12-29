"""Pentatonix 12 Days: split the "Lyrics" timing track into one track per singer, read off the video.

    python scripts/stories/scenes/ptx12_split_singers.py SEQ.xsq [--singers singers.json] [--all-track "Lyrics - All"]

singers.json = [[t, [names]], ...] (who is on screen from t). Each change is snapped to the nearest WORD start
(within 1.2 s), so a cut never lands mid-word. Every phrase / word / phoneme effect goes onto the track of each singer
on screen at its middle. "Lyrics - All" gets only the stretches where all five sing. Writes the snapped list next to
singers.json as singers.snapped.json (the singer matrix uses it). Backup .presingers.
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

NAMES = ["Mitch", "Scott", "Kirstin", "Kevin", "Matt"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--singers", type=Path,
                    default=Path("F:/ShowFolderAI/SongWork/Pentatonix-12-Days-Of-Christmas/singers.json"))
    ap.add_argument("--source", default="Lyrics")
    a = ap.parse_args()
    seg = json.loads(a.singers.read_text())

    tree = ET.parse(a.xsq)
    r = tree.getroot()
    ee, de = r.find("ElementEffects"), r.find("DisplayElements")
    src = next(e for e in ee if e.get("type") == "timing" and e.get("name") == a.source)
    src_disp = next(d for d in de if d.get("type") == "timing" and d.get("name") == a.source)
    layers = src.findall("EffectLayer")
    word_starts = [int(e.get("startTime")) / 1000 for e in layers[1]]

    snapped = []
    for t, who in seg:
        near = min(word_starts, key=lambda s: abs(s - t)) if word_starts else t
        snapped.append([near if abs(near - t) < 1.2 else t, who])
    snapped.sort(key=lambda x: x[0])
    a.singers.with_name("singers.snapped.json").write_text(json.dumps(snapped))

    def who_at(t):
        cur = []
        for s, w in snapped:
            if s <= t + 1e-6:
                cur = w
        return cur

    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".presingers"))
    names = NAMES + ["All"]
    for name in names:
        tname = f"Lyrics - {name}"
        for parent in (ee, de):
            for e in [e for e in parent if e.get("type") == "timing" and e.get("name") == tname]:
                parent.remove(e)
        el = ET.Element("Element", {"type": "timing", "name": tname})
        n = 0

        def mine(e):
            who = who_at((int(e.get("startTime")) + int(e.get("endTime"))) / 2000)
            return (name == "All" and len(who) == 5) or name in who

        own_words = [e for e in layers[1] if mine(e)] if len(layers) > 1 else []
        for li, lay in enumerate(layers):
            nl = ET.SubElement(el, "EffectLayer")
            if li == 0 and len(layers) > 1:
                # phrases: each source phrase clipped to this singer's own words in it, so a singer who takes
                # over mid-line still has a phrase there (the gnome eyes and brims key off the phrase layer)
                for e in lay:
                    p0, p1 = int(e.get("startTime")), int(e.get("endTime"))
                    ws = [w for w in own_words if p0 <= int(w.get("startTime")) < p1]
                    if ws:
                        at = dict(e.attrib)
                        at["startTime"] = ws[0].get("startTime")
                        at["endTime"] = ws[-1].get("endTime")
                        nl.append(ET.Element("Effect", at))
                        n += 1
                continue
            for e in lay:
                if mine(e):
                    nl.append(ET.Element("Effect", dict(e.attrib)))
                    n += 1
        ee.insert(list(ee).index(src) + 1 + names.index(name), el)
        d = ET.Element("Element", dict(src_disp.attrib))
        d.set("name", tname)
        de.insert(list(de).index(src_disp) + 1 + names.index(name), d)
        print(f"{tname}: {n} effects")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
