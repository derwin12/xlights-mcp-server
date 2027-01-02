"""U2 'New Year's Day' - TV-Right in the instrumental, when nobody sings: HAPPY / NEW YEAR / 2027, then each city and its 2027.

    python stories/scenes/nyd_tv.py SEQ
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
from matrix_scenes import Cues  # noqa: E402

COLS = ["#FFB81E", "#FFFFFF", "#00C8AA", "#FF683C"]
SIZE = {"HAPPY": 30, "NEW YEAR": 22, "NEW YORK": 22, "2027": 46, "SYDNEY": 27, "TOKYO": 31, "CAIRO": 32, "PARIS": 32, "LONDON": 26}


def main(p):
    c = Cues.from_xsq(Path(p))
    tree = ET.parse(p)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    tv = next(el for el in r.find("ElementEffects") if el.get("name") == "TV-Right")
    layer = tv.findall("EffectLayer")[0]
    proto = next(db[int(e.get("ref"))].text for e in layer.findall("Effect") if e.get("name") == "Text")
    a0, b0 = round(C.FLIP * 1000) - 60, round(C.P["final"][0] * 1000) - 60
    late = [e for e in layer if a0 <= int(e.get("startTime")) < b0]
    for e in late:                                                   # a re-run replaces its own
        layer.remove(e)
    for e in layer:                                                  # the last sung word ends where 2027 begins
        if int(e.get("startTime")) < a0 < int(e.get("endTime")):
            e.set("endTime", str(round(a0 / 25) * 25))
    seq, bt = [], c.beats_in(C.FLIP - .1, C.P["tour"][0])
    marks = bt[::2] + [C.beat(c, C.P["tour"][0])]
    for i, (t, u) in enumerate(zip(marks, marks[1:])):
        seq.append((("HAPPY", "NEW YEAR", "2027", "2027")[i % 4], t, u))
    for nm, a, strike, b in C.strikes(c):
        seq += [(nm, a, strike), ("2027", strike, b - .1)]
    for k, (word, t0, t1) in enumerate(seq):
        s = re.sub(r"E_TEXTCTRL_Text=[^,]*", f"E_TEXTCTRL_Text={word}", proto)
        s, n = re.subn(r"E_FONTPICKER_Text_Font=bold arial \d+", f"E_FONTPICKER_Text_Font=bold arial {SIZE[word]}", s)
        assert n == 1, "TV-Right font setting not found"
        ET.SubElement(db, "Effect").text = s
        col = COLS[k % 4]
        ET.SubElement(pals, "ColorPalette").text = f"C_BUTTON_Palette1={col},C_CHECKBOX_Palette1=1"
        ET.SubElement(layer, "Effect", name="Text", startTime=str(round(t0 * 40) * 25), endTime=str(round(t1 * 40) * 25), ref=str(len(db) - 1), palette=str(len(pals) - 1))
    layer[:] = sorted(layer, key=lambda e: int(e.get("startTime")))
    for e, f in zip(layer, list(layer)[1:]):
        assert int(e.get("endTime")) <= int(f.get("startTime")), f"TV words overlap at {f.get('startTime')}"
    tree.write(p, encoding="UTF-8", xml_declaration=True)
    print(f"TV-Right: {len(seq)} new-year words")


main(sys.argv[1])
