"""PAW Patrol Theme - the three pixel trees (PixTree-1..3, 6x25) and their stars (PixTree-N-Star, 10x10).

    for m in PixTree-1 PixTree-2 PixTree-3; do
        python matrix_scenes.py stories/scenes/paw_pixtrees.py SEQ --model $m --size 6x25 --out SEQ; done
    for m in PixTree-1-Star PixTree-2-Star PixTree-3-Star; do
        python matrix_scenes.py stories/scenes/paw_pixtrees.py SEQ --model $m --size 10x10 --out SEQ; done

Trees: verses breathe in the colour story (one colour per bar, each tree starting on another colour) under a soft
twinkle; hooks sweep up on every beat in the hook colours, the trees taking turns (1 -> 2 -> 3); a white flash on
each 'patrol' on the tree whose turn it is. The roll call lights the trees in the names' job colours, two names per
tree. Stars: a ring per beat in the hooks, a slow glow in the verses, a white burst on each 'patrol'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import PALETTE as P, PUP_COLOURS, PUPS, ROLL, WHITE, choruses, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "PixTree-1"


MODEL = model_arg()
PREFIX = "paw_pix_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
IDX = int(next((ch for ch in MODEL if ch.isdigit()), "1")) - 1
STAR = "Star" in MODEL


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    hooks = choruses(s)
    marks = sorted({0.3, end} | {x for h in hooks for x in (h["a"], h["z"])})
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    for a, b in zip(marks, marks[1:]):
        if b - a < 0.3:
            continue
        h = next((h for h in hooks if abs(h["a"] - a) < 0.01), None)
        if h is None:                                     # verse: breathing colour per bar (+ the roll call)
            bars = [a] + c.bars_in(a + 0.3, b) + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                if q - p > 0.3:
                    half = (q - p) / 2
                    s.wash(p, q, P.verse4[(k + IDX) % 4], z=0, fade_in=half * 0.7, fade_out=half * 0.7)
            s.twinkle(a, b, P.twinkle("verse"), count=6 if not STAR else 10, steps=40, z=2)
            mine = [x for j, x in enumerate(calls) if j // 2 == IDX]
            for j, (t, name) in enumerate(mine):
                t1 = ROLL[1] + 0.2
                if STAR:
                    s.ring(t, W / 2, H / 2, PUP_COLOURS[name], r=W * 0.8, width=2, dur=0.5, z=12)
                else:
                    s.sweep(t, t + 0.4, PUP_COLOURS[name], "bottom", z=10)
                    s.wash(t + 0.4, t1, PUP_COLOURS[name], z=8, fade_out=0.3)
            continue
        cols = P.chorus_sets[min(hooks.index(h), len(P.chorus_sets) - 1)]
        for k, t in enumerate(c.beats_in(a, b)):
            if STAR:
                s.ring(t, W / 2, H / 2, cols[k % len(cols)], r=W * 0.75, width=2, dur=0.4, z=4)
            elif k % 3 == IDX:
                s.sweep(t, t + 0.35, cols[k % len(cols)], "bottom", z=4)
            else:
                s.wash(t, t + 0.3, cols[(k + 1) % len(cols)], z=2, fade_out=0.25)
        s.twinkle(a, b, tuple(cols) + (WHITE,), count=8, steps=14, z=3)
        for j, t in enumerate(h["town"]):
            if STAR or j % 3 == IDX:
                s.wash(t, t + 0.25, WHITE, z=20, fade_out=0.2)
    s.wash(end - 1.2, end, P.glow, z=1, fade_in=0.2, fade_out=0.9)
