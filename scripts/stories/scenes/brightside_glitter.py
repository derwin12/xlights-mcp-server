"""Mr. Brightside - the video's gold-glitter backdrop carried across the house (user 2026-12-02 colour review): a fine
gold / cream Twinkle over the roof outline and icicles through the choruses (--overlay, on top of their chases).

    python matrix_scenes.py stories/scenes/brightside_glitter.py SEQ --model "House Outline" --size 200x10 --overlay
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_common import CHORUS, CREAM, GOLD  # noqa: E402

PREFIX = "mb_glitter"


def build(s):
    for a, b in CHORUS:
        s.twinkle(a, b, (GOLD, CREAM, (255, 150, 20)), count=25, steps=20, fade=0.3, z=40)
    s.windows = [(0.0, 0.0)]
