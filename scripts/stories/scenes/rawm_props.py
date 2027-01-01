"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - native-effect moves for the props, as per-part PLANS (by --model).

Mix for this song (bouncy): Circles with Bounce, Bars bouncing up / expanding, Wave (bounce), Kaleidoscope, Liquid
fountains, Fireworks in the last run, Meteors rising in the rises, Shimmer / On pumps on the beat (Dream On ran Plasma /
Fire / Tendril / Butterfly / Ripple / Strobe). Quiet parts drift in the song's pairs; the drops change colour on every
beat; white only on the drop itself.

    python matrix_scenes.py stories/scenes/rawm_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... Group - Presents 11x11 / Group - PixStakes 10x10 / Mega Super Star, Mega Star 30x30 / Group - Pixie Poles 6x50 /
        Group - Pixie Spheres 10x5 / (Md|Lg) 360 Mini Tree Coro 10x10, 10x17 / stars 10x10 /
        "99 Whole House w Matrix (last group)" 1000x400 --overlay

Whole house: one ring sweep on each drop's first beat, a second ring in the next colour pair (Normal blend).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import rawm_common as C  # noqa: E402
from chx_fx import BARS, CIRCLES, FIREWORKS, LIQUID, METEORS, SHIMMER, TWINKLE  # noqa: E402
from rawm_common import AQUA, COLS, FLAM, LEMON, LOUD, MANGO, PALM, PARTS, VIO, WHITE, times  # noqa: E402
from rob_fx import KALEIDO, ON, WASH, WAVE  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "rawm_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM = "B_CHOICE_BufferStyle=Per Model Default"
DEF = "B_CHOICE_BufferStyle=Default"
NEON = (FLAM, AQUA, LEMON, VIO, MANGO, PALM)          # strong contrasts next to each other
OFF = 0


def kind(part):
    return "drop" if part in LOUD else "rise" if part.startswith("rise") else part if part == "outro" else "soft"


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
    return {"ab": (a, b), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE), "alt": ((a,), (b,))[k2 % 2],
            "neon": (NEON[k % 6],), "neon2": (NEON[k % 6], NEON[(k + 2) % 6]), "neon3": (NEON[k % 6], NEON[(k + 2) % 6], NEON[(k + 4) % 6]),
            "pair": (NEON[k % 6], NEON[(k + 3) % 6]), "police": ((C.POLICE_R,), (C.POLICE_B,))[k2 % 2]}[spec]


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




SLOW = (0.8, 0.8)
SHIM = SHIMMER.format(cy="1.0")
TW = TWINKLE.format(n=8, st=30)
BOUNCE = CIRCLES.format(bounce=1, bub=0, rad=0, n=4, size=4, sp=14)
BOUNCE_F = CIRCLES.format(bounce=1, bub=0, rad=0, n=6, size=5, sp=30)
BUBBLES = CIRCLES.format(bounce=0, bub=1, rad=0, n=5, size=3, sp=10)
BARS_UP = BARS.format(d3=0, grad=1, dir="up", n=3, cy="1.0")
BARS_EXP = BARS.format(d3=0, grad=0, dir="expand", n=2, cy="1.0")
BARS_DN = BARS.format(d3=1, grad=0, dir="down", n=4, cy="2.0")
WAVE_B = WAVE.format(mir=1, fill="Palette", dir="Right to Left", ty="Sine", n=2, th=50, h=60, sp="12.00")
WAVE_F = WAVE.format(mir=0, fill="Palette", dir="Left to Right", ty="Sine", n=3, th=70, h=80, sp="25.00")
KAL = KALEIDO.format(ty="6-Fold", rot=20, size=8)
LIQ = LIQUID
FW = FIREWORKS.format(n=12, ex=20)
MET_UP = METEORS.format(dir="Up", n=10, ln=25, sp=25)
BED = M("On", ON.format(a=45, b=45), "bars2", cols="alt", z=-4, fade=(0.5, 0.5))
SPARK = M("Twinkle", TW, cols="w", z=6, fade=SLOW)
BEDH = M("On", ON.format(a=85, b=50), "beats2", cols="neon", z=-4)
PUMP = M("On", ON.format(a=100, b=30), "beats", cols="neon")
HIT = M("Shimmer", SHIM, "span", cols="w", z=9, dur=0.45)
BREATHE = M("Color Wash", WASH.format(hf=0, vf=0), "bars", fade=(0.9, 0.9))
RISE = [M("Meteors", MET_UP, "bars", cols="neon2", z=2), M("On", ON.format(a=20, b=90), "bars2", cols="neon", z=-4)]
OUT = [M("Twinkle", TWINKLE.format(n=12, st=45), cols="ab", fade=(0.4, 3.0)), M("On", ON.format(a=40, b=0), cols="alt", z=-4)]
SIREN = M("On", ON.format(a=100, b=60), "beats", cols="police")   # the police lights (GTA 6 touch, user 2026-12-22)
LAST_FW = [M("Fireworks", FW, "bars", cols="neon3", z=3), BEDH]

PLANS = {
    "cane": {"soft": [M("Wave", WAVE_B, "bars4", fade=SLOW), SPARK], "rise": RISE,
             "drop": [M("Bars", BARS_UP, "beats", cols="pair", z=2), BEDH, HIT], "lastrun": LAST_FW + [HIT], "outro": OUT},
    "present": {"soft": [M("Circles", BUBBLES, "bars4", fade=SLOW), BED], "rise": RISE,
                "drop": [M("Bars", BARS_EXP, "beats", cols="pair", z=2), BEDH, HIT], "outro": OUT},
    "stake": {"soft": [M("Circles", BOUNCE, "bars4", fade=SLOW), SPARK], "rise": RISE,
              "drop": [M("Circles", BOUNCE_F, "bars", cols="neon3", z=2), PUMP, HIT],
              "drop2": [M("Wave", WAVE_F, "bars", cols="neon2"), BEDH, HIT], "lastrun": LAST_FW, "outro": OUT},
    "megastar": {"soft": [M("Kaleidoscope", KAL, "bars4", fade=SLOW), SPARK], "rise": RISE,
                 "drop": [M("Bars", BARS_EXP, "beats", cols="pair", z=2), BEDH, HIT],
                 "drop2": [M("Kaleidoscope", KAL, "beats2", cols="neon3", z=2), PUMP, HIT], "lastrun": LAST_FW + [HIT], "outro": OUT},
    "topper": {"soft": [M("On", ON.format(a=70, b=70), "bars", cols="alt", fade=(0.8, 0.8)), SPARK], "rise": RISE,
               "drop": [PUMP, HIT], "outro": OUT},
    "pole": {"soft": [M("Liquid", LIQ, "bars4", z=2, fade=SLOW), BED], "rise": RISE,
             "drop": [M("Bars", BARS_DN, "beats", cols="pair", z=2), BEDH, HIT],
             "drop2": [M("Liquid", LIQ, "bars", cols="neon3", z=2), PUMP, HIT], "lastrun": LAST_FW, "outro": OUT},
    "sphere": {"soft": [BREATHE, SPARK], "rise": [SIREN], "drop": [PUMP, HIT], "outro": OUT},
    "minitree": {"soft": [M("Circles", BOUNCE, "bars4", z=2, fade=SLOW), BED], "rise": RISE,
                 "verse2": [M("Kaleidoscope", KAL, "bars4", fade=SLOW), SPARK],
                 "drop": [M("Bars", BARS_UP, "beats", cols="neon2", z=2), BEDH, HIT],
                 "drop2": [M("Wave", WAVE_F, "bars", cols="neon3"), HIT], "lastrun": LAST_FW, "outro": OUT},
}


def house(s):
    """One white-and-colour ring sweep over the whole house on each drop's first beat (Normal blend)."""
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width={w1},"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width={w0}")
    for k, (a, _) in enumerate(C.HOOKS):
        add(s, "Shockwave", a, a + 1.0, ring.format(w0=8, w1=20), (WHITE, NEON[k % 6]), 30, DEF)
        add(s, "Shockwave", a + 0.45, a + 1.5, ring.format(w0=8, w1=16), (NEON[(k + 2) % 6], NEON[(k + 4) % 6]), 28, DEF)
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
    _ = (times, LOUD)
