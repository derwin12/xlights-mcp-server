"""Boney M. 'Rivers of Babylon' - Group - Presents (11x11 per present).

  intro / verses  Ripple drops (implode) - rain on the water - every 2 bars
  choruses        3D Ripple squares exploding on the beats, a Kaleidoscope turn on the title words
  bridge          Candle glow
  outro           still river wash fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_presents"
PLAN = {
    "intro": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=12, cy="0.5"), when="bars2")],
    "verse": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=12, cy="0.5"), when="bars2")],
    "chorus": [dict(fx="Ripple", st=f(RIPPLE, d3=1, mv="Explode", obj="Square", th=20, cy="1.0"), when="beats"),
               dict(fx="Butterfly", st=f(BUTTERFLY, dir="Normal", ch=2, skip=2, sp=15, sty=2), when="babylon",
                    dur=1.0, cols="bw", z=8)],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=0, ag=2, wb=30), cols=(SUN, VERM))],
    "outro": [dict(fx="Color Wash", st=f(WASH, hf=0, vf=0), cols=(RIVER,), fade=(0.3, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
