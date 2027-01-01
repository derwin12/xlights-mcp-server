"""Jonas Brothers 'Coming Home This Christmas' - the mega tree stars (Mega Super Star / Mega Star, 30x30).

    python matrix_scenes.py stories/scenes/chx_star.py SEQ --model "Mega Super Star" --size 30x30 --out SEQ

  intro / verse  slow radial Circles in train blue / camel, Snowflakes drifting over them
  pre            a Shape star grows out of the centre on every bar (pine / brass)
  choruses       a Fireworks burst per bar, a white Strobe flash on every 'home', a Shape snowflake on 'coming'
  sax            Plasma in brass / red (the solo's warm glow), Shimmer on the beats
  last chorus    Shape stars bursting per beat, Fireworks on 'home'
  outro          brass wash fading, Snowflakes
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_star"
STAR = f(SHAPE, obj="Star", cy=50, g=40, life=60, size=5, th=40, n=1)
FLAKE = f(SHAPE, obj="Snowflake", cy=50, g=60, life=80, size=5, th=30, n=1)
PLAN = {
    "intro": [dict(fx="Circles", st=f(CIRCLES, bounce=0, bub=0, rad=1, n=2, size=6, sp=4), fade=(1.0, 0.3)),
              dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=5, sp=6, ty=1), cols="w", z=5)],
    "verse": [dict(fx="Circles", st=f(CIRCLES, bounce=0, bub=0, rad=1, n=3, size=6, sp=6)),
              dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=5, sp=8, ty=2), cols="w", z=5)],
    "pre": [dict(fx="Shape", st=STAR, when="bars"),
            dict(fx="Twinkle", st=f(TWINKLE, n=10, st=40), cols="w", z=5)],
    "ch1": [dict(fx="Fireworks", st=f(FIREWORKS, n=40, ex=4), when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=8, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Shape", st=FLAKE, when="coming", dur=1.0, cols="w", z=8)],
    "ch2": [dict(fx="Fireworks", st=f(FIREWORKS, n=40, ex=4), when="bars"),
            dict(fx="Strobe", st=f(STROBE, n=8, d=6), when="home", dur=0.6, cols="w", z=10),
            dict(fx="Shape", st=FLAKE, when="coming", dur=1.0, cols="w", z=8)],
    "sax": [dict(fx="Plasma", st=f(PLASMA, dens=2, sty=1, sp=8)),
            dict(fx="Shimmer", st=f(SHIMMER, cy=2), when="beats2", dur=0.3, cols="w", z=6)],
    "ch3": [dict(fx="Shape", st=STAR, when="beats"),
            dict(fx="Fireworks", st=f(FIREWORKS, n=60, ex=8), when="home", dur=1.5, cols=(BRASS, WHITE), z=10)],
    "outro": [dict(fx="Color Wash", st=WASH, cols=(BRASS,), fade=(0.3, 3.0)),
              dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=5, sp=6, ty=1), cols="w", z=5)],
}


def build(s):
    run_plan(s, PLAN, buf="")
