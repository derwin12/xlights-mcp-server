"""Fast Car - vertical words on the column matrices Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 production).

    python matrix_scenes.py stories/scenes/fastcar_columns.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Matrix - ColL,Matrix - ColR" --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out ...

Key words, one bold letter per row, pairs split across the columns: FAST / CAR, CITY / LIGHTS; DRIVING, SPEED,
BELONGED, CHECKOUT, SHELTER, PLAN, FLY on both. Long words scroll up the column.
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import text_image  # noqa: E402
from fastcar_common import AMBER, BLUE, GOLD, PURPLE, RED, WHITE  # noqa: E402

PREFIX = "fc_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
HOLD = 1.6


def vstack(s, text, color, shade):
    """The word as one picture, letters stacked top to bottom (bold 6-row font, 1 px gap)."""
    tiles = [text_image(ch, color, shade, (1, 0), 6, 1) for ch in text]
    w = max(t.width for t in tiles)
    h = sum(t.height + 1 for t in tiles) - 1
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y = 0
    for t in tiles:
        im.paste(t, ((w - t.width) // 2, y), t)
        y += t.height + 1
    key = f"v_{text}_{'%02x%02x%02x' % color}_{'%02x%02x%02x' % shade}"
    return s.image(key, im)


def word_on(st, s, text, t0, t1, color, shade):
    """Pop the word in place if it fits the column, else scroll it up through the column."""
    key = vstack(s, text, color, shade)
    w, h = s.size(key)
    cx = st.W / 2
    if h <= st.H:
        st.show(key, t0, t1, cx, st.H / 2, enter="pop", enter_s=0.25, exit="fade", exit_s=0.25, z=30)
    else:
        st.glide(key, [(t0, cx, st.H + h / 2), (t1, cx, -h / 2)], z=30)


def build(s):
    c = s.cues
    words = c.words
    cl, cr = s.on(L), s.on(R)

    def times(prefix):
        return [t for w, t, _ in words if w.startswith(prefix)]

    for lw, rw, lt, rt, col, sh in (("fast", "car", "FAST", "CAR", WHITE, BLUE), ("city", "lights", "CITY", "LIGHTS", GOLD, RED)):
        for t in times(lw):
            try:
                t2 = c.w(rw, t)
            except KeyError:
                continue
            if t2 - t < 2:
                word_on(cl, s, lt, t, t + 2.2, col, sh)
                word_on(cr, s, rt, t2, t2 + 2.2, AMBER if rw == "car" else col, RED if rw == "car" else sh)
    for prefix, text, col, sh in (("driving", "DRIVING", WHITE, BLUE), ("speed", "SPEED", AMBER, RED),
                                  ("belong", "BELONGED", RED, (90, 0, 0)), ("checkout", "CHECKOUT", WHITE, RED),
                                  ("shelter", "SHELTER", GOLD, PURPLE), ("plan", "PLAN", WHITE, PURPLE),
                                  ("fly", "FLY", WHITE, BLUE)):
        last = -10
        for t in times(prefix):
            if t - last < 2.5:
                continue
            last = t
            for st in (cl, cr):
                word_on(st, s, text, t, t + (2.4 if len(text) > 5 else HOLD), col, sh)
