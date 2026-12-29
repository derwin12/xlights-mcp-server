"""Aerosmith 'Dream On' - native-effect moves for the props, as per-part PLANS (the plan is picked by --model).

Mix for this song: Plasma, Circles, Shape, Fire (hue shifted), Tendril, Butterfly, Ripple, Strobe (the last song ran on
Marquee / Candle / Meteors / Bars / Snowflakes). Quiet parts drift; the drops change neon pairs on every beat; white only on the drop itself. Settings from rob_fx.py / chx_fx.py (mined from the user's own sequences).

    python matrix_scenes.py stories/scenes/dream_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... Group - Presents 11x11 / Group - PixStakes 10x10 / Mega Super Star, Mega Star 30x30 / Group - Pixie Poles 6x50 /
        Group - Pixie Spheres 10x5 / (Md|Lg) 360 Mini Tree Coro 10x10, 10x17 / stars 10x10 /
        "99 Whole House w Matrix (last group)" 1000x400 --overlay

Whole house: the lights cut to black just before each big drop (BLACKOUTS), then a white flash and two colour rings.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import dream_common as C  # noqa: E402
from chx_fx import CIRCLES, FIRE, PLASMA, SHAPE, SHIMMER, STROBE, TWINKLE  # noqa: E402
from dream_common import ACID, AQUA, COLS, FUCH, HOT, LOUD, PARTS, PURP, SUN, TANG, VIO, WHITE, times  # noqa: E402
from rob_fx import BUTTERFLY, ON, RIPPLE, TENDRIL, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "dream_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM = "B_CHOICE_BufferStyle=Per Model Default"
DEF = "B_CHOICE_BufferStyle=Default"
NEON = C.HUES_ALL            # strong contrasts next to each other (whole-house rings)
OFF = 0                                              # each prop starts the cycle at another colour (set in build)


def kind(part):
    return "drop" if part in LOUD else part if part == "outro" else "soft"


def add(s, name, t0, t1, settings, colors, z, buf=PM, fade=(0, 0)):
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def colors(part, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[part]
    k2, k = k, k + OFF
    H = lambda i: C.hue(part, i)                                     # noqa: E731  each loud part has its own neons
    return {"ab": (a, b), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE), "alt": ((a,), (b,))[k2 % 2],
            "neon": (H(k),), "neon2": (H(k), H(k + 1)), "neon3": (H(k), H(k + 1), H(k + 2)),
            "pair": (H(k + 1), H(k + 2))}[spec]


def marks(s, when, a, b, dur):
    c = s.cues
    if when == "span":
        return [(a, b)]
    if when.startswith(("bars", "beats")):
        n = int(when.lstrip("barset") or 1)
        pts = (c.bars_in if when.startswith("bars") else c.beats_in)(a, b - 0.1)[::n]
        pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
        return list(zip(pts, pts[1:] + [b]))
    return [(t, min(b, t + dur)) for t in times(s, when, a, b)]


def run(s, plan, buf=PM):
    for part, (a, b) in PARTS:
        a = max(a, 0.3)
        for mv in plan.get(part, plan[kind(part)]):
            last = -1
            for k, (p, q) in enumerate(marks(s, mv["when"], a, b, mv.get("dur", 1.0))):
                if "dur" in mv:
                    q = min(q, p + mv["dur"])
                if mv.get("every") and k % mv["every"][0] != mv["every"][1]:
                    continue
                p = max(p, last)
                if q - p < 0.08:
                    continue
                last = q
                add(s, mv["fx"], p, q, mv["st"], colors(part, mv.get("cols", "ab"), k), mv.get("z", 0), mv.get("buf", buf),
                    mv.get("fade", (0, 0)))


def M(fx, st, when="span", **kw):
    return dict(fx=fx, st=st, when=when, **kw)


def rip(mv, obj, th, cy="1.0"):
    return RIPPLE.format(d3=0, mv=mv, obj=obj, th=th, cy=cy)


def shape(obj, n=3, size=4, g=25, life=12, th=3):
    return SHAPE.format(obj=obj, cy=50, g=g, life=life, size=size, th=th, n=n)


SLOW = (0.8, 0.8)
SHIM = SHIMMER.format(cy="1.0")
TW = TWINKLE.format(n=8, st=30)
PLAS = PLASMA.format(dens=1, sty=1, sp=40)
PLAS_F = PLASMA.format(dens=2, sty=3, sp=160)
BUT = BUTTERFLY.format(dir="Normal", ch=1, skip=2, sp=10, sty=1)
BUT_F = BUTTERFLY.format(dir="Reverse", ch=2, skip=2, sp=50, sty=2)
TEND = TENDRIL.format(mv="Random", ln=40, sp=8, th=3, tr=1)
CIRC = CIRCLES.format(bounce=1, bub=0, rad=0, n=4, size=4, sp=12)
CIRC_F = CIRCLES.format(bounce=0, bub=0, rad=1, n=5, size=5, sp=28)
FIRE_S = FIRE.format(loc="Bottom", h=45, hue=70)
FIRE_F = FIRE.format(loc="Bottom", h=85, hue=78)
STRB = STROBE.format(n=25, d=4)
BED = M("On", ON.format(a=45, b=45), "bars2", cols="alt", z=-4, fade=(0.5, 0.5))
SPARK = M("Twinkle", TW, cols="w", z=6, fade=SLOW)
BEDH = M("On", ON.format(a=85, b=50), "beats2", cols="neon", z=-4)
PUMP = M("On", ON.format(a=100, b=40), "beats", cols="neon")
HIT = M("Shimmer", SHIM, "span", cols="w", z=9, dur=0.45)          # white only on the drop itself
BREATHE = M("Color Wash", WASH.format(hf=0, vf=0), "bars", fade=(0.9, 0.9))
OUT = [M("Twinkle", TWINKLE.format(n=12, st=45), cols="ab", fade=(0.4, 4.0)), M("On", ON.format(a=40, b=0), cols="alt", z=-4)]

PLANS = {
    "cane": {"soft": [M("Plasma", PLAS, "bars4", fade=SLOW), SPARK],
             "drop": [M("Ripple", rip("Explode", "Circle", 6), "beats2", cols="pair", z=2), BEDH, HIT], "outro": OUT},
    "present": {"soft": [M("Circles", CIRC, "bars4", fade=SLOW), BED],
                "drop": [M("Ripple", rip("Explode", "Square", 3), "beats", cols="pair", z=2), BEDH, HIT],
                "pre1": [M("Shape", shape("Star"), "bars", fade=(0.1, 0.4)), BED], "outro": OUT},
    "stake": {"soft": [M("Butterfly", BUT, "bars4", fade=SLOW), SPARK],
              "verse2": [M("Fire", FIRE_S, fade=SLOW), BED],
              "drop": [M("Ripple", rip("Explode", "Star", 4), "beats2", cols="pair", z=2), BEDH, HIT],
              "drop2": [M("Butterfly", BUT_F, "bars2", cols="neon3"), HIT], "wave3": [M("Fire", FIRE_F), BEDH, HIT],
              "scream": [M("Strobe", STRB, cols="neon3", z=3), PUMP], "outro": OUT},
    "megastar": {"soft": [M("Plasma", PLAS, "bars4", fade=SLOW), SPARK],
                 "drop": [M("Ripple", rip("Explode", "Star", 5), "beats", cols="pair", z=2), BEDH, HIT],
                 "wave1": [M("Ripple", rip("Implode", "Star", 5), "beats2", cols="pair", z=2), BEDH, HIT],
                 "drop3": [M("Ripple", rip("Explode", "Star", 6), "beats", cols="neon2", z=2), BEDH, M("Strobe", STRB, cols="neon3", z=5), HIT],
                 "outro": OUT},
    "topper": {"soft": [M("On", ON.format(a=70, b=70), "bars", cols="alt", fade=(0.8, 0.8)), SPARK], "drop": [PUMP, HIT],
               "scream": [M("Strobe", STRB, cols="neon3", z=3), PUMP], "outro": OUT},
    "pole": {"soft": [M("Tendril", TEND, "bars4", z=2, fade=SLOW), BED],
             "verse2": [M("Fire", FIRE_S, fade=SLOW)], "solo": [M("Butterfly", BUT, "bars4", fade=SLOW), SPARK],
             "drop": [M("Ripple", rip("Explode", "Circle", 5), "beats", cols="pair", z=2), BEDH, HIT],
             "drop2": [M("Circles", CIRC_F, "bars", cols="neon3", z=2), BEDH, HIT], "wave3": [M("Fire", FIRE_F), HIT],
             "drop3": [M("Butterfly", BUT_F, "beats2", cols="neon3"), HIT], "outro": OUT},
    "sphere": {"soft": [BREATHE, SPARK], "drop": [PUMP, HIT], "outro": OUT},
    "minitree": {"soft": [M("Circles", CIRC, "bars4", z=2, fade=SLOW), BED], "verse1": [M("Plasma", PLAS, "bars4", fade=SLOW), SPARK],
                 "break1": [M("Tendril", TEND, "bars4", z=2, fade=SLOW), BED],
                 "drop": [M("Ripple", rip("Explode", "Circle", 4), "beats", cols="neon2", z=2), BEDH, HIT],
                 "drop2": [M("Plasma", PLAS_F, "bars", cols="neon3"), HIT], "wave3": [M("Fire", FIRE_F), BEDH, HIT], "outro": OUT},
}


def house(s):
    """Black out, then hit: flash + two rings (Normal blend). The black is a Color Wash because add_end_fade.py removes
    every Min-blend *On* from this row when it is run again."""
    blend = "T_CHOICE_LayerMethod=Min"
    for t, secs in C.BLACKOUTS.items():
        add(s, "Color Wash", t - secs, t, WASH.format(hf=0, vf=0) + "," + blend, ((0, 0, 0),), 40, DEF)
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width={w1},"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width={w0}")
    for k, t in enumerate(C.KICKS + (71.42,)):                       # 71.42: the first cymbal crash of the drums
        big = t in C.BLACKOUTS
        add(s, "Shockwave", t, t + 1.0, ring.format(w0=8, w1=22 if big else 14), (WHITE, NEON[k % 6]), 30, DEF)
        if big:
            add(s, "On", t, t + 0.4, ON.format(a=100, b=100), (WHITE,), 34, DEF, fade=(0, 0.35))
            add(s, "Shockwave", t + 0.38, t + 1.4, ring.format(w0=8, w1=20), (NEON[(k + 2) % 6], NEON[(k + 4) % 6]), 28, DEF)
    # the scream: rings rush INTO the house, every beat, then every half beat, until it goes black (v4)
    a, b = C.P["scream"]
    st = [(p, q) for p, q in C.steps(s.cues, a, 219.78, 1)] + C.steps(s.cues, 219.78, b - 0.75, 2)
    suck = ring.replace("End_Radius=140", "End_Radius=0").replace("Start_Radius=0", "Start_Radius=140").replace("Accel=2", "Accel=0")
    for k, (p, q) in enumerate(st):
        add(s, "Shockwave", p, q, suck.format(w0=14, w1=8), (C.hue("scream", k), C.hue("scream", k + 1)), 30, DEF)
    s.windows = [(0.0, 0.0)]


def build(s):
    global OFF
    m = MODEL.lower()
    if "whole house" in m:
        return house(s)
    key = ("cane" if "cane" in m else "present" if "present" in m else "stake" if "stake" in m else "pole" if "poles" in m
           else "sphere" if "sphere" in m else "megastar" if "mega" in m else "topper" if "star" in m else "minitree")
    OFF = {"cane": 0, "present": 1, "stake": 2, "megastar": 3, "topper": 4, "pole": 5, "sphere": 1, "minitree": 3}[key]
    OFF += 2 * ("02" in m)
    run(s, PLANS[key], "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
    _ = PURP
