"""Stella Lefty 'Boston' - native-effect plans for the props (by --model). Mix for this song: Marquee (railway lamps running),
Wave (telegraph wires), Shape stars, Butterfly, Fireworks in the bridge, Tendrils on the poles, Shimmer in the last chorus."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from boston_common import BLUE, COLS, GOLD, GREEN, ICE, LOUD, PARTS, RED, WHITE  # noqa: E402
from chx_fx import BARS, FIREWORKS, MARQUEE, SHAPE, SHIMMER, TWINKLE  # noqa: E402
from rob_fx import BUTTERFLY, ON, TENDRIL, WASH, WAVE  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "bos_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM, DEF, M, add = R.PM, R.DEF, R.M, R.add
XMAS, COLD = (RED, GREEN, GOLD, WHITE), (ICE, WHITE, BLUE, GOLD)
OFF = 0


def kind(nm):
    return "loud" if nm in LOUD else nm if nm in ("intro", "final") else "soft"


def colors(nm, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[nm]
    k += OFF
    bag = XMAS if nm in LOUD else COLD
    return {"ab": (a, b), "alt": ((a,), (b,))[k % 2], "bag": (bag[k % 4],), "bag2": (bag[k % 4], bag[(k + 1) % 4]),
            "bag3": (bag[k % 4], bag[(k + 1) % 4], bag[(k + 2) % 4])}[spec]


def run(s, plan, buf):
    for nm, (a, b) in PARTS:
        a = max(a, .3)
        for mv in plan[nm] if nm in plan else plan[kind(nm)] if kind(nm) in plan else plan["soft"]:
            last = -1
            for k, (p, q) in enumerate(R.marks(s, mv["when"], a, b, 1.0)):
                p = max(p, last)
                if q - p < .08:
                    continue
                last = q
                add(s, mv["fx"], p, q, mv["st"].replace("{alt}", str(k % 2)), colors(nm, mv.get("cols", "ab"), k), mv.get("z", 0), mv.get("buf", buf), mv.get("fade", (0, 0)))


def marq(band, skip, sp, th=2):
    return MARQUEE.format(alt="{alt}", band=band, skip=skip, sp=sp, th=th)


def shape(obj, n=1, size=3):
    return SHAPE.format(obj=obj, cy=50, g=50, life=40, size=size, th=2, n=n)


SLOW, SOFT = (.8, .8), (.1, .25)
BED = M("On", ON.format(a=45, b=45), "bars4", cols="alt", z=-4, fade=(.7, .7))
SWELL = M("On", ON.format(a=95, b=40), "beats2", cols="bag", z=-4, fade=(0, .15))
SPARK = M("Twinkle", TWINKLE.format(n=7, st=35), cols=(WHITE, GOLD), z=6, fade=SLOW)
QUIET = [M("Twinkle", TWINKLE.format(n=9, st=50), cols="ab", z=2, fade=(1.2, .6)), M("On", ON.format(a=24, b=24), cols="alt", z=-4, fade=(1.2, .6))]
LAST = [M("Shimmer", SHIMMER.format(cy="1.0"), "bars2", cols="ab", z=2, fade=(.6, .8)), M("On", ON.format(a=30, b=30), cols="alt", z=-4, fade=(.6, .8))]
WIRE = M("Wave", WAVE.format(mir=1, fill="Palette", dir="Right to Left", ty="Sine", n=700, th=20, h=60, sp="8.0"), "bars4", cols="ab", z=2, fade=SLOW)
LAMPS = M("Marquee", marq(3, 3, 3), "bars2", cols="ab", z=2, fade=SOFT)
LAMPS_F = M("Marquee", marq(4, 2, 6), "bars", cols="bag3", z=2)
STARS = M("Shape", shape("Star"), "beats2", cols="bag2", z=3)
BOOM = M("Fireworks", FIREWORKS.format(n=30, ex=10), "bars2", cols="bag3", z=3)
FLY = M("Butterfly", BUTTERFLY.format(dir="Normal", ch=2, skip=2, sp=8, sty=1), "bars4", cols="ab", z=2, fade=SLOW)
VINE = M("Tendril", TENDRIL.format(mv="Vert. Zig Zag Return", ln=30, sp=8, th=2, tr=2), "bars2", cols="ab", z=3, fade=SOFT)
BASE = {"intro": QUIET, "final": LAST}
PLANS = {
    "cane": {"soft": [LAMPS, BED], "loud": [LAMPS_F, SWELL], "bridge": [STARS, SWELL]},
    "present": {"soft": [WIRE, BED], "loud": [M("Shape", shape("Present"), "beats2", cols="bag2", z=3), SWELL], "bridge": [LAMPS_F, SWELL]},
    "stake": {"soft": [WIRE, BED], "loud": [STARS, SWELL], "post1": [M("Bars", BARS.format(d3=0, grad=1, dir="expand", n=2, cy="1.0"), "bars", cols="bag2", z=2), SWELL],
              "bridge": [BOOM, SWELL], "v2": [FLY, BED]},
    "megastar": {"soft": [M("Shape", shape("Circle"), "bars", cols="ab", z=3), BED], "loud": [STARS, SWELL], "bridge": [BOOM, SWELL]},
    "topper": {"soft": [BED, SPARK], "loud": [SWELL, SPARK]},
    "pole": {"soft": [VINE, BED], "loud": [LAMPS_F, SWELL], "bridge": [VINE, SWELL]},
    "sphere": {"soft": [M("Color Wash", WASH.format(hf=0, vf=0), "bars2", fade=(.9, .9)), SPARK], "loud": [SWELL, SPARK]},
    "minitree": {"soft": [FLY, BED], "loud": [LAMPS_F, SWELL], "post1": [STARS, SWELL], "post2": [STARS, SWELL], "bridge": [BOOM, SWELL]},
}


def house(s):
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width=18,"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=8")
    for nm, cols in (("ch1", (WHITE, GOLD)), ("post1", (RED, WHITE)), ("ch2", (GREEN, WHITE)), ("bridge", (GOLD, RED))):
        t = min(s.cues.beats, key=lambda b: abs(b - C.P[nm][0]))
        add(s, "Shockwave", t, t + 1.2, ring, cols, 30, DEF)
    s.windows = [(0.0, 0.0)]


def build(s):
    global OFF
    m = MODEL.lower()
    if "whole house" in m:
        return house(s)
    key = ("cane" if "cane" in m else "present" if "present" in m else "stake" if "stake" in m else "pole" if "pole" in m
           else "sphere" if "sphere" in m else "megastar" if "mega" in m else "topper" if "star" in m else "minitree")
    OFF = {"cane": 0, "present": 1, "stake": 2, "megastar": 3, "topper": 2, "pole": 3, "sphere": 1, "minitree": 2}[key] + ("02" in m)
    run(s, {**BASE, **PLANS[key]}, "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
