"""Mariah Carey 'All I Want for Christmas Is You' - storybook scenes on the mega trees (--overlay; 32x75 AAA Super,
28x50 AA Mega Tree). The TOYLAND motif (aiwfc_common.py); scenes key off single hook words.

  intro       the girl in red earmuffs at the toy-shop window, snow falling; 'presents' a gift in the window,
              'tree' a little tree lights up; 'wish' the wishing star climbs the tree
  bell intro  gold bells ring on the beats as the band comes in
  verse 1     toy soldiers march across the foot of the tree; 'stocking' a stocking; 'santa' Santa waves
  choruses    'wish' the wishing star, CHRISTMAS (red / silver / gold per chorus)
  verse 2     'snow' a snowfall, 'mistletoe' mistletoe and a heart, 'reindeer' a reindeer bounds up the tree
  bridge      'lights' the tree lights come on one by one, 'sleigh' / 'bells' Santa's sleigh crosses
  outro       the toy-soldier parade with the polar bear, then the gold stage: candy canes, the gold star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_common import (CREAM, GOLD, GREEN, ICE, NIGHT, RED, SILVER, WHITE, art, first, march,  # noqa: E402
                          times)

PREFIX = "aw_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def shop_window(s, a, b):
    k = big(s)
    s.wash(a, b, (10, 8, 20), z=1, fade_in=1.0, fade_out=0.4)
    s.snow(a, b, count=8, speed=6, z=3)

    def frame(d, im):
        d.rectangle([0, 0, im.width - 1, im.height - 1], outline=(255, 190, 60, 255))
        d.rectangle([1, 1, im.width - 2, im.height - 2], fill=(60, 30, 10, 255))
    fw, fh = s.W - 4, Y(30)
    s.pic(s.drawn(f"aw_shop{fw}x{fh}", fw, fh, frame), a, b, CX, Y(26), fade_in=0.8, fade_out=0.4, z=10)
    s.show(art(s, "soldier"), a + 1.0, b, CX - 7, Y(30), enter="fade", enter_s=0.8, exit="fade", exit_s=0.4,
           z=14)
    tp = first(s, "presents", a, b)
    if tp:
        s.show(art(s, "gift"), tp, b, CX + 6, Y(35), enter="pop", enter_s=0.3, exit="fade", exit_s=0.4, z=14)
    tt = first(s, "tree", a, b)
    if tt:
        s.show(art(s, "tree"), tt, b, CX, Y(26), enter="pop", enter_s=0.3, exit="fade", exit_s=0.4, z=13)
    s.show(art(s, "girl", k), a + 0.5, b, CX, s.H - Y(10), enter="left", enter_s=1.0, exit="fade", exit_s=0.4, z=20)
    return a, b


def wish_star(s, a, b, t=None, col=GOLD):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.4)
    s.twinkle(a, b, (WHITE, SILVER, GOLD), count=12, z=3)
    tw = t or first(s, "wish", a, b, a + 0.5)
    s.glide(art(s, "wish", k), [(tw - 0.4, CX - 6 * k, s.H), (tw + 1.6, CX + 4 * k, Y(10)), (b, CX + 4 * k, Y(8))],
            z=24)
    for j in range(3):
        s.ring(tw + 1.6 + j * 0.15, CX + 4 * k, Y(10), (col, WHITE)[j % 2], r=s.H * 0.4, width=2, dur=0.7, z=22)
    for t2 in times(s, "christmas", a, b):
        s.show(s.word("XMAS", RED, font=6 if s.W >= 32 else 5), t2, min(t2 + 2.0, b), CX, Y(50), enter="pop",
               enter_s=0.25, exit="fade", exit_s=0.3, z=26)
    return a, b


def bells_in(s, a, b):
    k = big(s)
    s.wash(a, b, (20, 12, 0), z=1, fade_in=0.3, fade_out=0.3)
    bell = art(s, "bell", k)
    beats = s.cues.beats_in(a, b)
    for side in (-1, 1):
        x = CX + side * 7 * k
        pts = [(a, x, Y(36))] + [(t, x + side * ((j % 2) * 2 - 1), Y(36)) for j, t in enumerate(beats)]
        s.glide(bell, pts + [(b, x, Y(36))], z=22)
    for j, t in enumerate(beats):
        s.ring(t, CX + (-7, 7)[j % 2] * k, Y(38), (GOLD, WHITE)[j % 2], r=10 * k, width=2, dur=0.4, z=20)
    return a, b


def soldiers(s, a, b):
    k = big(s)
    s.wash(a, b, (8, 10, 20), z=1, fade_in=0.3, fade_out=0.3)
    s.snow(a, b, count=6, speed=6, z=3)
    sol = art(s, "soldier", k)
    for j in range(3):                                  # three soldiers march across, staggered
        march(s, sol, a + j * 0.6, b, -6 - j * 9 * k, s.W + 6 + (2 - j) * 2, s.H - Y(9), z=20 + j)
    key = art(s, "key", k)
    s.glide(key, [(a, CX, Y(30)), (b, CX, Y(30))], z=18)
    for t in s.cues.bars_in(a, b):
        s.ring(t, CX, Y(30), GOLD, r=6 * k, width=1, dur=0.4, z=17)
    return a, b


def stocking_santa(s, a, b):
    k = big(s)
    s.wash(a, b, (24, 6, 2), z=1, fade_in=0.3, fade_out=0.3)
    ts = first(s, "stocking", a, b, a + 0.3)
    s.show(art(s, "stocking", k), ts, b, CX - 5 * k, Y(24), enter="top", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=s.cues.beats_in(ts + 0.5, b)[::2], amp=1, z=20)
    tsa = first(s, "santa", a, b)
    if tsa:
        s.glide(art(s, "santa", k), [(tsa - 0.3, s.W + 10, Y(55)), (tsa + 1.2, CX + 3 * k, Y(55)),
                                     (b, CX + 3 * k, Y(55))], z=22)
    return a, b


def christmas_word(s, n, a, b):
    k = big(s)
    col = (RED, SILVER, GOLD)[n]
    s.wash(a, b, (20, 2, 4) if n != 1 else (6, 8, 20), z=1, fade_in=0.2, fade_out=0.3)
    s.twinkle(a, b, (WHITE, col), count=10, z=3)
    tx = first(s, "christmas", a, b, a + 0.2)
    for j, part in enumerate(("CHRIST", "MAS")):
        s.glide(s.word(part, col, font=6 if s.W >= 32 else 5, shade=(80, 0, 10)),
                [(tx + j * 0.25, CX, -6), (tx + j * 0.25 + 0.5, CX, Y(20 + j * 12)), (b, CX, Y(20 + j * 12))], z=24)
    s.show(art(s, "soldier", k), tx + 0.6, b, CX - 7 * k, Y(62), enter="bottom", enter_s=0.4, exit="fade",
           exit_s=0.3, hits=s.cues.beats_in(tx + 1, b), amp=1, z=22)
    s.show(art(s, "soldier", k, flip=True), tx + 0.6, b, CX + 7 * k, Y(62), enter="bottom", enter_s=0.4,
           exit="fade", exit_s=0.3, hits=s.cues.beats_in(tx + 1.2, b), amp=1, z=22)
    return a, b


def snow_mistletoe(s, a, b):
    k = big(s)
    s.wash(a, b, (8, 10, 24), z=1, fade_in=0.3, fade_out=0.3)
    s.snow(a, b, count=14, speed=8, z=3)
    tm = first(s, "mistletoe", a, b, a + 3)
    s.show(art(s, "mistletoe", k + 1), tm, b, CX, Y(12), enter="top", enter_s=0.4, exit="fade", exit_s=0.3, z=22)
    s.show(art(s, "heart", k), tm + 0.6, b, CX, Y(30), enter="pop", enter_s=0.3, exit="fade", exit_s=0.3,
           hits=s.cues.beats_in(tm + 1, b)[::2], amp=1, z=22)
    return a, b


def reindeer(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.3)
    s.twinkle(a, b, (WHITE, SILVER), count=10, z=3)
    tr = first(s, "reindeer", a, b, a + 0.5)
    pts = [(tr - 0.4, CX - 6, s.H + 6)]
    y, t, n = s.H, tr - 0.4, 0
    while y > Y(12):
        t += 0.45
        y -= Y(9)
        n += 1
        pts.append((t, CX + (-5, 5)[n % 2] * k, max(Y(12), y)))
    s.glide(art(s, "reindeer", k + (1 if k == 2 else 0)), pts + [(b, CX, Y(12))], z=22)
    return a, b


def lights_sleigh(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.3)
    tl = first(s, "lights", a, b, a + 0.5)
    tree = art(s, "tree", k + 1)
    s.show(tree, a, b, CX, Y(50), enter="bottom", enter_s=0.8, exit="fade", exit_s=0.3, z=18)
    for n, t in enumerate(t for _, t, _ in s.cues.words if tl <= t < b):
        s.ring(t, CX + ((n * 5) % 9 - 4) * (k + 1), Y(50) + ((n * 3) % 7 - 3) * (k + 1),
               (RED, GOLD, WHITE, GREEN)[n % 4], r=2 * (k + 1), width=1, dur=0.5, z=20)
    tsl = first(s, "sleigh", a, b) or first(s, "bells", a, b)
    if tsl:
        s.glide(art(s, "sleigh", k), [(tsl - 0.5, -12 * k, Y(14)), (tsl + 3.0, s.W + 12 * k, Y(8))], z=24)
        s.glide(art(s, "reindeer", k), [(tsl - 0.5, -2 * k, Y(12)), (tsl + 3.0, s.W + 22 * k, Y(6))], z=24)
    return a, b


def parade(s, a, b):
    k = big(s)
    s.wash(a, b, (10, 10, 24), z=1, fade_in=0.3, fade_out=0.3)
    s.snow(a, b, count=8, speed=6, z=3)
    sol = art(s, "soldier", k)
    for j in range(4):
        march(s, sol, a + j * 0.5, b, s.W + 6 + j * 8 * k, -8 - (3 - j) * 2, s.H - Y(9), z=20 + j)
    s.glide(art(s, "bear", k), [(a, -8, Y(40)), (b, s.W + 8, Y(40))], z=19)
    for t in times(s, "christmas", a, b):
        s.ring(t, CX, Y(40), (RED, GOLD, WHITE)[int(t) % 3], r=s.H * 0.5, width=2, dur=0.6, z=10)
    return a, b


def gold_stage(s, a, end):
    k = big(s)
    s.wash(a, end, (40, 22, 0), z=1, fade_in=0.5, fade_out=1.5)
    s.twinkle(a, end, (GOLD, CREAM, WHITE), count=24, z=3)
    for x, fl in ((4 * k, False), (s.W - 4 * k, True)):
        s.show(art(s, "cane", k, flip=fl), a, end, x, Y(58), enter="bottom", enter_s=0.6, exit="fade",
               exit_s=1.5, z=18)
    s.show(art(s, "mariah", k), a + 0.6, end, CX, Y(56), enter="bottom", enter_s=0.6, exit="fade", exit_s=1.5,
           hits=s.cues.beats_in(a + 1, end - 2)[::2], amp=1, z=20)
    xm = times(s, "christmas", a, end)
    for t in xm:
        for j, col in enumerate((GOLD, RED, WHITE)):
            s.ring(t + j * 0.15, CX, Y(30), col, r=s.H * 0.6, width=2, dur=0.8, z=22)
    top = xm[-1] if xm else end - 6
    s.show(art(s, "star", k), top, end, CX, Y(9), enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=26)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    end = s.cues.duration - 0.1
    ws = [shop_window(s, 0.4, 30.0), wish_star(s, 36.0, 46.5), bells_in(s, 54.6, 60.5), soldiers(s, 60.7, 67.2),
          stocking_santa(s, 75.0, 85.8), wish_star(s, 92.6, 99.4), snow_mistletoe(s, 110.3, 120.0),
          reindeer(s, 128.6, 134.0), christmas_word(s, 1, 141.9, 147.4), lights_sleigh(s, 153.8, 172.0),
          wish_star(s, 195.0, 201.0, col=RED), parade(s, 201.0, 222.0), gold_stage(s, 222.0, end)]
    s.windows = ws
    for a, b in ws:
        print(f"  scene {a:6.2f} - {b:6.2f}")
