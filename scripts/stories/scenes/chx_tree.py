"""Jonas Brothers 'Coming Home This Christmas' - lyric moments on the mega trees (--overlay, over the native layers
from replace_shaders.py). Objects at most ~half the tree wide (a 360 tree shows ~16 of 32 strings to the street);
only the train (moving) and the city skyline (a background) go all the way round.

    python matrix_scenes.py stories/scenes/chx_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/chx_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro      a big snowflake turns slowly in falling snow
  verse      'lights': the city skyline at the ground line, its windows lighting up block by block
  pre        'shout': star bursts; 'ready ... light ... fire': a brick fireplace flickers up
  chorus 1   first title line: a house pops up, its windows light on 'home', a star on 'christmas';
             'plane': the plane circles the cone, climbing; 'alone': one candle; next title line: a present
             drops and hops on the beats
  chorus 2   'miss': a pink heart; 'wait': the station clock, its minute hand spinning; title lines: a wreath
             and a star, then a suitcase lands and hops
  sax break  Kenny G's brass sax rocks on the beats, a note rising out of its bell on every beat; the chant lines
             spin the station's peppermint swirl
  last       the blue train spirals up the cone (three laps) and bursts into gold on the last 'home', a star on
             'christmas'; on the last 'coming' it lifts off the top of the tree trailing gold sparks (the video's
             flying train); outro: a lit Christmas tree in the snow
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import (BRASS, CH1, CH2, CH3, OUTRO, PEPPER, PRE, SAX, SOLO, TRAIN, VERSE, WARM, WHITE,  # noqa: E402
                        clock, fit, hearth, lines, skyline, swirl, times, train)

PREFIX = "chx_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    wins = []
    FW = 16 if W >= 30 else 14
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731
    G = round(Y(0.66))
    end = c.duration - 0.2

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    def win(a, b):
        wins.append((a, b))

    def burst(t, y, cols=(WHITE, BRASS)):
        for k, col in enumerate(cols):
            s.ring(t + 0.2 * k, X, y, col, r=W * (0.8 - 0.2 * k), width=2, dur=0.7)

    def sparks(t0, t1, x, y, n=10, col=BRASS):
        dot = s.drawn(f"chx_spark{col[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=col + (255,)))
        for j in range(n):
            tj = t0 + (t1 - t0) * j / n
            s.glide(dot, [(tj, x + (j % 5 - 2) * 2, y), (tj + 0.7, x + (j % 5 - 2) * 4, y + 8 + j % 4)], z=22)

    # intro: a turning snowflake in the snow
    a, b = 0.4, 7.2
    fl = big("flake", 0.75)
    s.show(fl, a + 0.3, b, X, Y(0.35), enter="fade", exit="fade", hits=c.bars_in(a + 1, b - 0.5), amp=2, z=18)
    s.snow(a, b, count=10, speed=6, z=13)
    win(a, b)

    # verse: the city lights come on, block by block
    t0 = (times(s, "light", *VERSE) or [VERSE[0] + 9])[0] - 0.2
    t1 = VERSE[1] - 0.2
    bars = [t0] + c.bars_in(t0 + 0.5, t1 - 0.5) + [t1]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        sk = skyline(s, "t", W, round(Y(0.2)), lit=min(0.7, 0.15 + 0.15 * k))
        s.pic(sk, p, q, X, G - Y(0.1), fade_in=0.4 if k == 0 else 0, fade_out=0.4 if q == t1 else 0, z=15)
    s.snow(t0, t1, count=6, speed=5, z=13)
    win(t0, t1)

    # pre: star bursts on 'shout'; the fireplace lights on 'ready / light / fire'
    for t in times(s, "shout", *PRE):
        if free(t - 0.1, t + 1.0):
            st = big("star", 0.6)
            s.show(st, t - 0.05, t + 1.0, X, Y(0.3), enter="pop", exit="fade", z=24)
            burst(t, Y(0.3))
            win(t - 0.1, t + 1.0)
    rd = (times(s, "ready", *PRE) or [PRE[1] - 1.5])[0]
    fe = (times(s, "fire", PRE[0], CH1[0] + 1) or [rd + 1])[0]
    a, b = rd - 0.3, min(fe + 2.0, lines(s)[0][0] - 0.2 if lines(s) else fe + 2.0)
    if free(a, b):
        hw, hh = round(FW * 0.9), round(Y(0.16))
        t, k = a, 0
        while t < b - 0.05:
            q = min(b, t + 0.15)
            s.pic(hearth(s, hw, hh, k % 6 if t >= fe - 0.1 else 99), t, q, X, G - hh / 2,
                  fade_in=0.3 if k == 0 else 0, fade_out=0.3 if q >= b else 0, z=16)
            t, k = q, k + 1
        win(a, b)

    # choruses: a scene per title line, in turn
    scenes = ["house", "gift", "wreath", "suitcase", "swirl", "swirl", "house", "house"]
    for n, (a, b, th) in enumerate(lines(s)):
        if th >= CH3[0] or not free(a, b + 0.3):
            continue
        kind = scenes[n % len(scenes)]
        if SAX[0] <= th < SAX[1]:
            kind = "swirl"
        b = b + 0.3
        if kind == "house":
            hs = big("house", 0.9)
            hw, hh = s.size(hs)
            s.show(hs, a, b, X, G - hh / 2, enter="bottom", exit="fade", z=18)
            for t in times(s, "christmas", a, b + 1.0)[:1]:
                s.show(big("star", 0.45), t - 0.05, b, X, G - hh - 5, enter="pop", exit="fade", z=24)
            burst(th, G - hh / 2, (WARM, BRASS))
        elif kind == "gift":
            gk = big("gift", 0.8)
            gw, gh = s.size(gk)
            s.glide(gk, [(a, X, -gh), (a + 0.4, X, G - gh / 2)], z=18)
            s.hold(gk, a + 0.4, b, X, G - gh / 2, hits=c.beats_in(a + 0.5, b - 0.3), amp=2, fade_out=0.3, z=18)
        elif kind == "wreath":
            s.show(big("wreath", 0.8), a, b, X, Y(0.4), enter="pop", exit="fade", z=18)
            for t in times(s, "christmas", a, b + 1.0)[:1]:
                burst(t, Y(0.4), (PEPPER, WHITE))
        elif kind == "suitcase":
            sc = big("suitcase", 0.8)
            sw, sh = s.size(sc)
            s.glide(sc, [(a, X, -sh), (a + 0.4, X, G - sh / 2)], z=18)
            s.hold(sc, a + 0.4, b, X, G - sh / 2, hits=c.beats_in(a + 0.5, b - 0.3), amp=3, fade_out=0.3, z=18)
        else:                                            # the peppermint swirl, turning
            size = round(FW * 0.8)
            t, k = a, 0
            while t < b - 0.05:
                q = min(b, t + 0.1)
                s.pic(swirl(s, size, k * 0.5), t, q, X, Y(0.42), fade_in=0.2 if k == 0 else 0,
                      fade_out=0.3 if q >= b else 0, z=18)
                t, k = q, k + 1
        win(a, b)

    # one-word moments
    for t in times(s, "plane", *CH1)[:1]:
        a, b = t - 0.4, t + 2.6
        if free(a, b):
            pl = fit(s, "plane", FW * 0.8, fy=1.2)
            pw, ph = s.size(pl)
            s.glide(pl, [(a, -pw / 2, Y(0.6)), (a + 1.5, W + pw / 2, Y(0.4))], z=20)
            s.glide(pl, [(a + 1.5, -pw / 2, Y(0.4)), (b, W + pw / 2, Y(0.15))], z=20)
            win(a, b)
    for t in times(s, "alone", *CH1)[:1]:
        a, b = t - 0.2, t + 2.2
        if free(a, b):
            cd = big("candle", 0.45)
            cw, chh = s.size(cd)
            s.show(cd, a, b, X, G - chh / 2, enter="fade", exit="fade", z=18)
            s.twinkle(a, b, (WARM,), count=4, z=14)
            win(a, b)
    for t in times(s, "miss", *CH2)[:1]:
        a, b = t - 0.2, t + 1.7
        if free(a, b):
            s.show(big("heart", 0.6), a, b, X, Y(0.4), enter="pop", exit="fade", hits=[t + 0.5, t + 1.0], z=20)
            win(a, b)
    for t in times(s, "wait", *CH2)[:1]:
        a, b = t - 0.2, t + 2.0
        if free(a, b):
            size = round(FW * 0.75)
            tt, k = a, 0
            while tt < b - 0.05:
                q = min(b, tt + 0.1)
                s.pic(clock(s, "t", size, (k * 5) % 60, 11 + (k * 5) // 60), tt, q, X, Y(0.4),
                      fade_in=0.2 if k == 0 else 0, fade_out=0.3 if q >= b else 0, z=20)
                tt, k = q, k + 1
            win(a, b)

    # sax break: Kenny G's sax rocking on the beats, a note out of the bell on each beat
    a = max([SOLO[0]] + [q for p, q in wins if p < SOLO[0] + 1])
    b = min([SAX[1] - 0.2] + [x[0] - 0.1 for x in lines(s) if x[0] > a])
    if b - a > 2 and free(a, b):
        sx = big("sax", 0.7)
        sw, sh = s.size(sx)
        beats = [a] + c.beats_in(a + 0.2, b - 0.1) + [b]
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(sx, p, q, X + (1 if k % 2 else -1), Y(0.5), fade_in=0.4 if k == 0 else 0,
                  fade_out=0.4 if q == b else 0, z=18)
        for k, t in enumerate(c.beats_in(a + 0.4, b - 0.8)):
            nt = fit(s, ("note", "note2")[k % 2], FW * 0.35, fy=1.3)
            bx = X + sw / 2 - 3
            s.glide(nt, [(t, bx, Y(0.5) - sh / 3), (t + 1.6, bx + (3 if k % 2 else -4), Y(0.08))], z=20)
        win(a, b)

    # last chorus: the train spirals up the tree, bursts into gold on 'home', lifts off on 'coming'
    hm = [t for t in times(s, "home", *CH3)]
    t_home = hm[-1] if hm else CH3[1] - 4
    a = CH3[0] + 0.3
    if free(a, t_home + 1.0):
        tr = train(s, cars=1)
        tw, th = s.size(tr)
        laps = 3
        lap = (t_home - 0.2 - a) / laps
        ys = [Y(0.85 - 0.24 * j) for j in range(laps + 1)]
        for j in range(laps):
            t0 = a + j * lap
            s.glide(tr, [(t0, -tw / 2, ys[j]), (t0 + lap, W + tw / 2, ys[j + 1])], z=22)
        burst(t_home, Y(0.2), (BRASS, WHITE, BRASS))
        sparks(t_home, t_home + 0.9, X, Y(0.2), n=12)
        tend = t_home + 1.0
        for t in times(s, "christmas", t_home, CH3[1] + 1)[:1]:
            s.show(big("star", 0.6), t - 0.05, t + 1.6, X, Y(0.2), enter="pop", exit="fade", z=24)
            tend = t + 1.6
        win(a, tend)
    lc = times(s, "coming", t_home, end)
    if lc:
        a, b = lc[-1] - 0.3, min(end, lc[-1] + 2.4)
        if free(a, b):
            tr = fit(s, "nose", FW * 0.95, fy=1.2)
            tw, th = s.size(tr)
            s.glide(tr, [(a, X, Y(0.75)), (b, X, -th)], z=22)
            sparks(a + 0.2, b, X, Y(0.75), n=14)
            for k in range(6):
                tk = a + (b - a) * k / 6
                s.ring(tk, X, Y(0.75) - (Y(0.75) + th) * k / 6 + th / 2, BRASS, r=6, width=1, dur=0.5, z=20)
            win(a, b)
    a, b = max(OUTRO[0], wins[-1][1] if wins else OUTRO[0]), end
    if b - a > 1.5 and free(a, b):
        tr_ = big("tree", 0.9)
        tw, th = s.size(tr_)
        s.show(tr_, a, b, X, G - th / 2, enter="fade", exit="fade", z=18)
        s.snow(a, b, count=8, speed=5, z=13)
        s.twinkle(a, b, (WHITE, BRASS), count=6, z=19)
        win(a, b)
    s.windows = wins
