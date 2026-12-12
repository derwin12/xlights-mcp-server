"""A "blown fuse" finale on the whole-house group: the house fills with light from the ground up, one step per hit,
then the last hit flashes the whole house white and the lights flicker out.

    python scripts/add_house_finale.py SEQ.xsq --hits "64.32,64.48,...,66.97" --final 67.34 [--colors "#B08820,#FFFFFF"]
        [--flicker "67.46-67.50,67.54-67.58"]

User 2026-12-12 (There I Ruined It 'Deck the Halls (War Pigs)'): "when the whole song crashes/ends .. what can we do with
the lights there?" - the band hammers out the ending (a hit every ~0.16 s) and stops dead.
  build    one Fill (direction Up, whole-house buffer) per hit, its level stepping from ~1/n to 100 %, palette
           --colors, layer blend Max (adds to every prop rendered before the group, never blanks them)
  final    a white On over the whole house for --flash s (Max)
  flicker  black On effects, layer blend Min (they blank everything below, as add_end_fade's cut does)
All on a new top layer of the "(last group)" row, tagged so a re-run replaces them. Run it AFTER add_end_fade (which
drops black Min Ons on that row) and give add_end_fade a short --secs so the cut lands after the flicker.
Backs the file up once as .prefinale.
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import palette_text  # noqa: E402

TAG = "X_Effect_Description=house finale"
FILL = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=0,"
        "E_CHECKBOX_Fill_Wrap=0,E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
        "E_SLIDER_Fill_Skip_Size=0,E_SLIDER_Fill_Position={pos},T_CHOICE_LayerMethod=Max," + TAG)
FLASH = ("B_CHOICE_BufferStyle=Default,E_TEXTCTRL_Eff_On_Start=100,E_TEXTCTRL_Eff_On_End=100,"
         "T_CHOICE_LayerMethod=Max,T_TEXTCTRL_Fadeout=0.05," + TAG)
BLACK = ("B_CHOICE_BufferStyle=Default,E_TEXTCTRL_Eff_On_End=0,T_CHOICE_LayerMethod=Min,"
         "T_SLIDER_EffectLayerMix=0," + TAG)


def ms(t):
    return max(0, int(round(t * 1000 / 25)) * 25)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--hits", required=True, help="comma-separated seconds of the build-up hits")
    ap.add_argument("--final", type=float, required=True, help="the last hit (the white flash)")
    ap.add_argument("--flash", type=float, default=0.12, help="white flash length (s)")
    ap.add_argument("--colors", default="#B08820,#FFFFFF")
    ap.add_argument("--flicker", default="", help="black spans after the flash, e.g. 67.46-67.50,67.54-67.58")
    ap.add_argument("--group", default=None)
    a = ap.parse_args()

    backup = a.xsq.with_suffix(".xsq.prefinale")
    if not backup.exists():
        shutil.copy2(a.xsq, backup)
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    edb, pals, eff = root.find("EffectDB"), root.find("ColorPalettes"), root.find("ElementEffects")
    row = next(el for el in eff.findall("Element") if el.get("type") == "model" and (
        el.get("name") == a.group if a.group else "(last group)" in el.get("name", "")))

    texts = [e.text for e in edb]

    def ref_of(text):
        if text in texts:
            return texts.index(text)
        texts.append(text)
        ET.SubElement(edb, "Effect").text = text
        return len(texts) - 1

    ptexts = [p.text for p in pals]

    def pal_of(*cols):
        t = palette_text(*cols)
        if t in ptexts:
            return ptexts.index(t)
        ptexts.append(t)
        ET.SubElement(pals, "ColorPalette").text = t
        return len(ptexts) - 1

    tagged = {i for i, t in enumerate(texts) if t and TAG in t}
    for lay in row.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            if int(e.get("ref", -1)) in tagged:
                lay.remove(e)
        if not len(lay):
            row.remove(lay)
    lay = ET.Element("EffectLayer")
    row.insert(0, lay)

    def add(name, t0, t1, ref, pal):
        s, e = ms(t0), ms(t1)
        if e > s:
            ET.SubElement(lay, "Effect", {"ref": str(ref), "name": name, "startTime": str(s), "endTime": str(e),
                                          "palette": str(pal)})

    hits = sorted(float(x) for x in a.hits.split(","))
    n = len(hits)
    pal = pal_of(*a.colors.split(","))
    for k, (t0, t1) in enumerate(zip(hits, hits[1:] + [a.final])):
        add("Fill", t0, t1, ref_of(FILL.format(pos=round(100 * (k + 1) / n))), pal)
    add("On", a.final, a.final + a.flash, ref_of(FLASH), pal_of("#FFFFFF"))
    spans = [tuple(float(v) for v in sp.split("-")) for sp in a.flicker.split(",") if sp]
    for t0, t1 in spans:
        add("On", t0, t1, ref_of(BLACK), pal_of("#000000"))
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{row.get('name')}: finale - {n} fill steps {hits[0]:.2f}-{a.final:.2f}, white flash {a.final:.2f}, "
          f"{len(spans)} flicker blackouts")


if __name__ == "__main__":
    main()
