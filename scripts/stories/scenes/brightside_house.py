"""Mr. Brightside - display-wide moments on '99 Whole House w Matrix (last group)' (Shape effects, as Pretty Baby).

    python matrix_scenes.py stories/scenes/brightside_house.py F:/ShowFolderQA/The-Killers-Mr-Brightside.xsq \
        --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out ...
    (then re-run add_end_fade.py - that group carries the end fade)

  'jealousy'    green / red hearts bloom across the whole house (1.8 s)
  'brightside'  gold / white stars burst all over the house and twinkle out (2.5 s)
  'never'       a firework of coloured stars over the house on each one (outro), the house flashes a new colour
  'brightside' also a warm white / gold flash over the whole house (1.5 s)
Shape sizes are buffer pixels (start size + growth, max 100) on the group's 1000-wide buffer.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from brightside_common import CREAM, GOLD, GREEN, MINT, RED, WHITE, times  # noqa: E402

PREFIX = "mb_house"
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
         "E_CHECKBOX_Shape_RandomInitial=1,E_CHECKBOX_Shape_RandomLocation=1,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,E_SLIDER_Shape_CentreY=50,"
         "E_SLIDER_Shape_Growth={grow},E_SLIDER_Shape_Lifetime={life},E_SLIDER_Shape_Points=5,"
         "E_SLIDER_Shape_Rotation=0,E_SLIDER_Shape_StartSize={start},E_SLIDER_Shape_Thickness={thick},"
         "E_TEXTCTRL_Shape_Count={count},T_TEXTCTRL_Fadein=0.10,T_TEXTCTRL_Fadeout=0.40")


def shape(s, t0, t1, cols, z=30, **kw):
    st = dict(p.split("=", 1) for p in SHAPE.format(**kw).split(","))
    s.fx.append(Fx("Shape", snap(t0), snap(t1), st, palette(*cols), z, {}))


def build(s):
    end = s.cues.duration - 1.0
    n = 0
    for t in times(s, "jealous"):
        shape(s, t - 0.05, t + 1.8, (GREEN, RED, MINT), obj="Heart", start=10, grow=100, life=70, thick=30, count=6)
        n += 1
    for t in times(s, "brightside"):
        shape(s, t - 0.05, min(t + 2.5, end), (GOLD, WHITE, CREAM), obj="Star", start=4, grow=40, life=40,
              thick=12, count=12)
        n += 1
    for k, t in enumerate(times(s, "never")):
        shape(s, t - 0.05, min(t + 2.0, end), ((RED, GOLD), (GREEN, WHITE), (GOLD, RED), (MINT, WHITE))[k % 4],
              obj="Star", start=2, grow=70, life=50, thick=8, count=8)
        n += 1
    # user (2026-12-02 colour review): 'brightside' flips the whole house to a warm white / gold flash, and each
    # 'never' briefly turns it a new colour (red, green, gold, white) like the video's fireworks
    for t in times(s, "brightside"):
        s.wash(t - 0.05, min(t + 1.5, end), (255, 220, 120), z=20, fade_in=0.05, fade_out=1.2)
        n += 1
    for k, t in enumerate(times(s, "never")):
        s.wash(t - 0.05, min(t + 0.9, end), ((255, 16, 32), (20, 220, 60), (255, 192, 32), (255, 255, 255))[k % 4],
               z=19, fade_in=0.05, fade_out=0.7)
        n += 1
    s.windows = [(0.0, 0.0)]
    print(f"  {n} display-wide moments")
