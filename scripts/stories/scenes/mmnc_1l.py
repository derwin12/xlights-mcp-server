"""Pentatonix 'Meet Me Next Christmas' - Matrix - 1L (48x32): Kirstin's drawn face (PTXKirstin) sings her lines;
these indoor Christmas scenes fill the gaps (--overlay, s.windows = the gaps).

    python matrix_scenes.py stories/scenes/mmnc_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

  chorus 1   the fireplace: three stockings hang one per bar, gifts appear under them on 'christmas'
  pre 2      decorating the tree: a bauble lights on each bar, the star goes on at the end
  chorus 2   the gingerbread house in the snow, its windows blinking on the beats
  groove     Santa's sleigh and the reindeer fly across the moon
  final      the toy train circles in front of the tree, a gift drops on each 'meet'
  short gaps a wreath / bells / the star pop in and fade
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import GOLDB, art, first, sky, snowfield, times  # noqa: E402

PREFIX = "mmnc_1l"
GAPS = [(2.5, 6.05), (30.0, 54.45), (68.5, 105.35), (110.3, 113.55), (118.4, 153.9), (156.8, 162.55),
        (164.55, 167.3)]
WALL = ((60, 14, 8), (30, 6, 4))
NIGHT = ((0, 0, 30), (12, 24, 90))


def fireplace(s, key):
    W, H = s.W, s.H

    def draw(d, im):
        d.rectangle([8, 10, W - 9, H - 1], fill=(120, 60, 40, 255))           # brick surround
        for y in range(11, H, 3):
            for x in range(9 + (y % 2) * 2, W - 9, 5):
                d.line([(x, y), (x + 3, y)], fill=(150, 80, 55, 255))
        d.rectangle([6, 8, W - 7, 10], fill=(90, 50, 30, 255))                # mantel
        d.rectangle([16, 18, W - 17, H - 1], fill=(20, 6, 4, 255))            # firebox
    return s.drawn(key, W, H, draw)


def flames(s, key, phase):
    def draw(d, im):
        for k, x in enumerate(range(2, 15, 3)):
            h = 4 + ((k + phase) % 3) * 2
            d.polygon([(x - 2, 9), (x + 2, 9), (x, 9 - h)], fill=(255, 120, 20, 255))
            d.line([(x, 9), (x, 9 - h + 2)], fill=(255, 220, 80, 255))
    return s.drawn(f"{key}{phase}", 17, 10, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    G = dict(enumerate(GAPS))

    # short gaps: one item pops in and fades
    for (a, b), item in zip((G[0], G[3], G[5], G[6]), ("wreath", "bells", "star", "star")):
        s.pic(sky(s, "mmnc_1lnight", *NIGHT), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
        s.twinkle(a, b, ((255, 210, 120), (120, 120, 200)), count=6, steps=40, z=2)
        s.show(art(s, item, 2), a + 0.1, b - 0.1, W / 2, H / 2, enter="pop", exit="fade",
               hits=c.beats_in(a + 0.5, b - 0.5)[::2], amp=1, z=10)

    # chorus 1: the fireplace, stockings one per bar, gifts on 'christmas'
    a, b = G[1]
    s.pic(sky(s, "mmnc_1lwall", *WALL), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    s.pic(fireplace(s, "mmnc_1lfire"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=2)
    s.flash([flames(s, "mmnc_1lfl", p) for p in range(3)], c.beats_in(a, b), W / 2, H - 5, z=3, end=b)
    bars = c.bars_in(a + 0.5, b - 4)
    for k, t in enumerate(bars[:3]):
        st = art(s, "stocking", 1, flip=bool(k % 2), recolor=({}, {"R": "G"}, {"R": "B"})[k])
        s.show(st, t, b - 0.3, 13 + k * 11, 15, enter="top", exit="fade", hits=c.bars_in(t + 1, b - 1), amp=1, z=6)
    for k, t in enumerate(times(s, "christmas", a, b)[:3]):
        g = art(s, ("gift", "gift2", "gift3")[k], 1)
        gw, gh = s.size(g)
        s.show(g, t, b - 0.3, (6, W - 6, W / 2)[k], H - gh / 2, enter="pop", exit="fade", z=8)

    # pre 2 (to the end of chorus 2's start): decorating the tree
    a, b = G[2][0], 83.0
    s.pic(sky(s, "mmnc_1lwall2", (10, 20, 30), (40, 30, 20)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.4, z=1)
    tree = art(s, "tree", 2)
    tw_, th = s.size(tree)
    s.pic(tree, a, b, W / 2, H - th / 2, fade_in=0.6, fade_out=0.4, z=5)
    spots = [(-6, 14), (5, 10), (-3, 4), (7, 18), (-9, 20), (2, 16), (-1, 9)]
    for k, t in enumerate(c.bars_in(a + 0.5, b - 1.5)[:len(spots)]):
        dx, dy = spots[k]
        col = ((226, 20, 30), (54, 206, 236), (255, 196, 60), (195, 84, 152))[k % 4]
        bb = s.drawn(f"mmnc_1ldot{k % 4}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1], fill=col + (255,)))
        s.show(bb, t, b - 0.2, W / 2 + dx, H - th + 6 + dy, enter="pop", exit="fade", z=7)
    star = art(s, "star", 1)
    s.show(star, b - 2.6, b - 0.2, W / 2, H - th + 2, enter="pop", exit="fade", z=8)

    # chorus 2 + breath: the gingerbread house in the snow
    a, b = 83.0, G[2][1]
    s.pic(sky(s, "mmnc_1lnight", *NIGHT), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    s.pic(snowfield(s, "mmnc_1lsnow", rows=5), a, b, W / 2, H - 2.5, fade_in=0.4, fade_out=0.6, z=2)
    gh_ = art(s, "gingerhouse", 2)
    _, hh = s.size(gh_)
    s.show(gh_, a + 0.2, b - 0.2, W / 2, H - 3 - hh / 2, enter="bottom", exit="fade", z=5)
    win = s.drawn("mmnc_1lwin", 4, 4, lambda d, im: d.rectangle([0, 0, 3, 3], fill=(255, 250, 200, 255)))
    for k, t in enumerate(c.beats_in(a + 1, b - 0.5)[::2]):
        x = W / 2 + (-6, 6)[k % 2]
        s.pic(win, t, t + 0.5, x, H - 3 - hh / 2 + 9, fade_out=0.3, z=6)
    s.snow(a, b, count=6, speed=6, z=7)

    # groove: the sleigh and reindeer fly across the moon
    a, b = G[4][0], 127.5
    s.pic(sky(s, "mmnc_1lnight", *NIGHT), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    moon = s.drawn("mmnc_1lmoon", 14, 14, lambda d, im: d.ellipse([0, 0, 13, 13], fill=(250, 240, 200, 255)))
    s.pic(moon, a, b, W / 2 + 8, 11, fade_in=0.8, fade_out=0.4, z=2)
    s.twinkle(a, b, ((255, 255, 255),), count=8, steps=40, z=2)
    for k, t in enumerate(c.bars_in(a + 0.3, b - 3)[::2]):
        flip = bool(k % 2)
        rn, sg = art(s, "reindeer", 1, flip=flip), art(s, "sleigh", 1, flip=flip)
        rw, _ = s.size(rn)
        sw, _ = s.size(sg)
        x0, x1 = (-rw - sw, W + rw + sw) if not flip else (W + rw + sw, -rw - sw)
        lead = rw / 2 + 1 if not flip else -rw / 2 - 1
        tail = -sw / 2 - 1 if not flip else sw / 2 + 1
        for key, dx, dy in ((rn, lead, 0), (sg, tail, 2)):
            s.glide(key, [(t, x0 + dx, 20 + dy), (t + 2.5, (x0 + x1) / 2 + dx, 10 + dy), (t + 5.0, x1 + dx, 16 + dy)],
                    z=8)

    # final chorus: the toy train circles in front of the tree, gifts drop on 'meet'
    a, b = 127.5, G[4][1]
    s.pic(sky(s, "mmnc_1lwall2", (10, 20, 30), (40, 30, 20)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    s.pic(tree, a, b, W / 2, H - th / 2, fade_in=0.4, fade_out=0.6, z=4)
    tr = art(s, "train", 1)
    trf = art(s, "train", 1, flip=True)
    tw2, trh = s.size(tr)
    for k, t in enumerate(c.bars_in(a + 0.5, b - 3)[::2]):
        key, x0, x1 = (tr, -tw2, W + tw2) if k % 2 == 0 else (trf, W + tw2, -tw2)
        s.glide(key, [(t, x0, H - trh / 2), (t + 4.5, x1, H - trh / 2)], z=9)
    for k, t in enumerate(times(s, "meet", a, b)[:4]):
        g = art(s, ("gift3", "gift", "gift2", "gift")[k], 1)
        gw, gh = s.size(g)
        x = (6, W - 6, 15, W - 15)[k]
        s.glide(g, [(t, x, -gh), (t + 0.4, x, H - gh / 2 - 1)], z=7)
        s.pic(g, t + 0.4, b - 0.3, x, H - gh / 2 - 1, fade_out=0.4, z=7)
    _ = (GOLDB, first)
    s.windows = GAPS
