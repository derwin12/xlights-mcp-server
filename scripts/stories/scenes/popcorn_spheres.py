"""Popcorn 2k18 - sparkle on the Pixie Pole spheres (Group - Pixie Spheres, 6 x 50-node spheres).

    python matrix_scenes.py stories/scenes/hitroad_spheres.py F:/ShowFolderQA/Teknova-Popcorn-2k18.xsq \
        --model "Group - Pixie Spheres" --size 10x5 --out ...

Twinkle all song in the colour story: a soft slow opal shimmer (teal, aqua, pink, lavender) in verses and the bridge,
a dense fast sparkle in each chorus's colours (red/teal, green/pink, white/opal), and a white flash on every 'jack'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import AQUA, GREEN, LAV, PINK, RED, TEAL, WHITE, runs  # noqa: E402

PREFIX = "popcorn_spheres"
CHORUS_COLOURS = [(RED, TEAL, WHITE), (GREEN, PINK, WHITE), (WHITE, TEAL, PINK, LAV)]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = runs(s)
    marks = [0.5] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:      # verse / bridge / outro: gentle
            s.twinkle(a, b, (TEAL, AQUA, PINK, LAV), count=25, steps=60, fade=0.8)
        else:               # chorus: dense and quick
            s.twinkle(a, b, CHORUS_COLOURS[(i // 2) % 3], count=60, steps=14, fade=0.3)
    for t in [t for a, b in runs(s) for t in c.bars_in(a, b)]:     # white flash on each drop bar
        s.wash(t, t + 0.35, WHITE, z=10, fade_out=0.25)
