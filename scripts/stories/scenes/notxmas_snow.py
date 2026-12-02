"""Not Christmas Till Somebody Cries - the snow globe's snow over the roof outline and icicles in the choruses
(--overlay Twinkle, white / icy blue)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notxmas_common import CHORUS, ICE, OUTRO, WHITE  # noqa: E402

PREFIX = "nx_snow"


def build(s):
    for a, b in CHORUS + [OUTRO]:
        s.twinkle(a, b, (WHITE, ICE, WHITE), count=25, steps=20, fade=0.3, z=40)
    s.windows = [(0.0, 0.0)]
