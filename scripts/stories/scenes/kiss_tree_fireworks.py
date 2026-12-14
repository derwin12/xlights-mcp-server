"""KISS 'Rock And Roll All Nite' - Fireworks on the mega trees on every 'party' (user 2026-12-14: "can we add the
fireworks effect for party"). Normal blend on the TOP layer:
a Max layer blanks every layer under it in current xLights (it hid the balloons and the chorus wash).
--overlay, cuts nothing; on the trees' own rows (a whole-house group row blanks the
props under it in current xLights):

    python matrix_scenes.py stories/scenes/kiss_tree_fireworks.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_fireworks.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  the user's own mega-tree Fireworks (16 explosions, gravity, hold colour); a burst per 'party', overlapping ones merged
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, RED, WHITE, times  # noqa: E402
from matrix_scenes import Fx, palette, snap  # noqa: E402

PREFIX = "kiss_tree_fw"
FIREWORKS = ("E_CHECKBOX_FIRETIMING=0,E_CHECKBOX_Fireworks_Gravity=1,E_CHECKBOX_Fireworks_HoldColour=1,"
             "E_CHECKBOX_Fireworks_UseMusic=0,E_SLIDER_Fireworks_Count=50,E_SLIDER_Fireworks_Explosions=16,"
             "E_SLIDER_Fireworks_Fade=50,E_SLIDER_Fireworks_Velocity=2,E_SLIDER_Fireworks_XLocation=-1,"
             "E_SLIDER_Fireworks_XVelocity=0,E_SLIDER_Fireworks_YLocation=-1,E_SLIDER_Fireworks_YVelocity=0,"
             "T_TEXTCTRL_Fadeout=0.3")


def build(s):
    s.windows = [(0.0, 0.0)]
    # the last 'party' of each chorus: fireworks all through the balloons' rise (kiss_tree_extras, pt + 0.1 .. + 2.6;
    # user: "add fireworks with the balloon images")
    last = {times(s, "party", a, z)[-1] for a, z in C.SPANS if times(s, "party", a, z)}
    spans = []
    for t in times(s, "party"):
        p, q = t - 0.05, t + (2.8 if t in last else 1.6)
        if spans and p <= spans[-1][1]:
            spans[-1][1] = q
        else:
            spans.append([p, q])
    st = dict(x.split("=", 1) for x in FIREWORKS.split(","))
    for p, q in spans:
        s.fx.append(Fx("Fireworks", snap(p), snap(min(q, s.cues.duration - 0.7)), dict(st), palette(RED, GOLD, WHITE, GREEN),
                       40, {}))
    print(f"fireworks: {len(spans)} spans on {len(times(s, 'party'))} 'party's")
