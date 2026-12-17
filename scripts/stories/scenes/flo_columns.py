"""Flo Rida 'My House' - Matrix - ColL / ColR as one stage: the hook words as stacked letters trading sides
(HOUSE on 'house', WELCOME on 'welcome', POP, LOUD, CHEERS, HOME); between them a swing line sways across both
columns on the bars (verses) / beats (hooks), a white flash on each drop, a climbing line into each drop.

    python matrix_scenes.py stories/scenes/flo_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import flo_common as C  # noqa: E402
from flo_common import CYAN, GOLD, GREEN, ORANGE, RED, WHITE, bars, swing_line, times  # noqa: E402

PREFIX = "flo_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

WORDS = [("house", "HOUSE", WHITE, RED), ("welcome", "WELCOME", WHITE, CYAN), ("pop", "POP", GOLD, GREEN),
         ("loud", "LOUD", ORANGE, WHITE), ("cheers", "CHEERS", GOLD, WHITE), ("home", "HOME", CYAN, WHITE),
         ("champagne", "POP", GOLD, GREEN)]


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
        if text == "HOUSE":                                   # MY | HOUSE across the pair (user)
            word_on((cl, cr)[side], s, "MY", t0, t1, face, shade)
            word_on((cl, cr)[1 - side], s, "HOUSE", t0, t1, face, shade)
        else:
            word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        side = 1 - side
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        col = C.COLS[name]
        kind = C.KIND[name]
        for st in (cl, cr):
            if kind in ("chorus", "post"):
                swing_line(st, a, b, (col[0], WHITE), head=3, z=2)
            elif kind in ("pre", "build"):
                for k, t in enumerate(c.beats_in(a, b)):
                    st.morph(t, t + 0.5, ((0, st.H - 1), (st.W - 1, st.H - 1)), ((0, 0), (st.W - 1, 0)),
                             [col[k % 2], WHITE], head=2, duration=60, z=2)
            else:
                swing_line(st, a, b, (col[0], col[1]), head=2, z=2, hits=bars(s, a, b))
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    for t in C.DROPS:
        for st in (cl, cr):
            st.wash(t - 0.025, t + 0.2, WHITE, z=40, fade_out=0.15)
    s.windows = [(0.0, c.duration)]
