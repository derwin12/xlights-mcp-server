"""Singing faces on matrices and colours for node-range faces (ChromaBulbs).

    python scripts/set_faces.py SEQ.xsq --face "Matrix - 1L=GhibliTaylor:Auto:Lyrics" \
        --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF0000,#FFC020" --palette "Bulb Green=#FFC020,#FFFFFF,#00FF20,#C0C0C0"

--face MODEL=FACEDEF[:EYES[:TRACK[:STATE]]] puts one full-length Faces effect on MODEL (settings copied from an existing Faces
effect in the file). EYES is Auto (blinks; needs eyes-closed images) or Open (photo faces without closed images flash red
when they blink). TRACK defaults to "Lyrics". STATE turns on "Use State as outline" with that state definition - the
Nelly Gnome (female singer): "Nelly Gnome=Nelly Gnome:Auto:Lyrics:Static", with an empty palette (--palette "Nelly Gnome=")
so the face/state's own colours show (as in the user's Choosin Texas sequence).
--track MODEL=TRACK repoints MODEL's existing Faces effects at another lyric track (keeps every other setting).
--palette MODEL=c1,c2,c3,c4 sets the palette of MODEL's Faces effects. For node-range faces xLights takes the checked
slots in order: mouth, eyes, outline (FaceOutline), socket/outline 2 (FaceOutline2) - FacesEffect.cpp.
Backs the file up as .prefaces.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET


def pal(cols):
    cols = [x for x in cols if x]      # "--palette MODEL=" -> nothing checked (the face/state's own colours)
    b = ",".join(f"C_BUTTON_Palette{i + 1}={(list(cols) + ['#FFFFFF'] * 8)[i]}" for i in range(8))
    c = ",".join(f"C_CHECKBOX_Palette{i + 1}={1 if i < len(cols) else 0}" for i in range(8))
    return f"{b},{c},C_SLIDER_Brightness=100,C_SLIDER_Contrast=0,C_SLIDER_SparkleFrequency=0"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--face", action="append", default=[])
    ap.add_argument("--palette", action="append", default=[])
    ap.add_argument("--track", action="append", default=[],
                    help="MODEL=TRACK: point MODEL's existing Faces effects at another lyric track, nothing else "
                         "changed (the bulbs: lead vs backing singers, split_lead_backing.py)")
    ap.add_argument("--spans", action="append", default=[],
                    help='MODEL=a-b;c-d (seconds): the face only in those spans, 0.25 s fades - a face that hops '
                         'between matrices (Pretty Baby: 1L <-> 2R per song part); the story fills the gaps (--overlay)')
    a = ap.parse_args()
    spans = {m: [tuple(float(v) for v in p.split("-")) for p in s.split(";") if p]
             for m, s in (x.split("=", 1) for x in a.spans)}
    shutil.copyfile(a.xsq, a.xsq + ".prefaces")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff, disp = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects"), r.find("DisplayElements")
    dur = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    tmpl = next((db[int(f.get("ref"))].text for el in eff for f in el.iter("Effect") if f.get("name") == "Faces"), None)
    if a.face and tmpl is None:
        raise SystemExit("no Faces effect in the file to copy settings from")

    def add(table, tag, text):
        ET.SubElement(table, tag).text = text
        return str(len(table) - 1)

    for spec in a.face:
        model, rest = spec.split("=", 1)
        face, eyes, track, state = (rest.split(":") + ["Auto", "Lyrics", ""][len(rest.split(":")) - 1:] + [""])[:4]
        s = re.sub(r"E_CHOICE_Faces_FaceDefinition=[^,]*", f"E_CHOICE_Faces_FaceDefinition={face}", tmpl)
        s = re.sub(r"E_CHOICE_Faces_TimingTrack=[^,]*", f"E_CHOICE_Faces_TimingTrack={track}", s)
        s = re.sub(r"E_CHOICE_Faces_Eyes=[^,]*", f"E_CHOICE_Faces_Eyes={eyes}", s)
        s = ",".join(p for p in s.split(",") if not p.startswith(("E_CHOICE_Faces_UseState=", "E_CHECKBOX_Faces_Outline=")))
        s += f",E_CHOICE_Faces_UseState={state},E_CHECKBOX_Faces_Outline={1 if state else 0}"
        for old in [x for x in eff if x.get("name") == model]:
            eff.remove(old)
        el = ET.SubElement(eff, "Element", type="model", name=model)
        layer = ET.SubElement(el, "EffectLayer")
        if model in spans:
            ref = add(db, "Effect", s + ",T_TEXTCTRL_Fadein=0.25,T_TEXTCTRL_Fadeout=0.25")
            for t0, t1 in spans[model]:
                ET.SubElement(layer, "Effect", {"ref": ref, "name": "Faces", "startTime": str(round(t0 * 20) * 50),
                                                "endTime": str(min(dur, round(t1 * 20) * 50))})
        else:
            ET.SubElement(layer, "Effect",
                          {"ref": add(db, "Effect", s), "name": "Faces", "startTime": "0", "endTime": str(dur)})
        if not any(d.get("name") == model for d in disp):
            ET.SubElement(disp, "Element", collapsed="0", type="model", name=model, visible="1", active="1")
        print(f"{model}: Faces {face} (eyes {eyes}, track {track}{', state outline ' + state if state else ''})")
    for spec in a.track:
        model, track = spec.split("=", 1)
        if not any(e.get("type") == "timing" and e.get("name") == track for e in eff):
            raise SystemExit(f"no timing track {track!r}")
        n = 0
        for el in eff:
            if el.get("name") == model:
                for f in el.iter("Effect"):
                    if f.get("name") == "Faces":
                        st = re.sub(r"E_CHOICE_Faces_TimingTrack=[^,]*", f"E_CHOICE_Faces_TimingTrack={track}",
                                    db[int(f.get("ref"))].text or "")
                        f.set("ref", add(db, "Effect", st))
                        n += 1
        print(f"{model}: {n} Faces effects sing {track}")
    for spec in a.palette:
        model, cols = spec.split("=", 1)
        for el in eff:
            if el.get("name") == model:
                for f in el.iter("Effect"):
                    if f.get("name") == "Faces":
                        f.set("palette", add(pals, "ColorPalette", pal(cols.split(","))))
                        print(f"{model}: palette {cols}")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
