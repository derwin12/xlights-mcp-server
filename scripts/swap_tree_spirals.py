"""Swap the over-shader Spirals on a story tree row for a story script's VERSE_FX / CHORUS_FX, in place
(user 2026-12-03, Mr. Brightside: "change up the simple spiral effects" on the mega trees).

    python scripts/swap_tree_spirals.py SEQ.xsq --model "AA Mega Tree" --plan stories/scenes/brightside_tree_layers.py
           [--swap-colours]

The tree-layers scripts put, outside the picture scenes, a pair of Spirals per verse slot (the partner carries a
B_CHOICE_BufferTransform) and one thick candy-cane Spirals (Count 3, Thickness 50) per chorus. This keeps every time
and layer: each verse slot's plain spiral becomes the next VERSE_FX effect, its partner is deleted, and each chorus
spiral becomes the next CHORUS_FX effect. --swap-colours reverses each effect's colours (the second tree is no copy).
A spiral that is render-disabled stays disabled. Empty layers left behind are removed. Backs up as .preswap.
Run on rows that are not under a story video (story_to_video_layer.py --unvideo first), then export + re-video.
"""
import argparse
import importlib.util
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from matrix_scenes import palette  # noqa: E402

OFF = "X_Effect_RenderDisabled=True"


def load_plan(path: Path):
    sys.path.insert(0, str(path.resolve().parent))
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.VERSE_FX, mod.CHORUS_FX


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", required=True)
    ap.add_argument("--plan", type=Path, required=True)
    ap.add_argument("--swap-colours", action="store_true")
    a = ap.parse_args()
    verse_fx, chorus_fx = load_plan(a.plan if a.plan.is_absolute() else HERE / a.plan)
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preswap"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, ee = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    el = next((x for x in ee if x.get("type") == "model" and x.get("name") == a.model), None)
    if el is None:
        sys.exit(f"no row {a.model!r}")

    def text(e):
        return db[int(e.get("ref"))].text or ""

    verse, chorus, partners = [], [], []
    for lay in el.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            if e.get("name") != "Spirals":
                continue
            s = text(e)
            if "B_CHOICE_BufferTransform=" in s:
                partners.append((lay, e))
            elif "E_SLIDER_Spirals_Count=3" in s and "E_SLIDER_Spirals_Thickness=50" in s:
                chorus.append(e)
            else:
                verse.append(e)
    verse.sort(key=lambda e: int(e.get("startTime")))
    chorus.sort(key=lambda e: int(e.get("startTime")))

    def put(e, fx):
        name, st, cols = fx
        if a.swap_colours and len(cols) > 1:
            cols = tuple(reversed(cols))
        if OFF in text(e):
            st += "," + OFF
        ET.SubElement(db, "Effect").text = st
        ET.SubElement(pals, "ColorPalette").text = palette(*cols)
        e.set("name", name)
        e.set("ref", str(len(db) - 1))
        e.set("palette", str(len(pals) - 1))
        return f"{int(e.get('startTime')) / 1000:7.2f}-{int(e.get('endTime')) / 1000:7.2f} {name}"

    for k, e in enumerate(verse):
        print("  verse ", put(e, verse_fx[k % len(verse_fx)]))
    for k, e in enumerate(chorus):
        print("  chorus", put(e, chorus_fx[min(k, len(chorus_fx) - 1)]))
    for lay, e in partners:
        lay.remove(e)
    empty = [lay for lay in el.findall("EffectLayer") if len(lay) == 0]
    for lay in empty:
        el.remove(lay)
    print(f"{a.model}: {len(verse)} verse + {len(chorus)} chorus spirals swapped, {len(partners)} partners deleted, "
          f"{len(empty)} empty layers removed")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
