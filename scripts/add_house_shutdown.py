"""Bring all the lights down, top to bottom: the dark falls over the whole house from the roof to the yard.

    python scripts/add_house_shutdown.py SEQ.xsq --drops "84.7-85.675-86.45,..."      (start - all dark - lights back)

User 2026-12-19 (I Gotta Feeling, 'shut it down'): "do we have a way to bring all the lights down from top to bottom".
On the last whole-house group: a white Fill on its whole-house buffer, position 100 -> 0 %, layer blend Min. White
leaves the props as they are, the unfilled part above it blacks them out. Then a black Min On (as add_end_fade) holds the
dark until the lights snap back. The group must be the last model row. Re-running replaces this script's layer.
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_end_fade import PALETTE as BLACK, WHITE  # noqa: E402

TAG = "X_Effect_Description=house shutdown"
FILL = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,"
        "E_CHECKBOX_Fill_Wrap=0,E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
        "E_SLIDER_Fill_Skip_Size=0,E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp|"
        "Min=0.00|Max=100.00|P1=100.00|P2=0.00|RV=TRUE|,T_CHOICE_LayerMethod=Min," + TAG)
HOLD = "E_TEXTCTRL_Eff_On_Start=100,E_TEXTCTRL_Eff_On_End=100,T_CHOICE_LayerMethod=Min," + TAG


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--drops", required=True, help="start-dark-back in seconds, comma separated")
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    row = next(e for e in r.find("ElementEffects") if e.get("type") == "model" and "(last group)" in e.get("name", ""))
    for lay in row.findall("EffectLayer"):
        for e in list(lay):
            if TAG in (db[int(e.get("ref"))].text or ""):
                lay.remove(e)
                if not len(lay):
                    row.remove(lay)

    def index(parent, tag, text):
        i = next((i for i, e in enumerate(parent) if e.text == text), None)
        if i is None:
            ET.SubElement(parent, tag).text = text
            i = len(parent) - 1
        return str(i)

    lay = ET.SubElement(row, "EffectLayer")
    for drop in a.drops.split(","):
        t0, t1, t2 = (round(float(v) * 40) * 25 for v in drop.split("-"))
        for name, text, pal, p, q in (("Fill", FILL, WHITE, t0, t1), ("On", HOLD, BLACK, t1, t2)):
            if q > p:
                ET.SubElement(lay, "Effect", ref=index(db, "Effect", text), name=name, startTime=str(p),
                              endTime=str(q), palette=index(pals, "ColorPalette", pal))
        print(f"lights down {t0 / 1000:.2f}-{t1 / 1000:.2f}, back on at {t2 / 1000:.2f}")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
