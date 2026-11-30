"""Patient Zero - sparkle on the Pixie Pole spheres (Group - Pixie Spheres, 6 x 50-node spheres).

    python matrix_scenes.py stories/scenes/patient_zero_spheres.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Group - Pixie Spheres" --size 10x5 --out ...

Twinkle all song in the colour story: soft slow ice-blue/white in verses and the bridge, a dense fast sparkle in each
chorus's colours (red/gold, red/green alternating), and a white flash on every 'patient zero'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import GOLD, GREEN, ICE, RED, SNOW, WHITE, runs  # noqa: E402

PREFIX = "pz_spheres"
CHORUS_COLOURS = [(RED, GOLD, WHITE), (RED, GREEN, WHITE), (RED, GOLD, WHITE), (WHITE, GOLD, RED)]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = runs(s)
    marks = [0.5] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:      # verse / bridge / outro: gentle
            s.twinkle(a, b, (ICE, SNOW, WHITE), count=25, steps=60, fade=0.8)
        else:               # chorus: dense and quick
            s.twinkle(a, b, CHORUS_COLOURS[(i // 2) % 4], count=60, steps=14, fade=0.3)
    for t in [t for w, t, _ in c.words if w.startswith("patient")]:
        s.wash(t, t + 0.35, WHITE, z=10, fade_out=0.25)
