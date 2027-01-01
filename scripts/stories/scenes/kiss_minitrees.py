"""KISS 'Rock And Roll All Nite' - the four 360 coro mini trees (minitrees_generic.py, solo singer): pins on the
first 'rock' of each hook part, rings on every 'rock'.

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/kiss_minitrees.py SEQ --model "$m" --size 10x10|10x17 --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kiss_common import STORY, choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402
from song_palette import load  # noqa: E402

build = make_build(choruses, load(STORY), pins=lambda h: [h["kiss"]], rings=lambda h: h["hook"])
