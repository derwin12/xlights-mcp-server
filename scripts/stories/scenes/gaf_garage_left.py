"""Gene Autry 'Frosty The Snowman' - Matrix Garage Left (48x27): the three hook spans (--overlay: the shaders play
in between).

    python matrix_scenes.py stories/scenes/gaf_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

  the magic   a snowy hilltop: Frosty and the three kids in a line, hopping in turn on the beats (a move per beat),
              gold sparkles over them on 'alive'
  the run     the sled ride: on every other bar the sled with Frosty and the kids zooms down the hill, snow spraying
  the finale  the march: on every 'thump' Frosty and the kids take one step to the right, footprints behind them; on
              'hills' Frosty climbs the hill and waves, the kids wave back
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import MUSTARD, SPANS, art, frosty, sky, times  # noqa: E402

PREFIX = "gaf_garage_left"


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def hill(s, key, slope=True):
    W, H = s.W, s.H

    def draw(d, im):
        for x in range(W):
            top = (H - 5 - round(x * 9 / W)) if slope else H - 5
            d.line([(x, top), (x, H - 1)], fill=(246, 249, 255))
            d.point((x, top + 1), fill=(200, 222, 240))
    return s.drawn(key, W, H, draw)


def ground(s, key, a, b, slope=True, fade_out=0.6):
    """The hill picture trims to its snow, so sit it on the bottom row."""
    g = hill(s, key, slope)
    s.pic(g, a, b, s.W / 2, s.H - s.size(g)[1] / 2, fade_in=0.6, fade_out=fade_out, z=2)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    (m0, m1), (r0, r1), (f0, f1) = SPANS
    kids = [art(s, f"kid{k}", 1) for k in (1, 2, 3)]
    kw, kh = s.size(kids[0])
    fr = frosty(s, 0.8)
    fw, fh = s.size(fr)
    gy = H - 5

    # the magic: in a line, a hop per beat in turn
    a, b = m0, m1
    s.pic(sky(s, "gaf_glday", (90, 140, 190), (196, 222, 244)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    ground(s, "gaf_glflat", a, b, slope=False)
    xs = [8, 18, 30, 40]
    figs = [kids[0], kids[1], fr, kids[2]]
    beats = c.beats_in(a + 0.5, b - 0.5)
    for k, (fig, x) in enumerate(zip(figs, xs)):
        h = s.size(fig)[1]
        s.show(fig, a + 0.2 * k, b, x, gy - h / 2 + 1, enter="bottom", exit="fade",
               hits=beats[k % 4::4], amp=3, z=10)
    alive = first(s, "alive", a, b, a + 13)
    sp = art(s, "sparkle", 1)
    for k in range(8):
        x = 4 + k * 6
        s.glide(sp, [(alive + 0.1 * k, x, -4), (alive + 0.1 * k + 1.6, x, 12)], z=12)
    s.ring(alive, W / 2, H / 2, MUSTARD, r=26, width=2, dur=0.8, z=13)

    # the run: sled rides down the hill
    a, b = r0, r1
    s.pic(sky(s, "gaf_gldusk", (60, 80, 140), (220, 170, 190)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    ground(s, "gaf_glhill", a, b)

    def sled(d, im):
        d.line([(1, 9), (24, 9)], fill=(132, 78, 48))         # runner, curled at the front (left)
        d.point((0, 8), fill=(132, 78, 48))
        d.rectangle([3, 7, 22, 8], fill=(206, 54, 84))         # the red sled
    sl = s.drawn("gaf_glsled", 25, 10, sled)

    def riders(d, im):
        d.ellipse([1, 1, 5, 5], fill=(246, 249, 255))          # Frosty's head
        d.rectangle([1, 0, 5, 0], fill=(72, 74, 94))           # hat brim
        d.rectangle([2, -2, 4, 0], fill=(72, 74, 94))
        d.ellipse([0, 4, 6, 9], fill=(246, 249, 255))
        for k, col in enumerate(((214, 194, 48), (48, 138, 96), (36, 66, 122))):
            x = 8 + k * 5
            d.ellipse([x, 2, x + 3, 5], fill=(240, 200, 170))  # kid heads
            d.rectangle([x, 5, x + 3, 8], fill=col)
    rd = s.drawn("gaf_glriders", 25, 10, riders)
    rides = c.bars_in(a + 0.5, b - 2.0)[::2]
    for t in rides:
        for key, zz in ((rd, 10), (sl, 11)):
            s.glide(key, [(t, W + 13, H - 18), (t + 1.8, -13, H - 8)], z=zz)    # down the slope
        s.snow(t + 0.4, t + 1.8, count=3, speed=14, z=12, fade=0.3)

    # the finale: the march on the thumps, then up the hill
    a, b = f0, c.duration - 0.1
    s.pic(sky(s, "gaf_glday2", (90, 140, 190), (196, 222, 244)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=1.0, z=1)
    ground(s, "gaf_glflat", a, b, slope=False, fade_out=1.0)
    thumps = times(s, "thump", a, b)
    hills = first(s, "hill", a, b, b - 3.0)
    x0 = 24
    step = (W - 8 - x0) / max(1, len(thumps))
    pts = [(a + 0.3, x0, gy - fh / 2 + 1)]
    foot = art(s, "foot", 1)
    for k, t in enumerate(thumps):
        x = x0 + step * (k + 1)
        pts.append((t - 0.12, pts[-1][1], gy - fh / 2 + 1))
        pts.append((t, x, gy - fh / 2 - 1))
        if k % 3 == 0:
            s.pic(foot, t, b, x - fw / 2, gy + 2, fade_out=0.8, z=4)
    pts.append((hills, pts[-1][1], gy - fh / 2 + 1))
    pts.append((hills + 1.6, W - 7, fh / 2 + 1))
    pts.append((b, W - 7, fh / 2 + 1))
    s.glide(fr, pts, z=10)
    for k, kid in enumerate(kids):
        s.show(kid, a + 0.3 * k, b, 4 + k * 6, gy - kh / 2 + 1, enter="left", exit="fade", exit_s=1.0,
               hits=thumps[k % 3::3] + c.beats_in(hills, b), amp=2, z=9)
    s.windows = [(m0, m1), (r0, r1), (f0, b)]
