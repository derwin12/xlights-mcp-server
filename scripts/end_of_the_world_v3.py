"""SIENNA SPIRO 'The End Of The World' v3: put the lyric track and the singing faces on a copy of v2.

    python scripts/end_of_the_world_v3.py SEQ.xsq WORDS.json

Writes the "Lyrics" track (phrases / words / phonemes), then the drawn face on Matrix - 1L while she sings (its v2
effects play in the gaps) and the node-range faces on Nelly Gnome and three bulbs. The face images are embedded
afterwards with embed_faces.py.
"""
import json
import sys
import xml.etree.ElementTree as ET

from set_faces import pal
from song_to_singing_props import build_tracks

BASE = {
    "B_CHOICE_BufferStyle": "Default", "E_CHECKBOX_Faces_Fade": "1", "E_CHECKBOX_Faces_Outline": "0",
    "E_CHECKBOX_Faces_SuppressShimmer": "0", "E_CHECKBOX_Faces_SuppressWhenNotSinging": "1",
    "E_CHECKBOX_Faces_TransparentBlack": "0", "E_CHOICE_Faces_EyeBlinkDuration": "Normal",
    "E_CHOICE_Faces_EyeBlinkFrequency": "Normal", "E_CHOICE_Faces_Eyes": "Auto", "E_CHOICE_Faces_TimingTrack": "Lyrics",
    "E_CHOICE_Faces_UseState": "", "E_SPINCTRL_Faces_LeadFrames": "0", "T_CHECKBOX_LayerMorph": "0",
    "T_CHOICE_LayerMethod": "Normal", "T_SLIDER_EffectLayerMix": "0"}
SPANS = [(5750, 117150), (132000, 148500)]          # the face on Matrix - 1L; the bridge and outro keep the scenes
BULBS = {"Bulb Yellow": "#FF3050,#FFFFFF,#FFC020,#C0C0C0", "Bulb Red": "#FFFFFF,#FFFFFF,#FF2030,#FFC020",
         "Bulb Green": "#FFC020,#FFFFFF,#10D040,#C0C0C0"}


def main():
    path, words = sys.argv[1:3]
    tree = ET.parse(path)
    r = tree.getroot()
    db, pals, eff, disp = (r.find(k) for k in ("EffectDB", "ColorPalettes", "ElementEffects", "DisplayElements"))
    dur = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    phrases = json.load(open(words))
    track = build_tracks(phrases, ["all"] * len(phrases), "all")

    for parent in (eff, disp):
        for old in [e for e in parent if e.get("name") == "Lyrics"]:
            parent.remove(old)
    el = ET.Element("Element", type="timing", name="Lyrics")
    for lab in track.labels:
        lay = ET.SubElement(el, "EffectLayer")
        end = 0
        for m in lab:
            a, b = (round(v / 25) * 25 for v in (m.start_time_ms, m.end_time_ms))
            a = max(a, end)
            if b > a:
                ET.SubElement(lay, "Effect", label=m.label, startTime=str(a), endTime=str(b))
                end = b
    last = max(i for i, e in enumerate(eff) if e.get("type") == "timing")
    eff.insert(last + 1, el)
    src = next(e for e in disp if e.get("type") == "timing")
    d = ET.Element("Element", dict(src.attrib, name="Lyrics", active="0"))
    disp.insert(max(i for i, e in enumerate(disp) if e.get("type") == "timing") + 1, d)

    def ref(table, tag, text):
        ET.SubElement(table, tag).text = text
        return str(len(table) - 1)

    def faces(model, face, spans, colours, **extra):
        st = dict(BASE, E_CHOICE_Faces_FaceDefinition=face, **extra)
        e = next(x for x in eff if x.get("type") == "model" and x.get("name") == model)
        for lay in [x for x in e.findall("EffectLayer") if len(x) == 0]:
            e.remove(lay)
        lay = ET.Element("EffectLayer")
        e.insert(0, lay)
        i, p = ref(db, "Effect", ",".join(f"{k}={v}" for k, v in sorted(st.items()))), ref(pals, "ColorPalette", pal(colours.split(",")))
        for a, b in spans:
            ET.SubElement(lay, "Effect", ref=i, name="Faces", startTime=str(a), endTime=str(b), palette=p)
        return e

    m = faces("Matrix - 1L", "SiennaDrawn", SPANS, "#FFFFFF", E_CHECKBOX_Faces_SuppressWhenNotSinging="0",
              E_CHECKBOX_Faces_Fade="0", T_TEXTCTRL_Fadein="0.50", T_TEXTCTRL_Fadeout="0.60")
    # behind the face only a dim wash in stage blue: the rings and twinkles stop inside its spans
    from matrix_scenes import _cut_windows
    keep = m[0]
    m.remove(keep)
    _cut_windows(m, SPANS)
    bg = ET.Element("EffectLayer")
    i = ref(db, "Effect", "T_TEXTCTRL_Fadein=0.50,T_TEXTCTRL_Fadeout=0.60")
    parts = [(5750, 21200, "#0C2A78"), (21200, 33800, "#2A1470"), (33800, 49100, "#0A3C70"), (49100, 61250, "#2A1470"),
             (61250, 89600, "#143060"), (89600, 104500, "#401040"), (104500, 117150, "#2A1470"), (132000, 148500, "#501838")]
    for a, b, col in parts:
        ET.SubElement(bg, "Effect", ref=i, name="Color Wash", startTime=str(a), endTime=str(b), palette=ref(pals, "ColorPalette", pal([col])))
    m.insert(0, bg)
    m.insert(0, keep)
    faces("Nelly Gnome", "Nelly Gnome", [(0, dur)], "")
    for b, cols in BULBS.items():
        faces(b, "ChromaBulb Face", [(0, dur)], cols, E_CHECKBOX_Faces_Outline="1")
    ET.indent(tree, space="    ")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print("lyrics", [len(x) for x in track.labels], "faces on Matrix - 1L, Nelly Gnome,", ", ".join(BULBS))


if __name__ == "__main__":
    main()
