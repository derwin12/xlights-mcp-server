"""Pentatonix 'Meet Me Next Christmas' - the upper windows and Matrix Seeds: three different windows onto Christmas,
each a parade of Christmas things that changes every two bars (user 2026-12-08: "incorporate many various christmas
items ... avoid using the same scene items for extended periods"). Each window has its own item list and backdrops,
and the backdrop changes with the song part.

    python matrix_scenes.py stories/scenes/mmnc_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/mmnc_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/mmnc_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

  Upper-1  the mantel by the fire: candle, stocking, lantern, cocoa, mittens, Santa hat, holly ... (warm backdrops)
  Upper-3  the night window: star, snowflake, bells, cardinal, wreath, the letter, gingerbread man ... (sky backdrops)
  Seeds    the snowy street: snowman, gingerbread house, the tree, sleigh, reindeer, the toy train, gifts ...
On the chorus title lines each window pops a heart / star / gift over its parade.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import (PARTS, SNOW, art, choruses, skyline, sky, snowfield, times)  # noqa: E402

PREFIX = "mmnc_windows"

WARM = [((40, 8, 4), (90, 30, 10)), ((30, 4, 20), (80, 20, 40)), ((10, 24, 10), (40, 60, 20))]
NIGHTS = [((0, 0, 30), (10, 20, 90)), ((10, 0, 40), (60, 10, 80)), ((0, 10, 40), (20, 60, 100))]

U1 = ["candle", "stocking", "lantern", "cocoa", "mitten", "santahat", "holly", "cane", "baubleB", "gift2", "bell",
      "ginger"]
U3 = ["star", "flake", "bells", "cardinal", "wreath", "envelope", "heart", "bauble", "santahat", "gift", "ginger",
      "candle"]
SEEDS = ["snowman", "gingerhouse", "tree", "sleigh", "reindeer", "train", "gift3", "wreath", "taxi", "stocking",
         "cocoa", "bells"]


def model(s):
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Seeds"


def build(s):
    m = model(s)
    W, H = s.W, s.H
    c = s.cues
    if "Upper-1" in m:
        items, backs, start, pop, every = U1, WARM, 0, "heart", 2
    elif "Upper-3" in m:
        items, backs, start, pop, every = U3, NIGHTS, 5, "star", 2
    else:
        items, backs, start, pop, every = SEEDS, NIGHTS[::-1], 2, "gift", 3
    k0 = start
    end = c.duration - 0.3
    for n, (name, (a, b)) in enumerate(PARTS):
        b = min(b, end)
        if b - a < 1.5:
            continue
        top, bot = backs[n % len(backs)]
        s.pic(sky(s, f"mmnc_w{n % len(backs)}{'u1' if items is U1 else ''}", top, bot), a, b, W / 2, H / 2,
              fade_in=0.6, fade_out=0.6, z=1)
        if items is SEEDS:
            s.pic(skyline(s, "mmnc_wsky", h=10, seed=n), a, b, W / 2, H - 9, fade_in=0.6, fade_out=0.6, z=2)
            s.pic(snowfield(s, "mmnc_wsnow", rows=4), a, b, W / 2, H - 2, fade_in=0.6, fade_out=0.6, z=3)
            s.snow(a, b, count=4, speed=6, z=4)
        elif items is U3:
            s.snow(a, b, count=3, speed=5, z=2)
        else:
            s.twinkle(a, b, ((255, 170, 60), (140, 60, 20)), count=3, steps=50, z=2)
        y = H - 6 if items is SEEDS else None
        got = __import__("mmnc_common").parade(s, a + 0.2, b - 0.2, items, every=every, start=k0,
                                               y=(None if y is None else y - 0), z=12)
        if items is SEEDS:          # stand the parade on the snow
            pass
        k0 += len(got)
    # the chorus title lines: a pop over the parade
    for h in choruses(s):
        for t in h["christmas"]:
            key = art(s, pop, 1)
            s.show(key, t - 0.05, t + 1.3, W / 2, 6, enter="pop", exit="fade", z=20)
    _ = (SNOW, times)
    s.windows = [(0.0, c.duration)]
