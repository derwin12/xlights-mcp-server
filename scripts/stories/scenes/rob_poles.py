"""Boney M. 'Rivers of Babylon' - Group - Pixie Poles (6x50). No VU Meter, no plain washes (user).

  intro / verses  Tendrils climbing up the poles in sea / palm (like reeds in the current)
  choruses        a Wave per bar up the pole, its direction flipping each bar; Lightning up on 'babylon'
  bridge          Candles (gold / vermilion)
  outro           a slow Tendril fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_poles"
PLAN = {
    "intro": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=40, sp=6, th=1, tr=1), fade=(1.0, 0))],
    "verse": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=60, sp=10, th=2, tr=1))],
    "chorus": [dict(fx="Wave", st=f(WAVE, mir=0, fill="Palette", dir="Left to Right", ty="Sine", n=360, th=30,
                                    h=60, sp=20), when="bars"),
               dict(fx="Lightning", st=f(LIGHTNING, fork=0, dir="Up", n=10, seg=5), when="babylon", dur=0.6,
                    cols="w", z=10)],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=6, wb=86), cols=(SUN, VERM))],
    "outro": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=40, sp=6, th=1, tr=1), fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
