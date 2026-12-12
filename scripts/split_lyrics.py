"""Split a lyric timing track into per-singer tracks by time spans, so each singing face mouths only its own lines
(user 2026-12-08, Jackson 5 'Santa Claus Is Coming To Town': the puppet Santa sings the title lines on 2R, the
cartoon kid the verses on 1L - both faces stay up all song).

    python scripts/split_lyrics.py SEQ.xsq --track "Lyrics - Santa=6.5-12.85;19.6-31.9" --track "Lyrics - Kid=12.85-19.5"

Each --track NAME=a-b;c-d gets a copy of --src (default "Lyrics", phrase / word / phoneme layers) holding only the
phrases that START inside its spans, with their words and phonemes. A re-run replaces tracks of the same name.
Then set_faces.py --face "Matrix - 1L=<Face>:Auto:<NAME>". Backup .presplit. Run check_xsq_refs.py afterwards.
"""
import argparse
import copy
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--src", default="Lyrics")
    ap.add_argument("--track", action="append", required=True)
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".presplit"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    disp, effs = r.find("DisplayElements"), r.find("ElementEffects")
    src_d = next(e for e in disp if e.get("type") == "timing" and e.get("name") == a.src)
    src_e = next(e for e in effs if e.get("type") == "timing" and e.get("name") == a.src)
    for spec in a.track:
        name, spans = spec.split("=", 1)
        sp = [tuple(int(float(v) * 1000) for v in p.split("-")) for p in spans.split(";") if p]
        for parent in (disp, effs):
            for e in [e for e in parent if e.get("type") == "timing" and e.get("name") == name]:
                parent.remove(e)
        d = copy.deepcopy(src_d)
        d.set("name", name)
        disp.insert(list(disp).index(src_d) + 1, d)
        e = copy.deepcopy(src_e)
        e.set("name", name)
        layers = e.findall("EffectLayer")
        keep = [(int(p.get("startTime")), int(p.get("endTime"))) for p in layers[0]
                if any(x <= int(p.get("startTime")) < y for x, y in sp)]
        for lay in layers:
            for p in list(lay):
                t = int(p.get("startTime"))
                if not any(x <= t < y for x, y in keep):
                    lay.remove(p)
        effs.insert(list(effs).index(src_e) + 1, e)
        print(f"{name}: {len(keep)} phrases, {len(layers[1]) if len(layers) > 1 else 0} words")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
