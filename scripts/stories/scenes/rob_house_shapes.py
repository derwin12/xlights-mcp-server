"""Boney M. 'Rivers of Babylon' - display-wide Shapes on "99 Whole House w Matrix (last group)" (--overlay):
a gold Star over the whole house on every 'zion', a Heart on each 'heart' in the bridge, and a Ripple ring
on the first 'babylon' of each hook.

    python matrix_scenes.py stories/scenes/rob_house_shapes.py SEQ --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import HIB, SEA, SUN, WHITE, times  # noqa: E402
from rob_fx import RIPPLE, add, f  # noqa: E402

PREFIX = "rob_house_shapes"
BIG = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
       "E_CHECKBOX_Shape_RandomInitial=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
       "E_CHECKBOX_Shapes_RandomMovement=0,E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,"
       "E_SLIDER_Shape_CentreY=40,E_SLIDER_Shape_Growth=100,E_SLIDER_Shape_Lifetime=100,E_SLIDER_Shape_Rotation=0,"
       "E_SLIDER_Shape_StartSize=5,E_SLIDER_Shape_Thickness=12,E_SLIDER_Shapes_Direction=90,"
       "E_SLIDER_Shapes_Velocity=0,E_TEXTCTRL_Shape_Count=1,E_TEXTCTRL_Shapes_Direction=90,"
       "E_TEXTCTRL_Shapes_Velocity=0")
WHOLE = "B_CHOICE_BufferStyle=Default"


def build(s):
    end = s.cues.duration - 0.8
    n = 0
    for t in times(s, "zion"):
        if t + 1.4 < end:
            add(s, "Shape", t - 0.03, t + 1.4, BIG.format(obj="Star"), (SUN, WHITE), 30, buf=WHOLE)
            n += 1
    for t in times(s, "heart"):
        if t + 1.2 < end:
            add(s, "Shape", t - 0.03, t + 1.2, BIG.format(obj="Heart"), (HIB, WHITE), 30, buf=WHOLE)
            n += 1
    for name, (a, b) in RC.PARTS:
        if name.startswith("ch"):
            bb = times(s, "babylon", a, b)
            if bb and bb[0] + 1.0 < end:
                st = f(RIPPLE, d3=0, mv="Explode", obj="Circle", th=6, cy="1.0").format(k=0, alt=0, partn=0, partalt=0)
                add(s, "Ripple", bb[0] - 0.03, bb[0] + 1.0, st, (SEA, WHITE), 30, buf=WHOLE)
                n += 1
    s.windows = [(0.0, 0.0)]
    print(f"  {n} display-wide shapes")
