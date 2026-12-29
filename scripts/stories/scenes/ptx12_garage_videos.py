"""Pentatonix 12 Days: put the two rendered videos on the garage matrices (no music video, user 2026-12-15).

    python scripts/stories/scenes/ptx12_garage_videos.py SEQ.xsq

Matrix Garage Left (48x27): Videos/Pentatonix-12-Days-Gifts.mov; Matrix Garage Right (66x44):
Videos/Pentatonix-12-Days-Singers.mov. Settings copied from map_sequence's Video effect on Garage Left; both get
their own palette at brightness 100 (palettes are shared). Backup .prevideo.
"""
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

VIDEOS = {"Matrix Garage Left": "Videos/Pentatonix-12-Days-Gifts.mov",
          "Matrix Garage Right": "Videos/Pentatonix-12-Days-Singers.mov"}


def main():
    p = Path(sys.argv[1])
    shutil.copy(p, p.with_name(p.name + ".prevideo"))
    tree = ET.parse(p)
    r = tree.getroot()
    dbe, pals, ee = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    db, pl = list(dbe), list(pals)
    src = next(x for e in ee if e.get("type") == "model" for x in e.iter("Effect") if x.get("name") == "Video")
    base = db[int(src.get("ref"))].text
    fn0 = next(kv.split("=", 1)[1] for kv in base.split(",") if kv.startswith("E_FILEPICKERCTRL_Video_Filename="))
    pal = pl[int(src.get("palette"))].text.replace("C_SLIDER_Brightness=150", "C_SLIDER_Brightness=100")
    ET.SubElement(pals, "ColorPalette").text = pal
    pidx = str(len(list(pals)) - 1)
    t0, t1 = src.get("startTime"), src.get("endTime")
    for e in ee:
        if e.get("type") == "model" and e.get("name") in VIDEOS:
            for lay in e.findall("EffectLayer"):
                e.remove(lay)
            lay = ET.SubElement(e, "EffectLayer")
            ET.SubElement(dbe, "Effect").text = base.replace(fn0, VIDEOS[e.get("name")])
            ET.SubElement(lay, "Effect", dict(name="Video", startTime=t0, endTime=t1, ref=str(len(list(dbe)) - 1),
                                              palette=pidx))
            print(e.get("name"), "->", VIDEOS[e.get("name")])
    ET.indent(tree, space="    ")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
