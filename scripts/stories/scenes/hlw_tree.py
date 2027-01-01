"""'This Is Halloween' - spooky moments on the mega trees (--overlay, over the native layers), standing on a grave-grass
ground line two thirds down the cone. Objects at most ~half the tree wide (the street sees ~16 of 32 strings); only
bats / the witch fly all the way round.

    python matrix_scenes.py stories/scenes/hlw_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/hlw_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro       the yellow moon rises over the grave grass, bats circle the cone (the clip opens on the night sky)
  verse 1     a tombstone rises out of the grass; a ghost floats up out of it on 'scream'
  hook runs   odd runs: a dark pumpkin drops in on the first 'this', hops on the beats and LIGHTS UP (a carved
              jack-o'-lantern + orange / purple rings) on the run's last 'halloween'; even runs: ghosts climb the
              cone, a toxic-green ring on each 'scream'
  verse 2     a spider drops down its thread on 'spider' and swings on the beats
  pre         the moon comes back on 'moon' with Oogie Boogie's shadow in it (the clip's yellow-moon shot)
  verse 3     the witch flies round the tree on 'shadow'; a black cat sits on the grass and hops on 'fright'
  PUMPKIN KING  the scarecrow rises on 'jack' and bursts into flame on 'king' (blood-red / orange rings, flames)
  outro       Jack's spiral hill curl glows white on the la-la outro, candy corn falling; the last pumpkin fades
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import (BLOOD, GHOST, KING, MOONY, ORANGE, OUTRO, PRE1, PURPLE, TOXIC, VERSE1, VERSE2,  # noqa: E402
                        VERSE3, WHITE, choruses, fit, times)

PREFIX = "hlw_tree"


def grass(s, key, rows=3, w=None):
    W = w or s.W

    def draw(d, im):
        for x in range(W):
            top = 0 if x % 3 == 1 else 1
            d.line([(x, top), (x, rows - 1)], fill=((40, 130, 20) if x % 2 else TOXIC) + (255,))
    return s.drawn(f"{key}{W}x{rows}", W, rows, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731  rows scale with the tree height
    wins = []
    FW = 16 if W >= 30 else 14                            # the tree's street-facing width
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731
    G = round(Y(0.66))
    end = c.duration - 0.2

    def ground(a, b):
        s.pic(grass(s, "hlw_tgrass"), a, b, X, G + 1, fade_in=0.4, fade_out=0.4, z=14)

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    def win(a, b):
        wins.append((a, b))

    def rings(t, y, cols):
        for k, col in enumerate(cols):
            s.ring(t + 0.2 * k, X, y, col, r=W * (0.8 - 0.15 * k), width=2, dur=0.7)

    def bats(a, b, n=4, y0=0.15):
        bt = fit(s, "bat", 10)
        bw, _ = s.size(bt)
        for j in range(n):
            t0 = a + j * (b - a) / n
            y = Y(y0 + 0.08 * (j % 3))
            s.glide(bt, [(t0, -bw / 2, y), (t0 + 2.2, W + bw / 2, y - 2)], z=24)

    # intro: the moon rises, bats circle
    a, b = 0.4, VERSE1[0] - 0.2
    ground(a, b)
    mn = big("moon", 0.8)
    mw, mh = s.size(mn)
    s.glide(mn, [(a + 0.3, X, G), (a + 4.0, X, Y(0.25))], z=12)
    s.pic(mn, a + 4.0, b, X, Y(0.25), fade_out=0.5, z=12)
    bats(a + 3.0, b - 1.0, n=4)
    win(a, b)

    # verse 1: a tombstone rises, a ghost floats up out of it on 'scream'
    a0, b0 = VERSE1
    sc = (times(s, "scream", a0, b0) or [b0 - 3])[0]
    t0 = a0 + 0.3
    t1 = min(b0 - 0.2, sc + 2.0)
    if free(t0, t1):
        ground(t0, t1)
        tb = big("tomb", 0.6)
        tw_, th = s.size(tb)
        s.glide(tb, [(t0, X, G + th / 2), (t0 + 1.5, X, G - th / 2)], z=16)
        s.pic(tb, t0 + 1.5, t1, X, G - th / 2, fade_out=0.4, z=16)
        gh = big("ghost", 0.6)
        gw, ghh = s.size(gh)
        s.glide(gh, [(sc - 0.4, X, G - th / 2), (sc + 1.6, X, Y(0.15))], z=18)
        s.ring(sc, X, G - th, TOXIC, r=W * 0.7, width=2, dur=0.7)
        win(t0, t1)

    # hook runs
    for k, h in enumerate(choruses(s)):
        hal = h["town"]
        if not hal:
            continue
        if k == len(choruses(s)) - 1:                    # the Pumpkin King run has its own scene
            hal = [t for t in hal if t > KING[1]]
            if not hal:
                continue
        t = hal[-1]
        a = max(h["a"] if k < len(choruses(s)) - 1 else KING[1], t - 3.5)
        if not free(a, t + 1.4):
            continue
        if k % 2 == 0:
            dark, lit = big("pumpkinD", 0.75), big("pumpkin", 0.75)
            pw, ph = s.size(dark)
            cy = Y(0.42)
            s.glide(dark, [(a, X, -ph), (a + 0.4, X, cy)], z=20)
            beats = [a + 0.4] + c.beats_in(a + 0.6, t - 0.1) + [t]
            for j, (p, q) in enumerate(zip(beats, beats[1:])):
                s.pic(dark, p, q, X, cy - (1 if j % 2 else 0), z=20)
            s.pic(lit, t, t + 1.4, X, cy, fade_out=0.4, z=21)
            rings(t, cy, (ORANGE, PURPLE, MOONY))
        else:
            gh = big("ghost", 0.55)
            gw, ghh = s.size(gh)
            for j in range(3):
                t0 = a + j * (t - a) / 3
                xx = X + (-4, 4, 0)[j]
                s.glide(gh, [(t0, xx, H + ghh / 2), (t0 + 2.2, xx, -ghh / 2)], z=20 + j)
            for sc in h["scream"] or [t]:
                s.ring(sc, X, Y(0.35), TOXIC, r=W * 0.8, width=2, dur=0.7)
        win(a, t + 1.4)

    # verse 2: the spider drops down its thread and swings
    a0, b0 = VERSE2
    sp = (times(s, "spider", a0, b0) or times(s, "hair", a0, b0) or [a0 + 9])[0] - 0.3
    t1 = min(b0 - 0.3, sp + 5.0)
    if free(sp, t1):
        spd = big("spider", 0.6)
        sw, sh = s.size(spd)
        cy = Y(0.4)
        thread = s.drawn(f"hlw_thread{round(cy)}", 1, round(cy), lambda d, im: d.line([(0, 0), (0, im.height)],
                                                                                         fill=(170, 170, 190, 255)))
        s.glide(spd, [(sp, X, -sh), (sp + 0.6, X, cy)], z=20)
        s.pic(thread, sp + 0.6, t1, X, cy / 2 - sh / 2, fade_out=0.3, z=19)
        beats = [sp + 0.6] + c.beats_in(sp + 0.8, t1 - 0.2) + [t1]
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(spd, p, q, X + (1 if j % 2 else -1), cy, fade_out=0.3 if q == t1 else 0, z=20)
        win(sp, t1)

    # pre: the moon with Oogie's shadow on 'moon'
    a0, b0 = PRE1
    mo = (times(s, "moon", a0, b0) or [a0 + 5])[0] - 0.3
    t1 = min(b0 - 0.2, mo + 3.0)
    if free(mo, t1):
        s.show(big("oogie", 0.85), mo, t1, X, Y(0.3), enter="fade", exit="fade", z=18)
        s.twinkle(mo, t1, (MOONY, WHITE), count=5, steps=30, z=13)
        win(mo, t1)

    # verse 3: the witch round the tree on 'shadow', a cat that hops on 'fright'
    a0, b0 = VERSE3
    sh_ = (times(s, "shadow", a0, b0) or [a0 + 12])[0] - 0.4
    fr = (times(s, "fright", a0, b0) or [sh_ + 3])[0]
    t1 = min(b0 - 0.3, fr + 1.6)
    if free(sh_, t1):
        ground(sh_, t1)
        wt = fit(s, "witch", 12, fy=1.3)
        ww, wh = s.size(wt)
        s.glide(wt, [(sh_, W + ww / 2, Y(0.15)), (sh_ + 2.4, -ww / 2, Y(0.3))], z=24)
        ct = big("cat", 0.5)
        cw, chh = s.size(ct)
        s.show(ct, sh_ + 0.4, t1, X, G - chh / 2, enter="fade", exit="fade", hits=[fr], amp=4, z=18)
        s.ring(fr, X, G - chh, PURPLE, r=W * 0.6, width=2, dur=0.6)
        win(sh_, t1)

    # the Pumpkin King: the scarecrow rises on 'jack' and bursts into flame on 'king'
    a0, b0 = KING
    jk = (times(s, "jack", a0 - 1, b0) or [a0 + 0.5])[0] - 0.3
    kings = times(s, "king", a0 - 1, b0) or [jk + 2]
    t1 = min(b0 + 1.0, kings[-1] + 2.0)
    if free(jk, t1):
        ground(jk, t1)
        scr = big("scarecrow", 0.75)
        sw, shh = s.size(scr)
        sy = G - shh / 2
        s.glide(scr, [(jk, X, G + shh / 2), (jk + 0.8, X, sy)], z=18)
        s.pic(scr, jk + 0.8, kings[0], X, sy, z=18)
        fl = big("flame", 0.9)
        fw, fh = s.size(fl)
        beats = [kings[0]] + c.beats_in(kings[0] + 0.2, t1 - 0.2) + [t1]
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(fl, p, q, X + (1 if j % 2 else -1), sy - (j % 2), fade_out=0.4 if q == t1 else 0, z=20)
        for t in kings:
            rings(t, sy, (BLOOD, ORANGE, MOONY))
        win(jk, t1)

    # outro: the spiral hill curl glows, candy corn falls, a last pumpkin fades out
    a0, b0 = OUTRO
    if free(a0 + 0.3, end):
        sp = big("spiral", 0.9)
        s.show(sp, a0 + 0.3, b0 - 3.5, X, Y(0.35), enter="fade", exit="fade", z=18)
        s.twinkle(a0 + 0.3, b0 - 3.5, (GHOST, WHITE), count=6, steps=30, z=13)
        cc = big("candycorn", 0.3)
        for j in range(int((b0 - 4 - a0) / 0.9)):
            t0 = a0 + 0.5 + j * 0.9
            xx = X + (-5, 3, -1, 5, -3, 1)[j % 6]
            s.glide(cc, [(t0, xx, -3), (t0 + 2.0, xx, G)], z=16)
        s.show(big("pumpkin", 0.75), b0 - 3.3, end, X, Y(0.42), enter="fade", exit="fade", exit_s=1.5, z=20)
        ground(a0 + 0.3, end)
        win(a0 + 0.3, end)
    s.windows = wins
