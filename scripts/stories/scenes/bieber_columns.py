"""Justin Bieber 'Megamix' - Matrix - ColL / ColR (production 16x20 and 8x40) as one stage: each song's hook words as
stacked letters (popped in if they fit, scrolled up the column if not), trading sides; between the words the
song's colours twinkle (verses) or stripe up from the bottom (hooks).

    python matrix_scenes.py stories/scenes/bieber_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CORAL, CYAN, MINT, PINK, PLUM, STAGE, SUIT, WHITE, XGREEN, XRED,  # noqa: E402
                           times)

PREFIX = "jb_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

# (word prefix, text, face, shade, the song it belongs to, at most n)
WORDS = [("second", "SECOND", WHITE, PINK, "hook", 9), ("bigger", "BIGGER", CYAN, STAGE, "hook", 9),
         ("better", "BETTER", PINK, STAGE, "hook", 9), ("strong", "STRONGER", WHITE, CYAN, "hook", 9),
         ("mean", "MEAN", BLOND, SUIT, "wdym", 9), ("where", "WHERE", CYAN, STAGE, "waun", 9),
         ("now", "NOW", MINT, STAGE, "waun", 9), ("world", "WORLD", XGREEN, CYAN, "aatw", 9),
         ("around", "AROUND", WHITE, XGREEN, "aatw", 9), ("baby", "BABY", PINK, CORAL, "bab", 6),
         ("beaut", "BEAUTY", CORAL, PINK, "bab", 2), ("beat", "BEAT", WHITE, PINK, "bab", 2),
         ("boyfriend", "BOYFRIEND", XRED, BLOND, "bf", 2), ("money", "MONEY", BLOND, XRED, "bf", 1),
         ("fire", "FIRE", BLOND, XRED, "bf", 1), ("alive", "ALIVE", PINK, CYAN, "hook", 9),
         ("fly", "FLY", WHITE, CYAN, "hook", 9), ("need", "NEED", WHITE, XRED, "stl", 2),
         ("love", "LOVE", XRED, WHITE, "stl", 3), ("somebody", "SOMEBODY", PINK, WHITE, "stl", 1)]


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    end = c.duration - 0.3
    cues = []
    for pre, text, face, shade, song, n in WORDS:
        ts = [t for t in times(s, pre) if BC.song_of(t) == song]
        cues += [(t, text, face, shade) for t in ts[:n]]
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
    for name, (a, b) in BC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 1.0:
            continue
        col = BC.COLS[name]
        for st in (cl, cr):
            if name.startswith("ch"):
                st.stripes(a, b, col, n=3, side="bottom", z=1)
            else:
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    s.windows = [(0.0, c.duration)]
    _ = (PLUM,)
