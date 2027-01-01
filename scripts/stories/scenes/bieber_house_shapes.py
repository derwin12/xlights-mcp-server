"""Justin Bieber 'Megamix' - display-wide Shapes on "99 Whole House w Matrix (last group)" (--overlay): a gold Star
over the whole house on every 'stronger', a Heart on each 'love', a ring on the first 'world' of 'All Around the
World' and on the first 'mean'.

    python matrix_scenes.py stories/scenes/bieber_house_shapes.py SEQ --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import BLOND, CYAN, PINK, WHITE, XRED, YELLOW, times  # noqa: E402
from bieber_fx import add  # noqa: E402

PREFIX = "jb_house_shapes"
BIG = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
       "E_CHECKBOX_Shape_RandomInitial=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
       "E_CHECKBOX_Shapes_RandomMovement=0,E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,"
       "E_SLIDER_Shape_CentreY=40,E_SLIDER_Shape_Growth=100,E_SLIDER_Shape_Lifetime=100,E_SLIDER_Shape_Rotation=0,"
       "E_SLIDER_Shape_StartSize=5,E_SLIDER_Shape_Thickness={th},E_SLIDER_Shapes_Direction=90,"
       "E_SLIDER_Shapes_Velocity=0,E_TEXTCTRL_Shape_Count=1,E_TEXTCTRL_Shapes_Direction=90,"
       "E_TEXTCTRL_Shapes_Velocity=0")
WHOLE = "B_CHOICE_BufferStyle=Default"


def build(s):
    end = s.cues.duration - 0.8
    n = 0
    for t in times(s, "strong"):
        if t + 1.4 < end:
            add(s, "Shape", t - 0.03, t + 1.4, BIG.format(obj="Star", th=12), (YELLOW, WHITE), 30, buf=WHOLE)
            n += 1
    for t in times(s, "love"):
        if t + 1.2 < end and BC.song_of(t) in ("stl", "bf"):
            add(s, "Shape", t - 0.03, t + 1.2, BIG.format(obj="Heart", th=12), (XRED, PINK), 30, buf=WHOLE)
            n += 1
    for pre, song, cols in (("world", "aatw", (CYAN, WHITE)), ("mean", "wdym", (BLOND, WHITE))):
        ts = [t for t in times(s, pre) if BC.song_of(t) == song]
        if ts and ts[0] + 1.0 < end:
            add(s, "Shape", ts[0] - 0.03, ts[0] + 1.0, BIG.format(obj="Circle", th=6), cols, 30, buf=WHOLE)
            n += 1
    s.windows = [(0.0, 0.0)]
    print(f"  {n} display-wide shapes")
