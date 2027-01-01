"""Rest chosen props in the quiet parts of a song: nearly dark, with only a gentle slow twinkle (user 2026-12-29: "some props
strategically dark", then "instead of total darkness on the props use a gentle slow twinkle effect").

    python scripts/rest_props.py SEQ.xsq --rest "0-15.6=Group - PixStakes,Pole *,SS Spinner *" --rest "15.6-30.7=..."

Names may use * ; a leading ! keeps a row fully dark (floods: a twinkle would blink a whole wall). --twinkle sets the colours,
--level the brightness. Effects inside the span are removed from every layer and submodel layer of the row; effects that cross an
edge are cut there (a leftover under 0.3 s goes too). Bring props back at the start of a song part, so their return is
heard as well as seen. Run it after the prop passes, before add_end_fade.py. Backs up as .prerest (first run only).
"""
import argparse
import copy
import fnmatch
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def cut(layer, a, b):
    n = 0
    for e in list(layer.findall("Effect")):
        s, t = int(e.get("startTime")), int(e.get("endTime"))
        if t <= a or s >= b:
            continue
        n += 1
        at = list(layer).index(e)
        layer.remove(e)
        for p, q in ((b, t), (s, a)):
            if q - p >= 300:
                k = copy.deepcopy(e)
                k.set("startTime", str(p))
                k.set("endTime", str(q))
                layer.insert(at, k)
    return n


TWINKLE = ("B_CHOICE_BufferStyle={buf},E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,"
           "E_CHOICE_Twinkle_Style=New Render Method,E_SLIDER_Twinkle_Count=14,E_SLIDER_Twinkle_Steps=120,"
           "T_TEXTCTRL_Fadein=1.00,T_TEXTCTRL_Fadeout=0.60")

# a few white strobes over the twinkle: the user's own opening in Cotton Eye Joe and Bluey Crazy Christmas Lights
STROBE = ("B_CHOICE_BufferStyle={buf},E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes={n},E_SLIDER_Strobe_Duration=10,"
          "E_SLIDER_Strobe_Type=1,T_TEXTCTRL_Fadein=1.00,T_TEXTCTRL_Fadeout=0.60")


def merged(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(b, out[-1][1])
        else:
            out.append([a, b])
    return out


def add_twinkles(root, xsq, rests, cols, level, strobes):
    """One slow twinkle per rest, on the first layer that is free, with a new top layer of strobes; a group is skipped when its own models rest too."""
    groups = {g.get("name"): set(g.get("models", "").split(",")) for g in ET.parse(xsq.parent / "xlights_rgbeffects.xml").getroot().iter("modelGroup")}
    names = {r.get("name") for r in rests}
    db, pals = root.find("EffectDB"), root.find("ColorPalettes")
    pal = ",".join(f"C_BUTTON_Palette{i}={c},C_CHECKBOX_Palette{i}=1" for i, c in enumerate(cols, 1)) + f",C_SLIDER_Brightness={level}"
    ET.SubElement(pals, "ColorPalette").text = pal
    pid, refs, n = str(len(pals) - 1), {}, 0
    ET.SubElement(pals, "ColorPalette").text = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1"
    white = str(len(pals) - 1)
    for row, spans in rests.items():
        name = row.get("name")
        if groups.get(name, set()) & names:
            continue
        buf = "Per Model Default" if name in groups else "Default"
        if buf not in refs:
            ET.SubElement(db, "Effect").text = TWINKLE.format(buf=buf)
            ET.SubElement(db, "Effect").text = STROBE.format(buf=buf, n=max(1, strobes // 2) if name in groups else strobes)
            refs[buf] = str(len(db) - 2)
        for a, b in merged(spans):
            layers = row.findall("EffectLayer")
            lay = next((x for x in layers if not any(int(e.get("startTime")) < b and int(e.get("endTime")) > a for e in x)), None)
            if lay is None:
                lay = ET.Element("EffectLayer")
                row.insert(len(layers), lay)
            at = sum(int(e.get("startTime")) < a for e in lay)
            lay.insert(at, ET.Element("Effect", {"ref": refs[buf], "name": "Twinkle", "startTime": str(a), "endTime": str(b), "palette": pid}))
            n += 1
        if strobes:
            top = ET.Element("EffectLayer")
            for a, b in merged(spans):
                ET.SubElement(top, "Effect", {"ref": str(int(refs[buf]) + 1), "name": "Strobe", "startTime": str(a), "endTime": str(b), "palette": white})
            row.insert(0, top)
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--rest", action="append", required=True, metavar="A-B=ROW,ROW*")
    ap.add_argument("--twinkle", default="#BFE4FF,#5ABEFF", help="colours of the resting twinkle; none = fully dark")
    ap.add_argument("--level", type=int, default=90, help="its brightness in %%")
    ap.add_argument("--strobes", type=int, default=2,
                    help="white strobes per prop over the twinkle, half that on groups of small props; 0 = none (user: 3 was twice too many)")
    a = ap.parse_args()
    rests = {}
    tree = ET.parse(a.xsq)
    rows = [e for e in tree.getroot().find("ElementEffects") if e.get("type") != "timing"]
    for spec in a.rest:
        span, names = spec.split("=", 1)
        t0, t1 = (round(float(v) * 40) * 25 for v in span.split("-"))
        n, hit = 0, 0
        for pat in (x.strip() for x in names.split(",")):
            dark, pat = pat.startswith("!"), pat.lstrip("!")
            found = [r for r in rows if fnmatch.fnmatchcase(r.get("name"), pat)]
            if not found:
                raise SystemExit(f"no row matches {pat!r}")
            hit += len(found)
            for r in found if not dark else ():
                rests.setdefault(r, []).append((t0, t1))
            n += sum(cut(p, t0, t1) for r in found for p in r.iter() if p.find("Effect") is not None)
        print(f"{t0 / 1000:.2f}-{t1 / 1000:.2f}: {hit} rows rest, {n} effects cut")
    if a.twinkle != "none":
        print("slow twinkles:", add_twinkles(tree.getroot(), a.xsq, rests, a.twinkle.split(","), a.level, a.strobes))
    bak = a.xsq.with_suffix(".xsq.prerest")
    if not bak.exists():
        shutil.copy2(a.xsq, bak)
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
