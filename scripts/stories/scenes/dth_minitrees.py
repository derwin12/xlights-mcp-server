"""There I Ruined It 'Deck the Halls (War Pigs)' - the four 360 coro mini trees (minitrees_generic.py, solo singer):
pins on the first hook word of each loud part, rings on every fa / fire / frost / choir.

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/dth_minitrees.py SEQ --model "$m" --size 10x10|10x17 --out SEQ; done
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dth_common import choruses  # noqa: E402
from minitrees_generic import make_build  # noqa: E402
from song_palette import load  # noqa: E402

build = make_build(choruses, load("F:/ShowFolderAI/There-I-Ruined-It-Deck-the-Halls-War-Pigs.story.json"),
                   pins=lambda h: [h["kiss"]], rings=lambda h: h["hook"])
