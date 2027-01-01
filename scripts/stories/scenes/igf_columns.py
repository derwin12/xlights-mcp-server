"""I Gotta Feeling (2026) - Matrix - ColL / Matrix - ColR (prod ColL 16x20): the hook words, big and vertical.

    python matrix_scenes.py stories/scenes/igf_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml --out SEQ

Hooks: GOOD on the left, NIGHT on the right on every 'good night'. Chants: LET'S left / DO IT right, every 2 bars.
Verse 2: CHEERS on both on each toast word. Bridge: each sung day on alternating columns. Rap + verses: glow sticks
climb the columns on the beats (taking turns). End: a string of Christmas lights down each column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from igf_art import glowstick  # noqa: E402
from igf_common import (CHANT1, CHANT2, CYAN, END, GOLD, HOOKS, MAGENTA, NAVY, NEON, RAP, RED, UV,  # noqa: E402
                        VERSE1, VERSE2, WHITE, cups, days, nights, times)

PREFIX = "igf_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    cl, cr = s.on(L), s.on(R)
    for t in nights(s):
        g = times(s, "good", t - 2.0, t)
        t0 = g[-1] if g else t - 0.6
        word_on(cl, s, "GOOD", t0, t + 1.2, GOLD, RED)
        word_on(cr, s, "NIGHT", t - 0.05, t + 1.3, WHITE, NAVY)
    for a, b in (CHANT1, CHANT2):
        stop = (times(s, "feel", a, b) or [b])[0] - 0.3
        for k, t in enumerate(c.bars_in(a, stop)[::2]):
            word_on(cl, s, "LETS", t, t + 1.6, NEON, UV)
            word_on(cr, s, "DOIT", t + 0.5, t + 2.0, MAGENTA, UV)
    for t in cups(s):
        for st in (cl, cr):
            word_on(st, s, "CHEERS", t, t + 1.8, GOLD, RED)
    for n, (t, d) in enumerate(days(s)):
        word_on((cl, cr)[n % 2], s, d, t, t + 1.2, (WHITE, NEON, CYAN, MAGENTA, GOLD, RED)[n % 6], UV)
    for a, b in (VERSE1, RAP, (VERSE2[0], VERSE2[0] + 6)):
        for n, t in enumerate(c.beats_in(a, b)):
            st = (cl, cr)[n % 2]
            stick = glowstick(s, 5, (NEON, CYAN, MAGENTA)[n % 3], 90)
            st.glide(stick, [(t, st.W / 2, st.H + 3), (t + 1.0, st.W / 2, -3)], z=20)
    a = END[0] - 2
    cols = ((230, 20, 30), (20, 200, 60), (255, 190, 30))
    for st in (cl, cr):
        for i in range(int(st.H // 3)):
            col = cols[i % 3]
            bulb = s.drawn(f"igf_bulb{i % 3}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1], fill=col + (255,)))
            st.pic(bulb, a + i * 0.15, end, st.W / 2 + (-1, 1)[i % 2], 2 + i * 3, fade_in=0.2, fade_out=1.0, z=20)
        st.twinkle(HOOKS[-1][0], END[0], (GOLD, WHITE), count=4, z=2)
    s.windows = [(0.0, c.duration)]
