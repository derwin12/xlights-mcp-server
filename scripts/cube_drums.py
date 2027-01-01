"""Turn the four 3D cubes into drums (user 2026-12-23, Dream On: "hit the 3d cubes like they are drums there").

    python scripts/cube_drums.py SEQ --hits drums.json --span 68.2-86.6 --crash 71.4

Top face = the round skin, the two street sides = the shell with its hoops; every cube has its own shell colour. The drums
stand there dim and light up when they are hit: a roll runs over the cubes 1-2-3-4, one cube a hit, and from --crash on
every cymbal hits all four together. Hits come from drum_hits.py ({"snare": [...], "cym": [...]}).
Run it after cube_letters.py (it uses the same rows and leaves the letters alone; the spans must not overlap a word) and
before add_end_fade.py. A re-run replaces its own effects."""

import argparse
import base64
import io
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

from cube_letters import CUBES, pic_settings, right_face

SHELLS = [(235, 30, 40), (0, 170, 255), (245, 150, 0), (170, 40, 255)]
SKIN, HOOP = (255, 244, 220), (255, 200, 70)
STAGES = ("idle", "hit", "ring")


def png(im, turned=None):
    if turned:
        up, im = im, Image.new("RGB", (10, 10))
        for p, q in turned.items():
            im.putpixel(p, up.getpixel(q))
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return base64.b64encode(b.getvalue()).decode("ascii")


def mul(c, f):
    return tuple(min(255, round(v * f)) for v in c)


def side(col, stage):
    """The shell: hoop, V-shaped tension ropes, hoop."""
    f = {"idle": 0.3, "hit": 1.0, "ring": 0.65}[stage]
    im = Image.new("RGB", (10, 10), mul(col, f))
    for x in range(10):
        for y in (0, 1, 8, 9):
            im.putpixel((x, y), mul((255, 255, 255) if stage == "hit" else HOOP, f))
        im.putpixel((x, 2 + round(abs((x % 6) - 2.5) * 2)), mul(SKIN, f))
    return im


def top(col, stage):
    """The round skin with its rim; a hit whitens it, then a ring runs out."""
    f = {"idle": 0.3, "hit": 1.0, "ring": 0.7}[stage]
    im = Image.new("RGB", (10, 10))
    for x in range(10):
        for y in range(10):
            r = ((x - 4.5) ** 2 + (y - 4.5) ** 2) ** 0.5
            if r <= 5.2:
                c = HOOP if r > 4.2 else (255, 255, 255) if stage == "hit" else col if stage == "ring" and 1.6 < r < 3.2 else SKIN
                im.putpixel((x, y), mul(c, f))
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--hits", required=True)
    ap.add_argument("--span", required=True, help="a-b seconds")
    ap.add_argument("--crash", type=float, default=0.0, help="cymbals from here on hit all four")
    ap.add_argument("--layout", default="", help="the show's xlights_rgbeffects.xml (default: beside the sequence)")
    a = ap.parse_args()
    s0, s1 = (float(v) for v in a.span.split("-"))
    d = json.loads(Path(a.hits).read_text())
    hits = sorted(t for t in d["snare"] if s0 <= t < s1 - 0.1)
    crash = [t for t in d["cym"] if max(s0, a.crash) <= t < s1 - 0.1]
    on, n = [[] for _ in CUBES], 0
    for t in hits:
        if any(abs(t - c) < 0.05 for c in crash):
            for v in on:
                v.append(t)
        else:
            on[n % 4].append(t)
            n += 1

    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff, media = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects"), r.find("SequenceMedia")
    turned = right_face(a.layout or Path(a.xsq).parent / "xlights_rgbeffects.xml")
    for m in [m for m in media.findall("Image") if (m.get("path") or "").startswith("CubeDrums/")]:
        media.remove(m)
    ET.SubElement(pals, "ColorPalette").text = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1"
    pal = str(len(pals) - 1)
    snap = lambda t: round(t * 40) * 25                              # noqa: E731
    count = 0
    for k, cube in enumerate(CUBES):
        el = next((e for e in eff if e.get("type") == "model" and e.get("name") == cube), None)
        assert el is not None, f"no row {cube}: run cube_letters.py first"
        spans, t0 = [], snap(s0)
        for j, t in enumerate(on[k]):
            nxt = snap(on[k][j + 1]) if j + 1 < len(on[k]) else snap(s1)
            t = snap(t)
            for stage, p, q in (("idle", t0, t), ("hit", t, min(t + 125, nxt)), ("ring", t + 125, min(t + 275, nxt))):
                if q > p:
                    spans.append((stage, p, q))
            t0 = min(t + 275, nxt)
        if snap(s1) > t0:
            spans.append(("idle", t0, snap(s1)))
        for face in ("Top", "Left", "Right"):
            ref = {}
            for stage in STAGES:
                path = f"CubeDrums/{k + 1}_{face}_{stage}.png"
                im = (top if face == "Top" else side)(SHELLS[k], stage)
                ET.SubElement(ET.SubElement(media, "Image", path=path), "Data").text = png(im, turned if face == "Right" else None)
                ET.SubElement(db, "Effect").text = pic_settings(path)
                ref[stage] = str(len(db) - 1)
            lay = next((x for x in el.findall("SubModelEffectLayer") if x.get("name") == face), None)
            if lay is None:
                lay = ET.SubElement(el, "SubModelEffectLayer", name=face)
            for e in [e for e in lay if "=CubeDrums/" in (db[int(e.get("ref") or 0)].text or "")]:
                lay.remove(e)
            for e in lay:
                assert int(e.get("endTime")) <= snap(s0) or int(e.get("startTime")) >= snap(s1), f"{cube}/{face} is busy"
            for stage, p, q in spans:
                ET.SubElement(lay, "Effect", ref=ref[stage], name="Pictures", startTime=str(p), endTime=str(q), palette=pal)
                count += 1
            lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"cube drums: {len(hits)} hits ({len(crash)} on all four), {count} effects")


if __name__ == "__main__":
    sys.exit(main())
