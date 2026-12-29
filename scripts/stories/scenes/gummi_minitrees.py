"""Gummibar 'Ring The Bells' - the four 360 coro mini trees (minitrees_generic.py, solo singer): pins on the first
ring / bells / ding of each hook run, rings on every ring / bells / ding.

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/gummi_minitrees.py SEQ --model "$m" --size 10x10|10x17 --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gummi_common import STORY, choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402
from song_palette import load  # noqa: E402

build = make_build(choruses, load(STORY), pins=lambda h: [h["first"]], rings=lambda h: h["hook"])
