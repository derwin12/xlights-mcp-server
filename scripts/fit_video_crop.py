"""Re-crop a matrix's music-video effect for the matrix's shape (user 2026-12-02: Matrix Garage Right went from
48x27 (16:9) to 66x44 (3:2) - the crops were set for 16:9).

    python scripts/fit_video_crop.py SEQ.xsq [--model "Matrix Garage Right"] [--layout LAYOUT.xml]

Reads the model's size from the layout (Matrix: strands = NumStrings x StrandsPerString, nodes per strand =
NodesPerString / StrandsPerString; Vertical swaps them; Custom: CustomWidth x CustomHeight), and each Video effect's
file size (ffprobe), then sets a centred crop with the matrix's aspect - sides cut when the video is wider, top /
bottom when taller - so nothing is stretched. The video FILE stays as downloaded (user): black bars in it are
found with ffmpeg cropdetect and the crop frames inside them. Skips story videos and render-disabled effects. Backs up as .precrop.
"""
import argparse
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path


def model_size(layout, name):
    m = next(x for x in ET.parse(layout).getroot().find("models") if x.get("name") == name)
    if m.get("DisplayAs") == "Custom":
        return int(m.get("CustomWidth")), int(m.get("CustomHeight"))
    strings, nps = int(m.get("NumStrings") or m.get("parm1")), int(m.get("NodesPerString") or m.get("parm2"))
    sps = int(m.get("StrandsPerString") or m.get("parm3") or 1)
    strands, per = strings * sps, nps // sps
    return (strands, per) if m.get("Vertical") == "true" else (per, strands)


def content_box(path, w, h):
    """The picture inside any black bars (ffmpeg cropdetect over the middle of the video): x, y, cw, ch."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(path)], capture_output=True, text=True).stdout.strip() or 60)
    out = subprocess.run(["ffmpeg", "-v", "info", "-ss", str(dur * 0.3), "-t", "30", "-i", str(path), "-vf",
                          "cropdetect=24:2:0", "-f", "null", "-"], capture_output=True, text=True).stderr
    boxes = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", out)
    if not boxes:
        return 0, 0, w, h
    cw, ch, x, y = map(int, max(set(boxes), key=boxes.count))
    return (x, y, cw, ch) if cw * ch >= 0.3 * w * h else (0, 0, w, h)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", default="Matrix Garage Right")
    ap.add_argument("--layout", type=Path)
    ap.add_argument("--box", help="X,Y,W,H: the picture inside the video frame, in source pixels, when it is framed by "
                                  "artwork rather than black bars (Friends In Low Places plays inside a cartoon TV: "
                                  "47,176,351,231 = the screen below the channel logo)")
    a = ap.parse_args()
    w, h = model_size(a.layout or a.xsq.parent / "xlights_rgbeffects.xml", a.model)
    target = w / h
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".precrop"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db = r.find("EffectDB")
    el = next((x for x in r.find("ElementEffects") if x.get("type") == "model" and x.get("name") == a.model), None)
    n = 0
    for e in (el.iter("Effect") if el is not None else []):
        if e.get("name") != "Video":
            continue
        s = db[int(e.get("ref"))].text or ""
        if "Story video" in s or "X_Effect_RenderDisabled" in s:
            continue
        fn = re.search(r"E_FILEPICKERCTRL_Video_Filename=([^,]*)", s).group(1)
        path = Path(fn) if ":" in fn else a.xsq.parent / fn
        vw, vh = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                          "stream=width,height", "-of", "csv=p=0", str(path)],
                                         capture_output=True, text=True).stdout.strip().split(",")[:2])
        # the downloaded file is used as it is (user: no re-encoding) - so frame inside its black bars, if any
        bx, by, bw, bh = map(int, a.box.split(",")) if a.box else content_box(path, vw, vh)
        if bw / bh > target:                 # the picture is wider than the matrix: cut its sides
            cw, ch = bh * target, bh
        else:                                # taller: cut its top and bottom
            cw, ch = bw, bw / target
        x0, y0 = bx + (bw - cw) / 2, by + (bh - ch) / 2
        crop = dict(Left=round(x0 / vw * 100), Right=round((x0 + cw) / vw * 100),
                    Bottom=round((vh - (y0 + ch)) / vh * 100), Top=round((vh - y0) / vh * 100))
        for k, v in crop.items():
            s = re.sub(rf"E_TEXTCTRL_Video_Crop{k}=[\d.]+", f"E_TEXTCTRL_Video_Crop{k}={v}", s)
        ET.SubElement(db, "Effect").text = s
        e.set("ref", str(len(db) - 1))
        n += 1
        print(f"{a.model} {w}x{h}: {path.name} {vw}x{vh} (picture {bw}x{bh}) -> crop L{crop['Left']} R{crop['Right']} "
              f"B{crop['Bottom']} T{crop['Top']}")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    if not n:
        print(f"{a.model}: no music-video effect")


if __name__ == "__main__":
    main()
