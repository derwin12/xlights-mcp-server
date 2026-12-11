"""Make a story row's Pictures effects play right on any matrix size, without a video (user 2026-12-07 idea).

matrix_scenes writes pixel-exact Pictures effects: a cropped sprite, 'No Scaling' + 'Offsets In Pixels', sometimes
sliding (direction 'vector') or zooming (Start/End Scale). On someone else's bigger/smaller matrix the sprites stay
small and misplaced - that is why story_to_video_layer.py bakes each story row into a .mov. This instead redraws every
Pictures effect on a full-buffer transparent canvas and sets 'Scale To Fit', so xLights stretches the whole frame to
whatever matrix it lands on:

  * a still picture   -> one W x H PNG with the sprite where xLights put it (offsets 0, exact on our own matrix)
  * a slide / hop / zoom -> an embedded frame series (<Image><Frame time=..>png</Frame>...), one W x H frame per
    sequence frame of the effect, each frame the sprite where xLights drew it at that frame. ('Scale To Fit' skips
    Start/End Scale and percent offsets move in whole 1% steps, so the motion is drawn into the frames instead.)
    xLights plays a frame series spread across the effect: frame k on the effect's k-th frame.

Placement follows src-core/effects/PicturesEffect.cpp (NONE / resolved VECTOR, no wrap): sprite left
= xoff - (iw - W) / 2, top = H - (H + ih) / 2 - yoff (C++ integer division), vector offsets
round(pos * (end - start)) + start with pos = k / (N - 1), zoom int(s0 + (s1 - s0) * pos) % of the sprite (point
sampled when enlarging, filtered when shrinking - like xlImage::Rescale; the filtered shrink is approximate).

    python scripts/fit_story_pictures.py SEQ.xsq [--models "Matrix - 2R" "AA Mega Tree" ...]
        [--size "MODEL=WxH" ...] [--layout <show>/xlights_rgbeffects.xml]

Close the sequence in xLights first. Default rows: every model row with pixel-exact MatrixScenes pictures or a story
video layer (singing-face matrices too - nothing is baked, so the face stays live). Sizes come from the layout next to
the sequence (Matrix, Tree, Custom models); --size overrides. A row still carrying a story video is un-videoed first
(story_to_video_layer.unvideo). Only enabled Pictures effects with pixel offsets change; Morph/Shockwave/etc. already
size to the buffer. Re-running is safe (converted effects are skipped). Afterwards unused video EffectDB entries and
unused MatrixScenes sprites are pruned. Backs up as .prefit. Run check_xsq_refs.py after.
"""
import argparse
import base64
import hashlib
import io
import math
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def cdiv(a: int, b: int) -> int:
    """C++ integer division (truncates toward zero)."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def settings(s: str) -> dict:
    out = {}
    for part in s.split(","):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k] = v
    return out


def png_b64(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def rescale(im: Image.Image, w: int, h: int) -> Image.Image:
    if (w, h) == im.size:
        return im
    # xlImage::Rescale: point sample when enlarging an axis, filtered when shrinking
    if w >= im.width and h >= im.height:
        return im.resize((w, h), Image.NEAREST)
    if w <= im.width and h <= im.height:
        return im.resize((w, h), Image.BICUBIC)
    return im.resize((w, im.height), Image.NEAREST if w >= im.width else Image.BICUBIC) \
             .resize((w, h), Image.NEAREST if h >= im.height else Image.BICUBIC)


def draw(sprite: Image.Image, W: int, H: int, xoff: int, yoff: int) -> Image.Image:
    """The sprite on a transparent W x H canvas where PicturesEffect NONE puts it."""
    iw, ih = sprite.size
    left = xoff - cdiv(iw - W, 2)
    top = H - (H + ih) // 2 - yoff
    a = np.array(sprite)
    c = np.zeros((H, W, 4), np.uint8)
    x0, y0 = max(0, -left), max(0, -top)
    x1, y1 = min(iw, W - left), min(ih, H - top)
    if x1 > x0 and y1 > y0:
        src = a[y0:y1, x0:x1]
        dst = c[top + y0:top + y1, left + x0:left + x1]
        m = src[..., 3] > 1
        dst[m] = src[m]
    return Image.fromarray(c, "RGBA")


def cround(v: float) -> int:
    """std::round: halves away from zero (Python's round() goes to even)."""
    return int(math.floor(abs(v) + 0.5)) * (1 if v >= 0 else -1)


def positions(n: int) -> list[float]:
    """RenderBuffer::GetEffectTimeIntervalPosition(1) for each of the effect's n frames (float32 like C++)."""
    if n <= 1:
        return [0.0] * n
    f = np.float32
    return [float(min(f(1), f(k) / (f(n) - f(1)))) for k in range(n)]


def layout_sizes(layout: Path) -> dict[str, tuple[int, int]]:
    """Default render buffer W x H of every Matrix / Tree / Custom model in the layout."""
    out = {}
    for m in ET.parse(layout).getroot().iter("model"):
        kind = m.get("DisplayAs", "")
        try:
            if kind == "Custom":
                out[m.get("name")] = (int(m.get("CustomWidth")), int(m.get("CustomHeight")))
                continue
            strings = int(m.get("NumStrings", "1"))
            strands = max(1, int(m.get("StrandsPerString", "1")))
            nodes = int(m.get("NodesPerString", "0"))
        except (TypeError, ValueError):
            continue
        lines, per_line = strings * strands, nodes // strands
        if kind == "Matrix":
            out[m.get("name")] = (lines, per_line) if m.get("Vertical") == "true" else (per_line, lines)
        elif kind.startswith("Tree"):
            out[m.get("name")] = (lines, per_line)
    return out


def story_rows(root) -> list[str]:
    """Model rows with pixel-exact MatrixScenes Pictures, or with a story video layer on top."""
    db, rows = root.find("EffectDB"), []
    for el in root.find("ElementEffects"):
        if el.get("type") != "model":
            continue
        for e in el.iter("Effect"):
            s = db[int(e.get("ref"))].text or "" if e.get("ref") else ""
            if (e.get("name") == "Pictures" and "MatrixScenes/" in s and "Pictures_PixelOffsets=1" in s) \
                    or "X_Effect_Description=Story video" in s:
                rows.append(el.get("name"))
                break
    return rows


def prune(root):
    """Drop EffectDB entries nothing uses that name a video (old story .mov files - map_sequence and packaging would
    still copy them) and MatrixScenes pictures nothing uses (the sprites the full-buffer pictures replaced)."""
    db, eff, media = root.find("EffectDB"), root.find("ElementEffects"), root.find(".//SequenceMedia")
    nodes = [e for e in eff.iter("Effect") if e.get("ref") is not None]
    used = {int(e.get("ref")) for e in nodes}
    entries = list(db)
    keep = [i for i, x in enumerate(entries) if i in used or "Video_Filename=" not in (x.text or "")]
    if len(keep) < len(entries):
        remap = {old: new for new, old in enumerate(keep)}
        for x in entries:
            db.remove(x)
        for i in keep:
            db.append(entries[i])
        for e in nodes:
            e.set("ref", str(remap[int(e.get("ref"))]))
    pics = set()
    live = list(db)
    for i in {int(e.get("ref")) for e in nodes}:
        for v in re.findall(r"E_TEXTCTRL_Pictures_Filename=([^,]*)", live[i].text or ""):
            pics.add(v)
    gone = [n for n in media.findall("Image") if n.get("path", "").startswith("MatrixScenes/") and n.get("path") not in pics]
    for n in gone:
        media.remove(n)
    return len(entries) - len(keep), len(gone)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--models", nargs="+", help="story rows to convert (default: every row with pixel-exact "
                                                "MatrixScenes pictures or a story video layer)")
    ap.add_argument("--size", nargs="*", default=[], help='"MODEL=WxH" buffer size (default: from the layout)')
    ap.add_argument("--layout", type=Path, help="xlights_rgbeffects.xml (default: next to the sequence)")
    args = ap.parse_args()

    shutil.copy(args.xsq, args.xsq.with_name(args.xsq.name + ".prefit"))
    models = args.models or story_rows(ET.parse(args.xsq).getroot())
    if not models:
        print("no story rows")
        return
    sizes = layout_sizes(args.layout or args.xsq.parent / "xlights_rgbeffects.xml")
    for s in args.size:
        m, wh = s.rsplit("=", 1)
        w, h = wh.lower().split("x")
        sizes[m] = (int(w), int(h))
    missing = [m for m in models if m not in sizes]
    if missing:
        sys.exit("no size for " + ", ".join(missing) + ' - give --size "MODEL=WxH"')

    # rows still carrying a story video: take it off first (Video + Off layers out, story effects back on)
    import story_to_video_layer as svl
    r0 = ET.parse(args.xsq).getroot()
    db0 = r0.find("EffectDB")
    videoed = [el.get("name") for el in r0.find("ElementEffects")
               if el.get("type") == "model" and el.get("name") in models
               and any(svl.is_video_layer(lay, db0) for lay in el.findall("EffectLayer"))]
    if videoed:
        svl.unvideo(args.xsq, videoed)

    tree = ET.parse(args.xsq)
    r = tree.getroot()
    frame_ms = int(re.match(r"\d+", r.find("head/sequenceTiming").text).group())
    db, eff, media = r.find("EffectDB"), r.find("ElementEffects"), r.find(".//SequenceMedia")
    images = {}
    for node in media.findall("Image"):
        d = node.find("Data")
        if d is not None:
            images[node.get("path")] = d.text
    new_images: dict[str, Image.Image | list[Image.Image]] = {}
    new_ref: dict[tuple, str] = {}
    sprite_cache: dict[str, Image.Image] = {}

    def sprite(path):
        if path not in sprite_cache:
            if path not in images:
                raise KeyError(f"picture {path} is not embedded in the sequence")
            sprite_cache[path] = Image.open(io.BytesIO(base64.b64decode(images[path]))).convert("RGBA")
        return sprite_cache[path]

    for model in models:
        W, H = sizes[model]
        el = next((x for x in eff if x.get("type") == "model" and x.get("name") == model), None)
        if el is None:
            print(f"{model}: no row - skipped")
            continue
        slug = re.sub(r"[^a-z0-9]+", "_", model.lower()).strip("_")
        n_still = n_anim = n_skip = 0
        for lay in el.iter():
            if lay.tag not in ("EffectLayer",):
                continue
            for e in lay.findall("Effect"):
                if e.get("name") != "Pictures" or e.get("ref") is None:
                    continue
                text = db[int(e.get("ref"))].text or ""
                st = settings(text)
                if ("X_Effect_RenderDisabled" in st or st.get("E_CHECKBOX_Pictures_PixelOffsets") != "1"
                        or st.get("E_CHOICE_Scaling", "No Scaling") != "No Scaling"
                        or st.get("E_CHOICE_Pictures_Direction", "none") not in ("none", "vector")
                        or st.get("E_CHECKBOX_Pictures_WrapX", "0") != "0"
                        or st.get("E_TEXTCTRL_Pictures_Speed", "1.0") not in ("1", "1.0")
                        or st.get("E_TEXTCTRL_Pictures_FrameRateAdj", "1.0") not in ("1", "1.0")):
                    n_skip += 1
                    continue
                path = st["E_TEXTCTRL_Pictures_Filename"]
                vec = st.get("E_CHOICE_Pictures_Direction") == "vector"
                xs, ys = int(st.get("E_SLIDER_PicturesXC", 0)), int(st.get("E_SLIDER_PicturesYC", 0))
                xe = int(st.get("E_SLIDER_PicturesEndXC", xs)) if vec else xs
                ye = int(st.get("E_SLIDER_PicturesEndYC", ys)) if vec else ys
                s0, s1 = int(st.get("E_SLIDER_Pictures_StartScale", 100)), int(st.get("E_SLIDER_Pictures_EndScale", 100))
                still = (xs, ys) == (xe, ye) and s0 == s1 == 100
                t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
                n = (t1 - 1) // frame_ms - t0 // frame_ms + 1
                base = Path(path).stem
                if still:
                    key = (path, W, H, xs, ys)
                    name = f"MatrixScenes/fit_{slug}/{base}_{xs}_{ys}.png"
                else:
                    key = (path, W, H, xs, ys, xe, ye, s0, s1, n)
                    h = hashlib.md5(repr(key).encode()).hexdigest()[:8]
                    name = f"MatrixScenes/fit_{slug}/{base}_{h}.png"
                if name not in new_images:
                    sp = sprite(path)
                    if still:
                        new_images[name] = draw(sp, W, H, xs, ys)
                    else:
                        frames = []
                        for pos in positions(n):
                            im = sp
                            if s0 != 100 or s1 != 100:
                                cs = int(s0 + (s1 - s0) * pos)
                                im = rescale(sp, max(1, sp.width * cs // 100), max(1, sp.height * cs // 100))
                            xo = cround(pos * (xe - xs)) + xs
                            yo = cround(pos * (ye - ys)) + ys
                            frames.append(draw(im, W, H, xo, yo))
                        new_images[name] = frames
                st2 = dict(st)
                for k in ("E_SLIDER_PicturesEndXC", "E_SLIDER_PicturesEndYC"):
                    st2.pop(k, None)
                st2.update({
                    "E_CHECKBOX_Pictures_PixelOffsets": "0",
                    "E_CHOICE_Pictures_Direction": "none",
                    "E_CHOICE_Scaling": "Scale To Fit",
                    "E_SLIDER_PicturesXC": "0",
                    "E_SLIDER_PicturesYC": "0",
                    "E_SLIDER_Pictures_StartScale": "100",
                    "E_SLIDER_Pictures_EndScale": "100",
                    "E_TEXTCTRL_Pictures_Filename": name,
                })
                new_text = ",".join(f"{k}={v}" for k, v in st2.items())
                if new_text not in new_ref:
                    ET.SubElement(db, "Effect").text = new_text
                    new_ref[new_text] = str(len(db) - 1)
                e.set("ref", new_ref[new_text])
                if still:
                    n_still += 1
                else:
                    n_anim += 1
        print(f"{model} {W}x{H}: {n_still} still, {n_anim} drawn motion, {n_skip} left alone")

    for node in media.findall("Image"):
        if node.get("path") in new_images:
            media.remove(node)
    for name, im in new_images.items():
        node = ET.SubElement(media, "Image", path=name)
        if isinstance(im, list):
            for fr in im:
                f = ET.SubElement(node, "Frame", time=str(frame_ms))
                f.text = png_b64(fr)
        else:
            ET.SubElement(node, "Data").text = png_b64(im)
    print(f"{sum(1 for v in new_images.values() if not isinstance(v, list))} still pictures, "
          f"{sum(1 for v in new_images.values() if isinstance(v, list))} frame series embedded")
    n_db, n_pic = prune(r)
    if n_db or n_pic:
        print(f"pruned {n_db} unused video entries, {n_pic} unused sprites")
    ET.indent(tree, space="    ")
    with open(args.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
