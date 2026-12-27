"""SIENNA SPIRO 'The End Of The World': seed the lyric matrix (TV-Right) so retext_lyrics.py can put the words on it.

    python scripts/end_of_the_world_lyrics.py SEQ.xsq
    python scripts/retext_lyrics.py SEQ.xsq --model TV-Right --width 150 Lyrics
    python scripts/blank_repeated_words.py SEQ.xsq --model TV-Right

One Text effect per song section on a new top layer, in that section's colour; retext_lyrics keeps the colour playing at
each word. The flakes behind are dimmed so the words stand out.
"""
import re
import sys
import xml.etree.ElementTree as ET

from enhance_layout import palette_text

TEXT = ("E_CHECKBOX_TextToCenter=1,E_CHECKBOX_Text_PixelOffsets=0,E_CHOICE_Text_Count=none,E_CHOICE_Text_Dir=none,"
        "E_CHOICE_Text_Effect=normal,E_CHOICE_Text_Font=Use OS Fonts,E_FILEPICKERCTRL_Text_File=,"
        "E_FONTPICKER_Text_Font=bold arial 24 windows-1252,E_SLIDER_Text_XEnd=0,E_SLIDER_Text_XStart=0,E_SLIDER_Text_YEnd=0,"
        "E_SLIDER_Text_YStart=0,E_TEXTCTRL_Text=X,E_TEXTCTRL_Text_Speed=10")
COL = {"Verse 1": "#A8C8FF", "Title line 1": "#FF80A0", "Verse 2": "#30D8E0", "Title line 2": "#FFFFFF", "Bridge": "#C8A0FF",
       "Verse 3": "#FF6090", "Title line 3": "#A8C8FF", "Title line 4": "#FFB830", "Hush": "#FFB830"}


def main():
    path = sys.argv[1]
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals, eff = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    row = next(e for e in eff if e.get("type") == "model" and e.get("name") == "TV-Right")
    if any(e.get("name") == "Text" for e in row.iter("Effect")):
        raise SystemExit("TV-Right already has Text effects")
    for e in row.iter("Effect"):                                  # dimmer flakes behind the words
        if e.get("name") == "Snowflakes":
            s = re.sub(r"C_SLIDER_Brightness=\d+", "C_SLIDER_Brightness=30", pals[int(e.get("palette"))].text)
            ET.SubElement(pals, "ColorPalette").text = s
            e.set("palette", str(len(pals) - 1))
    ET.SubElement(db, "Effect").text = TEXT
    ref = str(len(db) - 1)
    lay = ET.Element("EffectLayer")
    row.insert(0, lay)
    secs = next(e for e in eff if e.get("type") == "timing" and e.get("name") == "Sections")
    for s in secs.find("EffectLayer"):
        c = COL.get(s.get("label"))
        if c:
            ET.SubElement(pals, "ColorPalette").text = palette_text(c, brightness=100)
            ET.SubElement(lay, "Effect", ref=ref, name="Text", startTime=s.get("startTime"), endTime=s.get("endTime"),
                          palette=str(len(pals) - 1))
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print("seeded", len(lay), "sections")


if __name__ == "__main__":
    main()
