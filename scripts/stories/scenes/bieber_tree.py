"""Justin Bieber 'Megamix' - moments on the mega trees, a scene set per song of the megamix (--overlay, over the
native layers from replace_shaders.py; the layers are cut only inside each scene). Objects at most ~half the tree
wide (a 360 tree shows ~16 of 32 strings to the street); only moving things (the plane, dolphins, the arrow) and
backgrounds go all the way round.

    python matrix_scenes.py stories/scenes/bieber_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/bieber_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro  a stopwatch sweeps on 'second'; a star grows on 'bigger' / 'better' / 'stronger' and bursts
  wdym   the clock ticks on the beats (alternate bars); a big question mark pops on every 'mean'
  waun   verse: the moon, marker-doodle stars drawn in one per beat, the phone glowing on 'now';
         hook: a map pin drops on each 'where'; dolphins leap round the cone over the waves in the drop
  aatw   the globe turning, the plane flying round the cone on each 'around'
  bab    the disco ball comes down and spins; a beach ball bounces on the beats; the sun in shades over the pool,
         balloons rising; a little Justin dancing a pose per beat (8 s); the boombox hopping on 'beauty' / 'beat'
  bf     the ring on 'boyfriend', shopping bags on 'money', the fireplace on 'fire', mistletoe over a heart
  hook   winged hearts on 'alive', the rocket launching on 'fly', the stopwatch on 'second', the growing star
  stl    hearts rising, the love letter on 'need', cupid's arrow round the cone and a heart on 'love', a heart
         beating to the end on 'somebody'
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CYAN, MINT, PINK, STAGE, WHITE, XRED, YELLOW, beachball, clock, disco,  # noqa: E402
                           eq_bars, fit, globe, rolling, times)

PREFIX = "jb_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 17 if W >= 30 else 15                            # the strings seen from the street (~half round the cone)
    FY = round(0.7 * H / W, 2)                            # rows sit closer than strings: draw pictures taller
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    G = round(Y(0.84))                                    # ground line
    end = c.duration - 0.25
    wins = []

    def tall(key):
        """A procedural picture stretched FY times taller for the tree."""
        im = s.images[key]
        w, h = im.size
        h2 = max(1, round(h * FY))
        return s.drawn(f"{key}_t{round(FY * 100)}", w, h2,
                       lambda d, canvas: canvas.paste(im.resize((w, h2), Image.NEAREST), (0, 0)))

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    def scene(a, b, fn):
        b = min(b, end)
        if b - a < 0.6 or not free(a, b):
            return False
        fn(a, b)
        wins.append((a, b))
        return True

    def burst(t, y, cols=(WHITE, YELLOW)):
        for k, col in enumerate(cols):
            s.ring(t + 0.2 * k, X, y, col, r=W * (0.8 - 0.2 * k), width=2, dur=0.7)

    def watch(p, q):
        d = 13 if W >= 30 else 11
        n = max(1, round((q - p - 0.3) / 0.12))
        for k in range(n):
            t0 = p + 0.15 + k * (q - p - 0.3) / n
            key = tall(clock(s, d, k / n, 0.0, watch=True))
            s.pic(key, t0, t0 + (q - p - 0.3) / n, X, Y(0.42), fade_in=0.15 if k == 0 else 0,
                  fade_out=0.25 if k == n - 1 else 0, z=20)

    def grow(p, q, ts):
        """The star growing on three words (bigger / better / stronger), bursting on the last."""
        ks = (0.45, 0.7, 1.0)
        for j, t in enumerate(ts[:3]):
            t1 = ts[j + 1] if j + 1 < len(ts[:3]) else q
            st = big("star", ks[j])
            s.pic(st, t - 0.05, t1, X, Y(0.42), fade_out=0.3 if j == 2 else 0, z=20)
        burst(ts[min(2, len(ts) - 1)], Y(0.42))

    def bigger_runs():
        out = []
        for t in times(s, "bigger"):
            bb = [x for x in times(s, "better") if t < x < t + 3]
            ss = [x for x in times(s, "strong") if t < x < t + 4]
            ts = [t] + bb[:1] + ss[:1]
            out.append((t, (ss[0] if ss else t + 2) + 1.4, ts))
        return out

    # ---------------- intro / the hook's 'every second' and 'bigger better stronger'
    for t in times(s, "second"):
        scene(t - 0.1, t + 2.2, watch)
    for a, b, ts in bigger_runs():
        scene(a - 0.1, b, lambda p, q, ts=ts: grow(p, q, ts))
    # the rest of the intro: an equalizer at the foot of the tree, bars on the beats
    ia, ib = 9.8, BC.PARTS[1][1][0] - 0.1

    def eq_foot(p, q):
        beats = c.beats_in(p, q) or [p]
        for j, t in enumerate(beats):
            t1 = beats[j + 1] if j + 1 < len(beats) else q
            lv = [0.3 + 0.7 * abs(((i * 7 + j * 3) % 10) / 9 - 0.5) * 2 for i in range(8)]
            s.pic(eq_bars(s, W, H - G + round(Y(0.12)), lv, (CYAN, PINK, WHITE), key="teq"), t, t1,
                  X, H - (H - G + round(Y(0.12))) / 2, z=14)
    scene(ia, ib, eq_foot)

    # ---------------- wdym: '?' on every 'mean', the ticking clock on alternate bars
    for t in times(s, "mean"):
        scene(t - 0.1, t + 1.9, lambda p, q: (s.show(big("qmark", 0.7, recolor={"W": "B"}), p, q, X, Y(0.42),
                                                     enter="pop", exit="fade", hits=c.beats_in(p + 0.4, q - 0.3),
                                                     amp=2, z=20), burst(p + 0.1, Y(0.42), (CYAN, WHITE))))
    a, b = dict(BC.PARTS)["ch1"]
    bars = c.bars_in(a + 0.1, b)
    for j, (p, q) in enumerate(zip(bars, bars[1:])):
        if j % 2:
            continue

        def tick(p, q):
            d = 15 if W >= 30 else 13
            beats = c.beats_in(p, q) or [p]
            for k, t in enumerate(beats):
                t1 = beats[k + 1] if k + 1 < len(beats) else q
                key = tall(clock(s, d, (j * 4 + k) / 12, (j * 4 + k) / 144 + 0.2))
                s.pic(key, t, t1, X, Y(0.42), fade_in=0.15 if k == 0 else 0, fade_out=0.2 if t1 >= q else 0, z=20)
        scene(p + 0.02, q - 0.02, tick)

    # ---------------- waun
    a, b = dict(BC.PARTS)["v1"]

    def doodles(p, q):
        s.show(big("moon", 0.45), p, q, X + 3, Y(0.14), enter="fade", exit="fade", z=18)
        beats = c.beats_in(p + 0.3, q - 0.8)
        for j, t in enumerate(beats[:10]):
            name = "dstar" if j % 3 else "dheart"
            x = X + ((j * 5) % 13 - 6)
            y = Y(0.3 + (j * 0.13) % 0.5)
            s.show(big(name, 0.45, recolor={"W": "M" if j % 2 else "W"}), t, q, x, y, enter="pop", exit="fade",
                   z=17 + j % 3)
    scene(a + 2.1, a + 12.5, doodles)
    for t in times(s, "now", a, b):
        scene(t - 0.1, t + 2.4, lambda p, q: (s.show(big("phone", 0.55), p, q, X, Y(0.45), enter="bottom",
                                                     exit="fade", hits=c.beats_in(p + 0.4, q - 0.2), amp=1, z=20),
                                              s.ring(p + 0.4, X, Y(0.36), CYAN, r=W * 0.6, width=1, dur=0.6),
                                              s.ring(p + 1.0, X, Y(0.36), CYAN, r=W * 0.6, width=1, dur=0.6)))
    a, b = dict(BC.PARTS)["ch2"]
    for t in times(s, "where", a, b):
        def drop(p, q):
            pn = big("pin", 0.55)
            pw, ph = s.size(pn)
            s.pic(pn, p, p + 0.45, X, -ph / 2, to=(X, Y(0.45)), z=20)
            s.hold(pn, p + 0.45, q, X, Y(0.45), fade_out=0.3, z=20)
            s.ring(p + 0.45, X, Y(0.45) + ph / 2, PINK, r=W * 0.7, width=2, dur=0.7)
        scene(t - 0.1, t + 1.9, drop)

    def dolphins(p, q):
        dl = big("dolphin", 0.7)
        dw, dh = s.size(dl)
        rolling(s, p, q, X, G + (H - G) / 2, W, H - G, key="tdw", z=14)
        for j, t in enumerate(c.bars_in(p + 0.1, q - 1.6)):
            x0 = -dw / 2 + (j % 2) * W / 2
            s.glide(dl, [(t, x0, G), (t + 0.7, x0 + W / 2, Y(0.45)), (t + 1.4, x0 + W, G + dh)], z=20)
    da = max(77.0, a)
    scene(da, b - 0.2, dolphins)

    # ---------------- aatw: the globe turning, the plane round the cone on 'around'
    a, b = dict(BC.PARTS)["br1"]

    def world(p, q):
        d = 15 if W >= 30 else 13
        t, k = p, 0
        while t < q - 0.05:
            t1 = min(q, t + 0.2)
            s.pic(tall(globe(s, d, (k % 24) / 24)), t, t1, X, Y(0.45), fade_in=0.3 if k == 0 else 0,
                  fade_out=0.3 if t1 >= q else 0, z=18)
            t, k = t1, k + 1
        pl = big("plane", 0.8)
        pw, ph = s.size(pl)
        for j, t in enumerate(times(s, "around", p, q)):
            y = Y(0.25 + 0.15 * (j % 3))
            s.pic(pl, t - 0.1, t + 2.2, -pw / 2, y, to=(W + pw / 2, y), z=22)
        s.twinkle(p, q, (WHITE, CYAN), count=6, z=12)
    scene(a + 0.1, b - 0.1, world)

    # ---------------- bab
    a, b = dict(BC.PARTS)["ch3"]

    def ball(p, q):
        d = 13 if W >= 30 else 11
        hang = Y(0.36)
        s.pic(tall(disco(s, d, 0)), p, p + 1.0, X, -d, to=(X, hang), z=20)
        line = s.drawn(f"jb_tline{H}", 1, round(hang), lambda dd, im: dd.line([(0, 0), (0, im.height)],
                                                                            fill=(150, 150, 170, 255)))
        s.pic(line, p + 1.0, q, X, hang / 2 - d * FY / 2, fade_out=0.3, z=19)
        beats = c.beats_in(p + 1.0, q)
        for k, t in enumerate(beats):
            t1 = beats[k + 1] if k + 1 < len(beats) else q
            s.pic(tall(disco(s, d, (k % 16) / 16)), t, t1, X, hang, fade_out=0.3 if t1 >= q else 0, z=20)
        for t in times(s, "baby", p, q)[::2]:
            s.ring(t, X, hang, PINK, r=W * 0.7, width=1, dur=0.5)
        s.twinkle(p + 1.0, q, (WHITE, PINK, CYAN), count=12, z=12)
    scene(a + 0.1, a + 16.0, ball)

    def bounce(p, q):
        d = 9 if W >= 30 else 8
        beats = c.beats_in(p, q)
        for k, t in enumerate(beats[:-1]):
            t1 = beats[k + 1]
            x0 = X + (3 if k % 2 else -3)
            bb = tall(beachball(s, d, (k % 8) / 8))
            s.glide(bb, [(t, x0, G - d * FY / 2), ((t + t1) / 2, (x0 + X) / 2, Y(0.3)), (t1, X - (x0 - X),
                                                                                        G - d * FY / 2)], z=20)
        rolling(s, p, q, X, G + (H - G) / 2, W, H - G, key="tdw", z=14)
    scene(a + 18.0, b - 0.3, bounce)
    a, b = dict(BC.PARTS)["ch3b"]

    def pool(p, q):
        sun = big("sun", 0.8)
        sw, sh = s.size(sun)
        s.show(sun, p, q, X, Y(0.2), enter="top", exit="fade", z=18)
        s.show(big("shades", 0.6), p + 0.6, q, X, Y(0.2) + sh * 0.08, enter="pop", exit="fade", z=19)
        rolling(s, p, q, X, G + (H - G) / 2, W, H - G, key="tdw", z=14)
        for j, t in enumerate(c.beats_in(p + 1.0, q - 2.5)[::2]):
            x = X + ((j * 7) % 13 - 6)
            col = "PCOBM"[j % 5]
            s.glide(big("balloon", 0.4, recolor={"P": col}), [(t, x, G), (t + 2.5, x + (2 if j % 2 else -2), -8)],
                    z=20)
    scene(a + 0.1, a + 8.5, pool)

    def dancer(p, q):
        """The little Justin dancing (user 2026-12-11): a pose per beat from BC.ROUTINE, bobbing on the off-beats."""
        beats = c.beats_in(p, q)
        for k, t in enumerate(beats):
            t1 = beats[k + 1] if k + 1 < len(beats) else q
            name, flip = BC.ROUTINE[k % len(BC.ROUTINE)]
            key = fit(s, name, FW * 0.75, fmax=1.6, fy=FY, flip=flip)
            h = s.size(key)[1]
            bob = 1 if k % 2 else 0
            s.pic(key, t, t1, X, G - h / 2 + bob, fade_out=0.4 if t1 >= q else 0, z=21)
        s.ring(p, X, G - 6, PINK, r=W * 0.6, width=1, dur=0.6)
        s.twinkle(p, q, (PINK, CYAN, WHITE), count=10, z=12)
    for st in c.beats_in(a + 8.6, b - 8.5):
        if free(st - 0.1, st + 8.2):
            scene(st - 0.1, st + 8.2, dancer)
            break
    bt =[t for t in times(s, "beaut", a, b)] + [t for t in times(s, "beat", a, b)]
    if bt:
        t = min(bt)
        scene(t - 0.2, t + 4.6, lambda p, q: (s.show(big("boombox", 0.8), p, q, X, Y(0.45), enter="pop",
                                                     exit="fade", hits=c.beats_in(p + 0.4, q - 0.3), amp=2, z=20),
                                              s.twinkle(p, q, (PINK, CYAN), count=8, z=12)))

    # ---------------- bf
    a, b = dict(BC.PARTS)["v2"]
    for t in times(s, "boyfriend", a, b):
        scene(t - 0.1, t + 2.6, lambda p, q: (s.show(big("ring", 0.55), p, q, X, Y(0.42), enter="pop", exit="fade",
                                                     z=20),
                                              s.twinkle(p + 0.3, q, (WHITE, CYAN), count=6, z=12),
                                              burst(p + 0.3, Y(0.36), (WHITE, CYAN))))
    for t in times(s, "money", a, b):
        def bags(p, q):
            for j, dx in enumerate((-4, 4)):
                s.show(big("bag", 0.5, recolor={"P": "PO"[j]}), p + 0.2 * j, q, X + dx, Y(0.48), enter="bottom",
                       exit="fade", hits=c.beats_in(p + 0.5, q - 0.2)[j::2], amp=2, z=20)
        scene(t - 0.1, t + 2.6, bags)
    for t in times(s, "fire", a, b):
        def hearth(p, q):
            keys = [big("fire1", 0.95), big("fire2", 0.95)]
            fw, fh = s.size(keys[0])
            ts = [p + 0.25 * k for k in range(int((q - p) / 0.25))]
            s.flash(keys, ts, X, G - fh / 2 + 2, z=20, end=q)
        scene(t - 0.1, t + 2.8, hearth)
    ma = max([q for p, q in wins if a <= p < b and p < 190.0] + [a]) + 0.1
    scene(ma, min(b, ma + 3.5), lambda p, q: (s.show(big("mistletoe", 0.7), p, q, X, Y(0.14), enter="top",
                                                    exit="fade", z=20),
                                              s.show(big("heart", 0.55, recolor={"P": "R"}), p + 0.5, q, X, Y(0.45),
                                                     enter="pop", exit="fade", hits=c.beats_in(p + 0.9, q - 0.2),
                                                     amp=2, z=20)))

    # ---------------- the hook: winged hearts on 'alive', the rocket on 'fly'
    a, b = dict(BC.PARTS)["ch4"]
    al = times(s, "alive", a, b)
    for t in [x for j, x in enumerate(al) if j == 0 or x - al[j - 1] > 4]:
        def wings(p, q):
            wh = big("wingheart", 0.95)
            s.pic(wh, p, q, X, Y(0.55), to=(X, Y(0.25)), fade_in=0.2, fade_out=0.4, z=20)
            s.twinkle(p, q, (WHITE, PINK), count=8, z=12)
        scene(t - 0.2, t + 3.2, wings)
    fl = times(s, "fly", a, b)
    if fl:
        def launch(p, q):
            rk = big("rocket", 0.55)
            rw, rh = s.size(rk)
            s.pic(rk, p, p + 0.6, X, G - rh / 2, fade_in=0.2, z=20)
            s.pic(rk, p + 0.6, q, X, G - rh / 2, to=(X, -rh), z=20)
            dot = s.drawn("jb_tspark", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=YELLOW + (255,)))
            for i in range(16):
                ti = p + 0.6 + (q - p - 0.6) * i / 16
                y = G - rh / 2 + (-rh - G + rh / 2) * i / 16 + rh / 2
                s.glide(dot, [(ti, X + (i % 3 - 1), y), (ti + 0.8, X + (i % 5 - 2) * 2, y + 8)], z=19)
            s.twinkle(p + 1.0, q, (WHITE, YELLOW), count=10, z=12)
        scene(fl[0] - 0.3, fl[-1] + 1.4, launch)

    # ---------------- stl
    a, b = dict(BC.PARTS)["ch5"]

    def rise(p, q):
        for j, t in enumerate(c.beats_in(p, q - 1.6)):
            x = X + ((j * 5) % 11 - 5)
            s.glide(big("heart", 0.35, recolor={"P": "PR"[j % 2]}), [(t, x, G), (t + 1.8, x, -6)], z=20)
    scene(max([a + 0.2] + [q for p, q in wins if p < a < q]) + 0.1, a + 5.6, rise)
    # letter + cupid's heart enlarged (user 2026-12-11 at 4:10: "can that be 50% bigger"; the heart stops at the
    # tree's street-side width, ~1x FW, or it wraps round the cone)
    for t in times(s, "need", a, b)[:1]:
        scene(t - 0.1, t + 1.9, lambda p, q: s.show(big("letter", 0.9), p, q, X, Y(0.42), enter="bottom",
                                                    exit="fade", z=20))
    for t in times(s, "love", a, b)[:1]:
        def cupid(p, q):
            ar = big("arrow", 0.9)
            aw, ah = s.size(ar)
            s.pic(ar, p, p + 0.9, -aw / 2, Y(0.42), to=(X, Y(0.42)), z=22)
            s.show(big("heart", 1.0, recolor={"P": "R"}), p + 0.8, q, X, Y(0.42), enter="pop", exit="fade",
                   hits=c.beats_in(p + 1.2, q - 0.3), amp=2, z=20)
            burst(p + 0.85, Y(0.42), (PINK, WHITE))
        scene(t - 0.3, t + 3.0, cupid)
    for t in times(s, "somebody", a, end):
        scene(t - 0.1, end, lambda p, q: (s.show(big("heart", 0.9), p, q, X, Y(0.42), enter="pop", exit="fade",
                                                 exit_s=1.2, hits=c.beats_in(p + 0.4, q - 1.2), amp=2, z=20),
                                          s.twinkle(p, q, (WHITE, PINK, XRED), count=10, z=12)))
    s.windows = wins
    _ = (BLOND, MINT, STAGE)
