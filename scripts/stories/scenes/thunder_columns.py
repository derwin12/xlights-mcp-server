"""'The Thunder Rolls' - vertical words on Matrix - ColL / Matrix - ColR.

    python matrix_scenes.py stories/scenes/thunder_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ
    (production ColL is 16x20: add --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml)

The two columns are the two sides of the storm: THUNDER / ROLLS split across them on every 'thunder', LIGHTNIN /
STRIKES (and FLASH on 'flashes'), 3:30 on 'three', the hook words of each verse (TOWN, RAIN, STORM, LIGHT, PHONE,
COLD, DRIVE...) on one side, alternating. Long words scroll.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from thunder_common import AMBER, INDIGO, NEON, NEONY, PINE, STEEL, VIOLET, WHITE, times  # noqa: E402

PREFIX = "thunder_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
DEEP = (24, 8, 90)


def build(s):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    def pair(t, t2, t1, lt, rt, lc, rc):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on(cl, s, lt, t, t1, lc, DEEP)
        word_on(cr, s, rt, t2, t1, rc, DEEP)

    def pair2(t, t2, t1, lt, rt, lcs, rcs):
        """Two-tone (neon) words: face colour + its own shade on each side."""
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on(cl, s, lt, t, t1, lcs[0], lcs[1])
        word_on(cr, s, rt, t2, t1, rcs[0], rcs[1])

    def one(t, t1, side, text, col):
        if not free(t, t1):
            return
        used.append((t, t1))
        word_on((cl, cr)[side], s, text, t, t1, col, DEEP)

    for n, t in enumerate(times(s, "thunder")):
        pair2(t - 0.1, t + 0.35, t + 2.2, "THUNDER", "ROLLS", ((WHITE, NEON), (NEONY, NEON))[n % 2],
              ((NEONY, NEON), (WHITE, VIOLET))[n % 2])
    for t in times(s, "lightnin"):
        pair2(t - 0.1, t + 0.6, t + 2.0, "LIGHTNIN", "STRIKES", (WHITE, VIOLET), (NEONY, NEON))
    for t in times(s, "flashes"):
        one(t, t + 1.2, 1, "FLASH", WHITE)
    for t in times(s, "three"):
        pair(t - 0.1, t + 0.4, t + 2.2, "3", "30", WHITE, AMBER)
    for n, (word, text, col) in enumerate((("ghost", "TOWN", STEEL), ("raindrop", "RAIN", STEEL), ("storm", "STORM", VIOLET),
                                           ("light", "LIGHT", AMBER), ("telephone", "PHONE", NEON),
                                           ("miracle", "PRAY", AMBER), ("weather", "STORM", INDIGO),
                                           ("cold", "COLD", STEEL), ("sleepless", "NIGHT", VIOLET),
                                           ("heart", "HEART", NEON), ("window", "WAIT", AMBER), ("drive", "DRIVE", WHITE),
                                           ("perfume", "PERFUME", NEON), ("never", "NEVER", NEONY))):
        for k, t in enumerate(times(s, word)):
            one(t - 0.05, t + 1.3, (n + k) % 2, text, col)
    s.windows = [(0.0, c.duration)]
