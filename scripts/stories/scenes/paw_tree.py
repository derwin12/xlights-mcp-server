"""PAW Patrol Theme - rescue-team moments on the mega trees (--overlay, over the native layers). Original art only
(round job emblems, rescue vehicles, a lookout tower, paw prints, bones). Objects at most ~half the tree wide (the
street sees ~16 of 32 strings); words are not put on the tree.

    python matrix_scenes.py stories/scenes/paw_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/paw_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  hook 1      paw prints climb the tree, one per 'paw' / 'patrol' (left, right, left...); the team's paw roundel pops
              in at the top on 'double' with sky / mint rings
  verse       the lookout tower rises out of the bottom on 'problem', its beacon flashing on the beats; a sun on 'bay'
  roll call   each pup's name pops that job's emblem in the middle with a ring in its colour (fire, dig, police, eco,
              sea, air)
  hook 2      the rescue vehicles hop in one after another on each 'patrol' (police car, fire truck, digger,
              helicopter), siren-coloured rings on 'trouble'
  'double'    bones rain down the cone, the paw roundel pops again
  peak        a big paw print on 'big', a small one on 'small', rings rolling up the tree on 'roll'
  last hook   all six emblems stack up the tree on the beats from 'go', a white flash on the last 'patrol'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import (BLUE, CHORUS1, CHORUS2, CHORUS3, FINAL, MINT, PEAK, PUP_COLOURS, PUPS, PUP_BADGES,  # noqa: E402
                        RED, ROLL, SKY, VERSE1, WHITE, YELLOW, fit, times)

PREFIX = "paw_tree"
PAW_COLS = [RED, BLUE, YELLOW, (48, 198, 90), (252, 108, 216), (240, 102, 60)]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731  rows scale with the tree height
    FW = 16 if W >= 30 else 14                            # the tree's street-facing width
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731
    wins = []
    end = c.duration - 0.2

    def win(a, b):
        wins.append((a, b))

    def rings(t, y, cols):
        for k, col in enumerate(cols):
            s.ring(t + 0.15 * k, X, y, col, r=W * (0.8 - 0.15 * k), width=2, dur=0.6)

    def paw_key(col_i, k=0.45):
        return big("paw", k, recolor={"W": "RBYGPO"[col_i % 6]})

    # hook 1: paw prints climb, the roundel pops on 'double'
    a, b = CHORUS1
    steps = sorted(times(s, "paw", a, b) + times(s, "patrol", a, b))
    dbl = (times(s, "double", a, b) or [b - 1.0])[0]
    for j, t in enumerate(steps):
        k = paw_key(j)
        xx = X + (-4 if j % 2 == 0 else 4)
        yy = Y(0.82 - 0.17 * j)
        s.show(k, t - 0.05, dbl, xx, yy, enter="pop", enter_s=0.15, exit="fade", exit_s=0.3, z=18)
    badge = big("badge_paw", 0.75)
    s.show(badge, dbl - 0.1, b + 0.2, X, Y(0.3), enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=20)
    rings(dbl, Y(0.3), (SKY, MINT, WHITE))
    win(a, b + 0.2)

    # verse: the lookout rises on 'problem', beacon on the beats, sun on 'bay'
    a, b = VERSE1
    pr = (times(s, "problem", a, b) or [a + 1.0])[0] - 0.3
    bay = (times(s, "bay", a, b) or [b - 1.0])[0]
    tw = big("lookout", 0.8)
    _, th = s.size(tw)
    ty = Y(0.98) - th / 2
    s.glide(tw, [(pr, X, Y(0.98) + th / 2), (pr + 1.2, X, ty)], z=16)
    beats = [pr + 1.2] + c.beats_in(pr + 1.3, b - 0.1) + [b]
    beacon = s.drawn("paw_beacon", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=YELLOW + (255,)))
    for j, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(tw, p, q, X, ty, fade_out=0.3 if q == b else 0, z=16)
        if j % 2 == 0:
            s.pic(beacon, p, min(q, p + 0.25), X, ty - th / 2 - 1, z=17)
    sun = big("sun", 0.45)
    s.show(sun, bay - 0.1, b, X, Y(0.12), enter="fade", exit="fade", z=15)
    win(pr, b)

    # roll call: one emblem per name
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    for j, (t, name) in enumerate(calls):
        t1 = calls[j + 1][0] if j + 1 < len(calls) else ROLL[1] + 0.3
        em = big(PUPS[name], 0.7)
        s.show(em, t - 0.05, t1, X, Y(0.4), enter="pop", enter_s=0.12, exit=None, z=20)
        s.ring(t, X, Y(0.4), PUP_COLOURS[name], r=W * 0.8, width=2, dur=0.5)
    if calls:
        win(calls[0][0] - 0.05, ROLL[1] + 0.3)

    # hook 2: vehicles hop in on each 'patrol', rings on 'trouble'
    a, b = CHORUS2
    pats = times(s, "patrol", a, b) or [a + 1.0]
    veh = ["policecar", "firetruck", "dozer", "copter"]
    t0 = a
    for j, t in enumerate(pats + [b]):
        if j == len(pats):
            break
        t1 = pats[j + 1] if j + 1 < len(pats) else b
        v = big(veh[j % 4], 0.95)
        bts = [t] + c.beats_in(t + 0.15, t1 - 0.1) + [t1]
        for i, (p, q) in enumerate(zip(bts, bts[1:])):
            s.pic(v, p, q, X, Y(0.45) - (1 if i % 2 else 0), fade_in=0.1 if i == 0 else 0, z=20)
    for t in times(s, "trouble", a, b):
        rings(t, Y(0.45), (RED, BLUE, RED))
    win(pats[0], b)

    # 'double' in hook 3: bones rain, the roundel again
    a, b = CHORUS3
    dbl = (times(s, "double", a, b) or [b - 1.0])[0]
    bone = big("bone", 0.4)
    for j in range(10):
        tj = a + 0.2 + j * (dbl - a - 0.2) / 10
        xx = X + (-5, 3, -1, 5, -3, 1, 4, -4, 0, 2)[j]
        s.glide(bone, [(tj, xx, -3), (tj + 1.4, xx, Y(0.9))], z=16)
    s.show(badge, dbl - 0.1, b, X, Y(0.35), enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=20)
    rings(dbl, Y(0.35), (SKY, MINT, WHITE))
    win(a, b)

    # peak: big paw / small paw / rings rolling up on 'roll'
    a, b = PEAK
    bg = (times(s, "big", a, b) or [a + 0.8])[0]
    sm = (times(s, "small", a, b) or [bg + 1.0])[0]
    rl = (times(s, "roll", a, b) or [b - 0.8])[0]
    s.show(paw_key(0, 0.95), bg - 0.05, sm - 0.05, X, Y(0.45), enter="pop", enter_s=0.15, exit=None, z=20)
    s.show(paw_key(1, 0.35), sm - 0.05, rl - 0.1, X, Y(0.55), enter="pop", enter_s=0.15, exit="fade", z=20)
    for k, col in enumerate((RED, YELLOW, BLUE, WHITE)):
        s.ring(rl + 0.12 * k, X, Y(0.9 - 0.2 * k), col, r=W * 0.7, width=2, dur=0.6)
    win(a, b)

    # last hook: the six emblems stack up the tree from 'go', a white flash on the last 'patrol'
    a, b = FINAL
    go = (times(s, "go", a, b) or [a + 0.6])[0]
    last = (times(s, "patrol", a, b) or [end - 1.0])[-1]
    bts = ([go] + c.beats_in(go + 0.2, last))[:6]
    for j, t in enumerate(bts):
        em = big(PUP_BADGES[j], 0.45)
        s.show(em, t, end, X + (-3, 3)[j % 2], Y(0.88 - 0.14 * j), enter="pop", enter_s=0.12, exit="fade",
               exit_s=0.6, z=20)
    s.wash(last, last + 0.25, WHITE, z=30, fade_out=0.2)
    rings(last, Y(0.5), (RED, YELLOW, BLUE))
    win(go, end)
    s.windows = wins
