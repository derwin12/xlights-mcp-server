"""'This Is Halloween' - PixTree-1..3 and their stars, a different move every song part (user
2026-12-09: "can we find more things to do with the pixtree 1 thru 3 - the vu meter is overused"). The user's own
PixTree settings (decor/mmnc_pixtrees.py) plus their Twinkle / Garlands / Wave / Marquee / Meteors moves
(add_icicle_looks.py, replace_shaders.py). No VU Meter anywhere; Group - Pixel Tree stays empty.

    for m in PixTree-1 PixTree-2 PixTree-3; do
        python matrix_scenes.py stories/scenes/hlw_pixtrees.py SEQ --model $m --size 6x25 --out SEQ; done
    for m in PixTree-1-Star PixTree-2-Star PixTree-3-Star; do
        python matrix_scenes.py stories/scenes/hlw_pixtrees.py SEQ --model $m --size 10x10 --out SEQ; done

  intro       gold / white twinkle fading in                              stars  Circles
  refrain 1   a chase climbs one tree per beat (L, M, R, M); white Fill on all three on 'holiday'
                                                                          stars  dim wash, a burst on each 'merry'
  verse 1     Garlands drop up-then-down, each tree its own colour, a beat apart; snow (Meteors down) from 'snow'
                                                                          stars  low gold glow
  pre 1       Bars rise, ping-pong per bar                                stars  Fan
  chorus 1    candy-cane Spirals, all three together, turning the other way every 2 bars; Ripple on 'bless'
                                                                          stars  Pinwheel
  refrain 2   Morph sweeps up one tree per beat                           stars  burst per bar
  break       the sleigh break: sparks rise (Meteors up)                  stars  bursts on the beats
  verse 2     a sine Wave travels up each tree, mirrored, green / lime; gold flash on 'bells', white Fill on 'shout'
                                                                          stars  Circles
  pre 2       red / white Marquee runs round the trees                    stars  Fan the other way
  chorus 2    a cascade: all three chase up per beat, 0.12 s apart L -> R    stars  Pinwheel
  refrain 3   Fill up one tree per bar, L -> R                            stars  burst on each 'merry'
  bridge      soft twinkle over a breathing wash; a ripple runs across on 'celebrate'
                                                                          stars  low white glow
  refrain 4   Bars rise, ping-pong per bar, in the chorus colours        stars  Fan
  chorus 3    Morph up one tree per beat over red / white spirals          stars  Pinwheel
  last run    fast three-colour Spirals, white Fill on each 'holiday'     stars  burst on each 'merry'
  the end     snow falling, fading out                                    stars  gold glow fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from hlw_common import AMBER, LIME, SCARLET, SNOW, WHITE, XGREEN, times  # noqa: E402

# NSYNC's 16 blocks laid over 'This Is Halloween' (each used once, in this order through the song)
INTRO, HOOK0, CHORUS1, VERSE1 = (0.0, 14.0), (14.0, 32.3), (32.3, 43.0), (43.0, 62.0)
REFRAIN2, BREAK, VERSE2, CHORUS2 = (62.0, 76.0), (76.0, 81.1), (81.1, 90.4), (90.4, 95.5)
PRE1, PRE2, REFRAIN3, CHORUS3 = (95.5, 104.0), (104.0, 112.8), (112.8, 121.4), (121.4, 135.0)
REFRAIN4, FINAL, BRIDGE, OUTRO = (135.0, 150.0), (150.0, 170.1), (170.1, 180.0), (180.0, 188.8)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "PixTree-1"


MODEL = model_arg()
PREFIX = "hlw_pix_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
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
SPIRALS = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend={blend},"
           "E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count={count},"
           "E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=50,E_TEXTCTRL_Spirals_Movement={mv}")
BARS = ("E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=1,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=up,"
        "E_SLIDER_Bars_BarCount=3,E_TEXTCTRL_Bars_Cycles=1")
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={dir},E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length=25,E_SLIDER_Meteors_Speed={sp},"
           "E_SLIDER_Meteors_Swirl_Intensity=0")
TWINKLE = "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={st}"
GARLANDS = ("B_CHOICE_BufferStyle=Default,E_CHOICE_Garlands_Direction=Up then Down,"
            "E_SLIDER_Garlands_Spacing=60,E_SLIDER_Garlands_Type=2,E_TEXTCTRL_Garlands_Cycles=1")
WAVE = ("B_CHOICE_BufferStyle=Default,B_CHOICE_BufferTransform=Rotate CC 90,E_CHECKBOX_Mirror_Wave=1,"
        "E_CHOICE_Fill_Colors=None,E_CHOICE_Wave_Direction=Left to Right,E_CHOICE_Wave_Type=Sine,"
        "E_SLIDER_Number_Waves=180,E_SLIDER_Thickness_Percentage=40,E_SLIDER_Wave_Height=50,E_SLIDER_Wave_YOffset=0,"
        "E_TEXTCTRL_Wave_Speed=20.00")
MARQUEE = ("B_CHOICE_BufferStyle=Single Line,E_CHECKBOX_Marquee_PixelOffsets=0,E_CHECKBOX_Marquee_Reverse={rev},"
           "E_CHECKBOX_Marquee_WrapX=0,E_CHECKBOX_Marquee_WrapY=0,E_NOTEBOOK_Marquee=Settings,"
           "E_SLIDER_MarqueeXC=0,E_SLIDER_MarqueeYC=0,E_SLIDER_Marquee_Band_Size=3,"
           "E_SLIDER_Marquee_ScaleX=100,E_SLIDER_Marquee_ScaleY=100,E_SLIDER_Marquee_Skip_Size=4,"
           "E_SLIDER_Marquee_Speed=3,E_SLIDER_Marquee_Stagger=0,E_SLIDER_Marquee_Start=0,"
           "E_SLIDER_Marquee_Thickness=1")
WASH = "E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=1"
ON = "E_TEXTCTRL_Eff_On_End={e},E_TEXTCTRL_Eff_On_Start={s}"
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
OWN = {1: SCARLET, 2: AMBER, 3: XGREEN}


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
    col = OWN[N]
    beats = lambda a, b: [a] + c.beats_in(a + 0.1, b - 0.1) + [b]          # noqa: E731
    bars = lambda a, b: [a] + c.bars_in(a + 0.3, b - 0.3) + [b]            # noqa: E731
    lag = (N - 1) * 0.12                                                   # left -> right cascade

    def star_bursts(tt, cols=(WHITE, SCARLET)):
        for t in tt:
            fx(s, "Shockwave", t, t + 0.8, S_SHOCK, cols, 10)

    def per_beat(a, b, name, settings, cols, every=mine):
        for k, (p, q) in enumerate(zip(beats(a, b), beats(a, b)[1:])):
            if every(k):
                fx(s, name, p, q, settings, cols, 0)

    # intro
    a, b = 0.4, INTRO[1]
    if STAR:
        fx(s, "Circles", a, b, S_CIRCLES, (AMBER, WHITE), 0, (1.5, 0.3))
    else:
        fx(s, "Twinkle", a, b, TWINKLE.format(n=10, st=40), (AMBER, WHITE), 0, (2.0, 0.3))

    # refrain 1: chase climbs one tree per beat; white Fill on 'holiday'
    a, b = HOOK0
    if STAR:
        fx(s, "Color Wash", a, b, WASH, (dim(SCARLET), dim(WHITE)), 0, (0.3, 0.3))
        star_bursts(times(s, "this", a, b))
    else:
        per_beat(a, b, "SingleStrand", CHASE, (SCARLET, WHITE))
        for t in times(s, "halloween", a, b):
            fx(s, "Fill", t, t + 0.6, FILL, (WHITE,), 20)

    # verse 1: Garlands, each tree its own colour, a beat apart; snow from 'snow'
    a, b = VERSE1
    snow = (times(s, "snow", a, b) or [a + 6])[0]
    if STAR:
        fx(s, "On", a, b, ON.format(s=30, e=30), (AMBER,), 0, (0.6, 0.6))
    else:
        bt = c.beats_in(a, a + 4)
        g0 = bt[N - 1] if len(bt) >= N else a
        fx(s, "Garlands", g0, snow - 0.2, GARLANDS, (col, WHITE), 0, (0.4, 0.3))
        fx(s, "Meteors", snow, b, METEORS.format(dir="Down", n=10, sp=8), (WHITE, SNOW), 0, (0.6, 0.4))

    # pre 1: Bars ping-pong per bar
    a, b = PRE1
    if STAR:
        fx(s, "Fan", a, b, S_FAN.format(rev=N % 2), (AMBER, WHITE), 0, (0.5, 0.5))
    else:
        for k, (p, q) in enumerate(zip(bars(a, b), bars(a, b)[1:])):
            if mine(k):
                fx(s, "Bars", p, q, BARS, (col, WHITE), 0)

    # chorus 1: candy-cane spirals, all three, switching direction every 2 bars; Ripple on 'bless'
    a, b = CHORUS1
    if STAR:
        fx(s, "Pinwheel", a, b, S_PIN.format(rot=N % 2), (SCARLET, WHITE), 0, (0.3, 0.3))
    else:
        bb = bars(a, b)[::2]
        if bb[-1] < b:
            bb.append(b)
        for k, (p, q) in enumerate(zip(bb, bb[1:])):
            fx(s, "Spirals", p, q, SPIRALS.format(blend=0, count=2, rot=25 if k % 2 else -25, mv=1),
               (SCARLET, WHITE), 0, (0.3, 0.3))
        for t in times(s, "bless", a, b):
            fx(s, "Ripple", t + lag * 2, t + lag * 2 + 0.6, RIPPLE, (AMBER,), 10)

    # refrain 2 up to the break: Morph sweeps up one tree per beat
    a, b = REFRAIN2[0], BREAK[0]
    if STAR:
        star_bursts(c.bars_in(a, b), (WHITE, XGREEN))
    else:
        per_beat(a, b, "Morph", MORPH, (WHITE, XGREEN))

    # the sleigh break: sparks rise
    a, b = BREAK[0], VERSE2[0]
    if STAR:
        star_bursts(c.beats_in(a, b - 0.3), (AMBER, WHITE))
    else:
        fx(s, "Meteors", a, b, METEORS.format(dir="Up", n=14, sp=20), (AMBER, WHITE, SCARLET), 0, (0.2, 0.3))

    # verse 2: a sine wave up each tree; gold on 'bells', white Fill on 'shout'
    a, b = VERSE2
    if STAR:
        fx(s, "Circles", a, b, S_CIRCLES, (XGREEN, LIME), 0, (0.5, 0.5))
    else:
        fx(s, "Wave", a, b, WAVE, (XGREEN, LIME), 0, (0.5, 0.5))
        for t in times(s, "bells", a - 0.5, b):
            fx(s, "On", t, t + 0.5, ON.format(s=100, e=0), (AMBER,), 20)
        for t in times(s, "shout", a, b):
            fx(s, "Fill", t + lag, t + lag + 0.6, FILL, (WHITE,), 20)

    # pre 2: Marquee round the trees
    a, b = PRE2
    if STAR:
        fx(s, "Fan", a, b, S_FAN.format(rev=1 - N % 2), (SCARLET, WHITE), 0, (0.5, 0.5))
    else:
        fx(s, "Marquee", a, b, MARQUEE.format(rev=N % 2), (SCARLET, WHITE), 0, (0.5, 0.5))

    # chorus 2: a cascade - all three chase up per beat, a little apart left -> right
    a, b = CHORUS2
    if STAR:
        fx(s, "Pinwheel", a, b, S_PIN.format(rot=1 - N % 2), (XGREEN, WHITE), 0, (0.3, 0.3))
    else:
        bt = beats(a, b)
        for k, (p, q) in enumerate(zip(bt, bt[1:])):
            fx(s, "SingleStrand", p + lag, min(q + lag, b), CHASE, ((XGREEN, AMBER)[k % 2], WHITE), 0)

    # refrain 3: Fill up one tree per bar, left -> right
    a, b = REFRAIN3
    if STAR:
        fx(s, "Color Wash", a, b, WASH, (dim(XGREEN), dim(AMBER)), 0, (0.3, 0.3))
        star_bursts(times(s, "this", a, b), (WHITE, AMBER))
    else:
        for k, (p, q) in enumerate(zip(bars(a, b), bars(a, b)[1:])):
            if k % 3 == N - 1:
                fx(s, "Fill", p, q, FILL, (AMBER, SCARLET), 0)

    # bridge: soft twinkle over a breathing wash; a ripple runs across on 'celebrate'
    a, b = BRIDGE
    if STAR:
        fx(s, "On", a, b, ON.format(s=25, e=25), (WHITE,), 0, (0.8, 0.8))
    else:
        fx(s, "Color Wash", a, b, WASH, (dim(col, 0.3), dim(col, 0.6)), 0, (1.0, 0.8))
        fx(s, "Twinkle", a, b, TWINKLE.format(n=6, st=60), (WHITE, AMBER), 5, (1.0, 0.8))
        for t in times(s, "scream", a, b):
            fx(s, "Ripple", t + lag * 3, t + lag * 3 + 0.6, RIPPLE, (WHITE,), 10)

    # refrain 4: Bars ping-pong in the chorus colours
    a, b = REFRAIN4
    if STAR:
        fx(s, "Fan", a, b, S_FAN.format(rev=N % 2), (XGREEN, WHITE), 0, (0.5, 0.5))
    else:
        for k, (p, q) in enumerate(zip(bars(a, b), bars(a, b)[1:])):
            if mine(k):
                fx(s, "Bars", p, q, BARS, ((SCARLET, XGREEN)[k % 2], WHITE), 0)

    # chorus 3: Morph up one tree per beat over red / white spirals
    a, b = CHORUS3
    if STAR:
        fx(s, "Pinwheel", a, b, S_PIN.format(rot=N % 2), (SCARLET, AMBER), 0, (0.3, 0.3))
    else:
        fx(s, "Spirals", a, b, SPIRALS.format(blend=1, count=1, rot=15 * (1 if N % 2 else -1), mv=1),
           (dim(SCARLET, 0.6), dim(WHITE, 0.5)), 0, (0.3, 0.3))
        per_beat(a, b, "Morph", MORPH, (WHITE, AMBER))

    # last run: fast three-colour spirals, white Fill on each 'holiday'
    a, b = FINAL
    if STAR:
        fx(s, "Color Wash", a, b, WASH, (dim(SCARLET), dim(XGREEN)), 0, (0.3, 0.3))
        star_bursts(times(s, "this", a, b), (WHITE, SCARLET))
    else:
        fx(s, "Spirals", a, b, SPIRALS.format(blend=0, count=3, rot=40 * (1 if N % 2 else -1), mv=2),
           (SCARLET, XGREEN, AMBER), 0, (0.3, 0.3))
        for t in times(s, "halloween", a, b):
            fx(s, "Fill", t + lag, t + lag + 0.6, FILL, (WHITE,), 20)

    # the end
    a = OUTRO[0]
    if STAR:
        fx(s, "On", a, end, ON.format(s=50, e=50), (AMBER,), 0, (0.5, 2.0))
    else:
        fx(s, "Meteors", a, end, METEORS.format(dir="Down", n=10, sp=8), (WHITE, SNOW), 0, (0.5, 2.0))
    s.windows = [(0.0, c.duration)]
