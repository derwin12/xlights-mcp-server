"""Spin Me Round - display-wide Shockwaves on the deep heavy beats (user: "there are some deep heavy beats where we
should use shockwaves across the entire display ... adjust the radius and thickness to be appropriate for the entire
display shockwave").

    python matrix_scenes.py stories/scenes/hitroad_shockwaves.py F:/ShowFolderQA/Drayyix-You-Spin-Me-Round-x-Big-and-Chunky.xsq \
        --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out ...
    (then re-run add_end_fade.py - that group carries the end fade)

Spin Me Round: only the sung 'fireball' words (user: 67 bass hits were too many). Hit The Road Jack used the bass band (25-120 Hz) onset peaks of the song, the strongest 20 % (heavy.json beside this file, from
librosa; see video-to-house-show), at least MIN_GAP apart so the drum break doesn't become a constant pulse.
Sizes for a whole-display buffer (group GridSize 1000, 'Scale' on): radius is percent of half the buffer's larger side,
width percent of the larger side (ShockwaveEffect.cpp) - start 0 -> end 135 from low centre (50, 25) passes the top
corners; width 6 -> 16 % lights whole props as it rolls over them. Colours follow the song part: ember / white in the
verses, Christmas red / green / gold in the hook runs.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from spin_common import GOLD, GREEN, RED, WHITE, choruses, times  # noqa: E402

PREFIX = "spin_shockwaves"
MIN_GAP = 1.6
DUR = 0.75
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,"
         "E_SLIDER_Shockwave_Accel=2,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=25,"
         "E_SLIDER_Shockwave_Cycles=1,E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_End_Radius=135,"
         "E_SLIDER_Shockwave_Start_Width=6,E_SLIDER_Shockwave_End_Width=16")
HITS = Path(__file__).with_name("fireball_heavy.json")


def build(s):
    # user (Spin Me Round): the bass-hit rule fired 67 times on this dance track - just the 8 sung 'fireball's
    # the title hooks: each 'spin' and the 'chunky' of each 'I like them chunky' line
    hits = sorted(times(s, "spin") + [t for t in times(s, "chunky")
                                        if any(0 < t - u < 1.2 for u in times(s, "them"))])
    end = s.cues.duration - 0.8
    st = dict(p.split("=", 1) for p in SHOCK.split(","))
    n = 0
    for t in hits:
        if t + DUR > end:
            continue
        cols = [(RED, GOLD), (GREEN, WHITE), (GOLD, RED)][n % 3]
        s.fx.append(Fx("Shockwave", snap(t - 0.03), snap(t + DUR), dict(st), palette(*cols), 30, {}))
        n += 1
    s.windows = [(0.0, 0.0)]
    print(f"  {n} display-wide shockwaves on the title hooks")
