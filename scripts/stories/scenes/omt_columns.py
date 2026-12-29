"""One More Time - Matrix - ColL / Matrix - ColR (ColL 16x20 prod).

    python matrix_scenes.py stories/scenes/omt_columns.py SEQ --model "Matrix - ColL,Matrix - ColR" \
        --layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml --out SEQ

Every sung 'one more time': ONE on the left, MORE on the right, TIME on both (each on its own word). Groove: hard
hats climb the columns on the beats. Breakdown / filtered: snow. Build: caution stripes race up, faster each 2 bars.
End: a string of Christmas lights down each column.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from omt_common import (BEAT, BREAKDOWN, BUILD, END, FILTERED, GOLD, GROOVE, HIVIS, ORANGE, PINK, WHITE,  # noqa: E402
                        omt, vest_at)
from omt_worker import HAT, HAT_D  # noqa: E402

PREFIX = "omt_columns"
L, R = "Matrix - ColL", "Matrix - ColR"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    cl, cr = s.on(L), s.on(R)
    ws = c.words
    for t in omt(s):
        i = next(j for j, (w, st, _) in enumerate(ws) if abs(st - t) < 1e-6)
        trio = ws[i:i + 3]
        gold = vest_at(s, t) == "gold"
        e = trio[-1][2] + 0.35
        if len(trio) >= 1:
            word_on(cl, s, "ONE", trio[0][1], trio[1][1] if len(trio) > 1 else e, GOLD if gold else HIVIS, (50, 20, 0))
        if len(trio) >= 2:
            word_on(cr, s, "MORE", trio[1][1], trio[2][1] if len(trio) > 2 else e, WHITE if gold else ORANGE,
                    (50, 20, 0))
        if len(trio) >= 3:
            for st in (cl, cr):
                word_on(st, s, "TIME", trio[2][1], max(e, trio[2][1] + 0.4), GOLD if gold else PINK, (50, 0, 30))
    hat = s.drawn("omt_colhat", 9, 5, lambda d, im: [d.pieslice([1, 0, 7, 7], 180, 360, fill=HAT + (255,)),
                                                     d.rectangle([0, 4, 8, 4], fill=HAT_D + (255,))])
    for n, t in enumerate(c.beats_in(*GROOVE)):
        st = (cl, cr)[n % 2]
        st.glide(hat, [(t, st.W / 2, st.H + 3), (t + 1.0, st.W / 2, -3)], z=20)
    for st in (cl, cr):
        st.snow(BREAKDOWN[0], FILTERED[1], count=3, speed=6, z=4)
    bb = c.bars_in(*BUILD)
    for k, t in enumerate(bb):
        n = 1 + k // 4
        for j in range(n):
            u = t + j * 4 * BEAT / n
            for st in (cl, cr):
                band = s.drawn(f"omt_band{int(st.W)}", int(st.W), 3, lambda d, im, w=int(st.W): [
                    d.rectangle([x, 0, x, 2], fill=(HIVIS if (x // 2) % 2 == 0 else (20, 20, 20)) + (255,))
                    for x in range(w)])
                st.glide(band, [(u, st.W / 2, st.H + 2), (u + 4 * BEAT / n, st.W / 2, -2)], z=15)
    a = END[0] - 2
    cols = ((230, 20, 30), (20, 200, 60), (255, 190, 30))
    for st in (cl, cr):
        for i in range(int(st.H // 3)):
            col = cols[i % 3]
            bulb = s.drawn(f"omt_bulb{i % 3}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1], fill=col + (255,)))
            st.pic(bulb, a + i * 0.15, end, st.W / 2 + (-1, 1)[i % 2], 2 + i * 3, fade_in=0.2, fade_out=1.0, z=20)
    s.windows = [(0.0, c.duration)]
