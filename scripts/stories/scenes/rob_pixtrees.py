"""Boney M. 'Rivers of Babylon' - PixTree-1..3 (6x25) and their stars (10x10).

  trees   verses: Tendrils (reeds) / choruses: a Wave climbing per bar / bridge: Candle / outro fade
  stars   verses: Ripple drops on the bars / choruses: Ripple stars / bridge: Candle; one tree flashes white on
          each 'babylon' in turn
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rob_fx import (BUTTERFLY, CANDLE, CANVAS, KALEIDO, LIGHTNING, ON, RIPPLE, SPIRO, TENDRIL, WARP,  # noqa: E402,F401
                    WASH, WAVE, add, f, run_plan)
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402,F401

PREFIX = "rob_pixtrees"
TREE = {
    "intro": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=30, sp=5, th=1, tr=1), fade=(1.0, 0))],
    "verse": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=40, sp=8, th=1, tr=1))],
    "chorus": [dict(fx="Wave", st=f(WAVE, mir=0, fill="Palette", dir="Left to Right", ty="Sine", n=360, th=40,
                                    h=70, sp=20), when="bars")],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=1, ag=2, wb=30), cols=(SUN, VERM))],
    "outro": [dict(fx="Tendril", st=f(TENDRIL, mv="Vertical Zig Zag", ln=30, sp=5, th=1, tr=1), fade=(0, 3.0))],
}
STAR = {
    "intro": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=12, cy="0.5"), when="bars2")],
    "verse": [dict(fx="Ripple", st=f(RIPPLE, d3=0, mv="Explode", obj="Circle", th=5, cy="1"), when="bars")],
    "chorus": [dict(fx="Ripple", st=f(RIPPLE, d3=1, mv="Explode", obj="Star", th=12, cy="1.0"), when="bars")],
    "bridge": [dict(fx="Candle", st=f(CANDLE, pn=0, ag=2, wb=30), cols=(SUN, VERM))],
    "outro": [dict(fx="Color Wash", st=f(WASH, hf=0, vf=0), cols=(SUN,), fade=(0.3, 3.0))],
}


def build(s):
    run_plan(s, STAR if s.W == s.H else TREE)
    n = int("".join(ch for ch in (s.model or "1") if ch.isdigit())[:1] or 1)
    for j, t in enumerate(times(s, "babylon")):
        if j % 3 == n - 1:
            add(s, "On", t, t + 0.6, f(ON, a=100, b=0), (WHITE,), 10)
