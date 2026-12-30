"""List the models a sequence never lights on purpose.

    python scripts/find_dark_props.py "E:/Show/Artist - Title (2026).xsq" [--big 40]

A model counts as lit when it, one of its submodels, or a group with at most --big models has an effect. Bigger groups
(whole house, everything) are left out: a passing ring or the end fade made the wreath look used in every song when it was not.
Uses the xlights_rgbeffects.xml beside the sequence.
"""
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--big", type=int, default=40)
    a = ap.parse_args()
    lay = ET.parse(a.xsq.parent / "xlights_rgbeffects.xml").getroot()
    models = [m.get("name") for m in lay.iter("model") if m.get("LayoutGroup") != "Unassigned" and m.get("Active", "1") != "0"]
    groups = {g.get("name"): [x for x in g.get("models", "").split(",") if x] for g in lay.iter("modelGroup")}

    def members(name, seen=()):
        if name not in groups:
            return {name.split("/")[0]}
        return set().union(*(members(m, (*seen, name)) for m in groups[name] if m not in seen), set())

    lit = set()
    for el in ET.parse(a.xsq).getroot().find("ElementEffects"):
        if el.get("type") == "timing" or next(el.iter("Effect"), None) is None:
            continue
        m = members(el.get("name"))
        if el.get("name") not in groups or len(m) <= a.big:
            lit |= m
    dark = [m for m in models if m not in lit]
    print(f"{len(models) - len(dark)} of {len(models)} models lit; never lit on their own:")
    for m in dark:
        print("  ", m)


if __name__ == "__main__":
    main()
