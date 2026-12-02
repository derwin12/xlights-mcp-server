"""Preview the geometry-designed spinner / ornament moves (spinner_designs.py) one after another, to watch and rate.

    python scripts/build_design_preview.py BASE.xsq OUT.xsq [--palette-row "Group - Arches"] [--at 38.1]

BASE gives the audio, Bars/Beats and palettes. All other effects are removed. Each move plays for 2 bars, then 1 bar
of rest: the ornament moves on Ornament Left + Right, the spinner moves on SS Spinner L / M / R, the flake moves on the ChromaFlakes / EFlake46 (right-hand props
mirrored, parts a prop lacks skipped). A timing track "Designed Moves" names each one. Colours: the palette row's
palette at --at seconds (default: the first chorus).
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer, timing
from add_spinner_submodels import MIRROR, with_fade
from spinner_designs import MOVES, mirror_settings
from add_flake_submodels import ARM_MIRROR, CFL, CFR, EF


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("out")
    ap.add_argument("--palette-row", default="Group - Arches")
    ap.add_argument("--at", type=float, default=38.1)
    ap.add_argument("--families", nargs="+", default=["ORN", "SS", "CF", "EF"])
    a = ap.parse_args()
    shutil.copy(a.base, a.out)
    layout = ET.parse(Path(a.out).parent / "xlights_rgbeffects.xml").getroot()
    models = {m.get("name"): {s.get("name") for s in m.findall("subModel")} for m in layout.find("models")}
    mid = "SS Spinner M" if "SS Spinner M" in models else "Showstopper Spinner"
    w = Writer(a.out)
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))
    pal = next((p for s, p in reversed(marks) if s <= a.at * 1000 + 30), marks[0][1])
    bars = timing(w.r, "Bars")
    # clear every model row (timing tracks stay)
    for el in list(w.eff):
        if el.get("type") != "timing":
            w.eff.remove(el)
    props = {"ORN": [("Ornament Left", False), ("Ornament Right", True)],
             "SS": [("SS Spinner L", False), (mid, False), ("SS Spinner R", True)],
             "CF": [(CFL, False), (CFR, True)], "EF": [(EF, False)],
             "NSR": [("Spiral X NSR (Tree) 1", False), ("Spiral X NSR (Tree) 2", False)]}
    els = {n: w.reset(n) for fam in props for n, _ in props[fam]}
    # label track
    tt = ET.SubElement(w.eff, "Element", type="timing", name="Designed Moves")
    lay = ET.SubElement(tt, "EffectLayer")
    if not any(d.get("name") == "Designed Moves" for d in w.disp):
        ET.SubElement(w.disp, "Element", type="timing", name="Designed Moves", visible="1", active="1", collapsed="0")
    bi, placed = 1, []
    for fam in a.families:
        for name, (beats, fxs) in MOVES[fam].items():
            if bi + 3 >= len(bars):
                break
            t_start, t_end = bars[bi], bars[bi + 2]
            ET.SubElement(lay, "Effect", label=f"{fam} {name}", startTime=str(t_start), endTime=str(t_end))
            for rep in range(2):
                b0, b1 = bars[bi + rep], bars[bi + rep + 1]
                beat = (b1 - b0) / 4
                for model, right in props[fam]:
                    for f in fxs:
                        sub = (ARM_MIRROR.get(f.sub, MIRROR.get(f.sub, f.sub))) if right else f.sub
                        if sub not in models[model]:
                            continue
                        st = mirror_settings(f.settings) if right else f.settings
                        t0, t1 = b0 + int(f.b0 * 4 / beats * beat), b0 + int(f.b1 * 4 / beats * beat)
                        w.add(els[model], sub, f.eff, t0, t1, with_fade(st, f.kind, t1 - t0), pal)
            placed.append((fam, name, t_start / 1000))
            bi += 3
    w.save()
    print(f"{w.count} effects, {len(placed)} moves -> {a.out}")
    for fam, name, t in placed:
        print(f"  {t:6.1f}s  {fam} {name}")


if __name__ == "__main__":
    main()
