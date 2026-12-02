"""All I Want for Christmas Is You (from Not Christmas Till Somebody Cries) (from Fireball) - sparkle on the Pixie Pole spheres (Group - Pixie Spheres, 6 x 50-node spheres).

    python matrix_scenes.py stories/scenes/hitroad_spheres.py F:/ShowFolderQA/Mariah-Carey-All-I-Want-For-Christmas-Is-You.xsq \
        --model "Group - Pixie Spheres" --size 10x5 --out ...

Twinkle all song in the colour story: a soft slow opal shimmer (teal, aqua, pink, lavender) in verses and the bridge,
a dense fast sparkle in each chorus's colours (red/teal, green/pink, white/opal), and a white flash on every 'jack'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_common import ICE, AQUA, CREAM, GOLD, GREEN, LAV, PINK, RED, ROSE, SILVER, TEAL, WHITE, runs  # noqa: E402

PREFIX = "aw_spheres"
CHORUS_COLOURS = [(RED, WHITE, GOLD), (SILVER, WHITE, RED), (GOLD, RED, WHITE, GREEN)]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = runs(s)
    marks = [0.5] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:      # verse / bridge / outro: gentle
            s.twinkle(a, b, (WHITE, SILVER, CREAM), count=25, steps=60, fade=0.8)   # starry verses
        else:               # chorus: dense and quick
            s.twinkle(a, b, CHORUS_COLOURS[(i // 2) % 3], count=60, steps=14, fade=0.3)
    for t in [t for w, t, _ in c.words if w.startswith(("wish", "bells"))]:
        s.wash(t, t + 0.35, WHITE, z=10, fade_out=0.25)
