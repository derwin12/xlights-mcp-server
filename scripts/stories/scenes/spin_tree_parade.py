"""'You Spin Me Round x Big and Chunky' - an animal parade walking across BOTH mega trees, like the garage doors
(user: "more cartoon animals on the tree walking across the trees ... like you did for the garage matrices").

    python matrix_scenes.py stories/scenes/spin_tree_parade.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/spin_tree_parade.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ
    (QA names: "AAA Mega Super Tree" 32x75 / "AA Mega Tree" 28x50. Run after spin_tree.py + spin_tree_layers.py.)

One virtual stage (production layout: the Super Tree on the left, the Mega Tree on the right): left tree x 0-31,
a gap (the animal is between the trees), right tree from x 52. Each animal walks in from the left, crosses the
Super Tree, vanishes in the gap and comes out across the Mega Tree, hopping on the beats, one new animal per bar.
Original pixel animals: lion, zebra, giraffe, penguin, hippo and the chipmunk DJ. Twice the size on the big tree.
When: under the 'I want your love' hearts, the two free stretches (0:37-0:54, 1:39-1:52) and the finale.
Its own top layers (s.windows = nothing cut), so the tree story underneath stays.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import art  # noqa: E402

LEFT_W, RIGHT_X, STAGE_W = 32, 52, 80
WALK_S = 9.0                              # seconds to cross the whole stage
SPANS = [(0.4, 27.0), (37.0, 52.5), (99.3, 111.0), (125.0, 131.5)]
ANIMALS = ["lion", "zebra", "giraffe", "penguin", "hippo", "chipmunk"]


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


LEFT = "Super" in model_arg()            # the Super Tree is the left one
PREFIX = "spin_parade_" + ("left" if LEFT else "right")


def build(s):
    c = s.cues
    end = c.duration - 0.3
    k = 2 if s.H >= 70 else 1                          # twice the size on the big tree
    off = 0 if LEFT else RIGHT_X                       # stage x -> this tree's x
    n = 0
    for a, b in SPANS:
        for t in c.bars_in(a, b):
            if t + WALK_S > min(b + 4.0, end):
                continue
            key = art(s, ANIMALS[n % len(ANIMALS)], k)
            n += 1
            w, h = s.size(key)
            y = s.H - 1 - h / 2                        # feet on the bottom row
            gx0, gx1 = -w - 2, STAGE_W + w + 2
            beats = [t] + c.beats_in(t + 0.05, t + WALK_S - 0.05) + [t + WALK_S]
            pts = [(bt, gx0 + (gx1 - gx0) * (bt - t) / WALK_S - off, y - (k if i % 2 else 0))   # hop every beat
                   for i, bt in enumerate(beats)]
            s.glide(key, pts, z=40)
    s.windows = [(0.0, 0.0)]
    print(f"  {n} animals walk across ({'left' if LEFT else 'right'} tree)")
