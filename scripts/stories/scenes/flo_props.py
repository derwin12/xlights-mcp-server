"""Flo Rida 'My House' - native-effect moves for the props (one file; the plan is picked by --model).

Every prop SWAYS (user 2026-12-15): the swing line (flo_fx.SWING, a vertical line crossing left <-> right per beat or
bar; on group rows one line crosses the whole row) is the verse / post-chorus move, each prop with its own speed,
head and colours. Builds (pre-choruses, breaks) speed up into the drop (`ramp`: every 2 beats -> every beat ->
every half beat). Every DROP: a white On flash + a Shockwave on the prop; choruses get the punchy moves.

    python matrix_scenes.py stories/scenes/flo_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... "Group - Presents" 11x11 / "Group - PixStakes" 10x10 / "Mega Super Star" 30x30 / "Mega Star" 30x30 /
        "Group - Pixie Poles" 6x50 / "Group - Pixie Spheres" 10x5 / "Md 360 Mini Tree Coro - 01L" 10x10 (Lg 10x17) /
        "PixTree-1" 6x25 / "PixTree-1-Star" 10x10

  canes     verse swing per bar (white tail, candy stripe red/white) / build ramp swing / drop flash / chorus swing
            per beat + white flash on 'welcome' / post bounce chase / rap Fan per bar
  presents  verse Galaxy per 2 bars / build ramp On pulses / chorus swing per beat / post Fan / rap Curtain
  stakes    verse swing per beat (one line across the row) / build rising line ramp / chorus Fan per bar + swing /
            post swing per half... / rap Twinkle
  stars     verse Galaxy in / build Shockwave per ramp mark / drop burst / chorus Fan + flash on 'welcome'
  poles     verse swing per bar / build rising line ramp / chorus On per beat climbing / post swing per beat
  spheres   verse swing per 2 beats / build ramp strobe / chorus Twinkle strobe + flash on 'welcome'
  mini trees + PixTrees  swing / ramp rise / chorus wash per beat; their stars Galaxy / On
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flo_fx import (BOUNCE, CURTAIN, FAN, GALAXY, ON, PM, PREVIEW, RISE, SHOCK, TWINKLE, WASH, add, f, run_plan,
                    swing)  # noqa: E402
from flo_common import RED, WHITE, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
PREFIX = "flo_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]

FLASH = dict(fx="On", st=f(ON, a=100, b=0, sh=0), dur=0.5, cols="w", z=10)
DROP_FLASH = dict(fx="On", st=f(ON, a=100, b=0, sh=0), when="drops", dur=0.45, cols="w", z=12)
DROP_RING = dict(fx="Shockwave", st=SHOCK.format(r=140, w=12), when="drops", dur=0.8, cols="aw", z=11)
FADE_OUT = dict(fx="Color Wash", st=f(WASH, hf=0, vf=0, cy="1.0"), cols="ab", fade=(0.3, 3.0))
SW_SLOW = swing(head=12, dur=55)
SW_FAST = swing(head=6, dur=70)
SW_WIDE = swing(head=25, dur=45)
RISE_ = RISE.format(head=10, dur=60)
FAN3 = f(FAN, rev="{alt}", ang=90, bw=100, cy=50, er=150, nb=3, rv=720)
FAN1 = f(FAN, rev="{alt}", ang=6, bw=40, cy=50, er=150, nb=2, rv=360)
GAL_IN = f(GALAXY, inw=1, rev=0, ew=10, rv=1440)
GAL_OUT = f(GALAXY, inw=0, rev="{alt}", ew=10, rv=360)
TW = f(TWINKLE, strobe=0, n=40, steps=30)
TW_STROBE = f(TWINKLE, strobe=1, n=30, steps=20)
PULSE = f(ON, a=100, b=10, sh=0)
CURT = f(CURTAIN, rep=0, edge="center", eff="open", swag=3, sp="1.0")
BNC = BOUNCE.format(mix=50, n=1, rot="1.0")
BNC2 = BOUNCE.format(mix=50, n=2, rot="2.0")

DROPS = [DROP_FLASH, DROP_RING]

CANES = {   # candy stripes stay red / white
    "intro": [dict(fx="Morph", st=SW_SLOW, when="bars", cols=(RED, WHITE), buf=PREVIEW, fade=(0.5, 0))],
    "verse": DROPS + [dict(fx="Morph", st=SW_SLOW, when="bars", cols=(RED, WHITE), buf=PREVIEW)],
    "rap": [dict(fx="Fan", st=FAN3, when="bars", cols=(RED, WHITE))],
    "pre": [dict(fx="Morph", st=SW_FAST, when="ramp", cols=(WHITE, RED), buf=PREVIEW)],
    "build": [dict(fx="Morph", st=SW_FAST, when="ramp", cols=(WHITE, RED), buf=PREVIEW)],
    "chorus": DROPS + [dict(fx="Morph", st=SW_WIDE, when="beats", cols=(RED, WHITE), buf=PREVIEW),
                       dict(FLASH, when="welcome", cols=(WHITE,))],
    "post": [dict(fx="SingleStrand", st=BNC2, when="bars2", cols=(RED, WHITE))],
    "outro": [dict(FADE_OUT, cols=(RED, WHITE))],
}
PRESENTS = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, when="bars2", fade=(0.5, 0))],
    "verse": DROPS + [dict(fx="Galaxy", st=GAL_OUT, when="bars2")],
    "rap": [dict(fx="Curtain", st=CURT, when="bars")],
    "pre": [dict(fx="On", st=PULSE, when="ramp")],
    "build": [dict(fx="On", st=PULSE, when="ramp")],
    "chorus": DROPS + [dict(fx="Morph", st=SW_WIDE, when="beats", buf=PREVIEW, cycle=True)],
    "post": [dict(fx="Fan", st=FAN3, when="bars")],
    "outro": [FADE_OUT],
}
STAKES = {
    "intro": [dict(fx="Twinkle", st=TW, fade=(0.5, 0))],
    "verse": DROPS + [dict(fx="Morph", st=SW_FAST, when="beats", buf=PREVIEW, cycle=True)],
    "rap": [dict(fx="Twinkle", st=TW), dict(fx="Morph", st=SW_SLOW, when="bars", buf=PREVIEW, cols="w", z=4)],
    "pre": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "build": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "chorus": DROPS + [dict(fx="Fan", st=FAN1, when="bars"),
                       dict(fx="Morph", st=SW_FAST, when="beats", buf=PREVIEW, cols="w", z=4)],
    "post": [dict(fx="Morph", st=SW_WIDE, when="beats", buf=PREVIEW, cycle=True)],
    "outro": [FADE_OUT],
}
STAR = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, when="bars2", fade=(0.8, 0))],
    "verse": DROPS + [dict(fx="Galaxy", st=GAL_IN, when="bars2")],
    "rap": [dict(fx="Fan", st=FAN1, when="bars")],
    "pre": [dict(fx="Shockwave", st=SHOCK.format(r=120, w=10), when="ramp")],
    "build": [dict(fx="Shockwave", st=SHOCK.format(r=120, w=10), when="ramp")],
    "chorus": DROPS + [dict(fx="Fan", st=FAN3, when="bars"), dict(FLASH, when="welcome", dur=0.6)],
    "post": [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "outro": [dict(fx="Twinkle", st=f(TWINKLE, strobe=0, n=12, steps=40), cols=(WHITE,), fade=(0.3, 3.0))],
}
POLES = {
    "intro": [dict(fx="Morph", st=RISE_, when="bars", fade=(0.4, 0))],
    "verse": DROPS + [dict(fx="Morph", st=SW_SLOW, when="bars", buf=PREVIEW, cycle=True)],
    "rap": [dict(fx="Morph", st=RISE_, when="beats", cycle=True)],
    "pre": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "build": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "chorus": DROPS + [dict(fx="On", st=PULSE, when="beats", fade=(0, 0.2), cycle=True),
                       dict(fx="Morph", st=SW_FAST, when="beats2", buf=PREVIEW, cols="w", z=4)],
    "post": [dict(fx="Morph", st=SW_FAST, when="beats", buf=PREVIEW, cycle=True)],
    "outro": [FADE_OUT],
}
SPHERES = {
    "intro": [dict(fx="Twinkle", st=TW_STROBE, fade=(0.5, 0))],
    "verse": DROPS + [dict(fx="Morph", st=SW_WIDE, when="beats2", buf=PREVIEW, cycle=True)],
    "rap": [dict(fx="Twinkle", st=TW)],
    "pre": [dict(fx="On", st=PULSE, when="ramp", cycle=True)],
    "build": [dict(fx="On", st=PULSE, when="ramp", cycle=True)],
    "chorus": DROPS + [dict(fx="Twinkle", st=TW_STROBE), dict(FLASH, when="welcome", dur=0.6)],
    "post": [dict(fx="Morph", st=SW_WIDE, when="beats", buf=PREVIEW, cycle=True)],
    "outro": [FADE_OUT],
}
TREES = {
    "intro": [dict(fx="Twinkle", st=TW, fade=(0.6, 0))],
    "verse": DROPS + [dict(fx="Morph", st=SW_SLOW, when="bars", cycle=True)],
    "rap": [dict(fx="Morph", st=SW_FAST, when="beats", cycle=True)],
    "pre": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "build": [dict(fx="Morph", st=RISE_, when="ramp", cycle=True)],
    "chorus": DROPS + [dict(fx="Color Wash", st=f(WASH, hf=1, vf=0, cy="1.0"), when="beats", fade=(0, 0.25))],
    "post": [dict(fx="Morph", st=SW_WIDE, when="beats", cycle=True)],
    "outro": [dict(fx="Twinkle", st=TW, fade=(0, 3.0))],
}
# PixTree-1..3 (6x25; user 2026-12-15: "something other than the vu meter on the pix tree 1-2-3"): spirals in the
# verses, a fill climbing faster into each drop, Bars + the 1 -> 2 -> 3 -> 2 ping-pong in the hooks (build()),
# meteors shooting up in the post-choruses, fast spirals in the rap
SPIRALS = ("E_CHECKBOX_Spirals_3D={d3},E_CHECKBOX_Spirals_Blend=1,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
           "E_SLIDER_Spirals_Count={count},E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness={th},"
           "E_TEXTCTRL_Spirals_Movement={move}")
FILL_UP = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=0,"
           "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Skip_Size=0,"
           "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp|Min=0.00|Max=100.00|"
           "P1=0.00|P2=100.00|RV=TRUE|")
METEORS_UP = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Up,E_CHOICE_Meteors_Type=Palette,"
              "E_SLIDER_Meteors_Count=6,E_SLIDER_Meteors_Length=30,E_SLIDER_Meteors_Speed=20,"
              "E_SLIDER_Meteors_Swirl_Intensity=0")
BARS_UP = ("E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=1,E_CHOICE_Bars_Direction=up,"
           "E_SLIDER_Bars_BarCount=2,E_TEXTCTRL_Bars_Center=0,E_TEXTCTRL_Bars_Cycles=1.0")
PIXTREE = {
    "intro": [dict(fx="Spirals", st=SPIRALS.format(d3=0, count=2, rot=20, th=40, move="0.5"), fade=(0.6, 0))],
    "verse": DROPS + [dict(fx="Spirals", st=SPIRALS.format(d3=1, count=2, rot=25, th=45, move="{alt}.8"),
                           when="bars2", fade=(0.3, 0.3))],
    "rap": [dict(fx="Spirals", st=SPIRALS.format(d3=1, count=3, rot=40, th=35, move="2.5"), when="bars",
                 cols="ab")],
    "pre": [dict(fx="Fill", st=FILL_UP, when="ramp", cycle=True)],
    "build": [dict(fx="Fill", st=FILL_UP, when="ramp", cycle=True)],
    "chorus": DROPS + [dict(fx="Spirals", st=SPIRALS.format(d3=0, count=2, rot=30, th=30, move="1.5"),
                            cols="b", fade=(0.2, 0.2))],
    "post": [dict(fx="Meteors", st=METEORS_UP, cols="aw")],
    "outro": [dict(fx="Spirals", st=SPIRALS.format(d3=0, count=2, rot=20, th=40, move="0.5"), fade=(0, 3.0))],
}
TREE_STARS = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, when="bars2", fade=(0.5, 0))],
    "verse": DROPS + [dict(fx="Twinkle", st=TW)],
    "rap": [dict(fx="On", st=PULSE, when="beats2")],
    "pre": [dict(fx="On", st=PULSE, when="ramp")],
    "build": [dict(fx="On", st=PULSE, when="ramp")],
    "chorus": DROPS + [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "post": [dict(fx="On", st=PULSE, when="beats")],
    "outro": [FADE_OUT],
}
# Ornament Left / Right (user 2026-12-15: "the ornaments look"): --overlay on top of add_spinner_submodels' moves -
# a white swing line across the ornament per bar in the verses / per beat in the post-choruses, the two ornaments
# mirrored ({sx} flips with the model), a flash on each drop
ORN_SW = swing(head=10, dur=60)
ORNAMENT = {
    "verse": [dict(DROP_FLASH), dict(fx="Morph", st=ORN_SW, when="bars", cols="w", z=30)],
    "post": [dict(fx="Morph", st=ORN_SW, when="beats", cols="aw", z=30)],
    "chorus": [dict(DROP_FLASH)],
}


def plan_for(model):
    m = model.lower()
    if "ornament" in m:
        return ORNAMENT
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
    if m.startswith("pixtree-"):
        return PIXTREE
    return TREES


def build(s):
    if "ornament" in MODEL.lower():
        s.windows = [(0, 0)]                     # overlay: cut nothing of the submodel moves under it
        run_plan(s, ORNAMENT, buf=PM, flip="Right" in MODEL)
        return
    run_plan(s, plan_for(MODEL), buf="" if "mega" in MODEL.lower() else PM)
    if MODEL.startswith("PixTree-") and not MODEL.endswith("Star"):
        import flo_common as FC
        n = int("".join(ch for ch in MODEL if ch.isdigit())[:1] or 1)
        # the hooks: Bars climb the trees in a ping-pong 1 -> 2 -> 3 -> 2 -> 1 on the beats (a sway across the row)
        for name, (a, b) in FC.PARTS:
            if FC.KIND[name] != "chorus":
                continue
            bts = s.cues.beats_in(a, b)
            for k, (p, q) in enumerate(zip(bts, bts[1:] + [b])):
                if (1, 2, 3, 2)[k % 4] == n:
                    add(s, "Bars", p, q, BARS_UP, (FC.COLS[name][0], WHITE), 6, fade=(0, 0.15))
        # and take turns on the title word (one tree per 'welcome')
        for j, t in enumerate(times(s, "welcome")):
            if j % 3 == n - 1:
                add(s, "On", t, t + 0.7, f(ON, a=100, b=0, sh=0), (WHITE,), 10)
