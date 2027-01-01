"""Put a lossless video of each story model on top of its own effects, so the sequence plays right on any matrix size
(user 2026-12-02: picture stories are pixel-exact - 'No Scaling' + 'Offsets In Pixels' - so on someone else's
bigger / smaller matrix the pictures stay small and misplaced; a Video effect scales to any model).

    1. in xLights (the production sequence open) export each model with render_model_clip, format "losslessrgb",
       to EXPORT_DIR/<model>.mov (xLights writes .mov for this format: raw RGB when the model width is a multiple of
       8, else ProRes 4444 12-bit - full-colour, visually identical)
    2. python scripts/story_to_video_layer.py SEQ.xsq --export-dir EXPORT_DIR --models "Matrix - 2R" "AA Mega Tree" ...
           [--scale 1] [--videos-dir <show>/Videos]

For each model: EXPORT_DIR/<model>.avi -> <show>/Videos/<sequence> - <model>.mov at the model's own size (--scale 1;
user 2026-12-03, like purchased vendor packages) as uncompressed RGB: bit-exact to the export and it zips ~10x
(Snow in San Diego: 12 videos 164 MB zipped as 2x ProRes 4444 -> ~17 MB), so the .xsqz stays small. Then on the model's row (user's design): two NEW top layers - layer 1 a Video effect over the whole song,
layer 2 an Off effect over the whole song - and every original effect below (its layers, submodel and strand layers)
is render-disabled (X_Effect_RenderDisabled, right-click -> enable to get it back). Nothing is deleted. Re-running
replaces the two layers and the video. Backs up as .prevideo. Close the sequence in xLights first.

    python scripts/story_to_video_layer.py SEQ.xsq --unvideo --models "AA Mega Tree" ...
undoes it on those rows (backup .preunvideo): drops the Video + Off layers and turns the story effects back on, so a
story can be changed and the model exported again; then run the normal command to put the new video back on top.
"""
import argparse
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

VIDEO = ("E_CHECKBOX_SynchroniseWithAudio=0,E_CHECKBOX_Video_AspectRatio=0,E_CHECKBOX_Video_TransparentBlack=0,"
         "E_CHOICE_Video_DurationTreatment=Normal No Blue,E_FILEPICKERCTRL_Video_Filename={file},E_TEXTCTRL_SampleSpacing=0,"
         "E_TEXTCTRL_Video_CropBottom=0,E_TEXTCTRL_Video_CropLeft=0,E_TEXTCTRL_Video_CropRight=100,"
         "E_TEXTCTRL_Video_CropTop=100,E_TEXTCTRL_Video_Starttime=0.0,E_TEXTCTRL_Video_TransparentBlack=0,"
         "X_Effect_Description=Story video - plays on any matrix size - the original effects are below render-disabled")
OFF = "X_Effect_Description=Hides the render-disabled story effects under the video"
PALETTE = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1,C_SLIDER_Brightness=100"
MARK = "X_Effect_Description=Story video"
# Uncompressed RGB24 in .mov with pasp (1:1) + fiel (progressive) atoms - what xLights' own VideoWriter writes for
# raw .mov so AVFoundation (Mac, iPad) reads it, and what its .avi converter produces. ProRes 4444 compresses each frame
# alone and is ~10x bigger once zipped; HEVC/H.264 4:2:0 (the only kinds the iPad decodes) smear LED colours.
CODEC = ["-c:v", "rawvideo", "-pix_fmt", "rgb24", "-field_order", "progressive"]


def is_video_layer(lay, db):
    return len(lay) > 0 and all(MARK in (db[int(x.get("ref"))].text or "") or "Hides the render-disabled" in
                                (db[int(x.get("ref"))].text or "") for x in lay)


def unvideo(xsq, models):
    shutil.copy(xsq, xsq.with_name(xsq.name + ".preunvideo"))
    tree = ET.parse(xsq)
    r = tree.getroot()
    db, eff = r.find("EffectDB"), r.find("ElementEffects")
    enabled_ref = {}
    for model in models:
        el = next((x for x in eff if x.get("type") == "model" and x.get("name") == model), None)
        if el is None:
            print(f"{model}: no row in the sequence - skipped")
            continue
        gone = [lay for lay in el.findall("EffectLayer") if is_video_layer(lay, db)]
        for lay in gone:
            el.remove(lay)
        n = 0
        for node in el.iter("Effect"):
            old = node.get("ref")
            s = db[int(old)].text or "" if old is not None else ""
            if "X_Effect_RenderDisabled=True" not in s:
                continue
            if old not in enabled_ref:
                ET.SubElement(db, "Effect").text = ",".join(p for p in s.split(",") if p != "X_Effect_RenderDisabled=True")
                enabled_ref[old] = str(len(db) - 1)
            node.set("ref", enabled_ref[old])
            n += 1
        print(f"{model}: removed {len(gone)} video layers, re-enabled {n} effects")
    ET.indent(tree, space="    ")
    with open(xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--export-dir", type=Path)
    ap.add_argument("--unvideo", action="store_true", help="remove the video layers and re-enable the story effects")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--scale", type=int, default=1)
    ap.add_argument("--videos-dir", type=Path)
    a = ap.parse_args()
    if a.unvideo:
        return unvideo(a.xsq, a.models)
    if a.export_dir is None:
        ap.error("--export-dir is required")
    vdir = a.videos_dir or a.xsq.parent / "Videos"
    vdir.mkdir(exist_ok=True)
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prevideo"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000)) // 25 * 25

    def ref(text):
        ET.SubElement(db, "Effect").text = text
        return str(len(db) - 1)
    ET.SubElement(pals, "ColorPalette").text = PALETTE
    pal = str(len(pals) - 1)
    disabled_ref = {}                                    # old ref -> new ref with X_Effect_RenderDisabled

    def disable(e):
        old = e.get("ref")
        if old is None:
            return 0
        if old not in disabled_ref:
            s = db[int(old)].text or ""
            if "X_Effect_RenderDisabled" in s:
                disabled_ref[old] = old
            else:
                disabled_ref[old] = ref((s + "," if s else "") + "X_Effect_RenderDisabled=True")
        e.set("ref", disabled_ref[old])
        return 1

    for model in a.models:
        src = next((a.export_dir / f"{model}{ext}" for ext in (".avi", ".mov")
                    if (a.export_dir / f"{model}{ext}").exists()), a.export_dir / f"{model}.mov")
        if not src.exists():
            print(f"{model}: no export {src} - skipped")
            continue
        out = vdir / f"{a.xsq.stem} - {model}.mov"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf",
                        f"scale=iw*{a.scale}:ih*{a.scale}:flags=neighbor,setsar=1", *CODEC, "-an", str(out)], check=True)
        el = next((x for x in eff if x.get("type") == "model" and x.get("name") == model), None)
        if el is None:
            print(f"{model}: no row in the sequence - skipped")
            continue
        # drop an earlier run's two layers (they carry the Story video / Off descriptions)
        for lay in list(el.findall("EffectLayer")):
            if is_video_layer(lay, db):
                el.remove(lay)
        n = 0
        for node in el.iter("Effect"):                   # everything left on the row, its submodels and strands
            n += disable(node)
        rel = f"Videos/{out.name}"
        vl, ol = ET.Element("EffectLayer"), ET.Element("EffectLayer")
        ET.SubElement(vl, "Effect", {"ref": ref(VIDEO.format(file=rel)), "name": "Video", "startTime": "0",
                                     "endTime": str(end), "palette": pal})
        ET.SubElement(ol, "Effect", {"ref": ref(OFF), "name": "Off", "startTime": "0", "endTime": str(end),
                                     "palette": pal})
        el.insert(0, ol)
        el.insert(0, vl)                                 # layer 1 = the video, layer 2 = Off
        mb = out.stat().st_size / 1e6
        print(f"{model}: {rel} ({mb:.0f} MB, x{a.scale}); video + Off on top, {n} effects below render-disabled")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
