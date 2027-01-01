"""Save / restore xLights house-preview viewpoints (the <Viewpoints> Camera entries in xlights_rgbeffects.xml).

    python scripts/preview_camera.py save    E:/2023/ShowFolder3D scripts/preview_cameras/ShowFolder3D.json
    python scripts/preview_camera.py restore E:/2023/ShowFolder3D scripts/preview_cameras/ShowFolder3D.json [--name "Video Preivew"]

restore writes the saved camera(s) back into the layout (adds or overwrites by name; backup .precamera). xLights must
NOT have that show open with unsaved layout changes - close it first, it rewrites the file on save. Then pick the
viewpoint in the House Preview (right-click > Viewpoints) before rendering.
"""
import argparse, json, shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["save", "restore"])
    ap.add_argument("show", type=Path)
    ap.add_argument("json", type=Path)
    ap.add_argument("--name", action="append", help="only these cameras (restore)")
    a = ap.parse_args()
    layout = a.show / "xlights_rgbeffects.xml"
    tree = ET.parse(layout)
    vp = tree.getroot().find("Viewpoints")
    if a.action == "save":
        cams = {c.get("name"): dict(c.attrib) for c in vp if c.tag == "Camera"}
        a.json.parent.mkdir(parents=True, exist_ok=True)
        data = json.loads(a.json.read_text()) if a.json.exists() else {}
        data.update({"show": str(a.show), "cameras": cams})
        a.json.write_text(json.dumps(data, indent=1))
        print(f"saved {len(cams)} cameras: {', '.join(cams)}")
        return
    cams = json.loads(a.json.read_text())["cameras"]
    names = a.name or list(cams)
    shutil.copy(layout, layout.with_name(layout.name + ".precamera"))
    for n in names:
        old = next((c for c in vp if c.tag == "Camera" and c.get("name") == n), None)
        if old is None:
            old = ET.SubElement(vp, "Camera")
        old.attrib.clear()
        old.attrib.update(cams[n])
    tree.write(layout, encoding="UTF-8", xml_declaration=True)
    print(f"restored {', '.join(names)} into {layout}")


if __name__ == "__main__":
    main()
