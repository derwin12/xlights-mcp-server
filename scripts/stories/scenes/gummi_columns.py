"""Gummibar 'Ring The Bells' - Matrix - ColL / ColR as one stage (copied from flo_columns.py): the hook words as
stacked letters trading sides (RING | BELLS across the pair, DING, HEY, JUMP, STAR, SNOW, CLAP, MERRY | XMAS);
between them a swing line sways across both columns on the bars (verses) / beats (hooks), rainbow bars climb in the
pre-choruses, a white flash on each hook start.

    python matrix_scenes.py stories/scenes/gummi_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import gummi_common as C  # noqa: E402
from gummi_common import (CYAN, GOLD, GREEN, ICE, LEMON, ORANGE, PINK, PURPLE, RAINBOW, RED, WHITE, bars,
                          swing_line, times)  # noqa: E402

PREFIX = "gummi_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

WORDS = [("ring", "RING", LEMON, RED), ("ding", "DING", WHITE, PINK), ("hey", "HEY", WHITE, PURPLE),
         ("jump", "JUMP", GREEN, WHITE), ("star", "STAR", GOLD, WHITE), ("snowflakes", "SNOW", ICE, CYAN),
         ("clap", "CLAP", ORANGE, WHITE), ("slide", "WHEE", CYAN, WHITE), ("merry", "MERRY", RED, WHITE),
         ("twinkle", "STAR", LEMON, CYAN)]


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
        pair = {"RING": "BELLS", "MERRY": "XMAS"}.get(text)
        if pair:                                              # RING | BELLS, MERRY | XMAS across the pair
            word_on((cl, cr)[side], s, text, t0, t1, face, shade)
            word_on((cl, cr)[1 - side], s, pair, t0, t1, shade if shade != WHITE else face, WHITE)
        else:
            word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        side = 1 - side
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        col = C.COLS[name]
        kind = C.KIND[name]
        for st in (cl, cr):
            if kind == "chorus":
                swing_line(st, a, b, (col[0], WHITE), head=3, z=2)
            elif kind == "pre":
                for k, t in enumerate(c.beats_in(a, b)):
                    rc = RAINBOW[k % len(RAINBOW)]
                    st.morph(t, t + 0.5, ((0, st.H - 1), (st.W - 1, st.H - 1)), ((0, 0), (st.W - 1, 0)),
                             [rc, WHITE], head=2, duration=60, z=2)
            elif kind == "bridge":
                st.snow(a, b, count=4, speed=10, z=1)
            else:
                swing_line(st, a, b, (col[0], col[1]), head=2, z=2, hits=bars(s, a, b))
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    for t in C.DROPS:
        for st in (cl, cr):
            st.wash(t - 0.025, t + 0.2, WHITE, z=40, fade_out=0.15)
    s.windows = [(0.0, c.duration)]
