"""Gene Autry 'Frosty The Snowman' - Matrix - 1L (48x32): the singing face (Faces, FrostyDrawn) owns the matrix while
he sings; these scenes fill the gaps (--overlay).

    python matrix_scenes.py stories/scenes/gaf_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

  intro    a snowball rolls across the yard growing bigger, the kids chasing it - the start of the snowman
  break    the frozen pond at night: Frosty skates back and forth on the bars, sparkles flick off the ice; the moon
           rises and the owl flies across it halfway through
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import BREAK, WHITE, art, frosty, pines, sky, snowfield  # noqa: E402

PREFIX = "gaf_1l"
G_INTRO = (0.4, 5.8)
G_BREAK = (BREAK[0] + 0.2, BREAK[1] - 0.6)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    gy = H - 5

    # intro: the snowball rolls and grows, the kids run after it
    a, b = G_INTRO
    s.pic(sky(s, "gaf_1lday", (90, 140, 190), (196, 222, 244)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.4, z=1)
    s.pic(pines(s, "gaf_1lpines", h=8), a, b, W / 2, H - 10, fade_in=0.6, fade_out=0.4, z=2)
    s.pic(snowfield(s, "gaf_1lsnow", rows=6), a, b, W / 2, H - 3, fade_in=0.6, fade_out=0.4, z=3)
    ball = art(s, "ball", 1)
    bw, bh = s.size(ball)
    s.pic(ball, a + 0.4, b, 6, gy - bh / 2, to=(W - 12, gy - bh), scale=(60, 160), fade_out=0.4, z=10)
    for k in (1, 2, 3):
        kid = art(s, f"kid{k}", 1)
        kw, kh = s.size(kid)
        t0 = a + 0.8 + 0.4 * k
        s.glide(kid, [(t0, -kw, gy - kh / 2), (b, W - 22 - 8 * k, gy - kh / 2)], z=9)

    # the instrumental: skating on the frozen pond
    a, b = G_BREAK
    s.pic(sky(s, "gaf_1lnight", (6, 12, 30), (30, 48, 86)), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.8, z=1)
    s.pic(pines(s, "gaf_1lnpines", h=9, color=(40, 64, 96)), a, b, W / 2, H - 13, fade_in=1.0, fade_out=0.8, z=2)

    def pond(d, im):
        d.rectangle([0, 0, W - 1, 8], fill=(150, 196, 226))
        for x in range(2, W, 7):
            d.line([(x, 3), (x + 3, 3)], fill=(230, 244, 255))
        d.line([(0, 0), (W - 1, 0)], fill=(246, 249, 255))
    s.pic(s.drawn("gaf_1lpond", W, 9, pond), a, b, W / 2, H - 4.5, fade_in=1.0, fade_out=0.8, z=3)
    s.twinkle(a + 0.5, b, ((246, 249, 255), (126, 182, 212)), count=10, steps=60, z=2)
    moon = s.drawn("gaf_1lmoon", 7, 7, lambda d, im: d.ellipse([0, 0, 6, 6], fill=(246, 240, 214, 255)))
    s.glide(moon, [(a + 1, 8, H - 12), (a + 16, 10, 6), (b, 12, 5)], z=3)
    fr = frosty(s, 0.85)
    fw, fh = s.size(fr)
    fy = H - 6 - fh / 2
    bars = c.bars_in(a + 1.0, b - 1.0)[::2]
    pts = [(a + 0.5, -fw, fy)]
    sp = art(s, "sparkle", 1)
    for k, t in enumerate(bars):
        x = (W - 10) if k % 2 == 0 else 10
        pts.append((t, x, fy))
        s.glide(sp, [(t, x, H - 5), (t + 0.8, x + (-4 if k % 2 == 0 else 4), H - 12)], z=11)
    pts.append((b, W + fw, fy))
    s.glide(fr, pts, z=10)
    owl = art(s, "owl", 1)
    ow, oh = s.size(owl)
    mid = (a + b) / 2
    s.glide(owl, [(mid, W + ow, 4), (mid + 3.0, -ow, 9)], z=6)
    _ = WHITE
    s.windows = [G_INTRO, G_BREAK]
