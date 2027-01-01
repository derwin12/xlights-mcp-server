"""Put a shader on a model for a span, coloured by an On effect on the layer above it (layer blend "2 is Unmask": the
shader's shape shows in the On's colour) - the user's own way to colour a shader (410 of their Black Cherry Cosmos
effects have it).

    python scripts/add_masked_shader.py SEQ.xsq --models "AA Mega Super Tree" "AA Mega Tree" --span 27.36-30.66
        --shader "E:/2023/ShowFolder3D/Shaders/Black Cherry Cosmos.fs" --color "#B020E8"
        [--settings "B_CHOICE_BufferTransform=Rotate 180,E_SLIDER_Shader_Speed=400,E_TEXTCTRL_Shader_Zoom=34"]

User 2026-12-12 (There I Ruined It 'Deck the Halls (War Pigs)'): "at 28s can we use black cherry cosmos shader with
perhaps a mask for color". Every effect that fills exactly the span on the model is removed (the
replace_shaders slot there), then the On (mask colour) goes on the topmost layer it freed and the shader on the next
one down. Default shader settings are the user's on AA Mega Super Tree in their Bon Jovi 'Livin on a Prayer'.
--trim (user, same song: "at 23s as well"): a slot that started earlier and ends with the span is cut at the span's
start instead of left under the shader. Backs the file up once as .premask.
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import palette_text  # noqa: E402

DEFAULT = ("B_CHOICE_BufferTransform=Rotate 180,E_SLIDER_SHADERXYZZY_mouseX=0,E_SLIDER_SHADERXYZZY_mouseY=0,"
           "E_SLIDER_Shader_Speed=400,E_TEXTCTRL_Shader_LeadIn=0,E_TEXTCTRL_Shader_Offset_X=0,"
           "E_TEXTCTRL_Shader_Offset_Y=0,E_TEXTCTRL_Shader_Zoom=34")
ON = ("E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,E_TEXTCTRL_On_Cycles=1.0,"
      "T_CHOICE_LayerMethod=2 is Unmask,T_TEXTCTRL_Fadein={fi},T_TEXTCTRL_Fadeout={fo}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--span", required=True, help="A-B seconds")
    ap.add_argument("--shader", required=True, help="path of the .fs file")
    ap.add_argument("--color", required=True, help="mask colour; several, comma-separated = a gradient from the bottom to the top of the prop")
    ap.add_argument("--settings", default=DEFAULT)
    ap.add_argument("--trim", action="store_true",
                    help="also cut a longer slot that ends with the span: it plays up to the span's start")
    ap.add_argument("--fade", type=float, default=0.4, help="fade in / out (s)")
    a = ap.parse_args()

    t0, t1 = (int(round(float(x) * 1000)) for x in a.span.split("-"))   # exact ms: slots need not sit on the 25 ms grid
    if not a.xsq.with_suffix(".xsq.premask").exists():
        shutil.copy2(a.xsq, a.xsq.with_suffix(".xsq.premask"))
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    edb, pals = root.find("EffectDB"), root.find("ColorPalettes")
    texts, ptexts = [e.text for e in edb], [p.text for p in pals]

    def ref_of(t):
        if t in texts:
            return texts.index(t)
        texts.append(t)
        ET.SubElement(edb, "Effect").text = t
        return len(texts) - 1

    def pal_of(cols):
        t = palette_text(*cols)
        if t in ptexts:
            return ptexts.index(t)
        ptexts.append(t)
        ET.SubElement(pals, "ColorPalette").text = t
        return len(ptexts) - 1

    shader = (f"E_0FILEPICKERCTRL_IFS={Path(a.shader).as_posix()},{a.settings},"
              f"T_TEXTCTRL_Fadein={a.fade},T_TEXTCTRL_Fadeout={a.fade}")
    r_sh, r_on = ref_of(shader), ref_of(ON.format(fi=a.fade, fo=a.fade))
    cols = a.color.split(",")
    p_on, p_sh = pal_of(cols[:1]), pal_of(["#FFFFFF"])
    if len(cols) > 1:                                    # a spatial colour curve on the On (Timecurve 4 = up)
        stops = ";".join(f"x={k / (len(cols) - 1):.3f}^c={c.lower()}" for k, c in enumerate(cols))
        grad = ("C_BUTTON_Palette1=Active=TRUE|Id=ID_BUTTON_Palette1|Values=" + stops + "|Timecurve=4|,"
                "C_CHECKBOX_Palette1=1")
        if grad not in ptexts:
            ptexts.append(grad)
            ET.SubElement(pals, "ColorPalette").text = grad
        p_on = ptexts.index(grad)
    for el in root.find("ElementEffects"):
        if el.get("name") not in a.models:
            continue
        lays = el.findall("EffectLayer")
        freed = []
        for li, lay in enumerate(lays):
            for e in lay.findall("Effect"):
                s, t = int(e.get("startTime")), int(e.get("endTime"))
                if e.get("name") == "Pictures" or abs(t - t1) > 25:
                    continue
                if abs(s - t0) <= 25:
                    lay.remove(e)
                    freed.append(li)
                elif s < t0 and a.trim:                  # a longer slot ending with the span: keep its start
                    e.set("endTime", str(t0))
                    freed.append(li)
        free = sorted(set(li for li in range(len(lays)) if not any(
            int(e.get("startTime")) < t1 and int(e.get("endTime")) > t0 for e in lays[li].findall("Effect"))))
        top = [li for li in free if li >= min(freed)] if freed else free[-2:]
        top = next(((x, y) for x, y in zip(top, top[1:]) if y == x + 1), None)
        if top is None:
            lays += [ET.SubElement(el, "EffectLayer"), ET.SubElement(el, "EffectLayer")]
            top = (len(lays) - 2, len(lays) - 1)
        for li, ref, pal, name in ((top[0], r_on, p_on, "On"), (top[1], r_sh, p_sh, "Shader")):
            lay = lays[li]
            ef = ET.Element("Effect", {"ref": str(ref), "name": name, "startTime": str(t0), "endTime": str(t1),
                                       "palette": str(pal)})
            after = [i for i, e in enumerate(lay.findall("Effect")) if int(e.get("startTime")) < t0]
            lay.insert(len(after), ef)
        print(f"{el.get('name')}: removed {len(freed)}, On (2 is Unmask, {'/'.join(cols)}) L{top[0]} + "
              f"{Path(a.shader).stem} L{top[1]} {t0 / 1000:.2f}-{t1 / 1000:.2f}")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
