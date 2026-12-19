"""I Gotta Feeling (2026) - quicker arch chases in the intro and verse 1 (user 2026-12-18: "the arches should be
quicker for the intro and first verse").

    python scripts/stories/scenes/igf_fast_arches.py SEQ [--until 90.5] [--beats 2]

enhance_layout / vary_chases give Group - Arches and Group - Yard Boarders one SingleStrand chase per 2 bars (~3.75 s a
pass). Every chase that starts before --until keeps its type / direction / colours and gets Chase_Rotations so one pass
takes --beats beats. Run after vary_chases.py (re-running recomputes the same value).
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_common import BEAT, VERSE1  # noqa: E402

ROWS = ("Group - Arches", "Group - Yard Boarders")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("--until", type=float, default=VERSE1[1])
    ap.add_argument("--beats", type=float, default=2)
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db = r.find("EffectDB")
    idx = {e.text or "": i for i, e in reversed(list(enumerate(db)))}
    n = 0
    for el in r.find("ElementEffects"):
        if el.get("name") not in ROWS:
            continue
        for e in el.iter("Effect"):
            t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
            if e.get("name") != "SingleStrand" or t0 >= a.until * 1000:
                continue
            s = db[int(e.get("ref"))].text
            if "E_NOTEBOOK_SSEFFECT_TYPE=Chase" not in s and "Chase_Type1" not in s:
                continue
            rot = max(1, round((t1 - t0) / 1000 / (a.beats * BEAT)))
            if "Bounce" in s or "Dual" in s:          # a bounce goes there and back in one rotation
                rot = max(1, round(rot / 2))
            s2 = re.sub(r"E_TEXTCTRL_Chase_Rotations=[\d.]+", f"E_TEXTCTRL_Chase_Rotations={rot:.1f}", s)
            if s2 not in idx:
                ET.SubElement(db, "Effect").text = s2
                idx[s2] = len(db) - 1
            e.set("ref", str(idx[s2]))
            n += 1
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"arches: {n} chases sped up to one pass per {a.beats:g} beats before {a.until:g} s")


if __name__ == "__main__":
    main()
