"""Import the timing tracks of an xLights .xtiming file (one <timing> or a <timings> bundle) into a sequence.

    python scripts/import_xtiming.py SEQ.xsq All-Singers.xtiming [--prefix "Lyrics - "] [--only Scott Kirstin]

Each <timing name=N> becomes <Element type="timing" name="PREFIX+N"> with its layers (phrases / words / phonemes),
replacing a track of that name, plus a collapsed DisplayElements entry after the last timing entry. Labels are kept
as they are (phonemes 'etc' stay lower case - the Faces effect needs that). Made for a singer-split lyric file
(Pentatonix 'Meet Me Next Christmas', 2026-12-08: one track per singer). Backs SEQ up as .prextiming.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("xtiming", type=Path)
    ap.add_argument("--prefix", default="Lyrics - ")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    src = ET.parse(a.xtiming).getroot()
    timings = [src] if src.tag == "timing" else src.findall("timing")
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prextiming"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    ee, disp = r.find("ElementEffects"), r.find("DisplayElements")
    for t in timings:
        if a.only and t.get("name") not in a.only:
            continue
        name = a.prefix + t.get("name")
        for parent in (ee, disp):
            for el in [e for e in parent if e.get("type") == "timing" and e.get("name") == name]:
                parent.remove(el)
        el = ET.Element("Element", {"type": "timing", "name": name})
        for layer in t.findall("EffectLayer"):
            L = ET.SubElement(el, "EffectLayer")
            for e in layer:
                ET.SubElement(L, "Effect", {"label": e.get("label", ""), "startTime": e.get("starttime"),
                                            "endTime": e.get("endtime")})
        last = max((i for i, e in enumerate(ee) if e.get("type") == "timing"), default=len(ee) - 1)
        ee.insert(last + 1, el)
        dlast = max((i for i, e in enumerate(disp) if e.get("type") == "timing"), default=len(disp) - 1)
        disp.insert(dlast + 1, ET.Element("Element", {"collapsed": "1", "type": "timing", "name": name,
                                                      "visible": "1", "active": "0"}))
        print(f"{name}: " + ", ".join(str(len(L)) for L in el))
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
