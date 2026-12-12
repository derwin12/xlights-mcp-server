"""Fade out the Radio_EFL "Tune to Matrix" text at the end of a finished sequence (user 2026-12-06: "lets add a fade
out to the text in the efl radio at the end of the sequences"). enhance_layout.py now writes the fade itself; this
fixes sequences made before that.

    python scripts/fade_radio_text.py SEQ.xsq [SEQ2.xsq ...] [--secs 3]

Sets T_TEXTCTRL_Fadeout on the LAST Text effect on the Tune to Matrix row (a new EffectDB entry, appended - the
EffectDB is index-referenced). Run check_xsq_refs.py afterwards.
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET

ROW, SUB = "Radio_EFL", "Tune to Matrix"


def fade(path, secs):
    tree = ET.parse(path)
    r = tree.getroot()
    db = r.find("EffectDB")
    el = next((e for e in r.find("ElementEffects") if e.get("type") == "model" and e.get("name") == ROW), None)
    lay = None if el is None else next((l for l in el.findall("SubModelEffectLayer") if l.get("name") == SUB), None)
    texts = [] if lay is None else [e for e in lay.findall("Effect") if e.get("name") == "Text"]
    if not texts:
        return "no radio text"
    e = texts[-1]
    st = db[int(e.get("ref"))].text or ""
    new = re.sub(r",?T_TEXTCTRL_Fadeout=[\d.]+", "", st) + f",T_TEXTCTRL_Fadeout={secs:.2f}"
    if new == st:
        return "already faded"
    idx = next((i for i, d in enumerate(db) if (d.text or "") == new), None)
    if idx is None:
        ET.SubElement(db, "Effect").text = new
        idx = len(db) - 1
    e.set("ref", str(idx))
    ET.indent(tree, space="    ")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    return f"text {int(e.get('startTime')) / 1000:.1f}-{int(e.get('endTime')) / 1000:.1f} s fades out over {secs:g} s"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", nargs="+")
    ap.add_argument("--secs", type=float, default=3.0)
    a = ap.parse_args()
    for p in a.xsq:
        print(f"{p}: {fade(p, a.secs)}")


if __name__ == "__main__":
    sys.exit(main())
