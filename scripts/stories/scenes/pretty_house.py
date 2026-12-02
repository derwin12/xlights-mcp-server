"""Pretty Baby - display-wide moments on '99 Whole House w Matrix (last group)' instead of the shockwaves of the last
songs (user 2026-12-01: "change up a few things so this sequence is more unique").

    python matrix_scenes.py stories/scenes/pretty_house.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq \
        --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out ...
    (then re-run add_end_fade.py - that group carries the end fade)

  'kiss me now'      red / pink / white Shape hearts bloom at random spots across the whole house (1.8 s)
  'stars'            gold / white Shape stars pop all over the house and twinkle out (2.5 s)
  'la-da-da' bridge  candy canes (the Shape effect's own Candy Cane) pop across the house on the 'la's
Shape sizes are buffer pixels (ShapeEffect.cpp: start size + growth over the lifetime, max 100), so on the group's
1000-wide buffer each heart ends ~200 px across - a fifth of the house - thick (Thickness) and fading as it grows.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from pretty_common import CREAM, GOLD, PINK, RED, ROSE, WHITE, choruses, times  # noqa: E402

PREFIX = "pb_house"
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
         "E_CHECKBOX_Shape_RandomInitial=1,E_CHECKBOX_Shape_RandomLocation=1,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,E_SLIDER_Shape_CentreY=50,"
         "E_SLIDER_Shape_Growth={grow},E_SLIDER_Shape_Lifetime={life},E_SLIDER_Shape_Points=5,"
         "E_SLIDER_Shape_Rotation=0,E_SLIDER_Shape_StartSize={start},E_SLIDER_Shape_Thickness={thick},"
         "E_TEXTCTRL_Shape_Count={count},T_TEXTCTRL_Fadein=0.10,T_TEXTCTRL_Fadeout=0.40")


def shape(s, t0, t1, cols, z=30, **kw):
    st = dict(p.split("=", 1) for p in SHAPE.format(**kw).split(","))
    s.fx.append(Fx("Shape", snap(t0), snap(t1), st, palette(*cols), z, {}))


def build(s):
    end = s.cues.duration - 1.0
    n = 0
    for h in choruses(s):
        t = h["kiss"]
        shape(s, t - 0.05, t + 1.8, (RED, PINK, WHITE), obj="Heart", start=10, grow=100, life=70, thick=30, count=6)
        t = h["stars"]
        shape(s, t - 0.05, t + 2.5, (GOLD, WHITE, CREAM), obj="Star", start=4, grow=40, life=40, thick=12, count=12)
        n += 2
    for t in times(s, "stars", 167.0, end):           # the outro's 'stars' too
        shape(s, t - 0.05, min(t + 2.5, end), (GOLD, WHITE, CREAM), obj="Star", start=4, grow=40, life=40, thick=12,
              count=12)
        n += 1
    la = [t for w, t, _ in s.cues.words if w in ("la", "da") and 125 < t < 137]
    for k, t in enumerate(la[::3]):
        shape(s, t, t + 1.4, (RED, WHITE, ROSE), obj="Candy Cane", start=20, grow=60, life=80, thick=14, count=4)
        n += 1
    s.windows = [(0.0, 0.0)]
    print(f"  {n} display-wide shape moments")
