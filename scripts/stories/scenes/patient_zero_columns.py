"""Patient Zero - vertical words on the column matrices Matrix - ColL / Matrix - ColR (8x40 each).

    python matrix_scenes.py stories/scenes/patient_zero_columns.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Matrix - ColL,Matrix - ColR" --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out ...

Key words only, one bold letter per row (user 2026-11-30: vertical text at key moments). DEVIL on the left column and
HALO on the right (the shoulder pair); PATIENT scrolls up the left column while ZERO pops on the right; PARTY, TOXIN,
SICK, BET, LOVE and FEVER show on both. Between words the group row's VU meters run.
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import text_image  # noqa: E402
from patient_zero_common import GOLD, GREEN, ICE, RED, WHITE  # noqa: E402

PREFIX = "pz_columns"
L, R = "Matrix - ColL", "Matrix - ColR"
PINK = (255, 90, 160)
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

    def nxt(t):
        later = [a for _, a, _ in words if a > t + 0.2]
        return min(t + HOLD, later[0] + 0.6 if later else t + HOLD)

    for t in times("devil"):
        word_on(cl, s, "DEVIL", t, t + HOLD, RED, (90, 0, 0))
    for t in times("halo"):
        word_on(cr, s, "HALO", t, t + HOLD, GOLD, (120, 70, 0))
    for t in times("patient"):
        z = next((a for w, a, _ in words if w.startswith("zero") and t < a < t + 2.5), t + 0.8)
        word_on(cl, s, "PATIENT", t, t + 2.2, WHITE, RED)      # scrolls (7 letters > 40 rows)
        word_on(cr, s, "ZERO", z, z + HOLD, WHITE, RED)
        cr.ring(z, cr.W / 2, cr.H / 2, RED, r=20, width=2, dur=0.6)
    for prefix, text, col, sh in (("party", "PARTY", GOLD, RED), ("toxin", "TOXIN", GREEN, (0, 80, 20)),
                                  ("sick", "SICK", ICE, (0, 40, 120)), ("bet", "BET", WHITE, RED),
                                  ("love", "LOVE", PINK, RED), ("fever", "FEVER", RED, GOLD)):
        for t in times(prefix):
            for st in (cl, cr):
                word_on(st, s, text, t, nxt(t), col, sh)
