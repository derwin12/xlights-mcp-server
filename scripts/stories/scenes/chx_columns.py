"""Jonas Brothers 'Coming Home This Christmas' - two-tone vertical words on the columns (Matrix - ColL / ColR).

    python matrix_scenes.py stories/scenes/chx_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" --out SEQ

The title line splits across the pair - COMING on one column on 'coming', HOME on the other on 'home' (sides swap each
line); single words: LIGHTS, SHOUT, FIRE, PLANE, ALONE, MISS, WAIT, and XMAS on 'christmas'. Between words: the
station's departure lights - a slow train-blue / white chase climbing in the verses, brass / white sparkle in the
hooks; in Kenny G's solo the columns play SAX, then a brass note climbs each column per beat.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from chx_common import BRASS, CAMEL, PEPPER, PINE, SOLO, SRED, TRAIN, WHITE, art, lines, runs, times  # noqa: E402

PREFIX = "chx_columns"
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

    for n, (a, b, t) in enumerate(lines(s)):
        side = n % 2
        if not free(a, b) or SOLO[0] <= a < SOLO[1]:
            continue
        used.append((a, b))
        word_on((cl, cr)[side], s, "COMING", a, b, (WHITE, BRASS)[n % 2], (TRAIN, SRED)[n % 2])
        word_on((cl, cr)[1 - side], s, "HOME", t - 0.05, b, (BRASS, WHITE)[n % 2], (SRED, PINE)[n % 2])

    for k, (pre, text, face, shade) in enumerate((
            ("light", "LIGHTS", BRASS, TRAIN), ("shout", "SHOUT", WHITE, PEPPER), ("fire", "FIRE", BRASS, SRED),
            ("plane", "PLANE", WHITE, TRAIN), ("alone", "ALONE", WHITE, CAMEL), ("miss", "MISS", PEPPER, WHITE),
            ("wait", "WAIT", WHITE, PINE), ("christmas", "XMAS", SRED, WHITE))):
        for j, t in enumerate(times(s, pre)[:3]):
            put((k + j) % 2, text, t - 0.05, t + 1.3, face, shade)

    # Kenny G's solo
    a, b = SOLO
    if free(a, a + 2.5):
        for st in (cl, cr):
            word_on(st, s, "SAX", a, a + 2.5, BRASS, WHITE)
        used.append((a, a + 2.5))
    nt = art(s, "note", 1)
    for k, t in enumerate(c.beats_in(a + 2.6, b - 0.8)):
        st = (cl, cr)[k % 2]
        st.glide(nt, [(t, st.W / 2, st.H + 4), (t + 1.2, st.W / 2, -4)], z=20)
    used.append((a + 2.5, b))

    hooks = runs(s)
    end = c.duration - 0.3
    marks = [0.3] + [x for h in hooks for x in h] + [end]
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 1.0:
            continue
        for st in (cl, cr):
            if any(abs(a - h[0]) < 0.01 for h in hooks):
                st.twinkle(a, b, (BRASS, WHITE), count=4, steps=40, z=1)
            else:
                st.stripes(a, b, (TRAIN, WHITE), n=4, side="bottom", z=1)
    s.windows = [(0.0, c.duration)]
