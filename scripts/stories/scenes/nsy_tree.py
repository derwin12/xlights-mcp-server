"""*NSYNC 'Merry Christmas, Happy Holidays' - lyric moments on the mega trees (--overlay, over the native layers from
replace_shaders.py), standing on a ground line two thirds down the cone. Objects at most ~half the tree wide (a 360 tree shows ~16 of 32 strings to the street); only the
sleigh goes all the way round - it circles the cone.

    python matrix_scenes.py stories/scenes/nsy_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/nsy_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro       the North Pole sign (the video's first shot after the skit) rises out of the snow
  hook runs   odd runs: the sleigh circles the tree three times, climbing, and lands on the run's last 'holiday' with a
              star burst (the video's flying sleigh); even runs: a present drops in, hops on the beats and bursts into
              a gold star on 'holiday'
  verse 1     snow falls ('snow'), a pine stands in it ('tree'), a stocking drops in ('stocking'), Santa's hat lands
              on 'santa' and a star pops on 'arrive'
  pre 1 / 2   the presents pile up under a pine on 'gifts'; a heart on 'family'
  choruses    a big star shines on 'bless' and rays ring out on 'god'
  verse 2     bells swing on the beats ('bells'), fireworks on 'celebrate', a heart on 'love'
  bridge      the sleigh crosses the full moon (the video's moon shot), fireworks on 'celebrate'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nsy_common import (AMBER, BRIDGE, PRE1, PRE2, SCARLET, VERSE1, VERSE2, WHITE, XGREEN,  # noqa: E402
                        choruses, fit, snowfield, times)

PREFIX = "nsy_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731  rows scale with the tree height
    wins = []
    FW = 16 if W >= 30 else 14                            # the tree's street-facing width
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731
    G = round(Y(0.66))                                    # the scenes' ground line (user: the bottom of the cone was
    ground = lambda a, b: s.pic(snowfield(s, "nsy_tsnow", rows=4), a, b, X, G + 1, fade_in=0.4,  # noqa: E731
                                fade_out=0.4, z=14)        # too low to see - 2026-12-09); the shader shows below

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    def win(a, b):
        wins.append((a, b))

    def burst_star(t, y, end=None):
        st = big("star", 0.7)
        s.show(st, t - 0.05, end or t + 1.3, X, y, enter="pop", exit="fade", z=26)
        s.ring(t, X, y, WHITE, r=W * 0.8, width=2, dur=0.7)
        s.ring(t + 0.25, X, y, AMBER, r=W * 0.6, width=1, dur=0.6)

    # intro: the North Pole sign rises out of the snow
    a, b = 0.4, 9.6
    ground(a, b)
    np_ = big("northpole")
    nw, nh = s.size(np_)
    s.glide(np_, [(a + 0.5, X, G + nh / 2), (a + 2.5, X, G - nh / 2)], z=16)
    s.pic(np_, a + 2.5, b, X, G - nh / 2, fade_out=0.4, z=16)
    s.snow(a, b, count=8, speed=8, z=13)
    win(a, b)

    # choruses: a big star shines on 'bless', rays ring out on 'god'
    for t in times(s, "bless"):
        god = [g for g in times(s, "god") if t < g < t + 4]
        end = (god[0] if god else t + 2) + 1.4
        if not free(t - 0.2, end):
            continue
        st = big("star", 1.0)
        s.show(st, t - 0.1, end, X, Y(0.35), enter="fade", exit="fade", z=22)
        for g in god[:1]:
            for k, col in enumerate((WHITE, AMBER, WHITE)):
                s.ring(g + 0.2 * k, X, Y(0.35), col, r=W * 0.9, width=2, dur=0.8)
        win(t - 0.2, end)

    # hook runs: the sleigh (odd runs) or a present that bursts into a star (even runs) on the last 'holiday'
    team = fit(s, "santasleigh", W * 0.9, fy=1.3)
    tw, th = s.size(team)
    for k, h in enumerate(choruses(s)):
        hol = [t for t in times(s, "holiday", h["a"], h["z"])]
        if not hol:
            continue
        t = hol[-1]
        a = max(h["a"], t - 3.3)
        if not free(a, t + 1.3):
            continue
        if k % 2 == 0:
            laps = 3
            lap = (t - 0.3 - a) / laps
            ys = [Y(0.82 - 0.27 * j) for j in range(laps + 1)]
            for j in range(laps):
                t0 = a + j * lap
                s.glide(team, [(t0, -tw / 2, ys[j]), (t0 + lap, W + tw / 2, ys[j + 1])], z=24)
            burst_star(t, max(th / 2, Y(0.08)))
        else:
            gift = big("gift", 0.9)
            gw, gh = s.size(gift)
            cy = Y(0.5)
            s.glide(gift, [(a, X, -gh), (a + 0.4, X, cy)], z=20)
            beats = [a + 0.4] + c.beats_in(a + 0.6, t - 0.1) + [t]
            for j, (p, q) in enumerate(zip(beats, beats[1:])):
                s.pic(gift, p, q, X, cy - (1 if j % 2 else 0), z=20)
            burst_star(t, cy)
        win(a, t + 1.3)

    # verse 1: snow, a pine, the stocking, Santa's hat on 'santa', a star on 'arrive'
    a0, b0 = VERSE1
    snow = (times(s, "snow", a0, b0) or [a0 + 6])[0] - 0.3
    end = min(b0 - 0.3, (times(s, "arrive", a0, b0) or [b0 - 3])[0] + 1.6)
    if free(snow, end):
        ground(snow, end)
        s.snow(snow, end, count=8, speed=7, z=13)
        pine = big("pine", 0.9)
        pw, ph = s.size(pine)
        py = G - ph / 2
        for t in times(s, "tree", a0, b0)[:1]:
            s.show(pine, t - 0.1, end, X, py, enter="bottom", exit="fade", z=16)
        for t in times(s, "stocking", a0, b0)[:1]:
            sk = big("stocking", 0.55)
            s.show(sk, t - 0.1, end, X - FW * 0.3, Y(0.3), enter="top", exit="fade", z=18)
        for t in times(s, "santa", a0, b0)[:1]:
            hat = big("santahat", 0.5)
            hw, hh = s.size(hat)
            s.glide(hat, [(t - 0.1, X, -hh), (t + 0.4, X, py - ph / 2 - hh / 2 + 1)], z=19)
            s.pic(hat, t + 0.4, end, X, py - ph / 2 - hh / 2 + 1, fade_out=0.4, z=19)
        for t in times(s, "arrive", a0, b0)[:1]:
            burst_star(t, Y(0.12), end)
        win(snow, end)

    # pre-choruses: presents pile up under a pine on 'gifts', a heart on 'family'
    for a0, b0 in (PRE1, PRE2):
        g = times(s, "gift", a0, b0)
        if not g:
            continue
        t0 = g[0] - 1.0
        fam = (times(s, "family", a0, b0) or [g[0] + 3])[0]
        end = min(b0 - 0.2, fam + 1.4)
        if not free(t0, end):
            continue
        pine = big("pine", 0.8)
        pw, ph = s.size(pine)
        s.show(pine, t0, end, X, G - ph / 2 - 2, enter="fade", exit="fade", z=15)
        ground(t0, end)
        names = ["gift", "gift2", "gift3", "gift2"]
        xs = [X - 5, X + 5, X, X - 2]
        hits = [g[0]] + c.beats_in(g[0] + 0.3, fam - 0.3)[:3]
        for j, t in enumerate(hits):
            gk = big(names[j], 0.35)
            gw, gh = s.size(gk)
            s.glide(gk, [(t, xs[j], -gh), (t + 0.35, xs[j], G - 1 - gh / 2)], z=17 + j)
            s.pic(gk, t + 0.35, end, xs[j], G - 1 - gh / 2, fade_out=0.4, z=17 + j)
        s.show(big("heart", 0.45), fam, end, X, Y(0.2), enter="pop", exit="fade", z=22)
        win(t0, end)

    # verse 2: bells on the beats, fireworks on 'celebrate', a heart on 'love'
    a0, b0 = VERSE2
    bl = big("bells", 0.8)
    bt = (times(s, "bells", a0 - 0.5, b0) or [a0])[0]
    cel = (times(s, "celebrat", a0, b0) or [a0 + 9])[0]
    if free(bt, cel - 0.3):
        beats = [bt] + c.beats_in(bt + 0.2, cel - 0.4) + [cel - 0.3]
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(bl, p, q, X + (1 if j % 2 else -1), Y(0.3), fade_in=0.3 if j == 0 else 0,
                  fade_out=0.3 if q == beats[-1] else 0, z=18)
        win(bt, cel - 0.3)
    for t in times(s, "celebrat"):
        if free(t - 0.1, t + 2.0):
            for j, (col, yy) in enumerate(((SCARLET, 0.25), (XGREEN, 0.45), (AMBER, 0.2), (WHITE, 0.4))):
                s.ring(t + 0.4 * j, X + (-4, 4, 0, -2)[j], Y(yy), col, r=7, width=1, dur=0.6, z=21)
            win(t - 0.1, t + 2.0)
    for t in times(s, "love", a0, b0)[:1]:
        if free(t - 0.1, t + 1.6):
            s.show(big("heart", 0.6), t - 0.1, t + 1.6, X, Y(0.4), enter="pop", exit="fade", z=22)
            win(t - 0.1, t + 1.6)

    # bridge: the sleigh crosses the full moon
    a0, b0 = BRIDGE
    cel = (times(s, "celebrat", a0, b0) or [a0 + 4])[0]
    m0, m1 = cel + 2.2, min(b0 - 0.3, cel + 9.0)
    if free(m0, m1):
        mn = big("moon", 0.8)
        mw, mh = s.size(mn)
        s.show(mn, m0, m1, X, Y(0.3), enter="fade", exit="fade", z=16)
        s.twinkle(m0, m1, (WHITE, AMBER), count=6, steps=30, z=13)
        sm = fit(s, "santasleigh", FW * 0.9, fy=1.3)
        sw, sh = s.size(sm)
        for j in range(2):
            t0 = m0 + 0.8 + j * 3.0
            s.glide(sm, [(t0, -sw / 2, Y(0.42)), (t0 + 2.6, W + sw / 2, Y(0.2))], z=20)
        win(m0, m1)
    s.windows = wins
