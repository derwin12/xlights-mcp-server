"""Embed drawn singing faces in a sequence: the images go into <SequenceMedia> and the definition into the sequence's
own <FaceDefinitions> (xLights' Sequence Settings > Faces tab) - user 2026-12-02. The Faces effect looks the name up on
the model first, then in the sequence, so the sequence then plays its face on ANY layout (a package, another show)
with no Faces/ folder.

    python scripts/embed_faces.py SEQ.xsq --face MariahDrawn [--face Brandon ...] [--layout LAYOUT.xml]
        [--model "Matrix - 1L"]

The definition is copied from the layout's faceInfo of that name (on --model, else any model that has it) - every
attribute kept (ImagePlacement, ...) - and each image path is replaced by an embedded copy named
Faces/<Name>/<file>.png. Re-running replaces that face's embedded images and definition. Backs up as .prefaces.
"""
import argparse
import base64
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def is_image_key(k):
    return k.startswith("Mouth-") or k.startswith("Eyes-")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--face", action="append", required=True)
    ap.add_argument("--layout", type=Path)
    ap.add_argument("--model", default="Matrix - 1L")
    a = ap.parse_args()
    layout = ET.parse(a.layout or a.xsq.parent / "xlights_rgbeffects.xml").getroot()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prefaces"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    media = r.find("SequenceMedia")
    if media is None:
        media = ET.Element("SequenceMedia")
        r.insert(list(r).index(r.find("EffectDB")) + 1, media)
    fdefs = r.find("FaceDefinitions")
    if fdefs is None:                                   # must follow SequenceMedia (xLights resolves embedded names)
        fdefs = ET.Element("FaceDefinitions")
        r.insert(list(r).index(media) + 1, fdefs)
    for name in a.face:
        fi = None
        models = list(layout.find("models"))
        for m in sorted(models, key=lambda m: m.get("name") != a.model):
            fi = next((f for f in m.findall("faceInfo") if f.get("Name") == name), None)
            if fi is not None:
                break
        if fi is None:
            print(f"{name}: no face definition of that name in the layout - skipped")
            continue
        for old in [f for f in fdefs.findall("faceInfo") if f.get("Name") == name]:
            fdefs.remove(old)
        prefix = f"Faces/{name}/"
        for c in [c for c in media if (c.get("path") or "").startswith(prefix)]:
            media.remove(c)
        new = ET.SubElement(fdefs, "faceInfo", {"Name": name})
        n = 0
        for k, v in fi.attrib.items():
            if k == "Name":
                continue
            if is_image_key(k) and v:
                src = Path(v.replace("\\", "/"))
                if not src.exists():
                    src = a.xsq.parent / "Faces" / name / src.name
                emb = prefix + src.name
                if not any(c.get("path") == emb for c in media):
                    node = ET.SubElement(media, "Image", path=emb)
                    ET.SubElement(node, "Data").text = base64.b64encode(src.read_bytes()).decode("ascii")
                    n += 1
                new.set(k, emb)
            else:
                new.set(k, v)
        new.set("Type", "Matrix")
        print(f"{name}: {n} images embedded, definition in the sequence ({len(new.attrib) - 1} keys)")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
