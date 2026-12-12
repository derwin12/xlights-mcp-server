"""There I Ruined It 'Deck the Halls (War Pigs)' - Matrix - ColL / ColR as one stage: the hook words as stacked
letters trading sides (DECK, HALLS, HOLLY, JOLLY, CAROL, LORD, FA / LA, FIRE, FROST, CHOIR, YEAH); between them the
part's colours twinkle, red-hot stripes climb in the loud half.

    python matrix_scenes.py stories/scenes/dth_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import dth_common as DC  # noqa: E402
from dth_common import BRASS, HOLLY, RUST, STEEL, VIOLET, WHITE, WINE, times  # noqa: E402

PREFIX = "dth_columns"
L, R = "Matrix - ColL", "Matrix - ColR"

WORDS = [("deck", "DECK", WHITE, VIOLET), ("halls", "HALLS", BRASS, WINE), ("holly", "HOLLY", HOLLY, DC.RED),
         ("jolly", "JOLLY", BRASS, HOLLY), ("apparel", "GAY", WHITE, HOLLY), ("carol", "CAROL", WHITE, VIOLET),
         ("lord", "LORD", WHITE, VIOLET), ("fa", "FA", BRASS, RUST), ("la", "LA", WHITE, WINE),
         ("fire", "FIRE", DC.FLAME, WINE), ("frost", "FROST", DC.PAL["C"], STEEL), ("nose", "NOSE", DC.RED, WHITE),
         ("choir", "CHOIR", BRASS, WINE), ("eskimo", "IGLOO", WHITE, STEEL), ("yeah", "YEAH", WHITE, VIOLET)]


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
    for name, (a, b) in DC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        col = DC.COLS[name]
        for st in (cl, cr):
            if name in ("fala", "xs", "hey"):
                st.stripes(a, b, col, n=3, side="bottom", z=1)
            else:
                st.twinkle(a, b, col + (WHITE,), count=3, steps=50, z=1)
    s.windows = [(0.0, c.duration)]
