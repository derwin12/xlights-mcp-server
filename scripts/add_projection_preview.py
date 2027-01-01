"""Show a projector video on the house preview: one Video effect on 'Projection Wall' and one on 'Projection Roof'.

    python add_projection_preview.py SEQ.xsq NEW.xsq VIDEO.mp4      (video path relative to the show folder)

Both models play the same projector file; each one's crop settings pick out its own part of the picture (user 2026-12-27: "we just use the
one video and use the crop settings"). Whatever is on the two models is replaced. They are not on a controller: nothing changes in the yard.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SETTINGS = ("E_CHECKBOX_SynchroniseWithAudio=0,E_CHECKBOX_Video_AspectRatio=0,E_CHECKBOX_Video_TransparentBlack=0,E_CHOICE_Video_DurationTreatment=Normal,"
            "E_FILEPICKERCTRL_Video_Filename={},E_TEXTCTRL_SampleSpacing=0,E_TEXTCTRL_Video_CropBottom={},E_TEXTCTRL_Video_CropLeft={},E_TEXTCTRL_Video_CropRight={},"
            "E_TEXTCTRL_Video_CropTop={},E_TEXTCTRL_Video_Starttime=0.00,E_TEXTCTRL_Video_TransparentBlack=0,T_CHOICE_LayerMethod=Normal")

# percent of the 1920x1080 picture, up from the bottom: (bottom, left, right, top). From dream_projection.py: strip y 348-732, roof from 574
CROP = {"Projection Wall": (47, 0, 83, 68), "Projection Roof": (32, 0, 100, 47)}


def main():
    src, out, video = sys.argv[1:4]
    if Path(out).exists():
        raise SystemExit(f"{out} exists; choose a new name")
    r = ET.parse(src).getroot()
    db, end = r.find("EffectDB"), str(round(float(r.findtext("head/sequenceDuration")) * 1000))
    ET.SubElement(r.find("ColorPalettes"), "ColorPalette").text = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1"
    if not (Path(src).parent / video).exists():
        raise SystemExit(f"no video {video} in the show folder")
    for model, crop in CROP.items():
        el = next((e for e in r.find("ElementEffects") if e.get("name") == model), None)
        if el is None:
            ET.SubElement(r.find("DisplayElements"), "Element", collapsed="0", type="model", name=model, visible="1")
            el = ET.SubElement(r.find("ElementEffects"), "Element", type="model", name=model)
        for le in el.findall("EffectLayer"):
            el.remove(le)
        ET.SubElement(db, "Effect").text = SETTINGS.format(video.replace("/", "\\"), *crop)
        ET.SubElement(ET.SubElement(el, "EffectLayer"), "Effect", ref=str(len(db) - 1), name="Video", startTime="0", endTime=end,
                      palette=str(len(r.find("ColorPalettes")) - 1))
    Path(out).write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(r, encoding="unicode"), encoding="utf8")


if __name__ == "__main__":
    main()
