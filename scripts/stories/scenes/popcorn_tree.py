"""Teknova 'Popcorn 2k18' - storybook scenes on the mega trees (--overlay; 32x75 AAA / AA Super, 28x50 AA Mega).

    python matrix_scenes.py stories/scenes/popcorn_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/popcorn_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: a pot on a blue burner at the foot of the tree, warm glow, steam puffs once it heats up, the lid
   rattles on every beat of the second half
2. drop 1: the lid flies off on the drop and popcorn fountains up the tree, one piece per melody note and beat; POP at the top
   every 4 bars
3. break 1: a striped popcorn box at the foot; pieces rain down into it on the notes, the heap grows over the top
   (build 1, drop 2, break 2 and the first half of drop 3 are left to the shaders + popcorn_tree_layers)
4. build 2: a microwave popcorn bag in the middle puffs up over the build, hopping on the notes, and bursts on drop 3
5. second half of drop 3 + outro: the tree is strung with popcorn-and-cranberry garland, one swag per 2 bars from the
   top down, a gold star on top, red / green twinkle; popcorn keeps popping off the garland on the notes
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import (BREAKS, BUILDS, BUTTER, DEEP, DROPS, FLAME, GOLD, GREEN, RED, WHITE, art,  # noqa: E402
                            garland, piece, popfly, pops, rnd)

PREFIX = "popcorn_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def intro(s, a, b):
    k = big(s)
    c = s.cues
    s.wash(a, b, (40, 12, 0), z=1, fade_in=2.0)
    s.pic(art(s, "flame", k), a, DROPS[0][1], CX, Y(73), fade_in=1.0, z=10)
    s.pic(art(s, "pot", k), a, DROPS[0][1], CX, Y(73) - 4 * k, fade_in=1.0, z=12)
    beats = c.beats_in(a + 1, b)
    for i, t in enumerate(beats[len(beats) // 3::2]):         # steam puffs once it heats up
        x = CX + (-3, 3)[i % 2] * k
        s.glide(art(s, "pc1", 1), [(t, x, Y(73) - 10 * k), (t + 1.0, x + (-2, 2)[i % 2], Y(73) - 18 * k)], z=9)
    rattle = [t for t in beats if t > (a + b) / 2][::1]
    lid_y = Y(73) - 8 * k
    s.show(art(s, "lid", k), a, b, CX, lid_y, enter="fade", enter_s=1.0, exit=None, hits=rattle, amp=2 * k, z=13)
    return a, b


def fountain(s, a, b):
    k = big(s)
    c = s.cues
    lid_y = Y(73) - 8 * k
    s.glide(art(s, "lid", k), [(a, CX, lid_y), (a + 0.6, CX + 10, Y(10)), (a + 1.2, s.W + 12, Y(40))], z=13)
    notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a + 1.2, b)))
    for n, t in enumerate(notes):
        popfly(s, t, CX, lid_y - 2, up=Y(60) * (0.6 + 0.4 * rnd(t, 5)), spread=s.W / 2 - 2, scale=k, dur=1.4,
               z=24)
    for n, t in enumerate(c.bars_in(a, b)[::4]):
        s.show(s.word("POP", (BUTTER, RED, WHITE)[n % 3], font=6, shade=DEEP), t, t + 1.2, CX, Y(8), enter="pop",
               enter_s=0.12, exit="fade", exit_s=0.25, z=30)
    for t in c.bars_in(a, b)[::2]:
        s.wash(t, t + 0.25, (60, 30, 0), z=2, fade_out=0.2)
    return a, b


def box(s, a, b):
    k = big(s)
    by = Y(72) - 4 * k
    s.pic(art(s, "box", k), a, b, CX, by, fade_in=0.4, fade_out=0.4, z=20)
    mid = (a + b) / 2
    s.glide(art(s, "heap", k), [(a + 0.5, CX, by - 1 * k), (mid, CX, by - 5 * k), (b, CX, by - 6 * k)], z=19)
    for n, t in enumerate(pops(s, a, b) or s.cues.beats_in(a, b)):
        x = CX + (rnd(t) - 0.5) * 8 * k
        s.glide(piece(s, n, k), [(t, x, -3), (t + 0.9, x, by - 6 * k)], z=24)
    return a, b


def bag(s, a, b):
    k = big(s)
    c = s.cues
    y = Y(40)
    key = art(s, "bag", k)
    marks = [a] + pops(s, a + 0.2, b - 0.3) + [b]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        f0, f1 = (p - a) / (b - a), (q - a) / (b - a)
        s.pic(key, p, q, CX, y, scale=(int(60 + 110 * f0), int(60 + 110 * f1)), z=20)
    s.wash(b - 0.15, b + 0.25, WHITE, z=4, fade_out=0.2)
    for i in range(10):
        t = b + i * 0.03
        popfly(s, t, CX, y, up=Y(30), spread=s.W / 2, scale=k, dur=1.2, salt=i, z=24)
    for t in c.bars_in(a, b)[-4:]:
        s.ring(t, CX, y, FLAME, r=10 * k, width=1, dur=0.4)
    return a, b + 1.3


def christmas(s, a):
    k = big(s)
    c = s.cues
    end = c.duration - 0.1
    bars = c.bars_in(a, end)
    rows = [Y(v) for v in (14, 26, 38, 50, 62)]
    for i, y in enumerate(rows):
        t = bars[min(len(bars) - 1, i * 2)]
        g = garland(s, s.W, 6 * k, 3 + 2 * k, phase=i)
        s.pic(g, t, end, s.W / 2, y, fade_in=0.4, fade_out=1.2, z=20)
    s.show(art(s, "star", k), a, end, CX, Y(5), enter="pop", exit="fade", exit_s=1.5, z=26)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=18, z=4)
    for n, t in enumerate(pops(s, a, end)[::2]):
        y = rows[n % len(rows)] + 2 * k
        popfly(s, t, (rnd(t, 9) * 0.8 + 0.1) * s.W, y, up=6 * k, spread=3, scale=k, dur=0.8, z=24)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    drop3 = DROPS[2]
    half = (drop3[0] + drop3[1]) / 2
    bars = s.cues.bars_in(half - 1, half + 2)
    half = bars[0] if bars else half
    s.windows = [intro(s, 0.4, DROPS[0][0]), fountain(s, *DROPS[0]), box(s, *BREAKS[0]), bag(s, *BUILDS[1]),
                 christmas(s, half)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
