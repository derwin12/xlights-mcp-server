"""'Cupid Shuffle' V2 - the mega trees (--overlay): one full-height dancer in the refrains, hooks, crowd part and outro, on the street
or on the stage. The verses and the bridge keep their native effects. The second tree has another dancer, who mirrors
the first in the hooks but steps the called way in the refrains."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
from chx_fx import SHAPE  # noqa: E402
import rawm_props as R  # noqa: E402
from cup_common import BLUE, LAMP, MAGENTA, MUSTARD, P, STAGE, VIOLET, WHITE, dim, fd, moves, person, sky  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "cup_tree"
WHO = {"crowd": ("green", "red"), "hook1": ("green", "red"), "ref1": ("red", "blue"), "hook2": ("blue", "green"), "ref2": ("green", "mustard"),
       "ref3": ("blue", "red"), "hook3": ("white", "pink"), "ref4": ("mustard", "white"), "ref5": ("pink", "mustard"),
       "hook4": ("white", "pink"), "outro": ("white", "mustard")}
CONTRAST = {"green": VIOLET, "red": BLUE, "blue": MAGENTA, "mustard": VIOLET, "white": MAGENTA, "pink": BLUE}


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, fw = W / 2, 14 if W >= 30 else 12
    wins = []
    for nm, pair in WHO.items():
        a, b = P[nm]
        who = pair[TWO]
        base = CONTRAST[who]
        for k, (p, q) in enumerate(zip(*(lambda m: (m, m[1:] + [b]))([a] + c.bars_in(a + .3, b - .3)))):
            hi = dim(base, .75 if k % 2 else .55)
            lo = dim((MUSTARD, VIOLET)[TWO] if nm not in STAGE else (LAMP, VIOLET)[TWO], .5)
            s.pic(sky(s, *((hi, lo) if k % 2 else (lo, hi)), 1.0), p, q, X, H / 2, z=1, **fd(nm, p, q))
        for p, q, x, pose, flip, back, _ in moves(nm, c):
            dx = (x - 2) * 1.0 if nm.startswith("ref") else 0
            person(s, p, q, X + dx, H - 1, fw, round(H * .94), pose, who, flip ^ (TWO and not nm.startswith("ref")), back, z=20, **fd(nm, p, q))
        if nm.startswith("ref"):
            for t, kind, i in [v for v in C.CALLS if a - .05 <= v[0] < b - .05]:
                if kind == "kick":
                    R.add(s, "Shape", t, t + .7, SHAPE.format(obj="Circle", cy=22, g=60, life=30, size=2, th=3, n=1), ((MUSTARD, WHITE)[i % 2], WHITE), 8, "")
                elif kind != "walk":                               # bands climbing past behind the figure
                    x0, x1 = (0, W - 1) if kind == "right" else (W - 1, 0)
                    col = (WHITE, MUSTARD)[i % 2]
                    s.morph(t, t + .8, ((x0, 0), (x0, H - 1)), ((x1, 0), (x1, H - 1)), [col, dim(col, .3)], head=3, duration=85, z=6)
        else:
            for k, t in enumerate(c.bars_in(a, b - 1)):
                R.add(s, "Shape", t + 2 * C.BEAT, t + 3.6 * C.BEAT, SHAPE.format(obj=("Star", "Hexagon")[k % 2], cy=50, g=50, life=40, size=2, th=3, n=1),
                      ((MUSTARD, LAMP, WHITE)[k % 3], WHITE), 6, "")
        wins.append((a, b))
    s.windows = sorted(wins)
