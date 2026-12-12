"""Jackson 5 'Santa Claus Is Coming To Town' - lyric moments on the mega trees (--overlay, over the native layers from
replace_shaders.py). Objects at most ~half the tree wide (360 tree: the street sees ~16 of 32 strings); the one thing
that goes all the way round is Santa's sleigh - it CIRCLES the cone.

    python matrix_scenes.py stories/scenes/j5_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/j5_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  hook 0     the North Pole sign rises out of the snow, flakes falling
  every hook Santa's sleigh and reindeer fly round the tree three times, climbing, and land at the top on the run's
             last 'town' - a white star bursts there (the video's sleigh over the violet night)
  list       the list book drops in, a red tick on 'twice'; 'naughty' a crossed mark, 'nice' a heart
  sleeping   the moon and a little house with 'zzz' rising; its windows light on 'awake'; a star on 'good'
  toys       the toys drop in one by one on their words - horn, drum, doll, elephant, boat, car - and stack
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from j5_common import (BRIDGE, ICEP, SANTA, VERSE2, VERSE3, WHITE, WINTER, choruses, first, fit,  # noqa: E402
                       sky, snowfield, times)

PREFIX = "j5_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731  rows scale with the tree height
    wins = []
    FW = 16 if W >= 30 else 14                            # the tree's street-facing width
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731

    def win(a, b):
        wins.append((a, b))

    # hook 0: the North Pole sign rises out of the snow
    a, b = 6.6, first(s, "town", 11, 13, 12.2) + 0.4
    g = snowfield(s, "j5_tsnow", rows=4)
    s.pic(g, a, b, X, H - 2, fade_in=0.4, fade_out=0.4, z=14)
    np_ = big("northpole")
    nw, nh = s.size(np_)
    s.glide(np_, [(a, X, H + nh / 2), (a + 1.0, X, H - 3 - nh / 2)], z=16)
    s.pic(np_, a + 1.0, b, X, H - 3 - nh / 2, fade_out=0.4, z=16)
    s.snow(a, b, count=8, speed=8, z=13)
    win(a, b)

    # every hook run: the sleigh circles the tree three times, climbing, and lands on top on the last 'town'
    team = fit(s, "santasleigh", W * 0.9, fy=1.3)
    tw, th = s.size(team)
    for h in choruses(s):
        town = h["town"]
        if not town:
            continue
        t = town[-1]
        a = max(h["a"], t - 3.3)
        laps = 3
        lap = (t - 0.3 - a) / laps
        ys = [Y(0.82 - 0.27 * k) for k in range(laps + 1)]
        for k in range(laps):
            t0 = a + k * lap
            s.glide(team, [(t0, -tw / 2, ys[k]), (t0 + lap, W + tw / 2, ys[k + 1])], z=24)
        top = max(th / 2, Y(0.08))
        star = big("star", 0.7)
        s.show(star, t - 0.05, t + 1.3, X, top, enter="pop", exit="fade", z=26)
        s.ring(t, X, top, WHITE, r=W * 0.8, width=2, dur=0.7)
        s.ring(t + 0.25, X, top, ICEP, r=W * 0.6, width=1, dur=0.6)
        win(a, t + 1.3)

    # the list: the book drops in; a tick on 'twice', a crossed mark on 'naughty', a heart on 'nice'
    a0, b0 = VERSE2
    lst = first(s, "list", a0, b0, 33.2) - 0.3
    nice = first(s, "nice", a0, b0 + 1, 38.0)
    bk = big("book")
    bw, bh = s.size(bk)
    by = Y(0.42)
    s.show(bk, lst, nice + 1.2, X, by, enter="top", exit="fade", hits=c.beats_in(lst + 0.6, nice - 0.3)[::2], amp=1,
           z=18)
    for word, name, dy in (("twice", "tick", 0.7), ("naughty", "nogo", 0.7), ("nice", "heart", 0.6)):
        t = first(s, word, a0, b0 + 1, None) if times(s, word, a0, b0 + 1) else None
        if t is None:
            continue
        key = big(name, 0.6)
        s.show(key, t, min(t + 1.2, nice + 1.2), X, by + bh / 2 + Y(0.08), enter="pop", exit="fade", z=22)
    win(lst, nice + 1.2)

    # the bridge: the moon over a little house, 'zzz' rising; windows light on 'awake'; a star on 'good'
    a0, b0 = BRIDGE
    sleep = first(s, "sleeping", a0, b0, 52.6)
    awake = first(s, "awake", a0, b0, 55.6)
    good = times(s, "good", a0, b0)
    end = min(b0 - 0.2, (good[-1] if good else 62.0) + 1.4)
    mn = big("moon", 0.5)
    s.show(mn, sleep - 0.6, end, X + FW * 0.25, Y(0.12), enter="fade", exit="fade", z=16)
    hs = big("house", 0.9)
    hw, hh = s.size(hs)
    hy = H - 3 - hh / 2
    dark = fit(s, "house", FW * 0.9, fy=1.4, recolor={"Y": "n"})
    s.show(dark, sleep - 0.6, awake, X, hy, enter="bottom", exit="cut", z=17)
    s.pic(hs, awake, end, X, hy, fade_out=0.4, z=17)
    s.pic(snowfield(s, "j5_tsnow", rows=4), sleep - 0.6, end, X, H - 2, fade_in=0.4, fade_out=0.4, z=14)
    zz = big("zzz", 0.45)
    for k in range(3):
        t0 = sleep - 0.3 + k * 0.6
        s.glide(zz, [(t0, X + 2, hy - hh / 2), (t0 + 1.6, X + 5, hy - hh / 2 - Y(0.2))], z=19)
    for t in good[:2]:
        s.show(big("star", 0.5), t, min(t + 1.2, end), X - FW * 0.2, Y(0.2), enter="pop", exit="fade", z=20)
    win(sleep - 0.6, end)

    # the toys (user 2026-12-08: "they list a number of toys - can we place them on the tree?"): a bright winter sky,
    # each toy drops in BIG in the middle on its word and hops on the beats; when the next one comes it shrinks onto
    # a pile at the bottom, so the pile grows through the verse
    a0, b0 = VERSE3
    toys = [("horn", "horn"), ("drum", "drum"), ("doll", "doll"), ("elephant", "elephant"), ("boat", "boat"),
            ("car", "toycar")]
    hits = []
    for word, name in toys:
        tt = times(s, word, a0, b0)
        if tt:
            hits.append((tt[0], name))
    if hits:
        start = hits[0][0] - 0.6
        stop = min(b0, hits[-1][0] + 1.2)               # ("too" would also match "toot")
        s.pic(sky(s, "j5_ttoysky2", (8, 24, 100), (40, 90, 190)), start, stop, X, H / 2, fade_in=0.4,
              fade_out=0.4, z=12)
        s.snow(start, stop, count=6, speed=6, z=13)
        s.pic(snowfield(s, "j5_tsnow", rows=4), start, stop, X, H - 2, fade_in=0.4, fade_out=0.4, z=14)
        pile_x = [X - 5, X + 5, X, X - 6, X + 6, X]
        pile_y = [H - 5, H - 5, H - 5, H - 5 - Y(0.1), H - 5 - Y(0.1), H - 5 - Y(0.1)]
        for k, (t, name) in enumerate(hits):
            nxt = hits[k + 1][0] if k + 1 < len(hits) else stop - 0.6
            rc = {"elephant": {"M": "W"}, "toycar": {"B": "R"}}.get(name)     # grey / blue were lost on the sky
            key = fit(s, name, FW * 0.95, fy=1.4, recolor=rc)
            kw, kh = s.size(key)
            cy = Y(0.42)
            s.glide(key, [(t - 0.35, X, -kh), (t, X, cy)], z=20)
            beats = [t] + c.beats_in(t + 0.25, nxt - 0.2) + [nxt]
            for j, (p, q) in enumerate(zip(beats, beats[1:])):
                s.pic(key, p, q, X, cy - (1 if j % 2 else 0), z=20)
            small = fit(s, name, FW * 0.45, fy=1.4, recolor=rc)
            sw, sh = s.size(small)
            px, py = pile_x[k], pile_y[k] - sh / 2 + 2
            if k + 1 < len(hits):
                s.glide(small, [(nxt, X, cy), (nxt + 0.3, px, py)], z=16 + k)
                s.pic(small, nxt + 0.3, stop, px, py, fade_out=0.4, z=16 + k)
            else:
                s.pic(key, nxt, stop, X, cy, fade_out=0.4, z=20)
        win(start, stop)
    _ = (SANTA, WINTER)
    s.windows = wins
