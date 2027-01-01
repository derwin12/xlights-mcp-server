"""Boney M. 'Rivers of Babylon' - Group - Pixie Spheres (10x5).

  intro / verses  a 3D Ripple circle breathing in river / sea per 2 bars
  choruses / inst the group row sits out: add_sphere_cycles.py cycles Sphere 1..6 on the beats, white on 'river'
  bridge          Candle flicker
  outro           Ripple fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_spheres"
BREATHE = f(RIPPLE, d3=1, mv="Implode", obj="Circle", th=20, cy="0.5")
PLAN = {
    "intro": [dict(fx="Ripple", st=BREATHE, when="bars2")],
    "verse": [dict(fx="Ripple", st=BREATHE, when="bars2")],
    # choruses and the instrumental breaks: the six spheres cycle on the beats (add_sphere_cycles.py, own rows)
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=2, wb=30), cols=(SUN, VERM))],
    "outro": [dict(fx="Ripple", st=BREATHE, cols=(RIVER,), fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
