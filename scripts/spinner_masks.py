"""Shape moments on the Showstopper spinners through an image MASK (user 2026-12-17, Justin Bieber 'Baby': "unique
submodels for the showstopper spinners - perhaps using images masking the pixels?" -> "lets try the mask on this song").

    python scripts/spinner_masks.py SEQ --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml \
        --moment "57.81-60.1:heart:SS Spinner L,SS Spinner M,SS Spinner R:beat" \
        --moment "144.0-147.6:star:SS Spinner L,SS Spinner M,SS Spinner R:hop" ...

Shapes: heart, star, moon, tree - drawn as OUTLINES (a ~9 px band on the 191x191 spinner): the pixels of a spinner sit
on its arms and rings, so a filled shape picks a blob of the centre rings, while an outline reads (checked on a
preview of SS Spinner M, user saw it; the gift outline was not usable and is left out).

Each moment, on each spinner:
  * its submodel effects (add_spinner_submodels' rows) are cut out of [t0, t1] (trimmed / split),
  * layer 1 = a Pictures effect of the shape's mask (white on the outline's own pixels, transparent elsewhere; the
    image is the model's buffer size, so it lands pixel-exact), layer blend "1 is True Unmask": only the outline's
    pixels show what is below,
  * layers 2-3 = the colour under the mask: heart pink/red wash; star white/gold shockwaves on the beats over gold;
    moon ice/silver wash + white twinkle; tree green wash + red/gold/white twinkle (ornaments).
MODE: all = every spinner shows the shape for the whole moment; beat = the shape pulses small/medium/large on the
beats (a beating heart); hop = one spinner per beat, left -> right -> left.
The masks are PNGs in <SequenceMedia> under SpinnerMasks/. The spinners' own (whole-model) layers are cleared first - the pipeline only uses their submodel rows. Backup .premasks.
"""
import argparse
import base64
import io
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import palette_text  # noqa: E402

TAG = "SpinnerMasks"
BAND = 9


def draw_shape(name, n, scale):
    """The shape's filled silhouette on an n x n canvas, `scale` of full size, centred."""
    im = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(im)
    c = n / 2
    f = scale * n / 191

    def P(pts):
        return [(c + (x - 95.5) * f, c + (y - 95.5) * f) for x, y in pts]
    if name == "heart":
        d.polygon(P([(95, 170), (20, 90), (15, 55), (35, 25), (70, 22), (95, 50), (120, 22), (155, 25), (175, 55),
                     (170, 90)]), fill=255)
    elif name == "star":
        import math
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            r = 90 if k % 2 == 0 else 38
            pts.append((95.5 + r * math.cos(a), 97 + r * math.sin(a)))
        d.polygon(P(pts), fill=255)
    elif name == "moon":
        d.ellipse(P([(10, 10), (180, 180)]), fill=255)
        d.ellipse(P([(50, 0), (200, 160)]), fill=0)
    elif name == "tree":
        d.polygon(P([(95, 8), (30, 80), (60, 80), (15, 150), (175, 150), (130, 80), (160, 80)]), fill=255)
        d.rectangle(P([(80, 150), (110, 185)]), fill=255)
    else:
        raise SystemExit(f"unknown shape {name}")
    return im


def mask_png(nodes, w, h, shape, scale):
    sil = draw_shape(shape, max(w, h), scale)
    outer, inner = sil.filter(ImageFilter.MaxFilter(BAND)), sil.filter(ImageFilter.MinFilter(BAND))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    k = 0
    for x, y in nodes:
        if 0 <= x < w and 0 <= y < h and outer.getpixel((x, y)) and not inner.getpixel((x, y)):
            im.putpixel((x, y), (255, 255, 255, 255))
            k += 1
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii"), k


def model_nodes(layout, name):
    m = next((m for m in ET.parse(layout).getroot().iter("model") if m.get("name") == name), None)
    if m is None:
        raise SystemExit(f"no model {name} in {layout}")
    w, h = int(m.get("CustomWidth")), int(m.get("CustomHeight"))
    nodes = []
    for it in (m.get("CustomModelCompressed") or "").split(";"):
        if it:
            p = it.split(",")
            nodes.append((int(p[2]), int(p[1])))
    return nodes, w, h


PIC = ("E_CHECKBOX_Pictures_PixelOffsets=1,E_CHECKBOX_Pictures_WrapX=0,E_CHOICE_Pictures_Direction=none,"
       "E_CHOICE_Scaling=No Scaling,E_SLIDER_PicturesXC=0,E_SLIDER_PicturesYC=0,E_SLIDER_Pictures_EndScale=100,"
       "E_SLIDER_Pictures_StartScale=100,E_TEXTCTRL_Pictures_Filename={f},E_TEXTCTRL_Pictures_FrameRateAdj=1.0,"
       "E_TEXTCTRL_Pictures_Speed=1.0,T_CHOICE_LayerMethod=1 is True Unmask")
WASH = "B_CHOICE_BufferStyle=Default,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0"
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=25,E_SLIDER_Twinkle_Steps=20")
SHOCK = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,"
         "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
         "E_SLIDER_Shockwave_End_Radius=100,E_SLIDER_Shockwave_End_Width=30,E_SLIDER_Shockwave_Start_Radius=1,"
         "E_SLIDER_Shockwave_Start_Width=10")
UNDER = {   # layer 2 (over), layer 3 (base): (effect, settings, colours)
    "heart": [None, ("Color Wash", WASH, ("#FF3CA0", "#E0102A"))],
    "star": [("Shockwave", SHOCK, ("#FFFFFF", "#FFC83C")), ("Color Wash", WASH, ("#A07818",))],
    "moon": [("Twinkle", TWINKLE, ("#FFFFFF",)), ("Color Wash", WASH, ("#48DCFF", "#E8F0FF"))],
    "tree": [("Twinkle", TWINKLE, ("#E0102A", "#FFC83C", "#FFFFFF")), ("Color Wash", WASH, ("#18B848",))],
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--layout", required=True)
    ap.add_argument("--moment", action="append", required=True, help="T0-T1:SHAPE:MODEL,MODEL:all|beat|hop")
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".premasks")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    media = r.find("SequenceMedia")
    if media is None:
        media = ET.SubElement(r, "SequenceMedia")
    for n in [n for n in media.findall("Image") if (n.get("path") or "").startswith(TAG + "/")]:
        media.remove(n)
    beats_el = next(e for e in eff if e.get("type") == "timing" and e.get("name") == "Beats")
    beats = sorted(int(e.get("startTime")) for e in beats_el.iter("Effect"))
    db_idx, pal_idx = {}, {}

    def ref(table, idx, tag, text):
        if text not in idx:
            ET.SubElement(table, tag).text = text
            idx[text] = str(len(table) - 1)
        return idx[text]

    def add(layer, name, t0, t1, settings, colours):
        ET.SubElement(layer, "Effect", ref=ref(db, db_idx, "Effect", settings), name=name, startTime=str(t0),
                      endTime=str(t1), palette=ref(pals, pal_idx, "ColorPalette", palette_text(*colours)))

    snap = lambda t: int(round(t * 40)) * 25  # noqa: E731
    imgs = {}

    def image(model, shape, scale):
        key = (model, shape, scale)
        if key not in imgs:
            nodes, w, h = model_nodes(a.layout, model)
            data, k = mask_png(nodes, w, h, shape, scale)
            path = f"{TAG}/{model.replace(' ', '_')}_{shape}_{int(scale * 100)}.png"
            node = ET.SubElement(media, "Image", path=path)
            ET.SubElement(node, "Data").text = data
            imgs[key] = path
            print(f"  {path}: {k} pixels")
        return imgs[key]

    moments = []
    for spec in a.moment:
        span, shape, models, mode = spec.split(":")
        t0, t1 = (snap(float(v)) for v in span.split("-"))
        moments.append((t0, t1, shape, [m.strip() for m in models.split(",")], mode))
    all_models = sorted({m for *_, ms, _ in moments for m in ms})
    for model in all_models:
        el = next((e for e in eff if e.get("name") == model), None)
        if el is None:
            raise SystemExit(f"no row {model} in the sequence")
        layers = el.findall("EffectLayer")
        for L in layers:              # the pipeline leaves the spinners' own layers empty: they are ours (re-run)
            for e in list(L):
                L.remove(e)
        while len(layers) < 3:
            layers.append(ET.Element("EffectLayer"))
        for L in el.findall("EffectLayer"):
            el.remove(L)
        idx = [i for i, ch in enumerate(list(el)) if ch.tag == "SubModelEffectLayer"]
        at = idx[0] if idx else len(el)
        for j, L in enumerate(layers):
            el.insert(at + j, L)
        mine = [m for m in moments if model in m[3]]
        for t0, t1, shape, ms, mode in mine:
            # cut the spinner's submodel effects out of the moment
            for sl in el.findall("SubModelEffectLayer"):
                for e in list(sl):
                    s, f = int(e.get("startTime")), int(e.get("endTime"))
                    if f <= t0 or s >= t1:
                        continue
                    if s < t0 and f > t1:
                        tail = ET.Element("Effect", dict(e.attrib))
                        tail.set("startTime", str(t1))
                        sl.insert(list(sl).index(e) + 1, tail)
                        e.set("endTime", str(t0))
                    elif s < t0:
                        e.set("endTime", str(t0))
                    elif f > t1:
                        e.set("startTime", str(t1))
                    else:
                        sl.remove(e)
            bt = [b for b in beats if t0 <= b < t1]
            if mode == "all":
                slots = [(t0, t1, 1.0)]
            elif mode == "beat":
                pts = [t0] + [b for b in bt if b > t0 + 50] + [t1]
                slots = [(p, q, (0.6, 0.8, 1.0)[k % 3]) for k, (p, q) in enumerate(zip(pts, pts[1:]))]
            elif mode == "hop":
                pts = [t0] + [b for b in bt if b > t0 + 50] + [t1]
                order = ms + ms[-2:0:-1]
                slots = [(p, q, 1.0) for k, (p, q) in enumerate(zip(pts, pts[1:])) if order[k % len(order)] == model]
            else:
                raise SystemExit(f"unknown mode {mode}")
            for p, q, sc in slots:
                if q - p < 50:
                    continue
                add(layers[0], "Pictures", p, q, PIC.format(f=image(model, shape, sc)), ("#FFFFFF",))
            over, base = UNDER[shape]
            if base:
                add(layers[2], base[0], t0, t1, base[1], base[2])
            if over:
                if over[0] == "Shockwave":
                    pts = [t0] + [b for b in bt if b > t0 + 50] + [t1]
                    for p, q in zip(pts, pts[1:]):
                        add(layers[1], "Shockwave", p, q, over[1], over[2])
                else:
                    add(layers[1], over[0], t0, t1, over[1], over[2])
        for L in layers:                              # keep each layer's effects in time order
            kids = sorted(list(L), key=lambda e: int(e.get("startTime")))
            for e in list(L):
                L.remove(e)
            L.extend(kids)
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{len(moments)} shape moments on {', '.join(all_models)}")


if __name__ == "__main__":
    sys.exit(main())
