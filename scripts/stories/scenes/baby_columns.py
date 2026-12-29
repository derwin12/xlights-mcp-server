"""Justin Bieber 'Baby' - Matrix - ColL / ColR (production 16x20, 8x40 elsewhere) as one stage: the hook words of
each part as stacked letters (popped in if they fit, scrolled up the column if not), trading sides; between the
words the part's colours twinkle (verses) or stripe up from the bottom (choruses).

    python matrix_scenes.py stories/scenes/baby_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --layout LAYOUT --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import baby_common as B  # noqa: E402
from baby_common import GOLD, GREEN, ICE, LANE, LAV, NAVY, PINK, RED, SILVER, WHITE, times  # noqa: E402

PREFIX = "bb_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

# (word prefix, text, face, shade, at most n)
WORDS = [("love", "LOVE", PINK, WHITE, 9), ("care", "CARE", ICE, LANE, 1), ("there", "THERE", LAV, WHITE, 1),
         ("heart", "HEART", RED, WHITE, 9), ("apart", "APART", ICE, LAV, 1), ("item", "ITEM", GOLD, LAV, 1),
         ("friends", "FRIENDS", LAV, WHITE, 1), ("broke", "BROKE", RED, NAVY, 1), ("baby", "BABY", PINK, WHITE, 30),
         ("mine", "MINE", GOLD, RED, 9), ("whatever", "WHATEVER", ICE, LANE, 1), ("together", "TOGETHER", PINK, LAV, 1),
         ("cool", "COOL", ICE, WHITE, 1), ("anything", "ANYTHING", GOLD, PINK, 1), ("ring", "RING", GOLD, WHITE, 1),
         ("pieces", "PIECES", RED, LAV, 1), ("dream", "DREAM", LAV, NAVY, 1), ("down", "DOWN", ICE, LANE, 4),
         ("thirteen", "13", GOLD, RED, 1), ("starst", "STAR", GOLD, WHITE, 1), ("crazy", "CRAZY", PINK, LAV, 1),
         ("pound", "POUND", RED, WHITE, 1), ("playground", "PLAY", ICE, RED, 1), ("weekend", "WEEKEND", GOLD, LANE, 1),
         ("amazin", "AMAZING", PINK, GOLD, 1), ("breakin", "BREAK", RED, NAVY, 1), ("gone", "GONE", LAV, WHITE, 9)]
COLS = {"intro": (LANE, ICE), "verse": (LAV, ICE), "pre": (LAV, PINK), "chorus": (RED, GREEN), "rap": (GOLD, PINK),
        "outro": (LAV, SILVER)}


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    end = c.duration - 0.3
    cues = []
    for pre, text, face, shade, n in WORDS:
        cues += [(t, text, face, shade) for t in times(s, pre)[:n]]
    cues.sort()
    used = []
    side = 0
    for j, (t, text, face, shade) in enumerate(cues):
        t0 = t - 0.05
        nxt = [u for u, *_ in cues[j + 1:] if u > t + 0.3]
        t1 = min(end, t + 1.6, (nxt[0] - 0.1) if nxt else end)
        if t1 - t0 < 0.4 or any(not (t1 <= a or t0 >= b) for a, b in used):
            continue
        used.append((t0, t1))
        word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        side = 1 - side
    for name, (a, b) in B.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 1.0:
            continue
        kind = B.KIND[name]
        col = COLS[kind]
        for st in (cl, cr):
            if kind == "chorus":
                st.stripes(a, b, col, n=3, side="bottom", z=1)
            else:
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    s.windows = [(0.0, c.duration)]
