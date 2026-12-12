"""Jonas Brothers 'Coming Home This Christmas' - the four 360 coro mini trees (Md 10x10, Lg 10x17), on the tree models.

    for m in "Md 360 Mini Tree Coro - 01L:10x10" "Lg 360 Mini Tree Coro - 01L:10x17" "Lg 360 Mini Tree Coro - 02R:10x17" \
             "Md 360 Mini Tree Coro - 02R:10x10"; do ... chx_minitrees.py SEQ --model "${m%%:*}" --size "${m##*:}"; done

Verse: Snowstorm swirling round the cones; pre: a Marquee garland climbing; choruses: the Md pair and the Lg pair trade
bars - Bars rising on one pair while the other Shimmers - with Strobe on 'home'; sax: Plasma; last
chorus: Fireworks per bar; outro: Snowflakes.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_minitrees"


def plan(lg):
    off = 1 if lg else 0
    ch = [dict(fx="Bars", st=f(BARS, d3=1, grad=1, dir="up", n=2, cy=1), when="bars"),
          dict(fx="Strobe", st=f(STROBE, n=6, d=6), when="home", dur=0.6, cols="w", z=10)]
    return {
        "intro": [dict(fx="Snowstorm", st=f(SNOWSTORM, n=15, ln=6, sp=6), fade=(1.0, 0))],
        "verse": [dict(fx="Snowstorm", st=f(SNOWSTORM, n=20, ln=8, sp=8))],
        "pre": [dict(fx="Marquee", st=f(MARQUEE, band=2, skip=2, sp=5, th=1), when="bars2")],
        "ch1": ch if off == 0 else [dict(fx="Shimmer", st=f(SHIMMER, cy=4))] + ch[1:],
        "ch2": ch if off == 1 else [dict(fx="Shimmer", st=f(SHIMMER, cy=4))] + ch[1:],
        "sax": [dict(fx="Plasma", st=f(PLASMA, dens=1, sty=2, sp=8))],
        "ch3": [dict(fx="Fireworks", st=f(FIREWORKS, n=30, ex=3), when="bars")],
        "outro": [dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=3, sp=4, ty=1), cols="w", fade=(0, 3.0))],
    }


def build(s):
    run_plan(s, plan(s.H > 12))
