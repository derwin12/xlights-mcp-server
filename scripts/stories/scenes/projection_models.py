"""The projection as two custom models in the layout, so the house preview shows lights and projection together (user 2026-12-23).

    python projection_models.py layout SHOW_FOLDER                    adds or updates "Projection Wall" and "Projection Roof" (backup first; xLights closed)
    python projection_models.py sequence FILE.xsq PROJECTOR.mp4       both models play the real projector file (path relative to the show folder)

Each model shows its own part of the 1920x1080 file with the Video effect's crop. The crop takes whole percents, so the models'
boxes end exactly on those lines (user: "design it so that i can play the actual projector video"); any projector file made with
dream_projection.py's geometry fits. Preview only: no controller, in no group, pixels only where the projector's light lands. The real projection is the full-size
mp4 on the Pi. The wall is upright, the roof lies on the slope of the 3D house (top edge y 152.7 z 36, gutter y 111.9 z 121).
"""

import math
import re
import shutil
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

cmd, *rest = sys.argv[1:]
sys.argv = sys.argv[:1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_projection as D  # noqa: E402

RISE, RUN = 152.7 - 111.9, 121.0 - 36.0
SLOPE = math.hypot(RISE, RUN)
# name: crop of the projector file in percent (left, right, from the top, to), columns, rows
AREAS = {"Projection Wall": ((0, 83, 32, 54), 160, 25), "Projection Roof": ((0, 100, 53, 68), 192, 40)}
SHOW = Path("E:/2023/ShowFolder3D")
FIRST = 144101                                                       # the layout's last model without a controller ends at 144088


def box(name):
    """The crop in layout inches (seen from the front): x0, x1, y0, y1."""
    a, b, c, d = AREAS[name][0]
    x0, x1 = (D.WALL[0] - D.MARGIN + v / 100 * D.OUT_W / D.S for v in (a, b))
    y1, y0 = (D.WALL[3] - (v / 100 * D.OUT_H - D.TOP) / D.S for v in (c, d))
    return x0, x1, y0, y1


def grid(name):
    """Node numbers row by row, 0 where no light lands."""
    _, cols, rows = AREAS[name]
    x0, x1, y0, y1 = box(name)
    col = np.round(D.SX(x0 + (np.arange(cols) + 0.5) * (x1 - x0) / cols)).astype(int)
    row = np.round(D.SY(y1 - (np.arange(rows) + 0.5) * (y1 - y0) / rows)).astype(int)
    inside = (row >= 0) & (row < D.H) & ((row >= D.SPLIT) == name.endswith("Roof"))
    lit = (D.MASK[np.clip(row, 0, D.H - 1)[:, None], np.clip(col, 0, D.W - 1)[None], 0] > 0.5) & inside[:, None]
    g = np.zeros((rows, cols), int)
    g[lit] = np.arange(1, lit.sum() + 1)
    return g


def layout(show):
    f = Path(show) / "xlights_rgbeffects.xml"
    text = f.read_bytes().decode("utf-8")
    out, start = "", FIRST
    for name, (_, cols, rows) in AREAS.items():
        x0, x1, y0, y1 = box(name)
        g = grid(name)
        pos = [(x0 + x1) / 2, (y0 + y1) / 2, 39.4]                   # just in front of the siding, behind the window matrices
        high, rot = y1 - y0, 0.0
        if name.endswith("Roof"):
            pos[2] = 36 + (152.7 - pos[1]) * RUN / RISE
            pos[1] += 1.5 * RUN / SLOPE                              # 1.5 inches off the shingles
            pos[2] += 1.5 * RISE / SLOPE
            high *= SLOPE / RISE
            rot = -math.degrees(math.atan2(RUN, RISE))
        cells = ";".join(",".join(str(v) if v else "" for v in r) for r in g)
        a = {"name": name, "DisplayAs": "Custom", "Antialias": "1", "Controller": "No Controller", "CustomHeight": rows, "CustomWidth": cols, "Depth": 1,
             "Description": "Preview of the projector picture only, not a real prop", "Dir": "L", "LayoutGroup": "Default", "Locked": 1, "PixelSize": 3,
             "RotateX": f"{rot:.6f}", "RotateY": "0.000000", "RotateZ": "0.000000", "ScaleX": f"{(x1 - x0) / cols:.6f}", "ScaleY": f"{high / rows:.6f}",
             "ScaleZ": "1.000000", "SourceVersion": "2026.23", "StartChannel": start, "StartSide": "B", "StringType": "RGB Nodes", "Transparency": 0,
             "versionNumber": 8, "WorldPosX": f"{pos[0]:.6f}", "WorldPosY": f"{pos[1]:.6f}", "WorldPosZ": f"{pos[2]:.6f}", "xlId": uuid.uuid4(),
             "CustomModel": cells}
        old = re.search(rf'<model name="{name}"[^>]*>', text)
        if old:                                                      # only the shape changes, the user's own settings stay
            tag = re.sub(r' CustomModel(Compressed)?="[^"]*"', "", old.group(0))
            for k in ("CustomHeight", "CustomWidth", "RotateX", "ScaleX", "ScaleY", "StartChannel", "WorldPosX", "WorldPosY", "WorldPosZ"):
                tag, n = re.subn(rf' {k}="[^"]*"', f' {k}="{a[k]}"', tag)
                assert n == 1, k
            text = text.replace(old.group(0), tag.replace("<model ", f'<model CustomModel="{cells}" ', 1))
        else:
            out += "    <model " + " ".join(f'{k}="{v}"' for k, v in a.items()) + " />\n"
        print(name, f"{cols}x{rows}", g.max(), "pixels, channels", start, "-", start + 3 * g.max() - 1)
        start += 3 * int(g.max())
    assert text.count("</models>") == 1
    text = re.sub(r"[ \t]*</models>", lambda m: out + m.group(0), text)
    ET.fromstring(text)
    bak = f.with_name(f"xlights_rgbeffects.before-projection-{time.strftime('%Y%m%d-%H%M%S')}.xml")
    shutil.copy2(f, bak)
    f.write_bytes(text.encode("utf-8"))
    print("backup:", bak)


def settings(name, video):
    a, b, c, d = AREAS[name][0]
    return {"E_FILEPICKERCTRL_Video_Filename": video, "E_TEXTCTRL_Video_CropLeft": a, "E_TEXTCTRL_Video_CropRight": b,
            "E_TEXTCTRL_Video_CropTop": 100 - c, "E_TEXTCTRL_Video_CropBottom": 100 - d}


def sequence(xsq, video):
    f = Path(xsq)
    text = f.read_bytes().decode("utf-8")
    root = ET.fromstring(text)
    if not any((d / video).exists() for d in (f.parent, SHOW)):      # the build works in a temporary folder
        sys.exit(f"missing {video}")
    have = [e for e in root.find("ElementEffects") if e.get("name") in AREAS]
    if have:                                                         # already there: only the file and the crop change
        entries = re.findall(r"<Effect>[^<]*</Effect>|<Effect ?/>", text[text.index("<EffectDB>"):text.index("</EffectDB>")])
        assert len(entries) == len(root.find("EffectDB"))
        for e in have:
            for x in e.iter("Effect"):
                if x.get("name") == "Video":
                    old = new = entries[int(x.get("ref"))]
                    for k, v in settings(e.get("name"), video).items():
                        new, n = re.subn(rf"{k}=[^,<]*", lambda m: f"{k}={v}", new)      # noqa: B023
                        assert n == 1, k
                    assert text.count(old) == 1
                    text = text.replace(old, new)
                    was = re.search(r"Video_Filename=([^,<]*)", old).group(1).replace("\\", "/")
                    if was != video:                                 # xLights' own media list names each file once
                        entry = f'<Video path="{video}" />'
                        text = re.sub(rf'([ \t]*)<Video path="{re.escape(was)}" />(\r?\n)', lambda m: "" if entry in text else m[1] + entry + m[2], text)      # noqa: B023
        f.write_bytes(text.encode("utf-8"))
        print("projection updated in", f.name)
        return
    end = int(float(root.find("head/sequenceDuration").text) * 1000) // 25 * 25
    ref, pal = len(root.find("EffectDB")), len(root.find("ColorPalettes"))
    db = shown = rows = ""
    for i, name in enumerate(AREAS):
        s = {"E_CHECKBOX_SynchroniseWithAudio": 0, "E_CHECKBOX_Video_AspectRatio": 0, "E_CHECKBOX_Video_TransparentBlack": 0,
             "E_CHOICE_Video_DurationTreatment": "Normal No Blue", "E_TEXTCTRL_SampleSpacing": 0, "E_TEXTCTRL_Video_Starttime": "0.0",
             "E_TEXTCTRL_Video_TransparentBlack": 0, "T_CHECKBOX_LayerMorph": 0, "T_CHOICE_LayerMethod": "Normal", "T_SLIDER_EffectLayerMix": 0,
             **settings(name, video)}
        db += "<Effect>" + ",".join(f"{k}={v}" for k, v in sorted(s.items())) + "</Effect>\n    "
        shown += f'<Element collapsed="false" type="model" name="{name}" visible="true" />\n    '
        rows += f'<Element type="model" name="{name}">\n      <EffectLayer>\n        <Effect ref="{ref + i}" name="Video" startTime="0" endTime="{end}" palette="{pal}" />\n' \
                "      </EffectLayer>\n    </Element>\n    "
    colours = "<ColorPalette>C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1</ColorPalette>\n  "
    for tag, new in (("</EffectDB>", db), ("</ColorPalettes>", colours)):
        assert text.count(tag) == 1, tag
        text = text.replace(tag, new + tag)
    for tag, new in (("<DisplayElements>", shown), ("<ElementEffects>", rows)):      # first rows: the whole-house group must stay last
        assert text.count(tag) == 1, tag
        text = re.sub(re.escape(tag) + r"\s*", lambda m: m.group(0) + new, text)      # noqa: B023
    ET.fromstring(text)
    f.write_bytes(text.encode("utf-8"))
    print("projection added to", f.name)


if __name__ == "__main__":
    {"layout": layout, "sequence": sequence}[cmd](*rest)
