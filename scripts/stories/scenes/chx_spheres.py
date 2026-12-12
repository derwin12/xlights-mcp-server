"""Jonas Brothers 'Coming Home This Christmas' - Group - Pixie Spheres (each sphere on its own).

    python matrix_scenes.py stories/scenes/chx_spheres.py SEQ --model "Group - Pixie Spheres" --size 10x5 --out SEQ

Verse: slow Plasma colour flow; pre: Shimmer; choruses: Color Wash stepping through the chorus pair per beat
(baubles changing colour), white Strobe on 'home'; sax: Fire with a gold hue (lit lanterns); last chorus: Circles
bubbles + Strobe; outro: brass wash fading.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_spheres"
PLAN = {
    "intro": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=1, sp=3), fade=(1.0, 0))],
    "verse": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=1, sp=5))],
    "pre": [dict(fx="Shimmer", st=f(SHIMMER, cy=3))],
    "ch1": [dict(fx="Color Wash", st=WASH, when="beats", cols="a"),
            dict(fx="Color Wash", st=WASH, when="beats2", cols="b", z=2),
            dict(fx="Strobe", st=f(STROBE, n=4, d=6), when="home", dur=0.6, cols="w", z=10)],
    "ch2": [dict(fx="Color Wash", st=WASH, when="beats", cols="a"),
            dict(fx="Color Wash", st=WASH, when="beats2", cols="b", z=2),
            dict(fx="Strobe", st=f(STROBE, n=4, d=6), when="home", dur=0.6, cols="w", z=10)],
    "sax": [dict(fx="Fire", st=f(FIRE, loc="Bottom", h=80, hue=6))],
    "ch3": [dict(fx="Circles", st=f(CIRCLES, bounce=0, bub=1, rad=0, n=3, size=3, sp=10)),
            dict(fx="Strobe", st=f(STROBE, n=4, d=5), when="beats2", dur=0.3, cols="w", z=10)],
    "outro": [dict(fx="Color Wash", st=WASH, cols=(BRASS,), fade=(0.3, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
