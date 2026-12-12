"""Boney M. 'Rivers of Babylon' - the four 360 mini trees (Md 10x10, Lg 10x17), on the tree models.

  intro / verses  Spirograph (small) in sea / palm - the Md pair and Lg pair turn opposite ways
  choruses        Ripple exploding up per bar on one pair, Butterfly on the other, swapping each chorus
  bridge          Candles
  outro           Spirograph fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_minitrees"


def plan(lg):
    an = 15 if lg else -15
    rip = dict(fx="Ripple", st=f(RIPPLE, d3=1, mv="Explode", obj="Circle", th=8, cy="1.0"), when="bars")
    bfl = dict(fx="Butterfly", st=f(BUTTERFLY, dir="Normal", ch=1, skip=2, sp=10, sty=1))
    return {
        "intro": [dict(fx="Spirograph", st=f(SPIRO, R=7, d=30, r=1, an=an, ln=45, sp=6), fade=(1.0, 0))],
        "verse": [dict(fx="Spirograph", st=f(SPIRO, R=7, d=30, r=1, an=an, ln=45, sp=6))],
        "chorus": [dict(rip, only=[1, 3, 5]) if lg else dict(bfl, only=[1, 3, 5]),
                   dict(bfl, only=[2, 4, 6]) if lg else dict(rip, only=[2, 4, 6]),
                   dict(fx="On", st=f(ON, a=100, b=0), when="babylon", dur=0.5, cols="w", z=10)],
        "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=6, wb=86), cols=(SUN, VERM))],
        "outro": [dict(fx="Spirograph", st=f(SPIRO, R=7, d=30, r=1, an=an, ln=45, sp=4), fade=(0, 3.0))],
    }


def build(s):
    run_plan(s, plan(s.H > 12))
