"""Boney M. 'Rivers of Babylon' - the mega tree stars (Mega Super Star / Mega Star, 30x30).

  intro    a slow Ripple implodes in river blue (still water)
  verses   a Spirograph turning in sea / palm, a Ripple drop on 'river'
  choruses a Ripple star explodes on every bar, a white flash on 'babylon' / 'zion', a sparkling Spirograph between
  bridge   a gold Candle glow (the song asked for), Ripple on the beats
  outro    river-blue Ripple fading out
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_star"
DROP = f(RIPPLE, d3=0, mv="Explode", obj="Circle", th=3, cy="1.0")
STAR = f(RIPPLE, d3=1, mv="Explode", obj="Star", th=12, cy="1.0")
PLAN = {
    "intro": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=12, cy="0.2"), fade=(1.5, 0.3))],
    "verse": [dict(fx="Spirograph", st=f(SPIRO, R=63, d=40, r=10, an=-8, ln=25, sp=10)),
              dict(fx="Ripple", st=DROP, when="river", dur=1.0, cols="w", z=8)],
    "chorus": [dict(fx="Ripple", st=STAR, when="bars"),
               dict(fx="On", st=f(ON, a=100, b=0), when="babylon", dur=0.7, cols="w", z=10),
               dict(fx="On", st=f(ON, a=100, b=0), when="zion", dur=0.7, cols="w", z=10)],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=2, wb=30), cols=(SUN, VERM)),
               dict(fx="Ripple", st=DROP, when="beats2", dur=0.6, cols="w", z=6)],
    "outro": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=12, cy="0.2"), cols=(RIVER,),
                   fade=(0.3, 3.0))],
}


def build(s):
    run_plan(s, PLAN, buf="")
