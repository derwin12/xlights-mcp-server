"""Sia 'Round and Round' - native-effect moves for the props, a different move per part on each prop (one file; the
plan is picked by --model). Everything turns: Pinwheel, Spirals, Galaxy, Fan, Circles, Ripple / Shockwave rings,
Spirograph, Kaleidoscope, plus Twinkle / Shimmer / On beds. Candy canes stay red / white.

    python matrix_scenes.py stories/scenes/sia_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... --model "Group - Presents" --size 11x11 / "Group - PixStakes" --size 10x10 / "Mega Super Star" --size 30x30 /
        "Mega Star" --size 30x30 / "Group - Pixie Poles" --size 6x50 / "Group - Pixie Spheres" --size 10x5 /
        "PixTree-1" --size 6x25 / "PixTree-1-Star" --size 10x10

  'triple' = each sung 'round round round' (a hit on each of the three words)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, PINK, RED, WHITE, times  # noqa: E402
from chx_fx import CIRCLES, METEORS, SHIMMER  # noqa: E402
from rob_fx import KALEIDO, RIPPLE, SPIRO  # noqa: E402

PM = "B_CHOICE_BufferStyle=Per Model Default"
ON = "E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b},E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_On_Cycles=1.0"
WASH = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0,"
        "E_TEXTCTRL_ColorWash_Cycles=1.0")
FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_CHECKBOX_Fan_Scale=1,E_NOTEBOOK_Fan=Position,"
       "E_SLIDER_Fan_Accel=0,E_SLIDER_Fan_Blade_Angle={ang},E_SLIDER_Fan_Blade_Width={bw},E_SLIDER_Fan_CenterX=50,"
       "E_SLIDER_Fan_CenterY=50,E_SLIDER_Fan_Duration=80,E_SLIDER_Fan_Element_Width=100,"
       "E_SLIDER_Fan_End_Radius=150,E_SLIDER_Fan_Num_Blades={nb},E_SLIDER_Fan_Num_Elements=1,"
       "E_SLIDER_Fan_Revolutions={rv},E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=1")
GALAXY = ("E_CHECKBOX_Galaxy_Blend_Edges=1,E_CHECKBOX_Galaxy_Inward={inw},E_CHECKBOX_Galaxy_Reverse={rev},"
          "E_CHECKBOX_Galaxy_Scale=1,E_NOTEBOOK_Galaxy=End,E_SLIDER_Galaxy_Accel=0,E_SLIDER_Galaxy_CenterX=50,"
          "E_SLIDER_Galaxy_CenterY=50,E_SLIDER_Galaxy_Duration=20,E_SLIDER_Galaxy_End_Radius=110,"
          "E_SLIDER_Galaxy_End_Width={ew},E_SLIDER_Galaxy_Revolutions={rv},E_SLIDER_Galaxy_Start_Angle=0,"
          "E_SLIDER_Galaxy_Start_Radius=1,E_SLIDER_Galaxy_Start_Width=5")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={st}")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation={rot},E_CHOICE_Pinwheel_3D={d3},E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms={arms},"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed={sp},E_SLIDER_Pinwheel_Thickness={th},"
            "E_SLIDER_Pinwheel_Twist={tw}")
SPIRALS = ("E_CHECKBOX_Spirals_3D={d3},E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,"
           "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count={n},E_SLIDER_Spirals_Rotation={rot},"
           "E_SLIDER_Spirals_Thickness={th},E_TEXTCTRL_Spirals_Movement={mv}")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_End_Radius={er},"
         "E_SLIDER_Shockwave_End_Width={ew},E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=4")


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
PREFIX = "sia_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]


def f(template, **kw):
    return template.format(k="{k}", alt="{alt}", **kw)


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = C.COLS[part]
    return {"a": (a,), "b": (b,), "ab": (a, b), "ba": (b, a), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE),
            "candy": (RED, WHITE), "xmas": (RED, GREEN, WHITE), "all": (RED, WHITE, GREEN, PINK)}[spec]


def add(s, name, t0, t1, settings, colors, z, buf=PM, fade=(0, 0)):
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def run_plan(s, plan, buf=PM):
    c = s.cues
    end = c.duration - 0.2
    for part, (a, b) in C.PARTS:
        b = min(b, end)
        a = max(a, 0.2)
        moves = plan.get(part, plan.get(C.KIND[part], []))
        for move in moves:
            when = move.get("when", "span")
            if when == "span":
                marks = [(a, b)]
            elif when in ("bars", "bars2", "beats", "beats2"):
                pts = c.bars_in(a, b) if when.startswith("bars") else c.beats_in(a, b)
                if when.endswith("2"):
                    pts = pts[::2]
                pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
                marks = list(zip(pts, pts[1:] + [b]))
            elif when == "triple":
                marks = [(t + 0.45 * j, t + 0.45 * j + move.get("dur", 0.45)) for t in C.triples(s, a, b)
                         for j in range(3)]
            else:
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in times(s, when, a, b)]
            for k, (p, q) in enumerate(marks):
                if "dur" in move and when != "span":
                    q = min(q, p + move["dur"])
                if q - p < 0.08:
                    continue
                st = move["st"].format(k=k, alt=k % 2)
                add(s, move["fx"], p, q, st, _cols(part, move.get("cols", "ab")), move.get("z", 0),
                    move.get("buf", buf), move.get("fade", (0, 0)))


FADE_OUT = dict(fx="Color Wash", st=WASH, cols="ab", fade=(0.2, 2.5))
FADE_IN = dict(fx="Color Wash", st=WASH, cols="ab", fade=(1.0, 0.3))
FLASH = dict(fx="On", st=f(ON, a=100, b=0), dur=0.4, cols="w", z=10)
HIT = dict(FLASH, when="triple", dur=0.4)
PULSE = f(ON, a=100, b=20)
TWK = f(TWINKLE, n=20, st=40)
SHIM = f(SHIMMER, cy="3.0")
PIN = f(PINWHEEL, rot="{alt}", d3="3D", arms=3, sp=12, th=40, tw=20)
PIN6 = f(PINWHEEL, rot=1, d3="none", arms=6, sp=18, th=50, tw=0)
SPI_CANDY = f(SPIRALS, d3=0, n=3, rot=20, th=50, mv="1.0")
SPI_3D = f(SPIRALS, d3=1, n=2, rot=40, th=35, mv="-2.0")
FAN3 = f(FAN, rev="{alt}", ang=90, bw=100, nb=3, rv=720)
FAN5 = f(FAN, rev=1, ang=60, bw=60, nb=5, rv=360)
GAL_OUT = f(GALAXY, inw=0, rev="{alt}", ew=10, rv=360)
GAL_IN = f(GALAXY, inw=1, rev=0, ew=10, rv=1440)
CIRC = f(CIRCLES, bounce=0, bub=1, rad=0, n=6, size=4, sp=10)
CIRC_RAD = f(CIRCLES, bounce=0, bub=0, rad=1, n=3, size=6, sp=12)
RIP = f(RIPPLE, d3=0, mv="Explode", obj="Circle", th=8, cy="1.0")
RIP_IN = f(RIPPLE, d3=1, mv="Implode", obj="Circle", th=10, cy="1.0")
RIP_STAR = f(RIPPLE, d3=1, mv="Explode", obj="Star", th=12, cy="1.0")
SHOCKW = f(SHOCK, er=100, ew=20)
SPIROG = f(SPIRO, R=7, d=30, r=1, an=1, ln=45, sp=8)
KAL = f(KALEIDO, ty="Square", rot=30, size=10)
MET_UP = f(METEORS, dir="Up", n=10, ln=30, sp=16)
MET_DOWN = f(METEORS, dir="Down", n=12, ln=25, sp=14)

CANES = {     # candy stripes turning: spirals, the colours stay red / white (green in verse 2)
    "intro": [dict(fx="Spirals", st=SPI_CANDY, cols="candy", fade=(1.0, 0))],
    "verse": [dict(fx="Spirals", st=SPI_CANDY, cols="candy")],
    "v2": [dict(fx="Spirals", st=f(SPIRALS, d3=0, n=3, rot=-20, th=50, mv="-1.0"), cols=(GREEN, WHITE))],
    "pre": [dict(fx="Twinkle", st=TWK, cols="candy"), dict(FLASH, when="light", dur=0.6)],
    "chorus": [dict(fx="Spirals", st=f(SPIRALS, d3=1, n=3, rot=60, th=50, mv="3.0"), cols="candy", when="bars"),
               HIT],
    "tag": [dict(fx="Spirals", st=SPI_CANDY, cols="candy", fade=(0, 2.5))],
}
PRESENTS = {
    "intro": [FADE_IN],
    "verse": [dict(fx="Pinwheel", st=PIN6, when="bars2", cols="xmas")],
    "pre": [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "chorus": [dict(fx="Fan", st=FAN3, when="bars", cols="xmas"), HIT],
    "tag": [dict(fx="Ripple", st=RIP, when="bars"), FADE_OUT],
}
STAKES = {
    "intro": [FADE_IN],
    "verse": [dict(fx="Circles", st=CIRC, cols="ab")],
    "v2": [dict(fx="Ripple", st=RIP, when="bars")],
    "pre": [dict(fx="Twinkle", st=TWK, cols="aw"), dict(fx="Shockwave", st=SHOCKW, when="light", dur=1.0, z=5)],
    "chorus": [dict(fx="Pinwheel", st=PIN, when="bars", cols="xmas"), HIT],
    "tag": [dict(fx="Circles", st=CIRC_RAD, cols="ab", fade=(0, 2.5))],
}
STAR = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, cols="aw", fade=(0.8, 0))],
    "verse": [dict(fx="Shimmer", st=f(SHIMMER, cy="2.0"), fade=(0.5, 0.3)), dict(FLASH, when="wheel", dur=0.8),
              dict(FLASH, when="found", dur=0.5)],
    "pre": [dict(fx="Pinwheel", st=PIN6, cols="aw"), dict(FLASH, when="snow", dur=0.8)],
    "chorus": [dict(fx="Fan", st=FAN5, when="bars", cols="all"), HIT],
    "tag": [dict(fx="Galaxy", st=GAL_OUT, when="bars"), dict(fx="On", st=f(ON, a=100, b=0), cols="w", when="yeah",
                                                              dur=3.0, z=5)],
}
POLES = {
    "intro": [FADE_IN],
    "verse": [dict(fx="Spirals", st=SPI_3D, cols="ab")],
    "v2": [dict(fx="Meteors", st=MET_UP, when="bars")],
    "pre": [dict(fx="Meteors", st=MET_DOWN, cols="aw")],
    "chorus": [dict(fx="Spirals", st=f(SPIRALS, d3=1, n=3, rot=-60, th=40, mv="4.0"), when="bars", cols="candy"),
               HIT],
    "tag": [dict(fx="Spirals", st=SPI_3D, cols="ab", fade=(0, 2.5))],
}
SPHERES = {
    "intro": [FADE_IN],
    "verse": [dict(fx="On", st=PULSE, when="beats2")],
    "pre": [dict(fx="Shimmer", st=SHIM, cols="aw")],
    "chorus": [dict(fx="Kaleidoscope", st=KAL, when="bars", cols="xmas"), HIT],
    "tag": [FADE_OUT],
}
TREES = {
    "intro": [FADE_IN],
    "verse": [dict(fx="Spirals", st=f(SPIRALS, d3=0, n=1, rot=30, th=60, mv="1.5"), when="bars2")],
    "v2": [dict(fx="Spirograph", st=SPIROG)],
    "pre": [dict(fx="Ripple", st=RIP_IN, when="bars")],
    "chorus": [dict(fx="Pinwheel", st=PIN, when="bars", cols="xmas"), HIT],
    "tag": [dict(fx="Ripple", st=RIP_STAR, when="bars"), FADE_OUT],
}
TREE_STARS = {
    "intro": [FADE_IN],
    "verse": [dict(fx="Shimmer", st=SHIM)],
    "pre": [dict(fx="On", st=PULSE, when="beats2")],
    "chorus": [dict(fx="Fan", st=FAN3, when="bars"), HIT],
    "tag": [FADE_OUT],
}


def plan_for(model):
    m = model.lower()
    if "cane" in m:
        return CANES
    if "present" in m:
        return PRESENTS
    if "stake" in m:
        return STAKES
    if "mega" in m and "star" in m:
        return STAR
    if "pole" in m:
        return POLES
    if "sphere" in m:
        return SPHERES
    if "star" in m:
        return TREE_STARS
    return TREES


def build(s):
    run_plan(s, plan_for(MODEL), buf="" if "mega" in MODEL.lower() else PM)
    if MODEL.startswith("PixTree-") and not MODEL.endswith("Star"):      # the PixTrees take turns on each 'round'
        n = int("".join(ch for ch in MODEL if ch.isdigit())[:1] or 1)
        for j, t in enumerate(sorted(times(s, "round"))):
            if j % 3 == n - 1:
                add(s, "On", t, t + 0.4, f(ON, a=100, b=0), (WHITE,), 10)
    _ = (GOLD, MINT, PINK)
    s.windows = [(0.0, s.cues.duration)]
