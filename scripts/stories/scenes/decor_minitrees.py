"""Bob Rivers 'Decorations' - the four 360 coro mini trees (minitrees_generic.py, solo singer: the Md and Lg pairs
answer each other in the verses). Pinwheel on each hook's first 'decorations', rings on 'stations'.

    for m in "Md 360 Mini Tree Coro - 01L:10x10" "Lg 360 Mini Tree Coro - 01L:10x17" "Lg 360 Mini Tree Coro - 02R:10x17" \
             "Md 360 Mini Tree Coro - 02R:10x10"; do IFS=: read n sz <<< "$m"
        python matrix_scenes.py stories/scenes/decor_minitrees.py SEQ --model "$n" --size $sz --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402
from song_palette import load  # noqa: E402

build = make_build(choruses, load("F:/ShowFolderAI/Bob-Rivers-Decorations.story.json"),
                   pins=lambda h: h["text"][:1], rings=lambda h: h["merry"])
