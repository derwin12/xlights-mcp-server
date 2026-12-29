"""'That Time Of Year' - native-effect plans for the props (by --model). Mix for this song: Ripple objects (trees, presents,
stars), Kaleidoscope quilts, Bars ribbons, bouncing Circles (baubles), rising Meteors (sparks off the fire), Twinkle."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from adv_common import COLS, EMBER, FLAME, LIME, LOUD, MINT, ORCHID, PARTS, PLUM, SKY, STRAW, WHITE  # noqa: E402
from chx_fx import BARS, CIRCLES, METEORS, TWINKLE  # noqa: E402
from rob_fx import KALEIDO, ON, RIPPLE, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "adv_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM, DEF, M, add = R.PM, R.DEF, R.M, R.add
BAG = (EMBER, SKY, LIME, ORCHID, STRAW, MINT)
OFF = 0


def kind(nm):
    return "loud" if nm in LOUD and nm != "outro" else nm if nm in ("intro", "slow", "outro") else "soft"


def colors(nm, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[nm]
    k += OFF
    return {"ab": (a, b), "w": (WHITE,), "straw": (STRAW,), "alt": ((a,), (b,))[k % 2], "bag": (BAG[k % 6],),
            "bag2": (BAG[k % 6], BAG[(k + 3) % 6]), "bag3": (BAG[k % 6], BAG[(k + 2) % 6], BAG[(k + 4) % 6]),
            "fire": (EMBER, FLAME)}[spec]


def run(s, plan, buf):
    for nm, (a, b) in PARTS:
        a = max(a, .5)
        for mv in plan.get(nm, plan.get(kind(nm), plan["soft"])):
            last = -1
            for k, (p, q) in enumerate(R.marks(s, mv["when"], a, b, 1.0)):
                p = max(p, last)
                if q - p < .08:
                    continue
                last = q
                add(s, mv["fx"], p, q, mv["st"], colors(nm, mv.get("cols", "ab"), k), mv.get("z", 0), mv.get("buf", buf), mv.get("fade", (0, 0)))


def rip(obj, cy="1.0", mv="Explode", th=4):
    return RIPPLE.format(d3=0, mv=mv, obj=obj, th=th, cy=cy)


SLOW, SOFT = (.8, .8), (.15, .25)
BED = M("On", ON.format(a=45, b=45), "bars4", cols="alt", z=-4, fade=(.7, .7))
SWELL = M("On", ON.format(a=95, b=40), "beats2", cols="bag", z=-4, fade=(0, .15))
SPARK = M("Twinkle", TWINKLE.format(n=7, st=35), cols="straw", z=6, fade=SLOW)
QUIET = [M("Twinkle", TWINKLE.format(n=10, st=50), cols="ab", z=2, fade=(1.5, .6)), M("On", ON.format(a=22, b=22), cols="alt", z=-4, fade=(1.5, .6))]
NIGHT = [M("Twinkle", TWINKLE.format(n=8, st=45), cols=(WHITE, SKY), z=2, fade=SLOW), M("Color Wash", WASH.format(hf=0, vf=0), "bars2", cols=(SKY, PLUM), z=-4, fade=(.9, .9))]
OUT = [M("Twinkle", TWINKLE.format(n=12, st=40), cols="bag3", z=2, fade=(.2, 1.4)), SWELL]
QUILT = M("Kaleidoscope", KALEIDO.format(ty="6-Fold", rot=20, size=10), "bars4", z=2, fade=SLOW)
BALLS = CIRCLES.format(bounce=1, bub=0, rad=0, n=4, size=4, sp=12)
BALLS_F = CIRCLES.format(bounce=1, bub=0, rad=0, n=6, size=5, sp=24)
RIBBON = BARS.format(d3=0, grad=0, dir="H-expand", n=2, cy="1.0")
RIB_UP = BARS.format(d3=0, grad=1, dir="up", n=2, cy="1.0")
SPARKS = METEORS.format(dir="Up", n=8, ln=18, sp=16)
BASE = {"intro": QUIET, "slow": NIGHT, "outro": OUT}

PLANS = {
    "cane": {"soft": [M("Meteors", SPARKS, "bars4", cols="fire", z=2, fade=SLOW), BED],
             "loud": [M("Bars", RIB_UP, "beats2", cols="bag2", z=2, fade=SOFT), SWELL]},
    "present": {"soft": [M("Bars", RIBBON, "bars2", cols="ab", z=2, fade=SOFT), BED], "loud": [M("Ripple", rip("Present"), "bars", cols="bag2", z=2), SWELL]},
    "stake": {"soft": [M("Circles", BALLS, "bars4", cols="bag3", z=2, fade=SLOW), BED], "loud": [M("Ripple", rip("Tree"), "bars", cols="bag2", z=2), SWELL],
              "final": [M("Circles", BALLS_F, "bars", cols="bag3", z=2, fade=SOFT), SWELL]},
    "megastar": {"soft": [QUILT, BED], "loud": [M("Ripple", rip("Star"), "beats2", cols="bag2", z=2), SWELL]},
    "topper": {"soft": [BED, SPARK], "loud": [SWELL, SPARK]},
    "pole": {"soft": [M("Circles", BALLS, "bars4", cols="bag2", z=2, fade=SLOW), BED],
             "loud": [M("Meteors", SPARKS, "bars", cols="bag2", z=2, fade=SOFT), SWELL], "final": [M("Bars", RIB_UP, "beats2", cols="bag2", z=2), SPARK]},
    "sphere": {"soft": [M("Color Wash", WASH.format(hf=0, vf=0), "bars2", fade=(.9, .9)), SPARK], "loud": [SWELL, SPARK]},
    "minitree": {"soft": [M("Meteors", SPARKS, "bars2", cols="ab", z=2, fade=SLOW), BED], "loud": [M("Circles", BALLS_F, "bars", cols="bag3", z=2, fade=SOFT), SWELL],
                 "v2": [QUILT, SWELL], "final": [M("Ripple", rip("Star"), "beats2", cols="bag2", z=2), SWELL]},
}


def house(s):
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width=18,"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=8")
    for nm, cols in (("ride", (MINT, STRAW)), ("v2", (ORCHID, LIME)), ("v4", (SKY, WHITE)), ("final", (WHITE, FLAME))):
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
    OFF = {"cane": 0, "present": 1, "stake": 2, "megastar": 3, "topper": 4, "pole": 5, "sphere": 2, "minitree": 3}[key] + 2 * ("02" in m)
    run(s, {**BASE, **PLANS[key]}, "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
