"""Boney M. 'Rivers of Babylon' - Group - Candy Canes (51x100 group buffer).

  intro / verses  a slow sine Wave rolling across the canes in sea / river (the water)
  choruses        a Butterfly (style 1) in the chorus colours, a Lightning flick up on 'babylon'
  bridge          the canes take turns as Candles (warm, per node)
  outro           the Wave again, fading
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_canes"
SEAWAVE = f(WAVE, mir=0, fill="Palette", dir="Right to Left", ty="Sine", n=180, th=20, h=50, sp=12)
PLAN = {
    "intro": [dict(fx="Wave", st=SEAWAVE, fade=(1.0, 0))],
    "verse": [dict(fx="Wave", st=SEAWAVE)],
    "chorus": [dict(fx="Butterfly", st=f(BUTTERFLY, dir="Normal", ch=1, skip=2, sp=10, sty=1)),
               dict(fx="Lightning", st=f(LIGHTNING, fork=0, dir="Up", n=10, seg=5), when="babylon", dur=0.6,
                    cols="w", z=10)],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=6, wb=86), cols=(SUN, VERM))],
    "outro": [dict(fx="Wave", st=SEAWAVE, fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN)
