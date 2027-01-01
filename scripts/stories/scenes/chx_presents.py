"""Jonas Brothers 'Coming Home This Christmas' - Group - Presents (MediumPresent-1..4 + 3D Cube-1..4, 11x11).

    python matrix_scenes.py stories/scenes/chx_presents.py SEQ --model "Group - Presents" --size 11x11 --out SEQ

  intro / verse  slow Plasma per present in train blue / camel
  pre            Circles radial pulses on every bar
  choruses       a Shape present (bow on top) pops per bar; white Strobe on 'home'
  sax            Fire with a brass hue shift (gifts glowing gold)
  last chorus    Fireworks per bar, Shape stars on 'home'
  outro          Snowflakes on a dim wash
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_presents"
GIFT = f(SHAPE, obj="Present", cy=50, g=25, life=90, size=20, th=100, n=1)
STAR = f(SHAPE, obj="Star", cy=50, g=50, life=70, size=5, th=50, n=1)
PLAN = {
    "intro": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=1, sp=4), fade=(1.0, 0))],
    "verse": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=1, sp=6))],
    "pre": [dict(fx="Circles", st=f(CIRCLES, bounce=0, bub=0, rad=1, n=2, size=5, sp=8), when="bars")],
    "ch1": [dict(fx="Shape", st=GIFT, when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=8, d=6), when="home", dur=0.6, cols="w", z=10)],
    "ch2": [dict(fx="Shape", st=GIFT, when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=8, d=6), when="home", dur=0.6, cols="w", z=10)],
    "sax": [dict(fx="Fire", st=f(FIRE, loc="Bottom", h=60, hue=8))],
    "ch3": [dict(fx="Fireworks", st=f(FIREWORKS, n=30, ex=3), when="bars"),
            dict(fx="Shape", st=STAR, when="home", dur=1.2, cols=(BRASS, WHITE), z=10)],
    "outro": [dict(fx="Color Wash", st="E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,"
                                      "E_CHECKBOX_ColorWash_VFade=0,E_TEXTCTRL_ColorWash_Cycles=1.0",
                   cols=((4, 30, 80),), fade=(0.3, 3.0)),
              dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=3, sp=4, ty=1), cols="w", z=5)],
}


def build(s):
    run_plan(s, PLAN)
