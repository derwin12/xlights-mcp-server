"""Pentatonix 'Meet Me Next Christmas' - snowballs tossed across the house through the icicles (user 2026-12-07: "make a
few snow balls pass thru the icicles ... like they are being tossed across the house"). --overlay: a top layer of
Morph comets over the icicles' own effects. The icicles are lit white (On) most of the song, so each toss first dips
them to night blue for its 1.3 s - a white ball on white icicles can't be seen.

    python matrix_scenes.py stories/scenes/mmnc_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ

A toss = a white ball (3 drops wide, 12 of the 16 rows) with a short pale-blue trail crossing the whole eave in ~1.1 s, alternating direction:
on each 'play' (the kids at play) and three times in the instrumental, on the minis' snowball-fight bars.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import BREAK, times  # noqa: E402

PREFIX = "mmnc_icicles"


def ball(s, flip):
    """A snowball 3 drops wide x 12 rows (user 2026-12-07: 25% smaller than the first 4 x 16), a short pale-blue trail."""
    W, H = 9, round(s.H * 0.75)

    def draw(d, im):
        for k in range(6):                                     # the trail, fading out behind the ball
            v = (k + 1) / 7
            x = k if not flip else W - 1 - k
            d.line([(x, 2), (x, H - 3)], fill=(int(126 * v), int(182 * v), int(212 * v), 255))
        x0 = 6 if not flip else 0
        d.rectangle([x0, 0, x0 + 2, H - 1], fill=(255, 255, 255, 255))
    return s.drawn(f"mmnc_iceball{'L' if flip else 'R'}{W}x{H}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    fight = c.bars_in(BREAK[0] + 1.0, BREAK[1] - 1.5)[::2]
    tosses = sorted(times(s, "snow") + fight[1::3][:3])
    for k, t in enumerate(tosses):
        s.wash(t - 0.1, t + 1.3, (10, 22, 46), z=40, fade_in=0.1, fade_out=0.2)   # the icicles dip to night blue
        right = k % 2 == 0
        b = ball(s, flip=not right)
        x0, x1 = (-8, W + 8) if right else (W + 8, -8)
        s.glide(b, [(t, x0, H / 2), (t + 1.1, x1, H / 2)], z=50)
        print(f"  toss {t:6.2f} {'->' if right else '<-'}")
    s.windows = [(0.0, 0.0)]
