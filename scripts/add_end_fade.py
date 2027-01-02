"""Fade the whole house out at the end of a sequence, the way the user does it by hand (Patient Zero COMPLETE, 2026-11-30).

    python scripts/add_end_fade.py SEQ.xsq [--group "99 Whole House w Matrix (last group)"] [--secs 0.65]
        [--also "Bulb Red" "Nelly Gnome" ...] [--fade-in 10.5] [--ramp | --smooth]

Puts one On effect on GROUP (on its top layer; other layers on that row are kept) over the last SECS of the sequence: colour black (#000000), layer blend "Min", On end level 0
and a 0.2 s fade out - so every prop dims to black over the last moments. GROUP becomes the LAST model row in the
master view (DisplayElements and ElementEffects; only the timing tracks follow it), which the blend needs: it has to
render after everything else. Backs the file up as .preendfade. Run check_xsq_refs.py afterwards.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET

SETTINGS = ("E_TEXTCTRL_Eff_On_End=0,T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0,T_CHOICE_LayerMethod=Min,"
            "T_SLIDER_EffectLayerMix=0,T_TEXTCTRL_Fadeout=0.20")
PALETTE = ("C_BUTTON_Palette1=#ff00ff,C_BUTTON_Palette2=#00ffff,C_BUTTON_Palette3=#000000,C_BUTTON_Palette4=#ffff00,"
           "C_BUTTON_Palette5=#0000ff,C_BUTTON_Palette6=#00ff00,C_BUTTON_Palette7=#ff0000,C_BUTTON_Palette8=#ffffff,"
           "C_CHECKBOXBRIGHTNESSLEVEL=0,C_CHECKBOX_Chroma=0,C_CHECKBOX_MusicSparkles=0,C_CHECKBOX_Palette1=0,"
           "C_CHECKBOX_Palette2=0,C_CHECKBOX_Palette3=1,C_CHECKBOX_Palette4=0,C_CHECKBOX_Palette5=0,"
           "C_CHECKBOX_Palette6=0,C_CHECKBOX_Palette7=0,C_CHECKBOX_Palette8=0,C_SLIDER_SparkleFrequency=0")


# --fade-in (user 2026-12-02, Mariah Carey: "the fade in a bit longer to lead into the initial singing"): the house
# comes up from black over the intro - a WHITE On whose level ramps 0 -> 100, layer blend Min, so every prop below is
# capped by the ramp (black at the start, untouched at the end).
FADE_IN_SETTINGS = ("E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=0,T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0,"
                    "T_CHOICE_LayerMethod=Min,T_SLIDER_EffectLayerMix=0")
WHITE = ("C_BUTTON_Palette1=#FFFFFF,C_BUTTON_Palette2=#FFFFFF,C_BUTTON_Palette3=#FFFFFF,C_BUTTON_Palette4=#FFFFFF,"
         "C_BUTTON_Palette5=#FFFFFF,C_BUTTON_Palette6=#FFFFFF,C_BUTTON_Palette7=#FFFFFF,C_BUTTON_Palette8=#FFFFFF,"
         "C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=0,C_CHECKBOX_Palette3=0,C_CHECKBOX_Palette4=0,C_CHECKBOX_Palette5=0,"
         "C_CHECKBOX_Palette6=0,C_CHECKBOX_Palette7=0,C_CHECKBOX_Palette8=0,C_SLIDER_SparkleFrequency=0")


# --ramp (user 2026-12-03, Mr. Brightside: a 10 s fade with the music): the black On cuts to black at its start - fine for
# 0.65 s, a hard cut for a long fade. A WHITE On whose level ramps 100 -> 0 (Min blend) dims everything gradually.
FADE_OUT_SETTINGS = ("E_TEXTCTRL_Eff_On_End=0,E_TEXTCTRL_Eff_On_Start=100,T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0,"
                     "T_CHOICE_LayerMethod=Min,T_SLIDER_EffectLayerMix=0")


# --smooth (user 2026-12-30, New Year's Day: "stretch out the final fade"): the Min ramp caps red, green and blue one by one, so an
# orange sunrise turns grey halfway. The Brightness blend multiplies the picture instead: every colour keeps its hue as it dims.
SMOOTH_SETTINGS = FADE_OUT_SETTINGS.replace("T_CHOICE_LayerMethod=Min", "T_CHOICE_LayerMethod=Brightness")


def move_last_model(parent, el):
    """Move `el` right after the last non-timing child of `parent`."""
    parent.remove(el)
    kids = list(parent)
    idx = max((i for i, k in enumerate(kids) if k.get("type") != "timing"), default=-1) + 1
    parent.insert(idx, el)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--group", default="99 Whole House w Matrix (last group)")
    ap.add_argument("--secs", type=float, default=0.65)
    ap.add_argument("--also", nargs="*", default=[],
                    help="props outside GROUP that must fade too (singing bulbs, gnomes): the same black Min On on the "
                         "top layer of each one's own row")
    ap.add_argument("--fade-in", type=float, default=0.0,
                    help="seconds from the start over which the whole house comes up from black (e.g. up to the "
                         "first sung word); re-running replaces it")
    ap.add_argument("--ramp", action="store_true",
                    help="a gradual fade (white On ramping 100 -> 0) instead of the black cut - for a long --secs")
    ap.add_argument("--smooth", action="store_true", help="a gradual fade that keeps the colours (Brightness blend); best for a long --secs")
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".preendfade")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff, disp = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects"), r.find("DisplayElements")
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    start = end - int(round(a.secs * 1000))
    start -= start % 25

    def add(table, tag, text):
        ET.SubElement(table, tag).text = text
        return str(len(table) - 1)

    # keep the group's other layers (e.g. display-wide shockwaves); drop only an earlier end fade (black Min On)
    el = next((x for x in eff if x.get("name") == a.group), None)
    if el is None:
        el = ET.SubElement(eff, "Element", type="model", name=a.group)
    ref, pal = (add(db, "Effect", SMOOTH_SETTINGS), add(pals, "ColorPalette", WHITE)) if a.smooth else (add(db, "Effect", FADE_OUT_SETTINGS), add(pals, "ColorPalette", WHITE)) if a.ramp else         (add(db, "Effect", SETTINGS), add(pals, "ColorPalette", PALETTE))
    fin = int(round(a.fade_in * 1000)) // 25 * 25
    if fin:
        fref, fpal = add(db, "Effect", FADE_IN_SETTINGS), add(pals, "ColorPalette", WHITE)

    def fade_row(row):
        for layer in list(row.findall("EffectLayer")):
            for e in list(layer):
                rf = e.get("ref")
                if e.get("name") == "On" and rf is not None and ("T_CHOICE_LayerMethod=Min" in (db[int(rf)].text or "") or db[int(rf)].text == SMOOTH_SETTINGS):
                    layer.remove(e)
            if len(layer) == 0:
                row.remove(layer)
        top = ET.Element("EffectLayer")   # layer 0 = top: the Min blend dims every layer below it too
        row.insert(0, top)
        if fin:
            ET.SubElement(top, "Effect", {"ref": fref, "name": "On", "startTime": "0", "endTime": str(fin),
                                          "palette": fpal})
        ET.SubElement(top, "Effect", {"ref": ref, "name": "On", "startTime": str(start), "endTime": str(end),
                                      "palette": pal})

    fade_row(el)
    also = []
    for name in a.also:
        row = next((x for x in eff if x.get("type") == "model" and x.get("name") == name), None)
        if row is None:
            print(f"  --also {name!r}: no such row, skipped")
            continue
        fade_row(row)
        also.append(name)
    move_last_model(eff, el)
    d = next((x for x in disp if x.get("name") == a.group), None)
    if d is None:
        d = ET.SubElement(disp, "Element", collapsed="false", type="model", name=a.group, visible="true")
    d.set("visible", "true")
    move_last_model(disp, d)
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(f"{a.group}: {'smooth Brightness-blend' if a.smooth else 'white ramp Min-blend' if a.ramp else 'black Min-blend'} On {start / 1000:.3f}-{end / 1000:.3f} s, last model row"
          + (f"; fade-in from black 0-{fin / 1000:.2f} s" if fin else "")
          + (f"; also on {', '.join(also)}" if also else ""))


if __name__ == "__main__":
    main()
