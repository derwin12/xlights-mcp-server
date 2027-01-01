"""Jonas Brothers 'Coming Home This Christmas' - display-wide Shapes (instead of the earlier songs' display-wide
Shockwave rings): on each title line's 'home' one big Shape grows from the middle of the house across every prop -
a present, a snowflake, a Christmas tree, a star, taking turns; the last 'home' gets a star in brass + white.

    python matrix_scenes.py stories/scenes/chx_house_shapes.py SEQ --model "99 Whole House w Matrix (last group)" \
        --size 1000x400 --overlay --out SEQ        (then re-run add_end_fade.py)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

import sys as _s
from chx_common import lines, times  # noqa: E402
from chx_fx import COLS, add  # noqa: E402
from chx_common import part_of  # noqa: E402

PREFIX = "chx_house_shapes"
OBJS = ["Present", "Snowflake", "Tree", "Star"]
BIG = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
       "E_CHECKBOX_Shape_RandomInitial=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
       "E_CHECKBOX_Shapes_RandomMovement=0,E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,"
       "E_SLIDER_Shape_CentreY=40,E_SLIDER_Shape_Growth=100,E_SLIDER_Shape_Lifetime=100,E_SLIDER_Shape_Rotation=0,"
       "E_SLIDER_Shape_StartSize=5,E_SLIDER_Shape_Thickness=12,E_SLIDER_Shapes_Direction=90,"
       "E_SLIDER_Shapes_Velocity=0,E_TEXTCTRL_Shape_Count=1,E_TEXTCTRL_Shapes_Direction=90,"
       "E_TEXTCTRL_Shapes_Velocity=0")


def build(s):
    end = s.cues.duration - 0.8
    hs = [t for a, b, t in lines(s)]
    for k, t in enumerate(hs):
        if t + 1.0 > end:
            continue
        last = k == len(hs) - 1
        obj = "Star" if last else OBJS[k % len(OBJS)]
        cols = (BRASS, WHITE) if last else COLS[part_of(t)]
        add(s, "Shape", t - 0.03, t + (1.6 if last else 1.0), BIG.format(obj=obj), cols, 30,
            buf="B_CHOICE_BufferStyle=Default")
    s.windows = [(0.0, 0.0)]
    print(f"  {len(hs)} display-wide shapes on the title 'home's")
