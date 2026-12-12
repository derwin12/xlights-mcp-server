"""Teknova 'Popcorn 2k18' - Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/popcorn_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out SEQ

Drops: popcorn pieces shoot up the columns on the notes (left on even notes, right on odd), POP / CORN in bold
letters down the columns every 4 bars. Builds: kernels climb the columns on the beats. Outro: a cranberry-and-
popcorn string down each column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from popcorn_common import BUILDS, BUTTER, DEEP, DROPS, OUTRO, WHITE, art, piece, pops  # noqa: E402

PREFIX = "popcorn_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    cl, cr = s.on(L), s.on(R)
    for a, b in DROPS:
        notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a + 0.2, b)))
        for n, t in enumerate(notes):
            st = (cl, cr)[n % 2]
            st.glide(piece(s, n), [(t, st.W / 2, st.H + 3), (t + 0.8, st.W / 2, -3)], z=20)
        for k, t in enumerate(c.bars_in(a, b)[::4]):
            word_on(cl, s, "POP", t, t + 1.4, BUTTER, DEEP)
            word_on(cr, s, "CORN", t + 0.3, t + 1.6, WHITE, DEEP)
    for a, b in BUILDS:
        for n, t in enumerate(c.beats_in(a, b)):
            st = (cl, cr)[n % 2]
            st.glide(art(s, "kernel"), [(t, st.W / 2, st.H + 2), (t + 1.0, st.W / 2, st.H / 2)], z=20)
    a = OUTRO[0]
    for st in (cl, cr):
        for i in range(int(st.H // 3)):
            key = art(s, "cranberry") if i % 3 == 2 else piece(s, i)
            st.pic(key, a + i * 0.15, end, st.W / 2, 2 + i * 3, fade_in=0.2, fade_out=1.5, z=20)
    s.windows = [(0.0, c.duration)]
