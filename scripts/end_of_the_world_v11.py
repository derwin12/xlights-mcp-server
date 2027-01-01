"""The End Of The World v11: at 2:14 the words are "don't they know", not "don't blame don't" (user, 2026-12-26).

    python end_of_the_world_v11.py V10.xsq V11.xsq

Fixes the lyric line, words and mouth shapes, and the words on TV-Right.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

A, M, B = 134050, 134650, 135775                                             # they | know | it's (ms)


def main():
    src, out = sys.argv[1:3]
    if Path(out).exists():
        raise SystemExit(f"{out} exists; choose a new name")
    tree = ET.parse(src)
    r = tree.getroot()
    rows = {(e.get("type"), e.get("name")): e.findall("EffectLayer") for e in r.find("ElementEffects")}
    at = lambda le, a, b: [e for e in le if a <= int(e.get("startTime")) < b]  # noqa: E731
    lines, words, mouths = rows["timing", "Lyrics"]
    one, two = at(lines, 132775, 135776)
    assert "blame" in one.get("label") and two.get("label").replace("&apos;", "'") == "it's the end of the world"
    one.set("label", "don&apos;t they know " + two.get("label"))
    one.set("endTime", two.get("endTime"))
    lines.remove(two)

    def pair(le, attr):
        they, know = at(le, A, B)
        they.set("endTime", str(M))
        know.set("startTime", str(M))
        return they, know
    for e, w in zip(pair(words, "label"), ("they", "know")):
        e.set("label", w)
    old = at(mouths, A, B)
    i = list(mouths).index(old[0])
    for e in old:
        mouths.remove(e)
    for k, (a, b, p) in enumerate(((A, A + 175, "L"), (A + 175, M, "E"), (M, M + 250, "etc"), (M + 250, B, "O"))):   # as in the other choruses
        mouths.insert(i + k, ET.Element("Effect", dict(old[0].attrib, label=p, startTime=str(a), endTime=str(b))))
    db = r.find("EffectDB")
    tv = next(le for le in rows["model", "TV-Right"] if any(e.get("name") == "Text" for e in at(le, A, B)))
    for e, w in zip(pair(tv, "ref"), ("THEY", "KNOW")):
        t = re.sub(r"E_TEXTCTRL_Text=[^,]*", f"E_TEXTCTRL_Text={w}", db[int(e.get("ref"))].text)
        ET.SubElement(db, "Effect").text = t.replace("bold arial 38", "bold arial 40")
        e.set("ref", str(len(db) - 1))
    Path(out).write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(r, encoding="unicode"), encoding="utf8")


if __name__ == "__main__":
    main()
