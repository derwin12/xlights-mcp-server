"""Pentatonix 'Meet Me Next Christmas' - the Mega Stars above the mega trees on each title line (--overlay over
mmnc_star.py): the star glows yellow from 'meet', then goes dark DROP seconds before 'christmas' - the same moment
the picture star starts falling down the mega tree onto the tip of the Christmas-tree picture (mmnc_tree.py), so it
looks like the real star came down to the tree (user 2026-12-08). Dark until the tree picture fades.

    python matrix_scenes.py stories/scenes/mmnc_star_drop.py SEQ --model "Mega Super Star" --size 30x30 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/mmnc_star_drop.py SEQ --model "Mega Star" --size 30x30 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import DROP, title_lines  # noqa: E402

PREFIX = "mmnc_star_drop"
YELLOW = (255, 200, 0)


def build(s):
    wins = []
    for a, t, b in title_lines(s):
        d = t - DROP
        s.wash(a, d, YELLOW, z=10, fade_in=0.3)
        s.wash(d - 0.12, d, (255, 255, 220), z=11)            # a last bright blink as it lets go
        wins.append((a, b))                                   # cut the star's own effects: dark from d to b
    s.windows = wins
