"""Boney M. 'Rivers of Babylon' - Matrix - ColL / ColR (production: 16x20 and 8x40) as one stage: the hook words as
stacked letters (popped in if they fit, scrolled up the column if not), trading sides; water rising between words.

    python matrix_scenes.py stories/scenes/rob_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

  RIVERS / BABYLON on the title line (one each side), ZION with a star, SING / SONG, LAND, HEART, WORDS, TONIGHT;
  between the words: rolling water climbs the columns in the hooks, a slow sea-green ripple of stripes elsewhere.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastcar_columns import word_on  # noqa: E402
import rob_common as RC  # noqa: E402
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, art, runs, times  # noqa: E402

PREFIX = "rob_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    def put(side, text, t0, t1, face, shade):
        if not free(t0, t1):
            return False
        used.append((t0, t1))
        word_on((cl, cr)[side], s, text, t0, t1, face, shade)
        return True

    # the title line: RIVERS on one side, BABYLON on the other, swapping sides each time
    for n, t in enumerate(times(s, "river")):
        bab = [x for x in times(s, "babylon") if t < x < t + 4.0]
        t1 = (bab[0] if bab else t + 1.5) + 1.8
        if not free(t - 0.05, t1):
            continue
        used.append((t - 0.05, t1))
        word_on((cl, cr)[n % 2], s, "RIVERS", t - 0.05, t1, (SEA, WHITE)[n % 2], (RIVER, PALM)[n % 2])
        if bab:
            word_on((cl, cr)[1 - n % 2], s, "BABYLON", bab[0] - 0.05, t1, (SUN, WHITE)[n % 2], (VERM, HIB)[n % 2])

    for k, (pre, text, face, shade) in enumerate((
            ("zion", "ZION", SUN, VERM), ("sing", "SING", WHITE, SEA), ("song", "SONG", SUN, PALM),
            ("strange", "LAND", WHITE, VERM), ("heart", "HEART", HIB, WHITE), ("word", "WORDS", WHITE, RIVER),
            ("tonight", "TONIGHT", SUN, RIVER), ("remember", "ZION", SUN, HIB))):
        for j, t in enumerate(times(s, pre)[:4]):
            if put((k + j) % 2, text, t - 0.05, t + 1.6, face, shade) and pre == "zion":
                for st in (cl, cr):
                    st.show(art(st, "star", 1), t + 0.2, t + 1.6, st.W / 2, 5, enter="pop", exit="fade", z=31)

    hooks = runs(s)
    end = c.duration - 0.3
    marks = [0.3] + [x for h in hooks for x in h] + [end]
    for a, b in zip(marks, marks[1:]):
        if b - a < 1.0:
            continue
        in_hook = any(abs(a - h[0]) < 0.01 for h in hooks)
        for st in (cl, cr):
            if in_hook:
                st.stripes(a, b, (SEA, RIVER), n=3, side="bottom", z=1)
            else:
                st.twinkle(a, b, (SEA, WHITE), count=3, steps=50, z=1)
    s.windows = [(0.0, c.duration)]
