"""Flash one row (e.g. the floods) on a list of hits: a short On effect, full on, fading out, on a new top layer.

    python scripts/add_row_flash.py SEQ.xsq --row "Group - Floods" --hits "45.94,71.17" [--secs 0.6] [--color "#FFFFFF"]
        [--fade 0.45]

User 2026-12-06, Friends In Low Places: "flash the floods on the drop too" - the floods punch white on every 'low'
together with the whole-house drop (add_house_shockwaves.py --style drop) and the moving-head falls (mh_pops.py).
The flashes sit on their own top layer of the row, so the row's own effects (breathing, beat pulses) carry on under
them. Each flash starts 50 ms early so it is full on at the hit. Re-running replaces the flashes this script added
(their effects carry a tag). Backs the file up once as .preflash. Run check_xsq_refs.py afterwards.
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import palette_text  # noqa: E402

TAG = "X_Effect_Description=row flash hit"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--row", required=True, help="model / group row name")
    ap.add_argument("--hits", required=True, help="comma-separated seconds")
    ap.add_argument("--secs", type=float, default=0.6, help="flash length (default 0.6 s)")
    ap.add_argument("--fade", type=float, default=0.45, help="fade out (default 0.45 s)")
    ap.add_argument("--color", default="#FFFFFF")
    a = ap.parse_args()

    backup = a.xsq.with_suffix(".xsq.preflash")
    if not backup.exists():
        shutil.copy2(a.xsq, backup)
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    edb, pals, eff = root.find("EffectDB"), root.find("ColorPalettes"), root.find("ElementEffects")
    row = next((el for el in eff.findall("Element") if el.get("type") == "model" and el.get("name") == a.row), None)
    if row is None:
        sys.exit(f"no row named {a.row!r}")

    settings = f"E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadeout={a.fade:.2f},{TAG}"
    texts = [e.text for e in edb]
    if settings in texts:
        ref = texts.index(settings)
    else:
        ref = len(texts)
        ET.SubElement(edb, "Effect").text = settings
    pal_text = palette_text(a.color)
    ptexts = [p.text for p in pals]
    if pal_text in ptexts:
        pal = ptexts.index(pal_text)
    else:
        pal = len(ptexts)
        ET.SubElement(pals, "ColorPalette").text = pal_text

    tagged = {i for i, t in enumerate(texts) if t and TAG in t}
    for lay in row.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            if int(e.get("ref", -1)) in tagged:
                lay.remove(e)
        if not len(lay):
            row.remove(lay)
    lay = ET.Element("EffectLayer")
    row.insert(0, lay)
    out = []
    for h in sorted(float(x) for x in a.hits.split(",")):
        s = max(0, int(round((h - 0.05) * 1000 / 25)) * 25)
        e = s + int(round(a.secs * 1000 / 25)) * 25
        ET.SubElement(lay, "Effect", {"ref": str(ref), "name": "On", "startTime": str(s), "endTime": str(e),
                                      "palette": str(pal)})
        out.append(f"{s / 1000:.2f}")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{a.row}: {len(out)} flashes at {', '.join(out)}")


if __name__ == "__main__":
    main()
