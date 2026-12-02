"""All I Want for Christmas Is You - silver toyland sparkle in the verses, gold stage sparkle in the choruses, on the
roof outline and icicles (--overlay Twinkle)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_common import CHORUS, CREAM, GOLD, OUTRO, SILVER, WHITE  # noqa: E402

PREFIX = "aw_sparkle"


def build(s):
    for a, b in CHORUS + [OUTRO]:
        s.twinkle(a, b, (GOLD, CREAM, WHITE), count=25, steps=20, fade=0.3, z=40)
    for a, b in ((54.6, 86.0), (108.5, 139.5)):
        s.twinkle(a, b, (SILVER, WHITE), count=15, steps=40, fade=0.5, z=40)
    s.windows = [(0.0, 0.0)]
