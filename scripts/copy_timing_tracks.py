"""Copy timing tracks from one sequence into others, replacing tracks of the same name - e.g. re-timed lyric tracks
from the ShowFolderAI build into the QA / production copies without redoing their stories (user 2026-12-02).

    python scripts/copy_timing_tracks.py SRC.xsq DST.xsq [DST2.xsq ...] [--prefix Lyrics]

Every <Element type="timing"> in SRC whose name starts with --prefix replaces the one with the same name in each DST
(added if missing; its DisplayElements entry is added collapsed for lyric tracks). Effects that use the tracks (Faces
on 'Lyrics', ...) refer to them by name, so they follow. Then re-run retext_lyrics.py for the lyric matrix. Backs each
DST up as .pretracks. Close the sequences in xLights first.
"""
import argparse
import copy
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path)
    ap.add_argument("dst", type=Path, nargs="+")
    ap.add_argument("--prefix", default="Lyrics")
    a = ap.parse_args()
    src = ET.parse(a.src).getroot().find("ElementEffects")
    tracks = [e for e in src if e.get("type") == "timing" and e.get("name", "").startswith(a.prefix)]
    for dst in a.dst:
        shutil.copy(dst, dst.with_name(dst.name + ".pretracks"))
        tree = ET.parse(dst)
        r = tree.getroot()
        ee, disp = r.find("ElementEffects"), r.find("DisplayElements")
        n = 0
        for t in tracks:
            old = next((e for e in ee if e.get("type") == "timing" and e.get("name") == t.get("name")), None)
            new = copy.deepcopy(t)
            if old is not None:
                ee.insert(list(ee).index(old), new)
                ee.remove(old)
            else:
                ee.insert(0, new)
                if not any(d.get("name") == t.get("name") for d in disp):
                    ET.SubElement(disp, "Element", {"collapsed": "1" if t.get("name").startswith("Lyrics") else "0",
                                                    "type": "timing", "name": t.get("name"), "visible": "1",
                                                    "active": "0"})
            n += 1
        ET.indent(tree, space="    ")
        with open(dst, "w", encoding="utf-8") as fh:
            fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            tree.write(fh, encoding="unicode", xml_declaration=False)
        print(f"{dst.name}: {n} timing tracks replaced")


if __name__ == "__main__":
    main()
