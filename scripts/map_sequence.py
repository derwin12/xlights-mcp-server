"""Copy a finished sequence onto another show layout (e.g. ShowFolderAI -> ShowFolderQA -> E:/2023/ShowFolder3D).

    python scripts/map_sequence.py SRC.xsq DST_SHOW --name "Artist - Title" [--map map.json] [--face-def "ChromaBulb Face"]
        [--video-nocrop] [--os-font-text "TV-Right=150"] [--keep-unmapped]

Rows (models and groups) are renamed by --map ({"src": "dst"} or {"src": ["dst1", "dst2"]} to duplicate a row onto
several props); unmapped rows keep their name when the destination layout has a model/group of that name, else they are
dropped (listed). Submodel rows the destination model lacks are dropped too. Media follows: the audio is copied to
DST/Audio/<name>.mp3, Video effects' files to DST/Videos, and absolute shader paths into DST/Shaders (missing .fs copied).
Embedded pictures (SequenceMedia) travel inside the .xsq.

Options for props that differ: --face-def sets every Faces effect's face definition (the destination's singing props use
another face, e.g. "ChromaBulb Face"); --video-nocrop clears Video crops (a 16:9 video on a 16:9 matrix);
--os-font-text MODEL=WIDTH switches Text effects on MODEL to a bold OS font sized per word to fit WIDTH pixels (a big TV
where the 12-15x15 pixel font is tiny). Never overwrites DST/<name>.xsq.
Run scripts/check_xsq_refs.py on the result.
"""
import argparse
import copy
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path)
    ap.add_argument("dst_show", type=Path)
    ap.add_argument("--name", required=True, help="destination sequence/audio name")
    ap.add_argument("--map", type=Path, help="JSON {src_row: dst_row | [dst_rows]}")
    ap.add_argument("--face-def", help="face definition for every Faces effect")
    ap.add_argument("--video-nocrop", action="store_true")
    ap.add_argument("--os-font-text", action="append", default=[], help="MODEL=WIDTH: bold OS font sized to fit")
    ap.add_argument("--keep-unmapped", action="store_true", help="keep rows missing from the destination layout")
    a = ap.parse_args()
    # user (2026-12-02, "It's Not Christmas..."): no apostrophes in sequence / audio file names
    clean = a.name.replace("'", "").replace("’", "").replace("‘", "")
    if clean != a.name:
        print(f"name without apostrophes: {clean!r}")
        a.name = clean

    src_show = a.src.parent
    out = a.dst_show / f"{a.name}.xsq"
    if out.exists():
        raise SystemExit(f"{out} exists - not overwriting (rename or delete it first)")
    mapping = json.loads(a.map.read_text()) if a.map else {}
    lay = ET.parse(a.dst_show / "xlights_rgbeffects.xml").getroot()
    dst_models = {m.get("name"): {s.get("name") for s in m.findall("subModel")} for m in lay.find("models")}
    dst_rows = set(dst_models) | {g.get("name") for g in lay.find("modelGroups")}
    font_w = dict(x.split("=") for x in a.os_font_text)

    tree = ET.parse(a.src)
    r = tree.getroot()
    db = r.find("EffectDB")
    dbl = list(db)
    eff, disp = r.find("ElementEffects"), r.find("DisplayElements")

    def new_ref(text):
        ET.SubElement(db, "Effect").text = text
        dbl.append(db[-1])
        return str(len(dbl) - 1)

    # duplicate rows mapped onto several props
    for el in list(eff):
        tgt = mapping.get(el.get("name"))
        if el.get("type") == "model" and isinstance(tgt, list):
            for i, extra in enumerate(tgt[1:]):
                dup = copy.deepcopy(el)
                dup.set("name", f"__dup{i}__{el.get('name')}")
                mapping[dup.get("name")] = extra
                eff.insert(list(eff).index(el) + 1 + i, dup)
            mapping[el.get("name")] = tgt[0]

    kept, dropped = [], []
    for el in list(eff):
        if el.get("type") != "model":
            continue
        src_name = el.get("name")
        dst = mapping.get(src_name, src_name)
        if dst not in dst_rows and not a.keep_unmapped:
            if any(True for _ in el.iter("Effect")):
                dropped.append(src_name)
            eff.remove(el)
            continue
        el.set("name", dst)
        kept.append(dst)
        for sub in list(el.findall("SubModelEffectLayer")):
            if dst in dst_models and sub.get("name") not in dst_models[dst]:
                if len(sub):
                    dropped.append(f"{src_name}/{sub.get('name')}")
                el.remove(sub)
        for f in el.iter("Effect"):
            if f.get("ref") is None:
                continue
            s = t = dbl[int(f.get("ref"))].text or ""
            if f.get("name") == "Faces" and a.face_def and dst in dst_models:
                t = re.sub(r"E_CHOICE_Faces_FaceDefinition=[^,]*", f"E_CHOICE_Faces_FaceDefinition={a.face_def}", t)
            if f.get("name") == "Video" and a.video_nocrop:
                for k, v in (("CropLeft", 0), ("CropBottom", 0), ("CropRight", 100), ("CropTop", 100)):
                    t = re.sub(rf"E_TEXTCTRL_Video_{k}=[^,]*", f"E_TEXTCTRL_Video_{k}={v}", t)
            if f.get("name") == "Text" and dst in font_w:
                m = re.search(r"E_TEXTCTRL_Text=([^,]*)", t)
                w = m.group(1) if m else ""
                pt = max(14, min(40, int(int(font_w[dst]) * 0.92 / (0.72 * max(1, len(w))))))
                t = re.sub(r"E_CHOICE_Text_Font=[^,]*", "E_CHOICE_Text_Font=Use OS Fonts", t)
                t = re.sub(r"E_FONTPICKER_Text_Font=[^,]*", f"E_FONTPICKER_Text_Font=bold 'arial' {pt} windows-1252", t)
                t = re.sub(r"E_SLIDER_Text_X(Start|End)=[^,]*", r"E_SLIDER_Text_X\1=0", t)
            if t != s:
                f.set("ref", new_ref(t))
    names = {el.get("name") for el in eff}
    for d in list(disp):
        if d.get("type") != "model":
            continue
        tgt = mapping.get(d.get("name"), d.get("name"))
        if isinstance(tgt, list):
            tgt = tgt[0]
        if tgt in names:
            d.set("name", tgt)
            d.set("visible", "1")
        else:
            disp.remove(d)
    for n in names - {d.get("name") for d in disp}:
        ET.SubElement(disp, "Element", collapsed="0", type="model", name=n, visible="1", active="1")

    # media: shaders, videos, audio
    src_sh = str(src_show / "Shaders").replace("\\", "/") + "/"
    dst_sh = str(a.dst_show / "Shaders").replace("\\", "/") + "/"
    (a.dst_show / "Shaders").mkdir(exist_ok=True)
    for e in db:
        txt = e.text or ""
        for fs in re.findall(re.escape(src_sh) + r"([^,]*\.fs)", txt):
            if not (a.dst_show / "Shaders" / fs).exists():
                shutil.copyfile(src_show / "Shaders" / fs, a.dst_show / "Shaders" / fs)
                print("copied shader", fs)
        if src_sh in txt:
            e.text = txt.replace(src_sh, dst_sh)
        for v in re.findall(r"E_FILEPICKERCTRL_Video_Filename=([^,]*)", txt):
            sp = (src_show / v) if not Path(v).is_absolute() else Path(v)
            dp = a.dst_show / v if not Path(v).is_absolute() else a.dst_show / "Videos" / Path(v).name
            if sp.exists() and not dp.exists():
                dp.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(sp, dp)
                print("copied video", dp)
    media = Path(r.find("head").findtext("mediaFile"))
    (a.dst_show / "Audio").mkdir(exist_ok=True)
    audio = a.dst_show / "Audio" / f"{a.name}{media.suffix}"
    if not audio.exists():
        shutil.copyfile(media, audio)
    r.find("head").find("mediaFile").text = str(audio)

    ET.indent(tree, space="    ")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    ET.parse(out)
    print(f"wrote {out}: {len(kept)} rows; dropped (had effects): {dropped or 'none'}")


if __name__ == "__main__":
    main()
