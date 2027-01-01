"""A spectrum VU meter growing in from the side, in coloured bands (user 2026-12-11, Boney M 'Rivers of Babylon':
"can we do something similar on the matrix col l and r? vu meter coming from the side rather than the bottom" and
"adding more colors to our vu meter" - after a remix video with rainbow side meters).

    python scripts/add_side_vu.py SEQ.xsq --model "Matrix - ColL" --side left --bands 10 \
        --colors "#10E8A0,#F85068,#D8E818,#20A0FF,#D85020,#C040FF,#489818" --parts "0-20.4;20.4-53.4;..."

xLights' Spectrogram colours a bar along its length, not per bar, so the bands come from two layers:
  upper  VU Meter Spectrogram (the user's own settings) in white, buffer rotated so the bars grow from the --side edge,
         layer method "1 is Unmask" (the stripes show only where the meter is lit; "1 reveals 2" is just Normal)
  lower  Bars (horizontal stripes, the --colors in turn) drifting slowly up, only under the meter's spans (with no
         meter effect above, the stripes would show solid) - each band of the meter shows the stripe behind it. A new stripe order per --parts span, so the colours move on through the song.
The row's non-Pictures layers (background washes) are replaced; its Pictures layers (story words / pictures) stay on
top and the meter pauses while one is up (--gap 0.1 s each side). Backup .presidevu. check_xsq_refs.py after.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer
from add_star_parts import palette

VU = ("B_CHOICE_BufferStyle=Default,B_CHOICE_BufferTransform={rot},E_CHECKBOX_VUMeter_LogarithmicX=1,"
      "E_CHECKBOX_VUMeter_SlowDownFalls=1,E_CHOICE_VUMeter_Type=Spectrogram,E_SLIDER_VUMeter_Bars={bars},"
      "E_SLIDER_VUMeter_EndNote=84,E_SLIDER_VUMeter_StartNote=36,E_SLIDER_VUMeter_XOffset=0,"
      "T_CHOICE_LayerMethod=1 is Unmask,T_TEXTCTRL_Fadein=0.20,T_TEXTCTRL_Fadeout=0.20")
STRIPES = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,"
           "E_CHOICE_Bars_Direction=up,E_SLIDER_Bars_BarCount={n},E_TEXTCTRL_Bars_Cycles={cyc}")
ROT = {"left": "Rotate CW 90", "right": "Rotate CC 90"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", required=True)
    ap.add_argument("--side", choices=["left", "right"], required=True)
    ap.add_argument("--bands", type=int, required=True, help="meter bands = rows / 2")
    ap.add_argument("--colors", required=True)
    ap.add_argument("--parts", required=True, help="spans in seconds 'a-b;c-d' - one stripe order each")
    ap.add_argument("--repeat", type=int, default=1, help="times the colour list repeats down the column")
    ap.add_argument("--gap", type=float, default=0.1)
    ap.add_argument("--rot", default="", help="override the buffer rotation")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".presidevu"))
    w = Writer(a.xsq)
    el = next(e for e in w.eff if e.get("type") == "model" and e.get("name") == a.model)
    end = int(float(w.r.findtext("head/sequenceDuration")) * 1000) - 650
    layers = el.findall("EffectLayer")
    keep = [L for L in layers if L.findall("Effect") and all(e.get("name") == "Pictures" for e in L.findall("Effect"))]
    for L in layers:
        el.remove(L)
    for L in keep:
        el.append(L)
    vu_lay = ET.SubElement(el, "EffectLayer")
    st_lay = ET.SubElement(el, "EffectLayer")
    busy = sorted((int(e.get("startTime")) - int(a.gap * 1000), int(e.get("endTime")) + int(a.gap * 1000))
                  for L in keep for e in L.findall("Effect"))
    merged = []
    for s0, s1 in busy:
        if merged and s0 <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], s1)
        else:
            merged.append([s0, s1])
    cols = a.colors.split(",")
    vu = VU.format(rot=a.rot or ROT[a.side], bars=a.bands)
    vu_pal = palette(w, "#FFFFFF")
    n = 0
    for k, p in enumerate(x for x in a.parts.split(";") if x):
        x, y = (int(float(v) * 1000) for v in p.split("-"))
        y = min(y, end)
        if y - x < 500:
            continue
        order = cols[k % len(cols):] + cols[:k % len(cols)]
        cyc = max(0.5, round((y - x) / 1000 / 12, 1))      # one stripe drifts past about every 12 s
        st_ref, st_pal = w.ref(STRIPES.format(n=a.repeat, cyc=cyc)), palette(w, *order[:8])
        t = x
        for b0, b1 in merged + [[y, y]]:
            if b1 <= t:
                continue
            if b0 > t and min(b0, y) - t >= 300:
                ET.SubElement(vu_lay, "Effect", {"ref": w.ref(vu), "name": "VU Meter", "startTime": str(t),
                                                 "endTime": str(min(b0, y)), "palette": vu_pal})
                ET.SubElement(st_lay, "Effect", {"ref": st_ref, "name": "Bars", "startTime": str(t),
                                                 "endTime": str(min(b0, y)), "palette": st_pal})
                n += 1
            t = max(t, b1)
            if t >= y:
                break
    w.save()
    print(f"{a.model}: side VU from the {a.side} ({a.bands} bands) - {n} meter spans over the stripes; "
          f"{len(keep)} picture layers kept on top")


if __name__ == "__main__":
    main()
