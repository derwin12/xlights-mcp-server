"""Every effect's EffectDB settings must belong to its own effect type (catches off-by-n refs)."""
import collections
import sys
import xml.etree.ElementTree as ET

KEY = {"Pictures": "Pictures_", "Text": "Text_", "Shockwave": "Shockwave_", "Morph": "Morph", "Twinkle": "Twinkle_",
       "Snowflakes": "Snowflakes_", "Faces": "Faces_", "Shader": "Shader", "SingleStrand": "Chase_|Skips_|SingleStrand",
       "Moving Head": "MH", "Video": "Video_", "VU Meter": "VUMeter_", "Ripple": "Ripple_", "Pinwheel": "Pinwheel_",
       "Strobe": "Strobe"}
r = ET.parse(sys.argv[1]).getroot()
db = [e.text or "" for e in r.find("EffectDB")]
bad = collections.Counter()
n = 0
for el in r.find("ElementEffects"):
    for f in el.iter("Effect"):
        k = KEY.get(f.get("name"))
        if k is None or f.get("ref") is None:
            continue
        n += 1
        if not any(x in db[int(f.get("ref"))] for x in k.split("|")):
            bad[(el.get("name"), f.get("name"))] += 1
        other = [t for t, kk in KEY.items() if t != f.get("name") and kk.endswith("_") and kk in db[int(f.get("ref"))]]
        if f.get("name") == "Color Wash" and other:
            bad[(el.get("name"), "Color Wash->" + other[0])] += 1
for el in r.find("ElementEffects"):
    for f in el.iter("Effect"):
        if f.get("name") == "Color Wash" and f.get("ref") is not None and any(
                kk in db[int(f.get("ref"))] for kk in ("Text_", "Pictures_", "Shockwave_", "Shader")):
            bad[(el.get("name"), "Color Wash (foreign settings)")] += 1
print(f"checked {n} effects; mismatched: {dict(bad) or 'none'}")
