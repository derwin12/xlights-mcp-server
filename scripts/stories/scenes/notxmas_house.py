"""Not Christmas Till Somebody Cries - display-wide moments on '99 Whole House w Matrix (last group)'.

  'cries'   icy-blue / white Shape snowflakes burst across the whole house (the snow globe shaken), 1.8 s
  'tears'   a short icy-blue wash over the house, like a tear
  the last 'cries'  a pink / white flash over the whole house
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from notxmas_common import ICE, PINK, WHITE, times  # noqa: E402

PREFIX = "nx_house"
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
         "E_CHECKBOX_Shape_RandomInitial=1,E_CHECKBOX_Shape_RandomLocation=1,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,E_SLIDER_Shape_CentreY=50,"
         "E_SLIDER_Shape_Growth={grow},E_SLIDER_Shape_Lifetime={life},E_SLIDER_Shape_Points=6,"
         "E_SLIDER_Shape_Rotation=0,E_SLIDER_Shape_StartSize={start},E_SLIDER_Shape_Thickness={thick},"
         "E_TEXTCTRL_Shape_Count={count},T_TEXTCTRL_Fadein=0.10,T_TEXTCTRL_Fadeout=0.40")


def shape(s, t0, t1, cols, z=30, **kw):
    st = dict(p.split("=", 1) for p in SHAPE.format(**kw).split(","))
    s.fx.append(Fx("Shape", snap(t0), snap(t1), st, palette(*cols), z, {}))


def build(s):
    end = s.cues.duration - 1.0
    cr = times(s, "cries")
    for t in cr:
        shape(s, t - 0.05, min(t + 1.8, end), (ICE, WHITE), obj="Snowflake", start=6, grow=50, life=50, thick=10,
              count=10)
    for t in times(s, "tears"):
        s.wash(t - 0.05, t + 1.0, (60, 150, 255), z=19, fade_in=0.05, fade_out=0.8)
    if cr:
        s.wash(cr[-1] - 0.05, min(cr[-1] + 1.5, end), (255, 150, 200), z=20, fade_in=0.05, fade_out=1.2)
    s.windows = [(0.0, 0.0)]
    print(f"  {len(cr)} snowflake bursts")
