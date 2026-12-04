"""The Killers 'Mr. Brightside' - the four 360 coro mini trees (minitrees_generic.py, solo singer: the Md and Lg pairs
answer each other in the verses). Pinwheel on 'brightside', rings on 'jealous' (the outro: its 'never's).

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/brightside_minitrees.py SEQ --model "$m" --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_common import choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402
from song_palette import load  # noqa: E402

build = make_build(choruses, load("F:/ShowFolderAI/The-Killers-Mr-Brightside.story.json"),
                   pins=lambda h: [h["bright"]], rings=lambda h: h["pretty"])
