"""U2 'New Year's Day' - native-effect plans for the props (by --model). Mix for this song: Plasma and Color Wash (northern lights),
Fill (the years filling up), Fire (the red sky), Lightning (the wall breaks), Meteors up and Fireworks (rockets), Circles, Ripple,
Strobe at midnight, Spirograph. The whole house: rings on 2027 and the finale, and the gold MIDNIGHT LINE that crosses the
house from right to left each time a city on the garage door turns 2027.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from chx_fx import BARS, CIRCLES, FIRE, FIREWORKS, METEORS, PLASMA, SHAPE, SHIMMER, STROBE, TWINKLE  # noqa: E402
from nyd_common import COLS, CORAL, CRIM, FROST, GOLD, LOUD, PARTS, TEAL, VIOLET, WHITE  # noqa: E402
from rob_fx import LIGHTNING, ON, RIPPLE, SPIRO, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "nyd_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM, DEF, M, add = R.PM, R.DEF, R.M, R.add
PARTY, COLD, RED = (GOLD, VIOLET, TEAL, CRIM), (TEAL, FROST, VIOLET, WHITE), (CRIM, WHITE, CORAL, GOLD)
OFF = 0
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,E_CHOICE_Fill_Direction={d},E_SLIDER_Fill_Band_Size={band},"
        "E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Position=100,E_SLIDER_Fill_Skip_Size={skip},E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|"
        "Type=Ramp|Min=0.00|Max=100.00|P1={p1}.00|P2={p2}.00|RV=TRUE|")


def kind(nm):
    return "loud" if nm in LOUD else "quiet" if nm in ("intro", "riff", "tour") else nm if nm == "dawn" else "soft"


def bag_of(nm):
    return RED if nm in ("v2", "v3") else PARTY if nm in LOUD else (CORAL, GOLD, VIOLET, WHITE) if nm == "dawn" else COLD


def colors(nm, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[nm]
    k += OFF
    bag = bag_of(nm)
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


SLOW, SOFT = (.8, .8), (.1, .25)


def fill(d, when, cols, band=0, skip=0, z=2, fade=(.05, .4), p=(0, 100), **kw):
    return M("Fill", FILL.format(d=d, band=band, skip=skip, p1=p[0], p2=p[1]), when, cols=cols, z=z, fade=fade, **kw)


def meteors(d, when, cols, n=8, ln=25, sp=14, z=2, **kw):
    return M("Meteors", METEORS.format(dir=d, n=n, ln=ln, sp=sp), when, cols=cols, z=z, fade=(.1, .2), **kw)


def shape(obj, n=1, size=3):
    return M("Shape", SHAPE.format(obj=obj, cy=50, g=50, life=40, size=size, th=2, n=n), "beats2", cols="bag2", z=3)


# beds run on without a break: long fades on 4-bar beds made the whole yard blink dark together (v4)
JOIN = (.12, .12)
GLOW = M("Color Wash", WASH.format(hf=0, vf=0), "bars4", cols="bag2", z=-4, fade=JOIN)
DIM = M("On", ON.format(a=26, b=26), "bars4", cols="alt", z=-5, fade=JOIN)
PUMP = M("On", ON.format(a=95, b=45), "beats2", cols="bag", z=-4, fade=(0, .1))
AURORA = M("Plasma", PLASMA.format(dens=1, sty=1, sp=6), "span", cols=(TEAL, VIOLET, (0, 60, 110)), z=1, fade=SLOW)
STARS = M("Twinkle", TWINKLE.format(n=8, st=60), cols=(WHITE, FROST), z=4, fade=(1.2, .8))
SPARK = M("Twinkle", TWINKLE.format(n=7, st=30), cols=(WHITE, GOLD), z=6, fade=SLOW)
FLAMES = M("Fire", FIRE.format(loc="Bottom", h=55, hue=0), "span", cols=(CRIM, CORAL, GOLD), z=2, fade=SLOW)
BOLTS = M("Lightning", LIGHTNING.format(fork=1, dir="Down", n=12, seg=5), "beats2", cols="bag", z=3, fade=(0, .15))
BOOM = M("Fireworks", FIREWORKS.format(n=30, ex=12), "bars2", cols="bag3", z=3)
FLASH = M("Strobe", STROBE.format(n=12, d=6), cols=(WHITE,), z=6)
BALLS = M("Circles", CIRCLES.format(bounce=1, bub=0, rad=0, n=4, size=3, sp=14), "bars2", cols="bag3", z=2, fade=SOFT)
RIP = M("Ripple", RIPPLE.format(d3=0, mv="Explode", obj="Circle", th=4, cy="1.0"), "beats2", cols="bag2", z=2)
SPIN = M("Spirograph", SPIRO.format(R=70, r=20, d=40, an=10, ln=30, sp=8), "bars2", cols="bag3", z=2, fade=SOFT)
SUNUP = [fill("Up", "span", (CORAL, GOLD), fade=(.4, 1.5)), M("On", ON.format(a=25, b=25), cols=(VIOLET,), z=-4, fade=(.5, 1.5))]
QUIET = [STARS, DIM]
MIDN = [FLASH, BOOM, PUMP]
BASE = {"quiet": QUIET, "dawn": SUNUP, "midnight": MIDN}
PLANS = {
    "cane": {"soft": [fill("Up", "bars2", "bag"), DIM], "v2": [FLAMES, DIM], "v3": [BOLTS, PUMP], "loud": [fill("Up", "beats2", "bag"), PUMP], "solo": [meteors("Up", "bars2", "bag3"), DIM],
             "final": [M("Bars", BARS.format(d3=0, grad=1, dir="up", n=3, cy="1.0"), "bars", cols="bag3", z=2), PUMP]},
    "present": {"soft": [AURORA], "v2": [FLAMES, DIM], "v3": [RIP, PUMP], "loud": [RIP, PUMP], "solo": [BOOM, DIM], "final": [shape("Star"), PUMP]},
    "stake": {"soft": [AURORA], "v2": [GLOW, SPARK], "v3": [shape("Circle"), PUMP], "loud": [SPIN, PUMP], "solo": [BOOM, GLOW], "final": [BOOM, PUMP]},
    "megastar": {"soft": [RIP, DIM], "v2": [FLAMES, DIM], "v3": [BOLTS, PUMP], "loud": [shape("Star"), PUMP], "solo": [SPIN, GLOW], "final": [BOOM, PUMP]},
    "topper": {"soft": [GLOW, STARS], "loud": [PUMP, SPARK], "solo": [GLOW, SPARK]},
    "pole": {"soft": [fill("Up", "bars4", "bag"), DIM], "v2": [FLAMES, DIM], "v3": [BOLTS, PUMP], "loud": [meteors("Up", "bars", "bag2", 6, 30, 18), PUMP],
             "solo": [meteors("Up", "bars", "bag2", 6, 40, 20), DIM], "final": [meteors("Up", "bars", "bag3", 10, 30, 24), PUMP]},
    "sphere": {"soft": [GLOW, STARS], "v2": [FLAMES, DIM], "loud": [RIP, PUMP], "solo": [GLOW, SPARK], "final": [BALLS, PUMP]},
    "minitree": {"soft": [AURORA, STARS], "v2": [FLAMES, DIM], "v3": [BOLTS, PUMP], "loud": [BALLS, PUMP], "solo": [BOOM, GLOW], "final": [SPIN, PUMP]},
}
_ = SHIMMER


def house(s):
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width=18,"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=8")
    c = s.cues
    for t, cols in ((C.FLIP, (WHITE, GOLD)), (C.P["final"][0], (GOLD, WHITE))):
        t = C.beat(c, t)
        add(s, "Shockwave", t, t + 1.3, ring, cols, 30, DEF)
    W, H = s.W, s.H
    for i, (nm, a, strike, b) in enumerate(C.strikes(c)):              # midnight crosses the house, east to west
        s.morph(strike - .9, strike + .35, ((W - 1, 0), (W - 1, H - 1)), ((0, 0), (0, H - 1)), [WHITE, GOLD, (VIOLET, TEAL, CRIM)[i % 3]], head=3, duration=90, z=28)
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
