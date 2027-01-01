"""Boney M. 'Rivers of Babylon' - Group - PixStakes (10x10): the river across the yard.

  intro / verses  the river: a Wave (filled) flowing right to left, sea crest over river blue
  choruses        Tendrils zig-zagging in the chorus colours, Lightning down on 'zion'
  bridge          a Spirograph turning slowly (the meditation)
  outro           the river again, fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_stakes"
RIVERW = f(WAVE, mir=0, fill="Palette", dir="Right to Left", ty="Sine", n=216, th=45, h=50, sp=8)
PLAN = {
    "intro": [dict(fx="Wave", st=RIVERW, fade=(1.0, 0))],
    "verse": [dict(fx="Wave", st=RIVERW)],
    "chorus": [dict(fx="Tendril", st=f(TENDRIL, mv="Horizontal Zig Zag", ln=60, sp=10, th=2, tr=1)),
               dict(fx="Lightning", st=f(LIGHTNING, fork=1, dir="Down", n=10, seg=10), when="zion", dur=0.6,
                    cols="w", z=10)],
    "bridge": [dict(fx="Spirograph", st=f(SPIRO, R=100, d=76, r=16, an=-16, ln=18, sp=8))],
    "outro": [dict(fx="Wave", st=RIVERW, fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
