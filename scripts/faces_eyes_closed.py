"""Shut the singing faces' eyes through chosen lyric phrases (user 2026-12-03, Mr. Brightside: the eyes stay shut
where the words say they can't look - the gnome via add_gnome_eyes.py --closed, the bulbs via this).

    python scripts/faces_eyes_closed.py SEQ.xsq --models "Bulb Red" "Bulb Green" ... --closed "cant look" [--track Lyrics]

Every phrase of --track (layer 0) whose words (layer 1) contain the given words in a row, letters only, is cut out of
each model's Faces effects as its own piece with E_CHOICE_Faces_Eyes=Closed; the pieces either side keep their
settings. Times, timing track and face definition are unchanged. Re-running is safe (a span already Closed is left as
it is). Backs up as .preeyes.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_gnome_eyes import closed_phrases

CLOSED = "E_CHOICE_Faces_Eyes=Closed"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--closed", nargs="+", required=True)
    ap.add_argument("--track", default="Lyrics")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preeyes"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, ee = r.find("EffectDB"), r.find("ElementEffects")
    tr = next(e for e in ee if e.get("type") == "timing" and e.get("name") == a.track)
    shut = closed_phrases(tr, a.closed)
    print("phrases:", ", ".join(f"{p / 1000:.2f}-{q / 1000:.2f}" for p, q in shut))
    closed_ref = {}

    def closed(ref):
        if ref not in closed_ref:
            parts = [p for p in (db[int(ref)].text or "").split(",") if not p.startswith("E_CHOICE_Faces_Eyes=")]
            ET.SubElement(db, "Effect").text = ",".join(sorted(parts + [CLOSED]))
            closed_ref[ref] = str(len(db) - 1)
        return closed_ref[ref]

    for model in a.models:
        el = next((x for x in ee if x.get("type") == "model" and x.get("name") == model), None)
        if el is None:
            print(f"{model}: no row - skipped")
            continue
        n = 0
        for lay in el.findall("EffectLayer"):
            for e in list(lay.findall("Effect")):
                if e.get("name") != "Faces" or CLOSED in (db[int(e.get("ref"))].text or ""):
                    continue
                t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
                cuts = [(max(t0, p), min(t1, q)) for p, q in shut if p < t1 and q > t0]
                if not cuts:
                    continue
                pieces, at = [], t0
                for p, q in cuts:
                    if p > at:
                        pieces.append((at, p, e.get("ref")))
                    pieces.append((p, q, closed(e.get("ref"))))
                    at = q
                if at < t1:
                    pieces.append((at, t1, e.get("ref")))
                i = list(lay).index(e)
                lay.remove(e)
                for k, (p, q, ref) in enumerate(pieces):
                    attrs = dict(e.attrib, startTime=str(p), endTime=str(q), ref=ref)
                    attrs.pop("id", None)
                    lay.insert(i + k, ET.Element("Effect", attrs))
                n += len(cuts)
        print(f"{model}: eyes closed through {n} phrase(s)")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
