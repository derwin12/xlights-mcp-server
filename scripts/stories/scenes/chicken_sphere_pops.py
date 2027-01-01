"""Chicken Techno (copied) - the Pixie Pole spheres pop along with the melody (user: "with this song of popcorn we
should have the sphere popping along to the pops in the song").

    for k in 1 2 3 4 5 6; do
      python matrix_scenes.py stories/scenes/popcorn_sphere_pops.py SEQ --model "Sphere $k" --size 10x5 --overlay --out SEQ
    done
    (then re-run add_end_fade.py - the new Sphere rows land after the end-fade group)

Every melody note ('pop' in the Lyrics track) pops ONE sphere - a white flash that decays through butter yellow, like
a kernel bursting - and the next note pops a different sphere, chosen pseudo-randomly (never the same one twice in a
row), so the pops jump around the six spheres like popcorn in a pan. In the drops every 4th note pops a neighbour
pair. The group's twinkle (popcorn_spheres.py) stays underneath.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from chicken_common import BUTTER, CREAM, DROPS, WHITE, pops, rnd  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


K = int("".join(ch for ch in model_arg() if ch.isdigit()) or 1)
PREFIX = f"chicken_sphere{K}"
ON_POP = {"E_TEXTCTRL_Eff_On_Start": "100", "E_TEXTCTRL_Eff_On_End": "0"}


def assignment(times):
    """sphere number(s) 1-6 for each note: random, never repeating the last one; pairs on every 4th drop note."""
    out, last = [], 0
    for i, t in enumerate(times):
        k = 1 + int(rnd(t, 11) * 6)
        if k == last:
            k = k % 6 + 1
        last = k
        ks = {k}
        if i % 4 == 3 and any(a <= t < b for a, b in DROPS):
            ks.add(k % 6 + 1)
        out.append(ks)
    return out


def build(s):
    notes = pops(s)
    for i, (t, ks) in enumerate(zip(notes, assignment(notes))):
        if K not in ks:
            continue
        nxt = notes[i + 1] if i + 1 < len(notes) else t + 0.4
        t1 = t + max(0.12, min(0.35, nxt - t + 0.1))
        s.fx.append(Fx("On", snap(t - 0.02), snap(t1), dict(ON_POP), palette(WHITE if i % 3 else CREAM), 20, {}))
        s.fx.append(Fx("On", snap(t1), snap(t1 + 0.15), dict(ON_POP), palette(BUTTER), 19, {}))
    s.windows = [(0.0, 0.0)]
