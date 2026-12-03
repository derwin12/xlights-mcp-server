"""Show a gnome's eyes while it sings (user 2026-12-03: "when he is singing you can change the state so the eyes show").

    python scripts/add_gnome_eyes.py SEQ.xsq [--model "Nellis Gnome"] [--state eyes] [--track Lyrics] [--gap 4]

The user's own set-up (A Bar Song Tipsy, Back In Black, ...): a State effect with the model's eyes state definition
(Color Graduate, State <ALL>) on a NEW top layer of the gnome's row, over each sung stretch; the Faces effect stays
below it. Sung stretches = the phrases of --track merged when less than --gap seconds apart. Re-running replaces
the layer. Re-run add_end_fade.py after (its fade must stay the top layer).
"""
import argparse
import xml.etree.ElementTree as ET

from add_spinners_flakes import Writer

# the palette the user's Nellis Gnome State effects use (A Bar Song Tipsy)
PALETTE = ("C_BUTTON_Palette1=#FFFFFF,C_BUTTON_Palette2=#FF0000,C_BUTTON_Palette3=#953D2D,C_BUTTON_Palette4=#C17C57,"
           "C_BUTTON_Palette5=#248080,C_BUTTON_Palette6=#24626F,C_BUTTON_Palette7=#1352E6,C_BUTTON_Palette8=#FFFFFF,"
           "C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=1,C_CHECKBOX_Palette3=1,C_CHECKBOX_Palette4=1,"
           "C_CHECKBOX_Palette5=1,C_CHECKBOX_Palette6=1,C_CHECKBOX_Palette7=1,C_CHECKBOX_Palette8=0")
MARK = "X_Effect_Description=Gnome eyes while singing"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--model", default="Nellis Gnome")
    ap.add_argument("--state", default="eyes", help="the model's state definition holding the eyes")
    ap.add_argument("--track", default="Lyrics")
    ap.add_argument("--gap", type=float, default=4.0)
    a = ap.parse_args()
    w = Writer(a.xsq)
    tr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == a.track)
    phrases = sorted((int(e.get("startTime")), int(e.get("endTime"))) for e in tr.find("EffectLayer"))
    spans = []
    for s0, s1 in phrases:
        if spans and s0 - spans[-1][1] < a.gap * 1000:
            spans[-1][1] = max(spans[-1][1], s1)
        else:
            spans.append([s0, s1])
    el = next(e for e in w.eff if e.get("type") == "model" and e.get("name") == a.model)
    db = w.db
    for lay in list(el.findall("EffectLayer")):          # an earlier run's layer
        if len(lay) and all(MARK in (db[int(x.get("ref"))].text or "") for x in lay):
            el.remove(lay)
    pals = w.r.find("ColorPalettes")
    pal = next((str(i) for i, p in enumerate(pals) if (p.text or "") == PALETTE), None)
    if pal is None:
        ET.SubElement(pals, "ColorPalette").text = PALETTE
        pal = str(len(pals) - 1)
    lay = ET.Element("EffectLayer")
    ref = w.ref(f"E_CHOICE_State_Color=Graduate,E_CHOICE_State_State=<ALL>,E_CHOICE_State_StateDefinition={a.state},"
                f"T_TEXTCTRL_Fadein=0.20,T_TEXTCTRL_Fadeout=0.30,{MARK}")
    for s0, s1 in spans:
        ET.SubElement(lay, "Effect", {"ref": ref, "name": "State", "startTime": str(max(0, s0 - 100)),
                                      "endTime": str(s1 + 200), "palette": pal})
    el.insert(0, lay)
    w.save()
    print(f"{a.model}: eyes state '{a.state}' on a new top layer over {len(spans)} sung stretches "
          f"({sum(s1 - s0 for s0, s1 in spans) / 1000:.0f} s)")


if __name__ == "__main__":
    main()
