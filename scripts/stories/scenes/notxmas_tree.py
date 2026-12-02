"""Carly Rae Jepsen 'It's Not Christmas Till Somebody Cries' - storybook scenes on the mega trees (--overlay; 32x75 AAA
Super, 28x50 AA Mega Tree). The SNOW GLOBE motif (notxmas_common.py); scenes key off single hook words.

    python matrix_scenes.py stories/scenes/notxmas_tree.py F:/ShowFolderQA/<name>.xsq --model "AAA Mega Super Tree" \
        --size 32x75 --overlay --out ...

  intro     Carly in a snow globe at the foot of the tree; it shakes and the snow bursts on each 'christmas', a tear
            falls on 'cries'
  verse 1   'tree': a Christmas tree grows up the mega tree, its lights coming on word by word
  chorus 1  CHRISTMAS drops down the tree, a big tear on 'cries'; later the family dinner table with a teardrop over
            it on each 'cries'; 'tears' a rain of teardrops
  verse 2   'presents': a present rises and its lid pops off, gold stars out
  chorus 2  CHRISTMAS in red with a tear on 'cries'; 'tears' the tear rain; the family table again
  bridge    the snow globe again, shaken on each 'cries', pink snow
  verse 3   'santa': Santa climbs the tree with a gift
  chorus 3 / outro  the big snow globe: Carly inside, snow swirling, a tear on each 'cries', the gold star at the end
The gaps keep the tree shaders and notxmas_tree_layers.py.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from notxmas_common import (CREAM, GOLD, GREEN, ICE, NIGHT, PINK, RED, SILVER, TEAR, WHITE, art, first,  # noqa: E402
                            globe, table, times)

PREFIX = "nx_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def snow_globe(s, a, b, shake_words=("christmas", "cries"), d=None, y=None, inner="carly_s", snow=WHITE, z=20):
    """A snow globe with Carly inside; snow twinkles in it; it shakes on each hook word (and the snow bursts)."""
    c = s.cues
    d = d or (s.W - 4)
    y = y or s.H - d // 2 - Y(6)
    g = globe(s, d)
    shakes = sorted(t for w in shake_words for t in times(s, w, a, b))
    pts = [(a, CX - 0.5, y)]
    for t in shakes:
        pts += [(t, CX - 0.5, y), (t + 0.1, CX - 2.5, y), (t + 0.2, CX + 1.5, y), (t + 0.3, CX - 0.5, y)]
    s.glide(g, pts + [(b, CX - 0.5, y)], z=z)
    s.show(art(s, inner, big(s)), a + 0.3, b, CX, y - d * 0.05, enter="fade", enter_s=0.5, exit="fade", exit_s=0.4,
           z=z + 2)
    s.twinkle(a, b, (snow, WHITE, SILVER), count=8, z=z + 4)
    for t in shakes:
        s.ring(t + 0.1, CX, y - d // 4, snow, r=d // 2, width=1, dur=0.5, z=z + 5)
    return y, d


def tear_fall(s, t, x, y0, y1, k):
    s.glide(art(s, "tear", k), [(t, x, y0), (t + 1.1, x, y1)], z=28)
    s.ring(t + 1.1, x, y1, TEAR, r=6 * k, width=1, dur=0.4, z=27)


def intro(s, a, b):
    k = big(s)
    s.wash(a, b, (6, 10, 30), z=1, fade_in=1.0, fade_out=0.4)
    s.snow(a, b, count=8, speed=8, z=3)
    y, d = snow_globe(s, a, b)
    for t in times(s, "cries", a, b):
        tear_fall(s, t, CX, Y(8), y - d // 2 - 2, k)
    return a, b


def tree_grows(s, a, b):
    k = big(s)
    s.wash(a, b, (6, 4, 2), z=1, fade_in=0.4, fade_out=0.4)
    tree = art(s, "tree", k + 1)
    s.show(tree, a, b, CX, Y(52), enter="bottom", enter_s=1.2, exit="fade", exit_s=0.4, z=18)
    for n, t in enumerate(t for _, t, _ in s.cues.words if a + 1.2 <= t < b):
        s.ring(t, CX + ((n * 5) % 9 - 4) * k, Y(52) + ((n * 3) % 7 - 3) * k * 2, (RED, GOLD, WHITE, PINK)[n % 4],
               r=3 * k, width=1, dur=0.4, z=20)
    tt = first(s, "tree", a, b, a + 4)
    s.show(art(s, "star", k), tt, b, CX, Y(52) - 4 * (k + 1) - 5, enter="pop", enter_s=0.3, exit="fade", exit_s=0.4, z=22)
    return a, b


def christmas_drop(s, n, a, b):
    k = big(s)
    col, sh = [(WHITE, (40, 80, 160)), (RED, (90, 0, 10)), (PINK, (120, 30, 70))][n]
    s.wash(a, b, (4, 8, 24) if n != 1 else (24, 0, 4), z=1, fade_in=0.2, fade_out=0.3)
    s.snow(a, b, count=6, speed=10, z=3)
    tx = first(s, "christmas", a, b, a + 0.2)
    for j, part in enumerate(("CHRIST", "MAS")):
        s.glide(s.word(part, col, font=6 if s.W >= 32 else 5, shade=sh), [(tx + j * 0.25, CX, -6),
                (tx + j * 0.25 + 0.5, CX, Y(18 + j * 12)), (b, CX, Y(18 + j * 12))], z=24)
    for t in times(s, "cries", a, b):
        s.glide(art(s, "tear", 2 * k), [(t, CX, Y(40)), (t + 1.4, CX, s.H - Y(6))], z=28)
        s.ring(t + 1.4, CX, s.H - Y(6), TEAR, r=12 * k, width=2, dur=0.5, z=26)
    return a, b


def dinner(s, a, b):
    """The family table at the foot of the tree, Carly, grandma and uncle behind it; a teardrop over somebody on
    each 'cries'."""
    k = big(s)
    s.wash(a, b, (30, 2, 6), z=1, fade_in=0.3, fade_out=0.3)
    ty = s.H - Y(10)
    s.pic(table(s, s.W - 2), a, b, CX, ty, fade_in=0.3, fade_out=0.3, z=22)
    folks = [("grandma", CX - 9 * k / 2 - 2), ("carly", CX), ("uncle", CX + 9 * k / 2 + 2)]
    for name, x in folks:
        s.show(art(s, name), a + 0.2, b, x, ty - 10, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
               hits=s.cues.beats_in(a + 0.6, b)[::4], amp=1, z=20)
    for n, t in enumerate(times(s, "cries", a, b) + times(s, "somebody", a, b)):
        x = folks[n % 3][1]
        tear_fall(s, t, x, ty - 22, ty - 4, 1)
    s.twinkle(a, b, (GOLD, CREAM), count=6, z=3)
    return a, b


def tear_rain(s, a, b, col=TEAR):
    k = big(s)
    s.wash(a, b, (2, 8, 30), z=1, fade_in=0.2, fade_out=0.4)
    t0 = first(s, "tears", a, b, a + 0.1)
    for m in range(14):
        x = 2 + (m * 7) % (s.W - 4)
        t = t0 + m * 0.12
        s.glide(art(s, "tear", k), [(t, x, -4), (t + 1.6, x, s.H + 4)], z=24)
    return a, b


def presents(s, a, b):
    k = big(s)
    s.wash(a, b, (20, 4, 2), z=1, fade_in=0.3, fade_out=0.3)
    tp = first(s, "presents", a, b, a + 1)
    g = art(s, "gift", k)
    gy = Y(52)
    s.glide(g, [(a + 0.2, CX, s.H + 10), (a + 1.6, CX, gy), (b, CX, gy)], z=20)
    s.ring(tp, CX, gy, GOLD, r=20 * k, width=2, dur=0.6, z=22)
    for m in range(6):
        s.glide(art(s, "star_s", k), [(tp + m * 0.15, CX, gy - 6 * k), (tp + m * 0.15 + 1.4, CX + (m - 2.5) * 4,
                                                                         Y(6))], z=24)
    return a, b


def santa_scene(s, a, b, crying=False):
    k = big(s)
    s.wash(a, b, (4, 6, 20), z=1, fade_in=0.3, fade_out=0.3)
    s.snow(a, b, count=8, speed=8, z=3)
    santa = art(s, "santa", k)
    ts = first(s, "santa", a, b, a + 0.5)
    if crying:
        s.show(santa, a, b, CX, Y(44), enter="bottom", enter_s=0.5, exit="fade", exit_s=0.3, z=20)
        for t in times(s, "cries", a, b):
            tear_fall(s, t, CX + 2 * k, Y(44) - 2 * k, Y(66), k)
    else:                 # Santa climbs the tree with a gift
        s.glide(santa, [(ts - 1.0, CX, s.H + 10), (ts + 2.0, CX, Y(40)), (b, CX, Y(24))], z=20)
        s.glide(art(s, "gift", k), [(ts - 1.0, CX + 6 * k, s.H + 6), (ts + 2.0, CX + 6 * k, Y(46)),
                                    (b, CX + 6 * k, Y(30))], z=21)
    return a, b


def finale(s, a, end):
    k = big(s)
    s.wash(a, end, (6, 10, 30), z=1, fade_in=0.6, fade_out=1.5)
    y, d = snow_globe(s, a, end, shake_words=("cries",), d=s.W - 2, y=Y(46), snow=PINK)
    for t in times(s, "cries", a, end):
        tear_fall(s, t, CX + 4 * k, Y(8), y - d // 2 - 2, k)
    s.show(art(s, "star", k), end - 8, end, CX, Y(8), enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=30)
    for j, col in enumerate((GOLD, WHITE, PINK)):
        s.ring(end - 8 + j * 0.15, CX, Y(8), col, r=s.H * 0.6, width=2, dur=0.8, z=28)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    end = s.cues.duration - 0.1
    ws = [intro(s, 0.3, 16.3), tree_grows(s, 16.6, 27.8), christmas_drop(s, 0, 29.3, 34.6), dinner(s, 44.0, 50.6),
          tear_rain(s, 52.6, 57.2), presents(s, 70.4, 76.0), christmas_drop(s, 1, 92.3, 97.6),
          tear_rain(s, 100.6, 104.2), dinner(s, 104.6, 112.9), snow_globe_bridge(s, 113.6, 129.4),
          santa_scene(s, 135.0, 140.9), christmas_drop(s, 2, 142.3, 147.4), finale(s, 153.5, end)]
    s.windows = ws
    for a, b in ws:
        print(f"  scene {a:6.2f} - {b:6.2f}")


def snow_globe_bridge(s, a, b):
    s.wash(a, b, (24, 4, 16), z=1, fade_in=0.4, fade_out=0.4)
    s.snow(a, b, count=6, speed=6, z=3)
    snow_globe(s, a, b, shake_words=("cries", "somebody"), snow=PINK)
    return a, b
