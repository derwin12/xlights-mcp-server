"""Whole-show Shockwave rings on single hits (cymbal crashes, drops): one Shockwave on the last whole-house group per hit.

    python scripts/add_house_shockwaves.py SEQ.xsq --hits "1.387,3.016" [--secs 1.1] [--colors "#FFFFFF,#FFC020"]

User 2026-12-04 (Mr. Brightside): "at the start of the song are two cymbal hits .. can we place a couple of whole show
shockwaves for those hits". The rings go on the "(last group)" row (e.g. "99 Whole House w Matrix (last group)") with
the group's whole-house buffer, so one ring sweeps out from the middle of the house across every prop. Each hit
starts a few frames early so the ring is bright on the crash; re-running replaces the rings this script added (their
effects carry a tag). Backs the file up once as .preshock. Find hit times with librosa's high band (> 6 kHz) onsets.

--style drop: instead of a ring, a bright band falls from the top of the house to the ground (a one-bar Bars effect,
direction Down, on the whole-house buffer). User 2026-12-06, Friends In Low Places: on every 'low' the whole house
sinks. Drops and rings carry different tags, so each style re-runs on its own.
The ring blends "Normal" (2026-12-19): current xLights multiplies a Max layer by its alpha (PixelBuffer.cpp Mix_Max), so
with Max everything outside the ring went black for the length of the hit. The ring's empty pixels are transparent, so
Normal (checked in a render; Additive works too) leaves the rest of the house lit. The drop still uses Max.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import palette_text  # noqa: E402

TAG = "X_Effect_Description=house shockwave hit"
DROP_TAG = "X_Effect_Description=house drop hit"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--hits", required=True, help="comma-separated seconds")
    ap.add_argument("--secs", type=float, default=1.1, help="ring length (default 1.1 s)")
    ap.add_argument("--colors", default="#FFFFFF,#FFC020", help="palette, the ring blends through these")
    ap.add_argument("--style", choices=("ring", "drop"), default="ring")
    ap.add_argument("--group", default=None, help="row name (default: the row named '... (last group)')")
    a = ap.parse_args()

    backup = a.xsq.with_suffix(".xsq.preshock")
    if not backup.exists():
        shutil.copy2(a.xsq, backup)
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    edb, pals, eff = root.find("EffectDB"), root.find("ColorPalettes"), root.find("ElementEffects")
    row = next(el for el in eff.findall("Element") if el.get("type") == "model" and (
        el.get("name") == a.group if a.group else "(last group)" in el.get("name", "")))

    settings = ",".join([
        "B_CHOICE_BufferStyle=Default", "E_CHECKBOX_Shockwave_Blend_Edges=1", "E_CHECKBOX_Shockwave_Scale=1",
        "E_NOTEBOOK_Shockwave=Position", "E_SLIDER_Shockwave_Accel=3", "E_SLIDER_Shockwave_CenterX=50",
        "E_SLIDER_Shockwave_CenterY=45", "E_SLIDER_Shockwave_Cycles=1", "E_SLIDER_Shockwave_End_Radius=160",
        "E_SLIDER_Shockwave_End_Width=60", "E_SLIDER_Shockwave_Start_Radius=1", "E_SLIDER_Shockwave_Start_Width=25",
        "T_CHOICE_LayerMethod=Normal", "T_TEXTCTRL_Fadeout=0.35", TAG])
    tag = TAG
    if a.style == "drop":
        tag = DROP_TAG
        settings = ",".join([
            "B_CHOICE_BufferStyle=Default", "E_CHECKBOX_Bars_3D=0", "E_CHECKBOX_Bars_Gradient=1",
            "E_CHECKBOX_Bars_Highlight=1", "E_CHOICE_Bars_Direction=down", "E_SLIDER_Bars_BarCount=1",
            "E_TEXTCTRL_Bars_Cycles=1", "T_CHOICE_LayerMethod=Max", "T_TEXTCTRL_Fadeout=0.2", DROP_TAG])
    texts = [e.text for e in edb]
    if settings in texts:
        ref = texts.index(settings)
    else:
        ref = len(texts)
        ET.SubElement(edb, "Effect").text = settings
    cols = a.colors.split(",")
    pal_text = palette_text(*cols)
    ptexts = [p.text for p in pals]
    if pal_text in ptexts:
        pal = ptexts.index(pal_text)
    else:
        pal = len(ptexts)
        ET.SubElement(pals, "ColorPalette").text = pal_text

    tagged = {i for i, t in enumerate(texts) if t and tag in t}
    for lay in row.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            if int(e.get("ref", -1)) in tagged:
                lay.remove(e)
        if not len(lay):
            row.remove(lay)
    lay = ET.Element("EffectLayer")
    row.insert(0, lay)                 # top layer of the group row
    out = []
    for h in sorted(float(x) for x in a.hits.split(",")):
        s = max(0, int(round((h - 0.05) * 1000 / 25)) * 25)
        e = s + int(round(a.secs * 1000 / 25)) * 25
        ET.SubElement(lay, "Effect", {"ref": str(ref), "name": "Bars" if a.style == "drop" else "Shockwave", "startTime": str(s), "endTime": str(e),
                                      "palette": str(pal)})
        out.append(f"{s / 1000:.3f}-{e / 1000:.3f}")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{row.get('name')}: {'drops' if a.style == 'drop' else 'shockwaves'} at {', '.join(out)}")


if __name__ == "__main__":
    main()
