"""Hit The Road Jack - vertical words on the column matrices Matrix - ColL / Matrix - ColR (8x40 QA, ColL 16x20 production).

    python matrix_scenes.py stories/scenes/hitroad_columns.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Matrix - ColL,Matrix - ColR" --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out ...

The hook words, one bold letter per row, pairs split across the columns: WHAT / SAY? then a big '?' on both
(first claim on the columns), HIT / ROAD, NO / MORE,
HIT / IT!; JACK, BACK and HEY! on both. Long words scroll up the column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from hitroad_common import DEEP, EMBER, GOLD, GREEN, RED, WHITE  # noqa: E402

PREFIX = "hr_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    words = c.words
    cl, cr = s.on(L), s.on(R)
    used = []

    def times(prefix):
        return [t for w, t, _ in words if w.startswith(prefix)]

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    # the question first (user: text on the columns for WHAT YOU SAY): WHAT on the left, SAY? on the right on 'say',
    # then a big '?' on both until the next line starts
    q = s.word("?", RED, font=6, scale=2, shade=(90, 0, 0))
    for t in times("what"):
        try:
            t2 = c.w("say", t + 0.05)
        except KeyError:
            continue
        if t2 - t > 1.5:
            continue
        nxt = next((x for _, x, _ in words if x > t2 + 0.3), t2 + 2.0)
        t1 = max(t2 + 1.4, min(nxt, t2 + 2.4))
        used.append((t, t1))
        word_on(cl, s, "WHAT", t, t2 + 0.7, EMBER, DEEP)
        word_on(cr, s, "SAY?", t2, t2 + 0.7, WHITE, RED)
        for st in (cl, cr):
            st.show(q, t2 + 0.7, t1, st.W / 2, st.H / 2, enter="pop", enter_s=0.2, exit="fade", exit_s=0.2, z=31)
    pairs = (("hit", "road", "HIT", "ROAD", WHITE, RED, GOLD, DEEP),
             ("hit", "it", "HIT", "IT!", WHITE, RED, GOLD, DEEP),
             ("no", "more", "NO", "MORE", WHITE, RED, GOLD, DEEP))
    for lw, rw, lt, rt, lc, ls, rc, rs in pairs:
        for t in times(lw):
            try:
                t2 = c.w(rw, t + 0.05)
            except KeyError:
                continue
            if t2 - t > 1.2 or (rw == "it" and not 74 < t < 80):
                continue
            t1 = max(t + 1.0, t2 + 1.0)
            if not free(t, t1):
                continue
            used.append((t, t1))
            word_on(cl, s, lt, t, t1, lc, ls)
            word_on(cr, s, rt, t2, t1, rc, rs)
    for prefix, text, col, sh in (("jack", "JACK", EMBER, DEEP), ("back", "BACK", GOLD, RED),
                                  ("hey", "HEY!", GREEN, (0, 80, 20))):
        for t in times(prefix):
            t1 = t + 1.1
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
