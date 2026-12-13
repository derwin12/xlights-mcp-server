"""Sia 'Round and Round' - moments on the mega trees (--overlay, over the native layers from replace_shaders.py; the
layers are cut only inside each scene). Words as stacked letters, objects at most ~half the tree wide.

    python matrix_scenes.py stories/scenes/sia_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/sia_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro      a peppermint spinning up
  'wheel'    a Ferris wheel turning
  triples    each 'round round round': a peppermint spinning in the verses, R-O-U-N-D stacked with three rings in the
             choruses
  'hearts'   a heart beating
  'lights'   three baubles twirling down the tree
  'snow'     a snowman with snow falling
  'strong'   a bow tied
  'found'    presents stacking up, one per 'found'
  tag        a heart on the last line, then a gold star on top
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, PINK, RED, WHITE, fit, part, times  # noqa: E402

PREFIX = "sia_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    end = c.duration - 0.25
    wins = []
    on_top = []     # scenes that play over the running shader (not cut out of it)

    def scene(a, b, fn, over=False):
        b = min(b, end)
        if b - a < 0.3 or not all(b <= p or a >= q for p, q in wins):
            return
        wins.append((a, b))
        if over:
            on_top.append((a, b))
        fn(a, b)

    def stack(word, t0, t1, col, shade):
        step = 8 if H >= 60 else 7
        y0 = Y(0.5) - step * (len(word) - 1) / 2
        for i, ch in enumerate(word):
            s.letters(ch, t0 + i * 0.08, t1, X, y0 + i * step, color=col, shade=shade, font=6, enter="drop",
                      exit="fade", z=30)

    def mint(p, q, cols=(RED, WHITE)):
        d = FW
        C.spinner(s, lambda k: C.peppermint(s, d, k * 30, cols, fy=FY), p, q, X, Y(0.5), step=0.07, steps=12,
                  fade_out=0.25, z=20)
        # no backdrop wash (user 2026-12-13, v5 at 1:27: the peppermint looked stuck on top of something else) -
        # the peppermint scenes spin over the shader instead

    # intro
    scene(0.3, 3.4, lambda p, q: (mint(p, q), s.twinkle(p, q, (WHITE, PINK), count=8, z=10)), over=True)

    # 'wheel': a Ferris wheel turning
    for t in times(s, "wheel"):
        scene(t - 0.15, t + 1.9, lambda p, q: (
            C.spinner(s, lambda k: C.wheel(s, FW, k * 15, fy=FY), p, q, X, Y(0.48), step=0.08, steps=24,
                      fade_out=0.25, z=20),
            s.wash(p, q, (8, 6, 30), z=1, fade_in=0.1, fade_out=0.2)))

    # the 'round round round' triples
    ch_spans = [C.part("ch1"), C.part("ch2"), C.part("tag")]
    for j, t in enumerate(C.triples(s)):
        if any(a <= t < b for a, b in ch_spans):
            def rnd(p, q, t=t):
                stack("ROUND", p, q, WHITE, PINK)
                for k in range(3):
                    s.ring(t + 0.45 * k, X, Y(0.5), (PINK, WHITE, RED)[k], r=W * 0.8, width=2, dur=0.5, z=24)
                s.wash(p, q, (40, 4, 20), z=1, fade_in=0.1, fade_out=0.2)
            scene(t - 0.2, t + 1.8, rnd)
        else:
            # no green: they spin over the mint / green verse shaders (v6)
            cols = [(RED, WHITE), (PINK, WHITE), (RED, GOLD), (RED, PINK, WHITE)][j % 4]
            scene(t - 0.15, t + 1.6, lambda p, q, cols=cols: mint(p, q, cols), over=True)

    # ~17 s (user 2026-12-13): a colourful Christmas tree over the shader, its ornaments twinkling
    def xtree(p, q):
        tw, th = (16 if W >= 30 else 14), round(H * 0.78)
        key, spots, (sx, sy) = C.xmas_tree(s, tw, th)
        x0, y0 = X - tw / 2, H * 0.92 - th
        s.show(key, p, q, X, y0 + th / 2, enter="bottom", enter_s=0.5, exit="fade", exit_s=0.4, z=20)
        cols = (RED, GOLD, PINK, WHITE, (48, 112, 255), MINT)
        o = 2 if H >= 60 else 1
        bt = c.beats_in(p + 0.5, q - 0.3)
        for i, (ox, oy) in enumerate(spots):
            t, k = p + 0.5 + 0.05 * i, i
            while t < q - 0.3:                         # each ornament blinks through the colours, off between
                col = cols[k % len(cols)]
                dot = s.drawn(f"sia_orn{o}_{col[0]}{col[1]}{col[2]}", o, o,
                              lambda d, im, col=col: d.rectangle([0, 0, o - 1, o - 1], fill=col + (255,)))
                on = 0.3 + 0.1 * (i % 3)
                s.pic(dot, t, min(q - 0.3, t + on), x0 + ox + 0.5, y0 + oy + 0.5, z=22)
                t += on + 0.12
                k += 1
        star = big("star", 0.45)
        for j, b0 in enumerate([p + 0.5] + bt):
            b1 = bt[j] if j < len(bt) else q - 0.1
            s.pic(star, b0, b0 + 0.15, X, y0 + 2, scale=(100, 140), z=23)
            s.pic(star, b0 + 0.15, max(b0 + 0.16, b1), X, y0 + 2, z=23)
        s.twinkle(p, q, (GOLD, WHITE), count=6, z=19, fade=0.3)
    scene(16.0, 19.6, xtree)

    # hearts
    for t in times(s, "heart"):
        scene(t - 0.1, t + 1.5, lambda p, q: (
            s.show(big("heart", 0.8), p, q, X, Y(0.45), enter="pop", exit="fade", hits=c.beats_in(p + 0.3, q - 0.3),
                   amp=3, z=20),
            s.twinkle(p, q, (PINK, WHITE), count=8, z=10)))

    # lights: three baubles twirling down the tree
    for t in times(s, "light"):
        def bau(p, q):
            d = 9 if W >= 30 else 8
            for k, (col, st) in enumerate(((RED, WHITE), (GREEN, GOLD), (PINK, WHITE))):
                x = X + (-5, 5, 0)[k]
                y0, y1 = -6, Y(0.3 + 0.22 * k)
                a0 = p + 0.25 * k
                s.glide(C.bauble(s, d, 0, col, st), [(a0, x, y0), (a0 + 0.5, x, y1)], z=20)
                C.spinner(s, lambda j, col=col, st=st: C.bauble(s, d, j * 30, col, st), a0 + 0.5, q, x, y1,
                          step=0.1, steps=12, fade_out=0.3, z=20)
            s.twinkle(p, q, (GOLD, WHITE, RED, GREEN), count=12, z=10)
        scene(t - 0.2, t + 2.8, bau)

    # snow
    for t in times(s, "snow"):
        scene(t - 0.2, t + 2.8, lambda p, q: (
            s.show(big("snowman", 0.75), p, q, X, Y(0.6), enter="bottom", exit="fade", hits=c.beats_in(p + 0.5, q),
                   amp=2, z=20),
            s.snow(p, q, count=12, speed=10, z=12),
            s.wash(p, q, (6, 10, 40), z=1, fade_in=0.2, fade_out=0.2)))

    # strong: a bow
    for t in times(s, "strong"):
        scene(t - 0.1, t + 1.6, lambda p, q: (
            s.show(big("bow", 0.85), p, q, X, Y(0.4), enter="pop", exit="fade", z=20),
            s.ring(p + 0.2, X, Y(0.4), GOLD, r=W, width=2, dur=0.6, z=21)))

    # found: presents stacking up, one per 'found'
    fd = times(s, "found")
    groups = []
    for t in fd:
        if groups and t - groups[-1][-1] < 1.0:
            groups[-1].append(t)
        else:
            groups.append([t])
    for g in groups:
        if len(g) < 3:
            continue

        def stackp(p, q, g=g):
            pr = big("present2", 0.7)
            pw, ph = s.size(pr)
            for k, t in enumerate(g[:3]):
                y = Y(0.86) - ph / 2 - k * ph
                s.pic(pr, t, t + 0.25, X, -ph, to=(X, y), z=20 + k)
                s.pic(pr, t + 0.25, q, X, y, fade_out=0.3, z=20 + k)
            s.show(big("bow", 0.5), g[2] + 0.3, q, X, Y(0.86) - 3 * ph - 2, enter="pop", exit="fade", z=24)
        scene(g[0] - 0.1, g[-1] + 1.8, stackp)

    # tag: heart, then the star on top
    a, b = part("tag")
    last = C.first(s, "yeah", a, b, end - 6)
    scene(last - 0.1, end, lambda p, q: (
        s.show(big("heart", 0.9), p, q - 1.2, X, Y(0.55), enter="pop", exit="fade",
               hits=c.beats_in(p + 0.4, q - 1.6), amp=3, z=20),
        s.show(big("star", 0.6), p + 0.5, q, X, Y(0.12), enter="top", exit="fade", exit_s=1.0, z=22),
        s.twinkle(p, q, (GOLD, PINK, WHITE), count=14, z=10),
        s.wash(p, q, (30, 4, 20), z=1, fade_in=0.2, fade_out=1.0)))
    _ = (MINT,)
    s.windows = [w for w in wins if w not in on_top]
