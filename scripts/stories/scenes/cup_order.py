"""'Cupid Shuffle' V2 - put the drawn scenes on top of the line-dance sweeps: cup_order.py SEQ (run last).

"02 Whole House No Matrix" still contains the garage doors, windows, minis and mega trees, and a later row renders on top. So the
rows of every matrix, the TV and the mega trees go right after it, in their own order; the last group stays last."""
import sys
import xml.etree.ElementTree as ET

DANCE, LAST = "02 Whole House No Matrix", "99 Whole House w Matrix (last group)"
path = sys.argv[1]
tree = ET.parse(path)
r = tree.getroot()
for part in ("DisplayElements", "ElementEffects"):
    box = r.find(part)
    scene = [e for e in box if e.get("type") == "model" and any(k in e.get("name") for k in ("Matrix", "Matrices", "TV-Right", "AA Mega"))
             and e.get("name") not in (DANCE, LAST)]
    dance = next(e for e in box if e.get("name") == DANCE)
    last = next(e for e in box if e.get("name") == LAST)
    for e in (*scene, dance, last):
        box.remove(e)
    for e in (dance, *scene, last):
        box.append(e)
    print(part, [e.get("name") for e in box][-len(scene) - 2:])
tree.write(path, encoding="UTF-8", xml_declaration=True)
