"""Split embedded picture frame series at their holds - user 2026-12-07 ("if a picture is used for multiple frames,
couldn't the picture effect just be lengthened?").

    python scripts/split_picture_holds.py SEQ.xsq [--min-hold 8] [--dry-run]

fit_story_pictures.py draws every moving story picture as one full-matrix frame per 25 ms (<Image><Frame time="25">),
so a sprite that slides in and then sits still for 3 s stores the same frame 120 times (Frosty: 13,993 of 21,107
frames repeat the one before). This cuts each Pictures effect that plays a series into consecutive effects on the
same layer: every run of >= --min-hold identical frames becomes a still picture (one <Data> image, stored once per
file however many effects hold it) stretched over the hold; the frames between holds stay a (shorter) frame series.
A hold on a fully transparent frame becomes a gap (it draws nothing). Each piece keeps the effect's settings with
only the file name changed, so what renders is unchanged. Effects with a fade (T_TEXTCTRL_Fade*) are left whole.
Unreferenced series are pruned. Run after fit_story_pictures.py (and before collapse_layers.py is fine either way).
"""
import argparse
import base64
import hashlib
import io
import re
import xml.etree.ElementTree as ET

from PIL import Image

FRAME_MS = 25


def transparent(b64):
    im = Image.open(io.BytesIO(base64.b64decode(b64)))
    return im.mode in ("RGBA", "LA", "PA") and im.getchannel("A").getextrema()[1] == 0


def plan(frames, min_hold):
    """[(kind, i0, i1)] with kind 'still' / 'move', frames[i0:i1]."""
    runs, i = [], 0
    while i < len(frames):
        j = i
        while j + 1 < len(frames) and frames[j + 1] == frames[i]:
            j += 1
        runs.append((i, j + 1))
        i = j + 1
    segs = []
    for a, b in runs:
        if b - a >= min_hold:
            segs.append(["still", a, b])
        elif segs and segs[-1][0] == "move":
            segs[-1][2] = b
        else:
            segs.append(["move", a, b])
    return [tuple(s) for s in segs]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--min-hold", type=int, default=8, help="frames: shorter holds stay inside the series")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    dbel = r.find("EffectDB")
    db = [e.text or "" for e in dbel]
    dbidx = {t: i for i, t in enumerate(db)}
    media = r.find("SequenceMedia")
    series = {im.get("path"): im for im in media if im.findall("Frame")}
    frames_before = sum(len(im.findall("Frame")) for im in series.values())

    def ref_for(settings):
        if settings not in dbidx:
            ET.SubElement(dbel, "Effect").text = settings
            db.append(settings)
            dbidx[settings] = len(db) - 1
        return str(dbidx[settings])

    stills = {}                                   # frame b64 -> path
    new_images = {}                               # path -> Element
    split_of = {}                                 # series path -> [(kind, i0, i1, path or None)]

    def split(path):
        if path in split_of:
            return split_of[path]
        fr = [f.text or "" for f in series[path].findall("Frame")]
        stem = path[:-4] if path.endswith(".png") else path
        out = []
        segs = plan(fr, a.min_hold)
        if len(segs) == 1 and segs[0][0] == "move":
            split_of[path] = [("move", 0, len(fr), path)]      # no long hold: leave the series as it is
            return split_of[path]
        for kind, i0, i1 in segs:
            if kind == "still":
                b64 = fr[i0]
                if transparent(b64):
                    out.append((kind, i0, i1, None))
                    continue
                if b64 not in stills:
                    p = f"{stem}_h{hashlib.md5(b64.encode()).hexdigest()[:8]}.png"
                    stills[b64] = p
                    node = ET.Element("Image", path=p)
                    ET.SubElement(node, "Data").text = b64
                    new_images[p] = node
                out.append((kind, i0, i1, stills[b64]))
            else:
                p = f"{stem}_m{i0}-{i1}.png"
                if p not in new_images:
                    node = ET.Element("Image", path=p)
                    for t in fr[i0:i1]:
                        ET.SubElement(node, "Frame", time=str(FRAME_MS)).text = t
                    new_images[p] = node
                out.append((kind, i0, i1, p))
        split_of[path] = out
        return out

    n_eff = n_new = n_skip = 0
    for el in r.find("ElementEffects"):
        for lay in list(el.iter("EffectLayer")) + list(el.iter("SubModelEffectLayer")):
            for e in list(lay):
                if e.get("name") != "Pictures" or e.get("ref") is None:
                    continue
                st = db[int(e.get("ref"))]
                m = re.search(r"E_TEXTCTRL_Pictures_Filename=([^,]*)", st)
                if not m or m.group(1) not in series:
                    continue
                path = m.group(1)
                t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
                n = len(series[path].findall("Frame"))
                if "T_TEXTCTRL_Fade" in st or (t1 - t0) != n * FRAME_MS:
                    n_skip += 1
                    continue
                segs = split(path)
                if len(segs) == 1 and segs[0][0] == "move":
                    continue                      # nothing to gain
                pos = list(lay).index(e)
                lay.remove(e)
                k = 0
                for kind, i0, i1, p in segs:
                    if p is None:
                        continue
                    ne = ET.Element("Effect", dict(e.attrib))
                    ne.set("ref", ref_for(st.replace(f"Pictures_Filename={path}", f"Pictures_Filename={p}")))
                    ne.set("startTime", str(t0 + i0 * FRAME_MS))
                    ne.set("endTime", str(t0 + i1 * FRAME_MS))
                    lay.insert(pos + k, ne)
                    k += 1
                n_eff += 1
                n_new += k

    # add the new images, prune series nobody plays any more
    for node in new_images.values():
        media.append(node)
    used = set(re.findall(r"Pictures_Filename=([^,]*)",
                          " ".join(db[int(e.get("ref"))] for e in r.iter("Effect")
                                   if e.get("name") == "Pictures" and e.get("ref") is not None)))
    pruned = [p for p, im in series.items() if p not in used]
    for p in pruned:
        media.remove(series[p])
    frames_after = sum(len(im.findall("Frame")) for im in media)
    print(f"{n_eff} effects split into {n_new} ({n_skip} left whole: fades / length mismatch); "
          f"{len(stills)} distinct stills; frames {frames_before} -> {frames_after}; {len(pruned)} series pruned")
    if not a.dry_run:
        tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
