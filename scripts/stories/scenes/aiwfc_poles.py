"""All I Want for Christmas Is You (from Not Christmas Till Somebody Cries) (from Fireball) - the Pixie Poles (Group - Pixie Poles, 6 poles): real moves instead of colour washes, never a VU Meter.

    python matrix_scenes.py stories/scenes/hitroad_poles.py F:/ShowFolderQA/Mariah-Carey-All-I-Want-For-Christmas-Is-You.xsq \
        --model "Group - Pixie Poles" --size 6x50 --out ...

Settings are the user's own most-used Pixie Pole moves, mined from 338 sequences in E:/2023/ShowFolder3D (2026-11-30:
SingleStrand chases 8862, Shockwave 4209, Morph 1783, Spirals 1433, Fill 1108, Bars 741, Pinwheel 661, Garlands 241),
each pole rendering on its own (Per Model Default):
  verses / bridge  Spirals (2 spirals, slow) per 2 bars, turning the other way each time, in the opal colours;
                   Garlands climb on every 4th bar
  choruses         per beat: Fill up (beats 1, 3) and a SingleStrand chase up the pole (beats 2, 4); a Morph bar
                   rising on each bar; white Shockwaves on 'lightning strikes'; fast 3-colour opal Spirals on
                   'opalite'; gold Garlands on 'sunshine'
User 2026-11-30: "lets not use VU meter again for these props".
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from aiwfc_common import ICE, AQUA, GOLD, GREEN, LAV, PINK, RED, ROSE, TEAL, WHITE, choruses, times  # noqa: E402

PREFIX = "aw_poles"
PER_POLE = "B_CHOICE_BufferStyle=Per Model Default"

SPIRALS = ("E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
           "E_SLIDER_Spirals_Count={count},E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=30,"
           "E_TEXTCTRL_Spirals_Movement={move}")
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,"
        "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Position=100,"
        "E_SLIDER_Fill_Skip_Size=0")
CHASE = ("B_CHOICE_BufferTransform=Rotate CC 90,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1=Right-Left,"
         "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_Skips_Direction=Left,"
         "E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=60,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,"
         "E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Rotations=1.0")
MORPH = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,"
         "E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=20,E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,"
         "E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0,"
         "E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,"
         "E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_End_Radius=118,"
         "E_SLIDER_Shockwave_End_Width=130,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=62")
GARLANDS = ("E_CHOICE_Garlands_Direction=Up,E_SLIDER_Garlands_Spacing=10,E_SLIDER_Garlands_Type=0,"
            "E_TEXTCTRL_Garlands_Cycles=1.0")

VERSE_COLS = [(TEAL, PINK), (LAV, AQUA), (PINK, WHITE), (TEAL, LAV)]
CHORUS_COLS = [(ROSE, WHITE), (GREEN, GOLD), (RED, PINK)]


def fx(s, name, t0, t1, settings, colors, z, extra=""):
    st = dict(p.split("=", 1) for p in (PER_POLE + "," + settings + ("," + extra if extra else "")).split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:      # verse / bridge / outro
            bars = [a] + c.bars_in(a + 0.3, b)[1::2] + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                if q - p > 0.3:
                    fx(s, "Spirals", p, q, SPIRALS.replace("Thickness=30", "Thickness=50").format(
                       count=3, rot=60 if k % 2 else -60, move=1.0), (RED, WHITE), 0, "T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.3")  # barber / candy-cane pole
            for t in c.bars_in(a, b)[::4]:
                fx(s, "Garlands", t, min(t + 1.2, b), GARLANDS, (GOLD,), 10)
        else:               # chorus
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
            for t in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:4]:
                fx(s, "Shockwave", t, t + 0.45, SHOCK, (WHITE,), 20)
            for o in (h["opal1"], h["opal2"]):
                fx(s, "Spirals", o, o + 2.5, SPIRALS.format(count=3, rot=120, move=4.0), (GOLD, WHITE, RED), 25)
            if h["sunshine"]:
                fx(s, "Garlands", h["sunshine"], h["sunshine"] + 1.6, GARLANDS, (GOLD,), 25)
    st = times(s, "storm")
    if st:
        for t in (st[0], st[0] + 1.0):
            fx(s, "Shockwave", t, t + 0.45, SHOCK, (WHITE,), 20)
