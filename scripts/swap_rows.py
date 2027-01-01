"""Swap everything on two same-size models of a finished sequence: python scripts/swap_rows.py SEQ.xsq "Matrix - 1L" "Matrix - 2R"

For moving the singing face to the other matrix (user 2026-12-23, Ordinary). The effects move, the rows stay in place.
Backup .preswap. Close the sequence in xLights first; run check_xsq_refs.py afterwards."""
import shutil
import sys
import xml.etree.ElementTree as ET

path, a, b = sys.argv[1:4]
shutil.copy2(path, path + ".preswap")
tree = ET.parse(path)
els = {e.get("name"): e for e in tree.getroot().find("ElementEffects") if e.get("type") == "model"}
x, y = els[a], els[b]
cx, cy = list(x), list(y)
for el, kids in ((x, cy), (y, cx)):
    for k in list(el):
        el.remove(k)
    el.extend(kids)
tree.write(path, encoding="UTF-8", xml_declaration=True)
for el in (x, y):
    print(el.get("name"), "now has", sorted({e.get("name") for e in el.iter("Effect")}))
