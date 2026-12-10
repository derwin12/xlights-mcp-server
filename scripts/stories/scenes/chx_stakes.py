"""Jonas Brothers 'Coming Home This Christmas' - Group - PixStakes (10x10 group buffer): a move per song part.

    python matrix_scenes.py stories/scenes/chx_stakes.py SEQ --model "Group - PixStakes" --size 10x10 --out SEQ

  intro / verse  Snowstorm drifting across the stakes (train blue / white)
  pre            bouncing Circles (pine / brass)
  chorus 1       Liquid pouring down in peppermint / pine, a Shape heart on each 'home'
  chorus 2       Plasma ripples, Shape presents on 'home'
  sax            Lines with fading trails, brass / red
  last chorus    Circles bubbles rising, Strobe on the beats
  outro          Snowflakes
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_fx import (BARS, CIRCLES, FIRE, FIREWORKS, LIQUID, MARQUEE, METEORS, PLASMA, SHAPE, SHIMMER,  # noqa: E402,F401
                    SNOWFLAKES, SNOWSTORM, STROBE, TWINKLE, WASH, f, run_plan)
from chx_common import BRASS, PEPPER, PINE, SRED, TRAIN, WHITE  # noqa: E402,F401

PREFIX = "chx_stakes"
HEART = f(SHAPE, obj="Heart", cy=50, g=30, life=70, size=10, th=100, n=1)
GIFT = f(SHAPE, obj="Present", cy=50, g=30, life=70, size=10, th=100, n=1)
PLAN = {
    "intro": [dict(fx="Snowstorm", st=f(SNOWSTORM, n=20, ln=6, sp=6), fade=(1.0, 0))],
    "verse": [dict(fx="Snowstorm", st=f(SNOWSTORM, n=30, ln=8, sp=8))],
    "pre": [dict(fx="Circles", st=f(CIRCLES, bounce=1, bub=0, rad=0, n=6, size=4, sp=10))],
    "ch1": [dict(fx="Liquid", st=LIQUID, cols=(PEPPER, PINE)),
            dict(fx="Shape", st=HEART, when="home", dur=1.2, cols=(PEPPER,), z=10)],
    "ch2": [dict(fx="Plasma", st=f(PLASMA, dens=2, sty=2, sp=10)),
            dict(fx="Shape", st=GIFT, when="home", dur=1.2, cols=(BRASS, SRED), z=10)],
    "sax": [dict(fx="Lines", st="E_CHECKBOX_Lines_FadeTrails=1,E_SLIDER_Lines_Objects=4,E_SLIDER_Lines_Segments=3,"
                              "E_SLIDER_Lines_Speed=4,E_SLIDER_Lines_Thickness=1,E_SLIDER_Lines_Trails=6")],
    "ch3": [dict(fx="Circles", st=f(CIRCLES, bounce=0, bub=1, rad=0, n=8, size=4, sp=12)),
            dict(fx="Strobe", st=f(STROBE, n=4, d=5), when="beats2", dur=0.3, cols="w", z=10)],
    "outro": [dict(fx="Snowflakes", st=f(SNOWFLAKES, fall="Driving", n=6, sp=5, ty=1), cols="w", fade=(0, 3.0))],
}


def build(s):
    run_plan(s, PLAN, buf="B_CHOICE_BufferStyle=Default")
