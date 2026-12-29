"""Justin Bieber "Baby" (copied from Chicken Techno) - the four 360 coro mini trees (minitrees_generic.py; an instrumental: the Md and Lg pairs answer
each other). A Pinwheel on each drop's downbeat, rings on the clucks.

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/baby_minitrees.py SEQ --model "$m" --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baby_common import PALETTE, choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402

build = make_build(choruses, PALETTE, pins=lambda h: [h["lightning"]], rings=lambda h: h["words"][::2])
