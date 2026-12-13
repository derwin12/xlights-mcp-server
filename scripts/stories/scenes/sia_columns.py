"""Sia 'Round and Round' - Matrix - ColL / ColR as one stage: the hook words as stacked letters trading sides
(WHEEL, ROUND, GROUND, LOVE, HEART, SPIN, FOUND, NIGHT, LIGHTS, MOON, SNOW, SONG, STRONG, NEAR); between them the
part's colours twinkle, candy stripes climb in the choruses.

    python matrix_scenes.py stories/scenes/sia_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, PINK, RED, WHITE, times  # noqa: E402

PREFIX = "sia_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

WORDS = [("wheel", "WHEEL", WHITE, RED), ("ground", "GROUND", MINT, GREEN), ("love", "LOVE", PINK, RED),
         ("heart", "HEART", RED, PINK), ("spinn", "SPIN", WHITE, PINK), ("found", "FOUND", GOLD, RED),
         ("night", "NIGHT", WHITE, (40, 60, 160)), ("lights", "LIGHTS", GOLD, RED), ("moon", "MOON", WHITE, GOLD),
         ("snow", "SNOW", WHITE, (90, 140, 255)), ("song", "SONG", PINK, WHITE), ("strong", "STRONG", RED, WHITE),
         ("near", "NEAR", GREEN, WHITE), ("round", "ROUND", WHITE, RED)]


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    end = c.duration - 0.3
    cues = []
    for pre, text, face, shade in WORDS:
        cues += [(t, text, face, shade) for t in times(s, pre)]
    cues.sort()
    used = []
    side = 0
    for j, (t, text, face, shade) in enumerate(cues):
        t0 = t - 0.05
        nxt = [u for u, *_ in cues[j + 1:] if u > t + 0.25]
        t1 = min(end, t + 1.6, (nxt[0] - 0.05) if nxt else end)
        if t1 - t0 < 0.3 or any(not (t1 <= a or t0 >= b) for a, b in used):
            continue
        used.append((t0, t1))
        word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        side = 1 - side
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        col = C.COLS[name]
        for st in (cl, cr):
            if C.KIND[name] in ("chorus", "tag"):
                st.stripes(a, b, col, n=3, side="bottom", z=1)
            else:
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    s.windows = [(0.0, c.duration)]
