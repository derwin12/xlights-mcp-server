"""Gummibar 'Ring The Bells' (copied from flo_spiraltrees.py) - the six Spiral Trees + four Spiral minis their own moves (user 2026-12-15: they only got the
house outline's chases via Group - Spiral Trees).

Each Spiral Tree is ONE 82-pixel strand wound 9.5 times round a cone (buffer 1x82), each Spiral mini a 56x82 custom
spiral: the Spirals effect does nothing on them; light travelling bottom <-> top along the strand corkscrews round
the cone. The ten props form one row, left to right by their place in the yard, and take turns along it.

    python matrix_scenes.py stories/scenes/gummi_spiraltrees.py SEQ --model "Spiral Tree-1L" --size 1x82 --out SEQ
    ... for every name in ORDER (minis --size 56x82), then --model "Group - Spiral Trees" --size 1x82 (drops only)

  intro    a slow light climbs one tree per bar, walking the row left -> right
  verse    a light corkscrews up one tree per beat, walking left -> right -> left (the sway across the row), on a
           dim twinkle bed
  pre/brk  the coils fill from the bottom together, faster and faster into the drop (ramp)
  chorus   a light up every tree per beat - ch1 the left and right sides answer each other, ch2 the sway walk, ch3
           outside trees in to the middle; a white flash on every ring / bells / ding
  post     comets shooting up all the coils per bar
  bridge    comets up on even trees, down on odd ones, swapping per beat
  outro    the coils drain from the top
  drops    (group row) a white flash + a white light up every coil
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gummi_fx import ON, PM, RISE, TWINKLE, add, f, run_plan  # noqa: E402
import gummi_common as FC  # noqa: E402
from gummi_common import WHITE  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "gummi_spiral_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
GROUP = "Group - Spiral Trees"
# left to right by WorldPosX in the layout
ORDER = ["Spiral Tree-1BL", "Spiral Tree-1L", "Spiral mini-4", "Spiral mini-3", "Spiral mini-2", "Spiral mini-1",
         "Spiral Tree-2R", "Spiral Tree-3R", "Spiral Tree-4R", "Spiral Tree-5R"]

UP = RISE.format(head=18, dur=55)                    # a light corkscrewing up with a tail
UP_FAST = RISE.format(head=10, dur=70)
DOWN = (RISE.format(head=18, dur=55).replace("Start_Y1=0,", "Start_Y1=100,").replace("Start_Y2=0,", "Start_Y2=100,")
        .replace("End_Y1=100,", "End_Y1=0,").replace("End_Y2=100", "End_Y2=0"))
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=0,"
        "E_CHOICE_Fill_Direction={dir},E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Skip_Size=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp|Min=0.00|Max=100.00|"
        "P1=0.00|P2=100.00|RV=TRUE|")
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={dir},E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count=4,E_SLIDER_Meteors_Length=35,E_SLIDER_Meteors_Speed=22,"
           "E_SLIDER_Meteors_Swirl_Intensity=0")
BED = f(TWINKLE, strobe=0, n=12, steps=40)
FLASH = f(ON, a=100, b=0, sh=0)

PLAN = {
    "intro": [dict(fx="Morph", st=RISE.format(head=30, dur=45), when="bars", turn="wave", cols="aw")],
    "verse": [dict(fx="Morph", st=UP, when="beats", turn="pingpong", cols="aw", z=4),
              dict(fx="Twinkle", st=BED, cols="ab", z=0)],
    "bridge": [dict(fx="Meteors", st=METEORS.format(dir="Up"), when="beats", turn="odd", cols="ab", z=3),
            dict(fx="Meteors", st=METEORS.format(dir="Down"), when="beats", turn="odd", cols="ba", z=2,
                 flipturn=True)],
    "pre": [dict(fx="Fill", st=FILL.format(dir="Up"), when="ramp", cycle=True, z=2)],
    "build": [dict(fx="Fill", st=FILL.format(dir="Up"), when="ramp", cycle=True, z=2)],
    "chorus": [dict(fx="Morph", st=UP_FAST, when="beats", turn="halves", cols="aw", z=4, only=[1]),
               dict(fx="Morph", st=UP_FAST, when="beats", turn="pingpong", cols="aw", z=4, only=[2]),
               dict(fx="Morph", st=UP_FAST, when="beats", turn="outin", cols="aw", z=4, only=[3]),
               dict(fx="Twinkle", st=BED, cols="ab", z=0),
               dict(fx="On", st=FLASH, when="hooks", dur=0.5, cols="w", z=10)],
    "post": [dict(fx="Meteors", st=METEORS.format(dir="Up"), when="bars", cols="ab", z=3)],
    "outro": [dict(fx="Fill", st=FILL.format(dir="Down"), cols="ab", fade=(0, 2.5), z=2)],
}


def build(s):
    if MODEL == GROUP:                                       # the drops, on every member (Per Model)
        for t in FC.DROPS:
            add(s, "On", t, t + 0.45, FLASH, (WHITE,), 12, buf=PM, fade=(0, 0.3))
            add(s, "Morph", t + 0.1, t + 0.9, UP_FAST, (WHITE,), 11, buf=PM)
        return
    idx = ORDER.index(MODEL)
    plan = {k: [m for m in v if not m.get("flipturn")] for k, v in PLAN.items()}
    run_plan(s, plan, buf="", idx=idx, n=len(ORDER))
    # the rap's other half: the trees not climbing a beat run a comet down (odd turn shifted by one)
    flip = {k: [dict(m, turn="odd") for m in v if m.get("flipturn")] for k, v in PLAN.items()}
    run_plan(s, flip, buf="", idx=(idx + 1) % len(ORDER), n=len(ORDER))
