"""Happy Boy (copied from Pretty Baby) - the candy canes (Group - Candy Canes: Cane-1..4, 51x100 custom), dark in every pipeline song before
(user 2026-12-01: "make this sequence more unique ... perhaps add some candy cane effects").

    python matrix_scenes.py stories/scenes/pretty_canes.py F:/ShowFolderQA/Beat-Farmers-Happy-Boy.xsq \
        --model "Group - Candy Canes" --size 51x100 --out ...

Settings are the user's own most-used cane moves (mined 2026-12-01 from Group - Candy Canes in 213 sequences of
E:/2023/ShowFolder3D: SingleStrand 6647, Spirals 1887, Bars 895, Morph 1428, Pinwheel 1182, Shockwave 1100, Fill 1101,
Marquee 219), in candy-cane red / white with the song's rose / gold:
  verses / bridge  red-white candy-stripe Spirals per 2 bars, twisting the other way each time (the canes look like
                   real candy canes, slowly turning); a white chase bounces along them every 4th bar
  choruses         per beat: Fill up (beats 1, 3) then a chase from the head (beats 2, 4); a Morph per bar; a
                   Pinwheel on 'crazy', a Shockwave on 'kiss', gold Bars rising on 'stars', rose Fill on 'arms'
  bridge           'la-da-da': a red / white Marquee runs round the canes
  outro            slow candy stripes, a white Shockwave on each 'stars', twinkle out
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from hlw_common import PALETTE as P, ORANGE as RED, PURPLE as WHITE, times  # noqa: E402

ROSE, GOLD = P.sig, P.glow   # the song's colour story (song_palette.py); Halloween: the candy stripes are orange / purple
from hlw_common import choruses as _choruses  # noqa: E402


def choruses(s):
    """Happy Boy keys under Pretty Baby's names: kiss = the first 'happy', stars = 'good', arms = the first 'hey'."""
    out = []
    for h in _choruses(s):
        out.append(dict(h, kiss=h["lightning"], stars=h["sky2"], arms=h["sunshine"]))
    return out

PREFIX = "hlw_canes"
PM = "B_CHOICE_BufferStyle=Per Model Default"
CANDY = (PM + ",E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,"
         "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=3,E_SLIDER_Spirals_Rotation={rot},"
         "E_SLIDER_Spirals_Thickness=50,E_TEXTCTRL_Spirals_Movement={move},T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.3")
BOUNCE = (PM + ",E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1=Bounce from Left,E_CHOICE_Fade_Type=None,"
          "E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
          "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
          "E_SLIDER_Color_Mix1=20,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,"
          "E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations=1")
CHASE = (PM + ",E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1=Left-Right,E_CHOICE_Fade_Type=From Head,"
         "E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
         "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
         "E_SLIDER_Color_Mix1=60,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,"
         "E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations=1.0")
FILL = (PM + ",E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,"
        "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Position=100,"
        "E_SLIDER_Fill_Skip_Size=0")
MORPH = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,"
         "E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=20,E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,"
         "E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,"
         "E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,"
         "E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0")
PINWHEEL = (PM + ",E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms=2,"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed=10,E_SLIDER_Pinwheel_Thickness=30,E_SLIDER_Pinwheel_Twist=0")
SHOCK = (PM + ",E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=5,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_End_Radius=25,"
         "E_SLIDER_Shockwave_End_Width=23,E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=5")
BARS = ("E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=up,"
        "E_SLIDER_Bars_BarCount=1,E_TEXTCTRL_Bars_Cycles=1.0")
MARQUEE = ("B_CHOICE_BufferStyle=Per Model Single Line,E_CHECKBOX_Marquee_PixelOffsets=0,E_CHECKBOX_Marquee_Reverse=0,"
           "E_CHECKBOX_Marquee_WrapX=0,E_CHECKBOX_Marquee_WrapY=0,E_NOTEBOOK_Marquee=Settings,E_SLIDER_MarqueeXC=0,"
           "E_SLIDER_MarqueeYC=0,E_SLIDER_Marquee_Band_Size=11,E_SLIDER_Marquee_ScaleX=100,E_SLIDER_Marquee_ScaleY=100,"
           "E_SLIDER_Marquee_Skip_Size=14,E_SLIDER_Marquee_Speed=6,E_SLIDER_Marquee_Stagger=0,E_SLIDER_Marquee_Start=0,"
           "E_SLIDER_Marquee_Thickness=1")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=7,E_SLIDER_Twinkle_Steps=66,T_TEXTCTRL_Fadeout=1")
CHORUS_COLS = P.chorus_pairs


def fx(s, name, t0, t1, settings, colors, z):
    if t1 - t0 < 0.1:
        return
    st = dict(p.split("=", 1) for p in settings.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def candy(s, a, b, slow=False):
    c = s.cues
    bars = [a] + c.bars_in(a + 0.3, b)[1::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        mv = ("0.4", "-0.4") if slow else ("0.8", "-0.8")
        fx(s, "Spirals", p, q, CANDY.format(rot=(20, -20)[k % 2], move=mv[k % 2]), (RED, WHITE), 0)
    for t in c.bars_in(a, b)[2::4]:
        fx(s, "SingleStrand", t, min(t + 2.2, b), BOUNCE, (WHITE,), 10)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.windows = [(0.0, c.duration)]
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:
            if i == 4:          # verse... bridge (125-136): marquee on the la-da-da, stripes before it
                la = times(s, "la", a, b)
                m0 = la[0] if la else a
                candy(s, a, m0)
                fx(s, "Marquee", m0, b, MARQUEE, (RED, WHITE), 0)
            elif i == 6:        # outro
                candy(s, a, b, slow=True)
                for t in times(s, "halloween", a, b):
                    fx(s, "Shockwave", t, t + 0.7, SHOCK, (WHITE,), 20)
                fx(s, "Twinkle", max(a, b - 8), b, TWINKLE, P.twinkle("outro"), 15)
            else:
                candy(s, a, b, slow=(i == 0))
            continue
        h = ch[i // 2]
        cols = CHORUS_COLS[min(i // 2, 2)]
        beats = c.beats_in(a, b) + [b]
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            if q - p < 0.1:
                continue
            if k % 2 == 0:
                fx(s, "Fill", p, q, FILL, (cols[0],), 0)
            else:
                fx(s, "SingleStrand", p, q, CHASE, (cols[1], cols[0]), 0)
        for t in c.bars_in(a, b):
            fx(s, "Morph", t, t + 0.8, MORPH, (WHITE, cols[1]), 10)
        fx(s, "Pinwheel", h["onyx"], h["onyx"] + 1.6, PINWHEEL, (P.sig, WHITE), 20)
        fx(s, "Shockwave", h["kiss"], h["kiss"] + 0.7, SHOCK, (ROSE, WHITE), 25)
        fx(s, "Bars", h["stars"], h["stars"] + 1.2, BARS, (GOLD, WHITE), 25)
        if h["arms"]:
            fx(s, "Fill", h["arms"], h["arms"] + 1.0, FILL, (ROSE,), 25)
