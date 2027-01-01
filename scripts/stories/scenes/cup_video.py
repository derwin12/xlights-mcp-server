"""'Cupid Shuffle' V2 - the garage video starts 1.275 s in: cup_video.py SEQ

The video file was cut to the October audio, which starts that much later than V2's clock (see cup_base.sh)."""
import sys
import xml.etree.ElementTree as ET

path = sys.argv[1]
tree = ET.parse(path)
fx = [x for e in tree.getroot().find("ElementEffects") for x in e.iter("Effect") if x.get("name") == "Video"]
assert len(fx) == 1, f"expected one Video effect, found {len(fx)}"
fx[0].set("startTime", "1275")
tree.write(path, encoding="UTF-8", xml_declaration=True)
print("video runs", fx[0].get("startTime"), "-", fx[0].get("endTime"))
