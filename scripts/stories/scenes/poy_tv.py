"""The Cure 'Pictures of You' - the countdown and HAPPY NEW YEAR 2027 on TV-Right (the lyrics TV; it is free after the
last sung word). Text effects in the TV's own style (bold Arial, OS fonts), sized per word for the 150x100 screen.

    python stories/scenes/poy_tv.py SEQ
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from poy_common import COUNT, END, MIDNIGHT  # noqa: E402

COLS = ["#F5D76E", "#FFFFFF", "#FF8AD8", "#60B8FF"]


def main(p):
    tree = ET.parse(p)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    tv = next(el for el in r.find("ElementEffects") if el.get("name") == "TV-Right")
    layer = tv.findall("EffectLayer")[0]
    proto = next(db[int(e.get("ref"))].text for e in layer.findall("Effect") if e.get("name") == "Text")
    for e in [e for e in layer.findall("Effect") if int(e.get("startTime")) >= int(COUNT[0] * 1000) - 5]:
        layer.remove(e)                                    # a re-run replaces its own

    def pal(c):
        txt = f"C_BUTTON_Palette1={c},C_CHECKBOX_Palette1=1"
        ET.SubElement(pals, "ColorPalette").text = txt
        return str(len(pals) - 1)

    def text(word, size, t0, t1, col, fade=(0, 0)):
        s = re.sub(r"E_TEXTCTRL_Text=[^,]*", f"E_TEXTCTRL_Text={word}", proto)
        s = re.sub(r"E_FONTPICKER_Text_Font=bold arial \d+", f"E_FONTPICKER_Text_Font=bold arial {size}", s)
        if fade[1]:
            s += f",T_TEXTCTRL_Fadeout={fade[1]:.2f}"
        ET.SubElement(db, "Effect").text = s
        ET.SubElement(layer, "Effect", name="Text", startTime=str(round(t0 * 40) * 25), endTime=str(round(t1 * 40) * 25),
                      ref=str(len(db) - 1), palette=pal(col))
    for k, t in enumerate(COUNT):
        nxt = COUNT[k + 1] if k + 1 < len(COUNT) else MIDNIGHT
        n = str(10 - k)
        text(n, 70 if len(n) > 1 else 80, t, nxt - 0.05, COLS[k % 4])
    seq = [("HAPPY", 30), ("NEW YEAR", 22), ("2027", 46)]
    t, k = MIDNIGHT + 0.3, 0
    while t < END - 1.0:
        w, size = seq[k % 3]
        t1 = min(END - 0.2, t + (2.6 if k % 3 < 2 else 4.2))
        text(w, size, t, t1, COLS[k % 4], fade=(0, 0.8) if t1 >= END - 0.3 else (0, 0))
        t, k = t1, k + 1
    layer[:] = sorted(layer, key=lambda e: int(e.get("startTime")))
    tree.write(p, encoding="UTF-8", xml_declaration=True)
    print(f"TV-Right: countdown + {k} new-year words")


if __name__ == "__main__":
    main(sys.argv[1])
