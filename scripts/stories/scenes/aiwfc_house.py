"""All I Want for Christmas Is You - display-wide moments on '99 Whole House w Matrix (last group)'.

  'wish'       gold / white Shape stars burst across the whole house (the wishing star)
  'christmas' (outro)  the house flips red, white, gold in turn on each one, like the gold stage lights
  the last 'christmas'  a gold flash over the whole house
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from aiwfc_common import CREAM, GOLD, OUTRO, WHITE, times  # noqa: E402

PREFIX = "aw_house"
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
    for t in times(s, "wish"):
        shape(s, t - 0.05, min(t + 2.5, end), (GOLD, WHITE, CREAM), obj="Star", start=4, grow=40, life=40,
              thick=12, count=12)
    xm = times(s, "christmas", OUTRO[0], end)
    for k, t in enumerate(xm[:-1]):
        s.wash(t - 0.05, t + 0.9, ((255, 16, 32), (255, 255, 255), (255, 192, 64))[k % 3], z=19, fade_in=0.05,
               fade_out=0.7)
    if xm:
        s.wash(xm[-1] - 0.05, min(xm[-1] + 1.8, end), (255, 210, 110), z=20, fade_in=0.05, fade_out=1.4)
    s.windows = [(0.0, 0.0)]
    print(f"  {len(times(s, 'wish'))} wish bursts, {len(xm)} outro flips")
