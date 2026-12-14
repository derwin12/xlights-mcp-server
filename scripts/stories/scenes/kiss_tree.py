"""KISS 'Rock And Roll All Nite' - moments on the mega trees (--overlay, over the Hex Vortex / Kaleidoscope Jewels
shaders; the layers are cut only inside the scenes that need a dark backdrop). Words as stacked letters, objects at
most ~half the tree wide.

    python matrix_scenes.py stories/scenes/kiss_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro    a lightning bolt strikes down the tree on the riff's first bars, then a gold guitar rises and rocks
  v1       Snow (the singer) hops on the tree; snow falls
  pre      a disco ball turns over the shader, bolts flicker at the end
  hooks    each title 'rock': R-O-C-K stacked (dark backdrop) or a pyro column + bolt over the shader, in turn;
           fireworks over the shader on each 'party' in the choruses
  v2       Candy with her guitar, gold sparkle
  outro    a Christmas tree with blinking ornaments and the gold star on top
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, ICE, RED, WHITE, fit, part, times  # noqa: E402

PREFIX = "kiss_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    end = c.duration - 0.25
    wins, on_top = [], []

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

    # intro: a bolt strikes down the tree on the first bars, then a gold guitar rocks on the beats
    bolt = big("bolt", 0.7)
    bh = s.size(bolt)[1]
    for t in c.bars_in(0.4, 6.0)[:3]:
        scene(t - 0.05, t + 0.5, lambda p, q: s.pic(bolt, p, q, X, -bh / 2, to=(X, Y(0.55)), z=24), over=True)
    scene(7.0, 12.8, lambda p, q: (
        s.show(big("guitar", 0.9), p, q, X, Y(0.5), enter="bottom", exit="fade", hits=c.beats_in(p + 0.5, q - 0.3),
               amp=3, z=20),
        s.twinkle(p, q, (GOLD, WHITE), count=8, z=10)), over=True)

    # v1: Snow hops on the tree, snow falling
    a, b = part("v1")
    scene(a + 4.0, a + 9.0, lambda p, q: (
        s.show(big("snow", 0.85), p, q, X, Y(0.55), enter="bottom", exit="fade", hits=c.beats_in(p + 0.5, q - 0.3),
               amp=3, z=20),
        s.snow(p, q, count=12, speed=10, z=12),
        s.wash(p, q, (4, 8, 30), z=1, fade_in=0.2, fade_out=0.3)))
    # v2: Candy and her guitar
    a, b = part("v2")
    scene(a + 2.0, a + 7.0, lambda p, q: (
        s.show(big("candy", 0.85), p, q, X, Y(0.55), enter="bottom", exit="fade", hits=c.beats_in(p + 0.5, q - 0.3),
               amp=3, z=20),
        s.twinkle(p, q, (GOLD, WHITE), count=12, z=12),
        s.wash(p, q, (30, 4, 10), z=1, fade_in=0.2, fade_out=0.3)))

    # pre-choruses: a disco ball turning over the shader, bolts flicker at the end
    for name in ("pre1", "pre2"):
        a, b = part(name)
        d = FW
        scene(a + 1.0, a + 6.5, lambda p, q: (
            C.spinner(s, lambda k: C.disco(s, d, k), p, q, X, Y(0.42), step=0.12, steps=8, fade_out=0.3, z=20),
            s.twinkle(p, q, (WHITE, ICE), count=14, z=12)), over=True)
        bt = c.beats_in(b - 2.2, b - 0.2)
        if bt:
            def flick(p, q, bt=bt):
                for j, t in enumerate(bt):
                    s.pic(bolt, t, t + 0.15, X + (-4, 4)[j % 2], Y(0.3 + 0.15 * (j % 3)), z=24)
            scene(bt[0] - 0.05, bt[-1] + 0.3, flick, over=True)

    # the title hooks: ROCK stacked (dark backdrop) / a pyro column + bolt over the shader, in turn
    for j, t in enumerate(C.hooks(s)):
        if j % 2 == 0:
            def rock(p, q, t=t, j=j):
                col, shade = [(WHITE, RED), (GOLD, RED), (WHITE, GREEN)][(j // 2) % 3]
                stack("ROCK", p, q, col, shade)
                for k in range(2):
                    s.ring(t + 0.4 * k, X, Y(0.5), (RED, GOLD)[k], r=W * 0.8, width=2, dur=0.5, z=24)
                s.wash(p, q, (30, 2, 8), z=1, fade_in=0.1, fade_out=0.2)
            scene(t - 0.2, t + 1.9, rock)
        else:
            def fire(p, q, t=t):
                C.pyro(s, p, q, X, H, round(FW * 0.8), round(H * 0.75), step=0.07, z=20)
                s.pic(bolt, t + 0.6, t + 1.0, X, -bh / 2, to=(X, Y(0.4)), z=24)
            scene(t - 0.1, t + 1.6, fire, over=True)

    # 'party' in the choruses: fireworks over the shader
    for j, t in enumerate(times(s, "party", 45.0, end)):
        cols = [[RED, GOLD, WHITE], [GREEN, WHITE, GOLD], [RED, GREEN, WHITE]][j % 3]
        scene(t - 0.05, t + 1.3, lambda p, q, cols=cols, j=j: (
            s.burst(p, q, cols, n=8, at=(X, Y(0.3 + 0.15 * (j % 2))), duration=70, z=20)), over=True)

    # outro: a Christmas tree with blinking ornaments, the gold star on top
    a, b = part("outro")

    def xtree(p, q):
        tw, th = (16 if W >= 30 else 14), round(H * 0.78)
        key, spots = C.xmas_tree(s, tw, th)
        x0, y0 = X - tw / 2, H * 0.94 - th
        s.show(key, p, q, X, y0 + th / 2, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.6, z=20)
        cols = (RED, GOLD, WHITE, ICE, GREEN)
        o = 2 if H >= 60 else 1
        for i, (ox, oy) in enumerate(spots):
            t, k = p + 0.6 + 0.05 * i, i
            while t < q - 0.4:
                col = cols[k % len(cols)]
                dot = s.drawn(f"kiss_orn{o}_{col[0]}{col[1]}{col[2]}", o, o,
                              lambda d, im, col=col: d.rectangle([0, 0, o - 1, o - 1], fill=col + (255,)))
                on = 0.3 + 0.1 * (i % 3)
                s.pic(dot, t, min(q - 0.4, t + on), x0 + ox + 0.5, y0 + oy + 0.5, z=22)
                t += on + 0.12
                k += 1
        s.show(big("star", 0.6), p + 1.0, q, X, y0 + 1, enter="top", exit="fade", exit_s=0.8,
               hits=c.beats_in(p + 1.6, q - 0.8), amp=2, z=23)
        s.twinkle(p, q, (GOLD, WHITE), count=10, z=10)
        s.wash(p, q, (20, 4, 8), z=1, fade_in=0.4, fade_out=0.8)
    scene(a + 1.0, end, xtree)
    s.windows = [w for w in wins if w not in on_top]
