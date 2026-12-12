"""Jonas Brothers 'Coming Home This Christmas' - the Pixie Poles (Group - Pixie Poles, 6x50 each, per pole).

    python matrix_scenes.py stories/scenes/chx_poles.py SEQ --model "Group - Pixie Poles" --size 6x50 --out SEQ

  intro / verse  the station's candles: Fire from the base, low, warm
  pre            a camel / white Marquee band climbing (reversing every 2 bars)
  choruses       Bars rising per bar, direction swapping; white Strobe on 'home'; brass Meteors up on 'coming'
  sax            Plasma brass / red, slow
  last chorus    the train's sparks: brass Meteors up, fast; Fireworks on 'home'
  outro          candles again, dying down
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_poles"
PLAN = {
    "intro": [dict(fx="Fire", st=f(FIRE, loc="Bottom", h=30, hue=0), fade=(1.5, 0))],
    "verse": [dict(fx="Fire", st=f(FIRE, loc="Bottom", h=45, hue=0))],
    "pre": [dict(fx="Marquee", st=f(MARQUEE, band=4, skip=4, sp=4, th=6), when="bars2", cols=(PINE, WHITE))],
    "ch1": [dict(fx="Bars", st=f(BARS, d3=1, grad=1, dir="up", n=2, cy=1), when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=6, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Meteors", st=f(METEORS, dir="Up", n=10, ln=25, sp=20), when="coming", dur=1.2,
                 cols=(BRASS, WHITE), z=8)],
    "ch2": [dict(fx="Bars", st=f(BARS, d3=1, grad=1, dir="down", n=2, cy=1), when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=6, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Meteors", st=f(METEORS, dir="Up", n=10, ln=25, sp=20), when="coming", dur=1.2,
                 cols=(BRASS, WHITE), z=8)],
    "sax": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=1, sp=6))],
    "ch3": [dict(fx="Meteors", st=f(METEORS, dir="Up", n=14, ln=30, sp=30), cols=(BRASS, WHITE)),
            dict(fx="Fireworks", st=f(FIREWORKS, n=40, ex=6), when="home", dur=1.4, cols=(BRASS, WHITE), z=10)],
    "outro": [dict(fx="Fire", st=f(FIRE, loc="Bottom", h=30, hue=0), fade=(0.3, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
