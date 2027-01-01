"""'Cupid Shuffle' V2 - THE WHOLE YARD DOES THE LINE DANCE. matrix_scenes story for "02 Whole House No Matrix" 1000x400, run once
the other rows are in place. The group still holds the garage doors, windows and mega trees, so cup_order.py moves the rows of the
drawn scenes below this one: they render on top and stay readable. Everything else moves with the calls:

  right / left   a broad bright bar with a tail sweeps over the whole house the called way, one per call
  kick           a ring bursts from the right foot of the yard, then the left, in turn
  walk           the yard drops to about a third and one narrow spotlight walks across it, there and back
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from cup_common import BEAT, BLUE, GREEN, LAMP, MAGENTA, MUSTARD, RED, REFS, VIOLET, WHITE  # noqa: E402

PREFIX = "cup_dance"
CAP = "E_TEXTCTRL_Eff_On_Start=34,E_TEXTCTRL_Eff_On_End=34,T_CHOICE_LayerMethod=Min,T_SLIDER_EffectLayerMix=0,T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0"


def ring(cx):
    return ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            f"E_SLIDER_Shockwave_CenterX={cx},E_SLIDER_Shockwave_CenterY=15,E_SLIDER_Shockwave_End_Radius=70,E_SLIDER_Shockwave_End_Width=12,"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=8")


def build(s):
    W, H = s.W - 1, s.H - 1
    for r, t0 in enumerate(REFS):
        cols = (GREEN, BLUE, RED, MUSTARD) if r < 3 else (MAGENTA, VIOLET, LAMP, MUSTARD)
        for t, kind, i in [k for k in C.CALLS if t0 - .05 <= k[0] < t0 + 32 * BEAT - .05]:
            if kind in ("right", "left"):
                x0, x1 = (0, W) if kind == "right" else (W, 0)
                s.morph(t, t + 2 * BEAT - .025, ((x0, 0), (x0, H)), ((x1, 0), (x1, H)), [WHITE, cols[i], cols[i]], head=60, duration=86, z=20)
            elif kind == "kick":
                R.add(s, "Shockwave", t, t + .75, ring((80, 20)[i % 2]), (WHITE, cols[i]), 20, R.DEF)
            elif i % 2 == 0:                                   # one walk over, one walk back; each step is one beat
                d = 1 if i == 0 else -1
                for k in range(4):
                    x0 = (k if d > 0 else 4 - k) * W / 4
                    x1 = x0 + d * W / 4
                    s.morph(t + k * BEAT, t + (k + 1) * BEAT, ((x0, 0), (x0, H)), ((x1, 0), (x1, H)), [WHITE, MUSTARD, MUSTARD], head=70, duration=80, z=20)
        w0 = t0 + 24 * BEAT
        R.add(s, "On", w0, w0 + 8 * BEAT, CAP, (WHITE,), 10, R.DEF, (.15, .2))
    s.windows = [(0.0, 0.0)]
