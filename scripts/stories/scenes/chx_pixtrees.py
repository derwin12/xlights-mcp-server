"""Jonas Brothers 'Coming Home This Christmas' - PixTree-1..3 (6x25) and their stars (10x10), one model at a time.

    for m in PixTree-1 PixTree-2 PixTree-3; do python matrix_scenes.py stories/scenes/chx_pixtrees.py SEQ --model $m --size 6x25 --out SEQ; done
    for m in PixTree-1-Star PixTree-2-Star PixTree-3-Star; do ... --size 10x10 ...; done

Trees: Snowflakes in the verse; Marquee garland bands winding up in the pre; Meteors up per bar in the choruses
(trees take turns on 'home' with a Strobe: tree n flashes on every 3rd 'home'); Liquid gold in the sax break; Bars
expanding in the last chorus. Stars: Shimmer in the verses, a Shape star per bar in the choruses, Strobe on 'home'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_pixtrees"
TREE = {
    "intro": [dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=3, sp=5, ty=1), cols="w", fade=(1.0, 0))],
    "verse": [dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=4, sp=6, ty=2), cols="aw")],
    "pre": [dict(fx="Marquee", st=f(MARQUEE, band=2, skip=3, sp=4, th=1), when="bars2")],
    "ch1": [dict(fx="Meteors", st=f(METEORS, dir="Up", n=8, ln=30, sp=15), when="bars")],
    "ch2": [dict(fx="Meteors", st=f(METEORS, dir="Up", n=8, ln=30, sp=15), when="bars")],
    "sax": [dict(fx="Liquid", st=LIQUID, cols=(BRASS, SRED))],
    "ch3": [dict(fx="Bars", st=f(BARS, d3=1, grad=0, dir="expand", n=1, cy=2), when="bars")],
    "outro": [dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=3, sp=4, ty=1), cols="w", fade=(0, 3.0))],
}
STAR = {
    "intro": [dict(fx="Shimmer", st=f(SHIMMER, cy=1), cols="w", fade=(1.0, 0))],
    "verse": [dict(fx="Shimmer", st=f(SHIMMER, cy=2))],
    "pre": [dict(fx="Shimmer", st=f(SHIMMER, cy=4))],
    "ch1": [dict(fx="Shape", st=f(SHAPE, obj="Star", cy=50, g=40, life=80, size=8, th=60, n=1), when="bars")],
    "ch2": [dict(fx="Shape", st=f(SHAPE, obj="Star", cy=50, g=40, life=80, size=8, th=60, n=1), when="bars")],
    "sax": [dict(fx="Shimmer", st=f(SHIMMER, cy=8), cols=(BRASS, WHITE))],
    "ch3": [dict(fx="Shape", st=f(SHAPE, obj="Star", cy=50, g=40, life=80, size=8, th=60, n=1), when="beats2")],
    "outro": [dict(fx="Shimmer", st=f(SHIMMER, cy=1), cols=(BRASS,), fade=(0, 3.0))],
}


def build(s):
    star = s.W == s.H
    run_plan(s, STAR if star else TREE)
    n = int("".join(ch for ch in (s.model or "1") if ch.isdigit())[:1] or 1)
    from chx_common import times
    from chx_fx import add
    for j, t in enumerate(times(s, "home")):
        if j % 3 == n - 1:
            add(s, "Strobe", t, t + 0.6, f(STROBE, n=6, d=6).format(k=0, alt=0), (WHITE,), 10)
