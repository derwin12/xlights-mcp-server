"""Stella Lefty 'Boston' - changes the user made by hand in xLights, applied again after every rebuild (run after rest_props.py).

2026-12-29, opening (0-30.7 s): Group - Arches twinkle count 25 and no strobe; Group - Pixie Poles twinkle count 25.
"""
import re
import sys
import xml.etree.ElementTree as ET

path = sys.argv[1]
tree = ET.parse(path)
root = tree.getroot()
db = root.find("EffectDB")
done = []
for row in root.find("ElementEffects"):
    name = row.get("name")
    if name not in ("Group - Arches", "Group - Pixie Poles"):
        continue
    for lay in row.findall("EffectLayer"):
        for e in list(lay.findall("Effect")):
            if e.get("startTime") != "0" or int(e.get("endTime")) < 30000:
                continue
            if e.get("name") == "Strobe" and name == "Group - Arches":
                lay.remove(e)
                done.append(f"{name}: strobe removed")
            elif e.get("name") == "Twinkle":
                ET.SubElement(db, "Effect").text = re.sub(r"(E_SLIDER_Twinkle_Count)=\d+", r"\1=25", db[int(e.get("ref"))].text)
                e.set("ref", str(len(db) - 1))
                done.append(f"{name}: twinkle 25")
if len(done) != 3:
    raise SystemExit(f"expected 3 hand edits, made {done}")
tree.write(path, encoding="UTF-8", xml_declaration=True)
print("hand edits:", "; ".join(done))
