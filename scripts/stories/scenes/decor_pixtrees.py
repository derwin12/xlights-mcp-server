"""Bob Rivers 'Decorations' - PixTree-1..3 and their stars, a move per song part (copied from frozen_pixtrees.py: the
user's own PixTree settings, the three trees taking turns left -> middle -> right).

    for m in PixTree-1 PixTree-2 PixTree-3; do
        python matrix_scenes.py stories/scenes/decor_pixtrees.py SEQ --model $m --size 6x25 --out SEQ; done
    for m in PixTree-1-Star PixTree-2-Star PixTree-3-Star; do
        python matrix_scenes.py stories/scenes/decor_pixtrees.py SEQ --model $m --size 10x10 --out SEQ; done
    (clear the Group - Pixel Tree row first)

  verse 1    slow spirals, each tree its own colour; a ripple runs across the trees on 'lights'; stars Circles
  hooks      a chase climbs one tree per beat; the stars burst on 'stations'
  3 a.m.     dark; one white ripple on all three on the shout
  winter     snow falls (Meteors down); stars dim
  amen       all three fill up in gold, the stars full gold
  manger     Bars rise, ping-pong per bar; stars Pinwheel
  fa la      a ripple per 'fa', the trees taking turns; stars a Fan in surf turquoise
  last hook  Morph sweeps up one tree per beat; stars Pinwheel, a burst on 'decorations'
  the end    multicolour meteors falling, fading out; stars glow and fade
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from decor_common import (AMEN, C9, CHORUS1, FALA, FINAL, MANGER, NEIGHBOUR, OUTRO, PALETTE as P,  # noqa: E402
                          SURF, TINSEL, WHITE, WINTER, choruses, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "PixTree-1"


MODEL = model_arg()
PREFIX = "decor_pix_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
STAR = "Star" in MODEL
N = int(MODEL.split("-")[1])           # 1 left, 2 middle, 3 right

CHASE = ("B_CHOICE_BufferTransform=Rotate CW 90,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1=Left-Right,"
         "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_Skips_Direction=Left,"
         "E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=50,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,"
         "E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Rotations=1.0")
RIPPLE = ("B_CHOICE_BufferTransform=Rotate CW 90,E_CHECKBOX_Ripple3D=0,E_CHOICE_Ripple_Movement=Explode,"
          "E_CHOICE_Ripple_Object_To_Draw=Circle,E_SLIDER_Ripple_Thickness=3,E_TEXTCTRL_Ripple_Cycles=0.8")
MORPH = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,"
         "E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=40,E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,"
         "E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,"
         "E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,"
         "E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0")
FILL = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,"
        "E_CHECKBOX_Fill_Wrap=1,E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp|Min=0.00|Max=100.00|"
        "P1=0.00|P2=100.00|RV=TRUE|,E_SLIDER_Fill_Skip_Size=0")
SPIRALS = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=1,"
           "E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=1,"
           "E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=50,E_TEXTCTRL_Spirals_Movement=1")
BARS = ("E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=1,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=up,"
        "E_SLIDER_Bars_BarCount=3,E_TEXTCTRL_Bars_Cycles=1")
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count=10,E_SLIDER_Meteors_Length=25,E_SLIDER_Meteors_Speed=8,"
           "E_SLIDER_Meteors_Swirl_Intensity=0")
WASH = "E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=1"
ON = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100"
S_SHOCK = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,"
           "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
           "E_SLIDER_Shockwave_Cycles=1,E_SLIDER_Shockwave_End_Radius=85,E_SLIDER_Shockwave_End_Width=60,"
           "E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=5")
S_PIN = ("E_CHECKBOX_Pinwheel_Rotation={rot},E_CHOICE_Pinwheel_3D=None,E_CHOICE_Pinwheel_Style=New Render Method,"
         "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_Arms=3,E_SLIDER_Pinwheel_ArmSize=100,"
         "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed=10,E_SLIDER_Pinwheel_Thickness=48,"
         "E_SLIDER_Pinwheel_Twist=0")
S_CIRCLES = ("E_CHECKBOX_Circles_Bounce=0,E_CHECKBOX_Circles_Bubbles=0,E_CHECKBOX_Circles_Linear_Fade=0,"
             "E_CHECKBOX_Circles_Plasma=0,E_CHECKBOX_Circles_Radial=1,E_CHECKBOX_Circles_Radial_3D=0,"
             "E_CHECKBOX_Circles_Random_m=0,E_SLIDER_Circles_Count=3,E_SLIDER_Circles_Size=1,E_SLIDER_Circles_Speed=3")
S_FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_NOTEBOOK_Fan=Options,E_SLIDER_Fan_Accel=0,"
         "E_SLIDER_Fan_Blade_Angle=90,E_SLIDER_Fan_Blade_Width=60,E_SLIDER_Fan_CenterX=50,E_SLIDER_Fan_CenterY=50,"
         "E_SLIDER_Fan_Duration=100,E_SLIDER_Fan_Element_Width=100,E_SLIDER_Fan_End_Radius=102,"
         "E_SLIDER_Fan_Num_Blades=3,E_SLIDER_Fan_Num_Elements=1,E_SLIDER_Fan_Revolutions=180,"
         "E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=1")
FADE = "T_TEXTCTRL_Fadein={i},T_TEXTCTRL_Fadeout={o}"
TURN = [1, 2, 3, 2]          # left, middle, right, middle ...


def fx(s, name, t0, t1, settings, colors, z=0, fade=None):
    if t1 - t0 < 0.1:
        return
    full = settings + ("," + FADE.format(i=fade[0], o=fade[1]) if fade else "")
    st = dict(p.split("=", 1) for p in full.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def dim(c, k=0.35):
    return tuple(int(v * k) for v in c)


def mine(k):
    return TURN[k % len(TURN)] == N


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    v4 = P.verse4
    col = v4[N % len(v4)]

    def hook(h, k0=0):
        bt = c.beats_in(h["a"], h["z"]) + [h["z"]]
        cols = P.chorus_pairs[k0 % len(P.chorus_pairs)]
        if STAR:
            fx(s, "Color Wash", h["a"], h["z"], WASH, (dim(cols[0]), dim(cols[1])), 0, (0.3, 0.3))
            for t in h["snow"]:
                fx(s, "Shockwave", t, t + 0.8, S_SHOCK, (WHITE, cols[0]), 10)
            return
        for k, (p, q) in enumerate(zip(bt, bt[1:])):
            if mine(k):
                fx(s, "SingleStrand", p, q, CHASE, (cols[k % 2], WHITE), 0)

    # verse 1
    a, b = 0.4, CHORUS1[0]
    if STAR:
        fx(s, "Circles", a, b, S_CIRCLES, (col, WHITE), 0, (1.0, 0.3))
    else:
        fx(s, "Spirals", a, b, SPIRALS.format(rot=20 * (1 if N % 2 else -1)), (col, dim(col, 0.5)), 0, (1.0, 0.3))
    for t in times(s, "lights", a, b):
        tt = t + (N - 1) * 0.25
        fx(s, "On" if STAR else "Ripple", tt, tt + 0.4, ON if STAR else RIPPLE, (WHITE,), 10)
    hook(ch[0], 0)
    hook(dict(ch[1], z=NEIGHBOUR[0]), 1)
    # 3 a.m.
    for t in times(s, "hey", *NEIGHBOUR):
        fx(s, "On" if STAR else "Ripple", t, t + 0.6, ON if STAR else RIPPLE, (WHITE,), 10)
    # winter: snow
    a, b = WINTER
    if STAR:
        fx(s, "On", a, b, ON.replace("100", "25"), (WHITE,), 0, (0.6, 0.6))
    else:
        fx(s, "Meteors", a, b, METEORS, (WHITE, SURF), 0, (0.6, 0.6))
    # amen: gold
    a, b = AMEN
    fx(s, "On" if STAR else "Fill", a, b, ON if STAR else FILL, (TINSEL,), 0, (0.2, 0.5))
    # manger: bars ping-pong / pinwheel
    a, b = MANGER
    bars = [a] + c.bars_in(a + 0.3, b) + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        if STAR:
            fx(s, "Pinwheel", p, q, S_PIN.format(rot=k % 2), (P.glow, WHITE), 0)
        elif mine(k):
            fx(s, "Bars", p, q, BARS, (col, WHITE), 0)
    # fa la: a ripple per 'fa', taking turns; stars a fan
    a, b = FALA
    if STAR:
        fx(s, "Fan", a, b, S_FAN.format(rev=N % 2), (SURF, WHITE), 0, (0.5, 0.5))
    else:
        for k, t in enumerate(times(s, "fa", a, b)):
            if mine(k):
                fx(s, "Ripple", t, t + 0.7, RIPPLE, (SURF, P.burst[0]), 10)
    # last hook: Morph up one tree per beat
    h = ch[4]
    bt = c.beats_in(h["a"], h["z"]) + [h["z"]]
    if STAR:
        fx(s, "Pinwheel", h["a"], h["z"], S_PIN.format(rot=N % 2), (P.chorus_pairs[0][0], WHITE), 0, (0.3, 0.3))
        for t in h["text"]:
            fx(s, "Shockwave", t, t + 1.0, S_SHOCK, (WHITE, TINSEL), 10)
    else:
        for k, (p, q) in enumerate(zip(bt, bt[1:])):
            if mine(k):
                fx(s, "Morph", p, q, MORPH, (WHITE, P.chorus_pairs[0][0]), 0)
    # the end
    a = OUTRO[0]
    if STAR:
        fx(s, "On", a, end, ON.replace("100", "50"), (TINSEL,), 0, (0.5, 2.0))
    else:
        fx(s, "Meteors", a, end, METEORS, C9[:3], 0, (0.5, 2.0))
    s.windows = [(0.0, c.duration)]
