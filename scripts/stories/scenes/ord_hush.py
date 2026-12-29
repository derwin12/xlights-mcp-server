"""'Ordinary': no dark orange (user 2026-12-23: "i dont like the dark orange at 2:30 or so"): python ord_hush.py SEQ.xsq

Run after the prop / house passes, before the whole-house step.
  1. Candle effects get "Use Palette" - without it xLights draws its built-in orange fire whatever the palette says (the
     poles were orange in the teal verses too).
  2. The hush (2:25-2:46): each prop's flame is moonlit - periwinkle, rose or teal with a cream core - over a dim
     blue bed instead of the wine one; gold on the lines and flakes becomes cream. The drawn candles keep their gold flames.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402

FLAMES = (("#7C8CFF", "#FFF0C8"), ("#FF5E6C", "#FFF0C8"), ("#2FB8B0", "#FFF0C8"))
GOLDS = re.compile(r"=#(FFB020|FFC040|FF6E28)", re.I)
KEEP = re.compile(r"^(AA Mega|Matrix|TV-|Window|Nellis|Bulb|Radio|Video|Lyrics)")


def main():
    path = sys.argv[1]
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    a, b = (round(v * 1000) for v in C.P["hush"])
    cache, lit, cool, row = {}, 0, 0, 0

    def ref(parent, tag, text):
        if (tag, text) not in cache:
            ET.SubElement(parent, tag).text = text
            cache[tag, text] = str(len(parent) - 1)
        return cache[tag, text]

    def two(cols):
        return ",".join(f"C_BUTTON_Palette{i + 1}={c},C_CHECKBOX_Palette{i + 1}=1" for i, c in enumerate(cols))

    for el in r.find("ElementEffects"):
        if el.get("type") != "model":
            continue
        hit = False
        for e in el.iter("Effect"):
            if e.get("palette") is None:
                continue
            if e.get("name") == "Candle":
                st = re.sub(r",?E_CHECKBOX_UsePalette=\d", "", db[int(e.get("ref"))].text or "")
                e.set("ref", ref(db, "Effect", st + ",E_CHECKBOX_UsePalette=1"))
                lit += 1
            t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
            if KEEP.match(el.get("name")) or not a <= (t0 + t1) / 2 < b:
                continue
            old = pals[int(e.get("palette"))].text or ""
            if e.get("name") == "Candle":
                new, hit = two(FLAMES[row % 3]), True
            elif e.get("name") == "On" and "=#8C1C4A" in old.upper() and "Candle" in {x.get("name") for x in el.iter("Effect")}:
                new = re.sub("#8C1C4A", "#1F5F8C", old, flags=re.I)
            else:
                new = GOLDS.sub("=#FFF0C8", old)
            if new != old:
                e.set("palette", ref(pals, "ColorPalette", new))
                cool += 1
        row += hit
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"hush: {lit} candles use their palette, {cool} effects cooled down between {a / 1000} and {b / 1000} s")


if __name__ == "__main__":
    main()
