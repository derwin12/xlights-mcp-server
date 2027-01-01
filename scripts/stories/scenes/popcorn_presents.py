"""Popcorn 2k18 (copied from Pretty Baby) - the 3D cubes and medium presents (Group - Presents: MediumPresent-1..4 + 3D Cube-1..4, cubes 11x11
custom with Top / Right / Left submodels) - dark in every pipeline song before (user 2026-12-01: "do we place any
effects on the 3d-cubes?" -> yes).

    python matrix_scenes.py stories/scenes/pretty_presents.py F:/ShowFolderQA/Teknova-Popcorn-2k18.xsq \
        --model "Group - Presents" --size 11x11 --out ...

Settings are the user's own cube / present moves (mined 2026-12-01 from E:/2023/ShowFolder3D: Fan in 14 songs,
Shockwave, SingleStrand chases Stacked Z Vertically, Bars 3D expand, Spirals 3 arms thick), each prop on its own
(Per Model Default) except the Per Preview shockwave that rolls across all of them:
  verses   red / white 3-arm Spirals per 2 bars (wrapped gifts), turning the other way each time
  choruses a Fan per bar (4 blades), a chase on the off-beats, a Per Preview Shockwave over all on 'kiss',
           gold Bars expanding on 'stars', rose on 'arms'
  bridge   white Fans on the 'la-da's; outro: slow gift spirals, twinkle out
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from popcorn_common import CREAM, GOLD, GREEN, PINK, RED, WHITE, SP_ORANGE as ROSE, times  # noqa: E402
from popcorn_common import choruses as _choruses  # noqa: E402


def choruses(s):
    """Popcorn 2k18 keys under Pretty Baby's names: kiss = the first 'happy', stars = 'good', arms = the first 'hey'."""
    out = []
    for h in _choruses(s):
        out.append(dict(h, kiss=h["lightning"], stars=h["sky2"], arms=h["sunshine"]))
    return out

PREFIX = "popcorn_presents"
PM = "B_CHOICE_BufferStyle=Per Model Default"
SPIRAL = (PM + ",E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
          "E_SLIDER_Spirals_Count=3,E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=80,"
          "E_TEXTCTRL_Spirals_Movement={move},T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.3")
FAN = (PM + ",E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_NOTEBOOK_Fan=Position,E_SLIDER_Fan_Accel=0,"
       "E_SLIDER_Fan_Blade_Angle=90,E_SLIDER_Fan_Blade_Width=100,E_SLIDER_Fan_CenterX=50,E_SLIDER_Fan_CenterY=50,"
       "E_SLIDER_Fan_Duration=100,E_SLIDER_Fan_Element_Width=100,E_SLIDER_Fan_End_Radius=75,E_SLIDER_Fan_Num_Blades=4,"
       "E_SLIDER_Fan_Num_Elements=1,E_SLIDER_Fan_Revolutions=360,E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=1")
CHASE = ("B_CHOICE_BufferStyle=Stacked Z Vertically,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1=Left-Right,"
         "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
         "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
         "E_SLIDER_Color_Mix1=5,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,"
         "E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations=1")
SHOCK = ("B_CHOICE_BufferStyle=Per Preview,E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,"
         "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
         "E_SLIDER_Shockwave_End_Radius=82,E_SLIDER_Shockwave_End_Width=81,E_SLIDER_Shockwave_Start_Radius=1,"
         "E_SLIDER_Shockwave_Start_Width=5")
BARS = (PM + ",E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=expand,"
        "E_SLIDER_Bars_BarCount=1,E_TEXTCTRL_Bars_Center=0,E_TEXTCTRL_Bars_Cycles=2")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=7,E_SLIDER_Twinkle_Steps=66,T_TEXTCTRL_Fadeout=1")
CHORUS_COLS = [(RED, WHITE), (GREEN, GOLD), (ROSE, WHITE)]


def fx(s, name, t0, t1, settings, colors, z):
    if t1 - t0 < 0.1:
        return
    st = dict(p.split("=", 1) for p in settings.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def gifts(s, a, b, slow=False):
    bars = [a] + s.cues.bars_in(a + 0.3, b)[1::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        mv = "0.5" if slow else "1.0"
        fx(s, "Spirals", p, q, SPIRAL.format(rot=(20, -20)[k % 2], move=(mv, "-" + mv)[k % 2]),
           ((RED, WHITE), (GREEN, WHITE), (RED, GOLD))[k % 3], 0)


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
            if i == 4:                                   # bridge: white fans on the la-da-da
                la = [t for w, t, _ in c.words if a <= t < b and w in ("la", "da")]
                gifts(s, a, la[0] if la else b)
                for k, t in enumerate(la[::2]):
                    fx(s, "Fan", t, t + 0.9, FAN.format(rev=k % 2), (WHITE, PINK), 10)
            elif i == 6:                                 # outro
                gifts(s, a, b, slow=True)
                fx(s, "Twinkle", max(a, b - 8), b, TWINKLE, (WHITE, CREAM, RED), 15)
            else:
                gifts(s, a, b, slow=(i == 0))
            continue
        h = ch[i // 2]
        cols = CHORUS_COLS[min(i // 2, 2)]
        bars = c.bars_in(a, b) + [b]
        for k, (p, q) in enumerate(zip(bars, bars[1:])):
            fx(s, "Fan", p, q, FAN.format(rev=k % 2), cols, 0)
        for k, t in enumerate(c.beats_in(a, b)):
            if k % 2 == 1:
                fx(s, "SingleStrand", t, t + 0.5, CHASE, (WHITE, cols[0]), 10)
        fx(s, "Shockwave", h["kiss"], h["kiss"] + 0.9, SHOCK, (ROSE, WHITE), 25)
        fx(s, "Bars", h["stars"], h["stars"] + 1.5, BARS, (GOLD, WHITE), 25)
        if h["arms"]:
            fx(s, "Bars", h["arms"], h["arms"] + 1.2, BARS, (ROSE, PINK), 25)
