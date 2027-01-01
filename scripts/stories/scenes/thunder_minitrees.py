"""Garth Brooks 'The Thunder Rolls' - the four 360 coro mini trees (minitrees_generic.py, solo singer: the Md and Lg
pairs answer each other in the verses). Pinwheel on the first 'thunder' of each hook, rings on 'lightnin' / 'strikes'.

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"              "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/thunder_minitrees.py SEQ --model "$m" --size 10x10|10x17 --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import PALETTE, choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402

build = make_build(choruses, PALETTE, pins=lambda h: h["thunder"][:1], rings=lambda h: h["strike"])
