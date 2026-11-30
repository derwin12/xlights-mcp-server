"""Add a drawn image face (e.g. from ghibli_face.py) as a face definition on matrix models in a show layout.

    python scripts/ghibli_face.py SHOW/Faces/GhibliTaylor --name GhibliTaylor --size 48x32
    python scripts/add_face_def.py SHOW --images SHOW/Faces/GhibliTaylor --name GhibliTaylor --models "Matrix - 1L" "Matrix - 2R"

Writes <faceInfo Name=NAME Type="Matrix" ImagePlacement="Scaled" Mouth-<m>-EyesOpen/-EyesClosed=...> into each model
(images <NAME>_<mouth>_EO.png / _EC.png; mouths AI E etc FV L MBP O rest U WQ - "etc" lower case, as xLights names it).
Close xLights on that show first (it would overwrite the file on save); backs up xlights_rgbeffects.xml as .prefacedef.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

MOUTHS = ["AI", "E", "etc", "FV", "L", "MBP", "O", "rest", "U", "WQ"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("show", type=Path)
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--models", nargs="+", required=True)
    a = ap.parse_args()
    lay = a.show / "xlights_rgbeffects.xml"
    shutil.copyfile(lay, str(lay) + ".prefacedef")
    s = lay.read_text(encoding="utf-8")
    base = str(a.images.resolve()) + "\\" + a.name + "_"
    attrs = " ".join(f'Mouth-{m}-EyesClosed="{base}{m}_EC.png" Mouth-{m}-EyesOpen="{base}{m}_EO.png"' for m in MOUTHS)
    for model in a.models:
        i = s.index(f'<model name="{model}" ')
        j = s.index(">", i) + 1
        if f'Name="{a.name}"' in s[i:s.index("</model>", i)]:
            print(f"{model}: already has {a.name}")
            continue
        s = s[:j] + f'\n      <faceInfo ImagePlacement="Scaled" {attrs} Name="{a.name}" Type="Matrix"/>' + s[j:]
        print(f"{model}: added {a.name}")
    lay.write_text(s, encoding="utf-8")
    ET.parse(lay)


if __name__ == "__main__":
    main()
