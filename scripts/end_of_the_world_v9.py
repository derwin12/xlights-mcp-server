"""The End Of The World v9: layered blue spirals under the mega trees' picture scenes, in place of the plain base effects.

    python end_of_the_world_v9.py V8.xsq V9.xsq

Replaces each tree's two bottom layers (plain effects + colour wash) with looks from spiral_looks.py, one per song part:
calm ones in the verses, ribbons in the choruses, the sash on the key change. AA is champagne; AAA is ice and turns the
other way. The picture scenes and the accent layer stay; the accents take the tree's line colours.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import matrix_scenes as ms
import spiral_looks as sl

sys.path.insert(0, str(Path(__file__).parent / "stories/scenes"))
from eotw_tree_more import WINS  # noqa: E402  (these scenes cover the whole tree, nothing runs under them)

PLAN = [(0, "Aurora"), (5.35, "Fine wrap"), (14.675, "Aurora"), (21.675, "Soft 3D ribbon"), (33.3, "Fine wrap"), (42.6, "Aurora"),
        (49.625, "Ribbon and falling light"), (61.25, "Aurora"), (70.6, "Fine wrap"), (79.9, "Aurora"), (89.0, "Fine wrap"),
        (98.55, "Aurora"), (105.525, "Ribbon and falling light"), (117.175, "Soft 3D ribbon"), (127.6, "Glitter sash"),
        (131.175, "Soft 3D ribbon"), (140.55, "Aurora"), (149.825, "Glitter sash"), (158.15, "Aurora"), (169.5, None)]
TREES = {"AA Mega Tree": ("champagne", 1), "AAA Mega Super Tree": ("ice", -1)}


def rgb(*cols):
    return ms.palette(*(tuple(bytes.fromhex(c[1:])) for c in cols))


def spans():
    """(start, end, look), with the full-tree scenes taken out."""
    for (a, look), (b, _) in zip(PLAN, PLAN[1:]):
        parts = [(a, b)]
        for x, y in WINS:
            parts = [q for p0, p1 in parts for q in ((p0, min(p1, x)), (max(p0, y), p1)) if q[1] - q[0] > .3]
        for p0, p1 in sorted(set(parts)):
            yield p0, p1, look


def main():
    src, out = sys.argv[1:3]
    if Path(out).exists():
        raise SystemExit(f"{out} exists; choose a new name")
    tree = ET.parse(src)
    r = tree.getroot()
    db, pl = r.find("EffectDB"), r.find("ColorPalettes")
    for model, (scheme, way) in TREES.items():
        el = next(e for e in r.find("ElementEffects") if e.get("name") == model and e.get("type") == "model")
        lays = el.findall("EffectLayer")
        accents = lays[-3]
        assert {e.get("name") for e in lays[-1]} == {"Color Wash"} and {e.get("name") for e in accents} <= {"Shockwave", "Morph"}, model
        for le in lays[-2:]:
            el.remove(le)
        c = sl.SCHEMES[scheme]
        ET.SubElement(pl, "ColorPalette").text = rgb(c[2], c[3])
        for e in accents:
            e.set("palette", str(len(pl) - 1))
            if e.get("name") == "Morph":                                     # a thin line of light, not a flood of solid colour
                t = db[int(e.get("ref"))].text
                for q in ("StartLength", "EndLength"):
                    t = re.sub(rf"(E_SLIDER_Morph{q})=\d+", r"\1=2", t)
                ET.SubElement(db, "Effect").text = re.sub(r"(E_SLIDER_MorphDuration)=\d+", r"\1=94", t)
                e.set("ref", str(len(db) - 1))
        looks = dict(sl.designs(*c))
        depth = max(map(len, looks.values()))
        new = [ET.SubElement(el, "EffectLayer") for _ in range(depth)]
        used = {}
        for a, b, look in spans():
            k = used[look] = used.get(look, 0) + 1
            fx = looks[look]
            for i, (name, st, cols, sparkle) in enumerate(fx):
                st, d = dict(st), b - a
                if name == "Spirals":                                        # the looks were tuned on 6 s
                    turn = way * (1 if k % 2 else -1)                         # each return of a look winds the other way
                    st["E_TEXTCTRL_Spirals_Movement"] = round(float(st["E_TEXTCTRL_Spirals_Movement"]) * d / 6 * turn, 2)
                    st["E_SLIDER_Spirals_Rotation"] = round(st["E_SLIDER_Spirals_Rotation"] * turn * (1 + .12 * ((k - 1) % 3)))
                if name == "Color Wash":
                    st["E_TEXTCTRL_ColorWash_Cycles"] = round(max(1, d / 5), 1)
                fade = min(.8 if look in ("Aurora", "Fine wrap") else .3, d / 4)
                st.update(T_TEXTCTRL_Fadein=f"{fade:.2f}", T_TEXTCTRL_Fadeout=f"{fade:.2f}")
                ET.SubElement(db, "Effect").text = ",".join(f"{q}={v}" for q, v in sorted(st.items()))
                ET.SubElement(pl, "ColorPalette").text = rgb(*cols) + (
                    f",C_COLOURPICKERCTRL_SparklesColour=#FFFFFF,C_SLIDER_SparkleFrequency={sparkle}" if sparkle else "")
                ET.SubElement(new[depth - len(fx) + i], "Effect", ref=str(len(db) - 1), name=name, startTime=str(round(a * 40) * 25),
                              endTime=str(round(b * 40) * 25), palette=str(len(pl) - 1))
        print(model, {q: v for q, v in used.items()}, f"{depth} base layers")
    ET.indent(tree, space="    ")
    Path(out).write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(r, encoding="unicode"), encoding="utf8")


if __name__ == "__main__":
    main()
