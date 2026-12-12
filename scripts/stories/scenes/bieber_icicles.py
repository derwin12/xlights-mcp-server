"""Justin Bieber 'Megamix' - Eaves - Icicles (172x16, --overlay): things travelling the roofline.

    python matrix_scenes.py stories/scenes/bieber_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ

  each 'around'     the plane flies the length of the eaves, a vapour trail behind it
  the waun drop     the dolphin swims along the eaves over rolling water, twice
  each 'stronger'   a shooting star crosses the eaves, gold sparks falling down the icicles
  stl               hearts drip down the icicles on the beats
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import WHITE, YELLOW, art, rolling, times  # noqa: E402

PREFIX = "jb_icicles"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    end = c.duration - 0.3

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    dot = s.drawn("jb_ispark", 1, 1, lambda d, im: d.point((0, 0), fill=YELLOW + (255,)))
    vap = s.drawn("jb_ivap", 1, 1, lambda d, im: d.point((0, 0), fill=(200, 210, 230, 255)))
    pl = art(s, "plane", 1)
    pw, ph = s.size(pl)
    for k, t in enumerate(times(s, "around")):
        a, q = t - 0.1, min(end, t + 3.0)
        if not free(a, q):
            continue
        s.pic(pl, a, q, -pw / 2, ph / 2, to=(W + pw / 2, ph / 2), z=20)
        for i in range(20):
            ti = a + (q - a) * i / 20
            x = -pw / 2 + (W + pw) * i / 20 - pw / 2
            s.pic(vap, ti, ti + 0.6, x, 4, fade_out=0.5, z=18)
        wins.append((a, q))
    a, b = dict(BC.PARTS)["ch2"]
    dl = art(s, "dolphin", 1)
    dw, dh = s.size(dl)
    for k, t in enumerate(c.bars_in(max(a, 77.0), b - 4.0)[::3][:2]):
        q = t + 4.0
        if not free(t, q):
            continue
        rolling(s, t, q, W / 2, H - 3, W, 6, key="iw", z=16)
        s.pic(dl, t, q, -dw / 2, H - 6 - dh / 2 + 2, to=(W + dw / 2, H - 6 - dh / 2 + 2), z=20)
        wins.append((t, q))
    st = art(s, "star", 1)
    for k, t in enumerate(times(s, "strong")):
        a, q = t - 0.05, min(end, t + 1.6)
        if not free(a, q):
            continue
        x0, x1 = (-5, W + 5) if k % 2 == 0 else (W + 5, -5)
        s.pic(st, a, q, x0, 4, to=(x1, 4), z=20)
        for i in range(16):
            f = (i + 0.5) / 16
            ti = a + (q - a) * f
            x = x0 + (x1 - x0) * f
            s.glide(dot, [(ti, x, 6), (ti + 0.7, x + (1 if i % 2 else -1), H)], z=19)
        wins.append((a, q))
    a, b = dict(BC.PARTS)["ch5"]
    hs = art(s, "heart", 1, recolor={"P": "R"})
    beats = c.beats_in(a + 0.3, b - 1.2)
    if beats and free(beats[0], b - 0.2):
        for j, t in enumerate(beats):
            x = 5 + (j * 37) % (W - 10)
            s.glide(hs, [(t, x, -4), (t + 1.1, x, H + 4)], z=20)
        wins.append((beats[0], b - 0.2))
    s.windows = wins
    _ = WHITE
