"""'Do You Want to Build a Snowman?' - the four 360 coro mini trees (Lg / Md 360 Mini Tree Coro - 01L / 02R),
copied from textme_minitrees.py (the user's own mini-tree moves).

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/frozen_minitrees.py SEQ --model "$m" --size 10x10 --out SEQ; done

The two sisters: the MEDIUM pair is Anna (magenta / white), the LARGE pair is Elsa (ice / crocus). The pair whose
sister has the moment spirals (Anna while she sings, Elsa on her one line, when she is alone at the window and while
her ice grows), the other pair climbs a soft Garland every 2nd bar; the funeral is shared, dim plum. Hooks: a Fill
ping-pongs between the pairs beat by beat, a Morph climbs all four every 2nd bar, Pinwheels on 'snowman'.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from frozen_common import (ALONE, CROCUS, DAMASK, ELSA, FUNERAL, GROWING, MAGENTA, MINT, MOURN, SAGE,  # noqa: E402
                           WHITE, choruses)
RED, GREEN, GOLD, BLUE, MSG = DAMASK, SAGE, CROCUS, MAGENTA, ELSA   # Anna = magenta, Elsa = ice

BREAK = (0.0, 0.0)          # no spoken break in this song
ORDER = ["Md 360 Mini Tree Coro - 01L", "Lg 360 Mini Tree Coro - 01L", "Lg 360 Mini Tree Coro - 02R",
         "Md 360 Mini Tree Coro - 02R"]


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ORDER[0]


MODEL = model_arg()
PREFIX = "frozen_minitree_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
LEFT = MODEL.endswith("01L")          # side: only mirrors the spiral rotation within a pair
BIG = MODEL.startswith("Lg")          # pair: Md = her, Lg = him
HER = not BIG

BUF = "B_CHOICE_BufferStyle=Per Model Default"
SPIRALS = ("E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
           "E_SLIDER_Spirals_Count=1,E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=50,"
           "E_TEXTCTRL_Spirals_Movement={move}")
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,"
        "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Skip_Size=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp Up/Down|Min=0.00|"
        "Max=100.00|P2=100.00|RV=TRUE|")
MORPH = ("E_CHECKBOX_Morph_AutoRepeat=0,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
         "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=60,"
         "E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
         "E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,"
         "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,"
         "E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=None,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms=3,"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed=14,E_SLIDER_Pinwheel_Thickness=11,"
            "E_SLIDER_Pinwheel_Twist=0")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_End_Radius=17,"
         "E_SLIDER_Shockwave_End_Width=30,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=5")
GARLANDS = ("E_CHOICE_Garlands_Direction=Up,E_SLIDER_Garlands_Spacing=10,E_SLIDER_Garlands_Type=0,"
            "E_TEXTCTRL_Garlands_Cycles=1.0")


def fx(s, name, t0, t1, settings, colors, z, extra=""):
    if t1 - t0 < 0.1:
        return
    st = dict(p.split("=", 1) for p in (BUF + "," + settings + ("," + extra if extra else "")).split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def voice_at(cues, t):
    v = "all"
    for t0, who in cues:
        if t >= t0:
            v = who
    return v


def build(s):
    c = s.cues
    end = c.duration - 0.3
    ch = choruses(s)
    # who the trees follow: Anna (Md pair) sings; Elsa (Lg pair) has her one line and the stretches she is alone /
    # her ice grows; the funeral is shared and dim
    cues = [[0, "female"], [38.0, "male"], [39.8, "male"], [ALONE[1], "female"], [GROWING[0], "male"],
            [FUNERAL[0], "all"], [FUNERAL[1], "female"]]
    mine = "female" if HER else "male"
    rot = (20 if LEFT else -20) * (1 if BIG else -1)   # mirrored within the pair, Lg / Md turn opposite ways
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 1:                                    # hook run
            h = ch[i // 2]
            beats = c.beats_in(a, b) + [b]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):     # ping-pong: Md pair, Lg pair, Md pair...
                if k % 2 == int(BIG):
                    fx(s, "Fill", p, q, FILL, ((RED, GREEN, ELSA, WHITE)[(k // 4) % 4],), 0)
            for t in c.bars_in(a, b)[::2]:
                fx(s, "Morph", t, t + 1.0, MORPH, (WHITE, (MINT if HER else CROCUS)), 10)
            for t in h["snow"]:
                fx(s, "Pinwheel", t, t + 1.2, PINWHEEL, (RED, ELSA, WHITE), 20)
            for t in h["text"]:
                fx(s, "Shockwave", t, t + 0.5, SHOCK, (BLUE if HER else MSG,), 25)
            continue
        if a < BREAK[1] and b > BREAK[0]:                 # split around the text-message break
            parts = [(a, BREAK[0]), (BREAK[1], b)]
            lines = []
            for w, t, _ in c.words:
                if BREAK[0] <= t < BREAK[1] and (not lines or t - lines[-1][0] > 0.9):
                    lines.append((t, voice_at(cues, t)))
            for n, (t, who) in enumerate(lines):
                nxt = lines[n + 1][0] if n + 1 < len(lines) else BREAK[1]
                if who in (mine, "all"):
                    fx(s, "Fill", t, min(nxt, t + 1.6), FILL, (BLUE if HER else MSG, WHITE), 0)
        else:
            parts = [(a, b)]
        for p0, p1 in parts:
            if p1 - p0 < 0.3:
                continue
            bars = [p0] + c.bars_in(p0 + 0.3, p1)[1::2] + [p1]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                who = voice_at(cues, (p + q) / 2)
                if who in (mine, "all"):
                    cols = (MOURN, CROCUS) if who == "all" else ((BLUE, WHITE) if HER else (MSG, GOLD))
                    fx(s, "Spirals", p, q, SPIRALS.format(rot=rot if k % 2 else -rot, move=2), cols, 0,
                       "T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.3")
                else:
                    fx(s, "Garlands", p, min(q, p + 1.5), GARLANDS, (MINT if HER else ELSA,), 0)
    s.windows = [(0.0, c.duration)]
