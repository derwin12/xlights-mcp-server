"""Jonas Brothers 'Coming Home This Christmas' - the candy canes (Group - Candy Canes, 51x100 custom), in the
station market's peppermint pink / white (candy stripes stay pink-white, the song's colours ride on top).

    python matrix_scenes.py stories/scenes/chx_canes.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ

  intro / verse  a slow peppermint Marquee of stripes running along each cane
  pre            Shimmer in pine / brass on the beats
  choruses       Marquee stripes fast, reversing every bar; white Strobe on 'home'; brass Meteors down on 'coming'
  sax            Twinkle brass / red under a slow Marquee
  last chorus    Bars sliding (3D, highlight-free) per bar, Strobe on the beats
  outro          slow stripes fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_canes"
STRIPES = f(MARQUEE, band=3, skip=3, sp=2, th=6)
FAST = f(MARQUEE, band=3, skip=3, sp=8, th=6)
PLAN = {
    "intro": [dict(fx="Marquee", st=STRIPES, cols=(PEPPER, WHITE), fade=(1.0, 0))],
    "verse": [dict(fx="Marquee", st=STRIPES, when="bars2", cols=(PEPPER, WHITE))],
    "pre": [dict(fx="Shimmer", st=f(SHIMMER, cy=4), when="beats", dur=0.4)],
    "ch1": [dict(fx="Marquee", st=FAST, when="bars", cols=(PEPPER, WHITE)),
            dict(fx="Strobe", st=f(STROBE, n=10, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Meteors", st=f(METEORS, dir="Down", n=12, ln=20, sp=25), when="coming", dur=1.0,
                 cols=(BRASS,), z=8)],
    "ch2": [dict(fx="Marquee", st=FAST, when="bars", cols=(SRED, WHITE)),
            dict(fx="Strobe", st=f(STROBE, n=10, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Meteors", st=f(METEORS, dir="Down", n=12, ln=20, sp=25), when="coming", dur=1.0,
                 cols=(BRASS,), z=8)],
    "sax": [dict(fx="Marquee", st=STRIPES, cols=(BRASS, SRED)),
            dict(fx="Twinkle", st=f(TWINKLE, n=15, st=30), cols="w", z=5)],
    "ch3": [dict(fx="Bars", st=f(BARS, d3=1, grad=0, dir="expand", n=1, cy=2), when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=6, d=5), when="beats2", dur=0.3, cols="w", z=10)],
    "outro": [dict(fx="Marquee", st=STRIPES, cols=(PEPPER, WHITE), fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
