"""'You Spin Me Round x Big and Chunky' - storybook scenes on the mega trees (--overlay; 32x75 AAA, 28x50 AA).

    python matrix_scenes.py stories/scenes/spin_tree.py F:/ShowFolderQA/Drayyix-You-Spin-Me-Round-x-Big-and-Chunky.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

1. 'I want your love' (the chant): a heart rises up the tree on every 'want', LOVE pops at the top on 'love'
2. 'You spin me right round': a big record spins at the top (a quarter turn per beat), SPIN / ROUND words, rings
3. the verse 'the way they walk / the way they talk / eat a shark': the hippo walks up the tree, a shark fin circles
   under him on 'shark', WALK / TALK on the words
4. the chunky chant: the hippo bounces at the foot of the tree on every beat, CHUNKY pops on 'chunky'
5. 'say my name' to the end: SAY / MY / NAME stack up the tree, then the hippo wears a Santa hat under a gold star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import CYAN, DEEP, GOLD, GREEN, PINK, PURPLE, RED, WHITE, art, record, times  # noqa: E402

PREFIX = "spin_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def love(s, a, b):
    k = big(s)
    for n, t in enumerate(times(s, "want", a, b)):
        x = CX + (-6, 6, -3, 3)[n % 4] * k / 2
        s.glide(art(s, "heart", k), [(t, x, Y(70)), (t + 1.6, x, Y(14))], z=24)
    for n, t in enumerate(times(s, "love", a, b)):
        s.show(s.word("LOVE", (RED, PINK)[n % 2], font=6, shade=DEEP), t, t + 0.9, CX, Y(8), enter="pop",
               enter_s=0.12, exit="fade", exit_s=0.2, z=30)
    return a, b


def spin(s, a, b):
    k = big(s)
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(record(s, i, 2 * k), p, q, CX, Y(22), z=22)
    for t in times(s, "spin", a, b):
        s.show(s.word("SPIN", CYAN, font=6, shade=(0, 60, 90)), t, t + 1.4, CX, Y(50), enter="left", z=30)
    for n, t in enumerate(times(s, "round", a, b)):
        s.show(s.word("ROUND", (PINK, GOLD)[n % 2], font=6, shade=DEEP), t, t + 0.8, CX, Y(62), enter="pop",
               enter_s=0.12, exit="fade", exit_s=0.2, z=30)
        s.ring(t, CX, Y(22), (PINK, CYAN, GOLD)[n % 3], r=26, width=2, dur=0.5)
    return a, b


def walk(s, a, b):
    k = big(s)
    s.glide(art(s, "hippo", k), [(a, CX, Y(68)), (b, CX, Y(18))], z=22)
    for t in times(s, "walk", a, b):
        s.show(s.word("WALK", GOLD, font=6, shade=DEEP), t, t + 1.0, CX, Y(6), enter="left", z=30)
    for t in times(s, "talk", a, b):
        s.show(s.word("TALK", PINK, font=6, shade=DEEP), t, t + 1.0, CX, Y(6), enter="right", z=30)
    for t in times(s, "shark", a, b):
        span = (b - a)
        y = Y(68) - (t - a) / span * (Y(68) - Y(18)) + 9 * k
        s.glide(art(s, "fin", k), [(t, 2, y), (t + 1.2, s.W - 3, y)], z=24)
    for t in times(s, "love", a, b):
        s.show(art(s, "heart", k), t, t + 1.5, CX, Y(8), enter="pop", exit="fade", z=30)
    return a, b


def chunky(s, a, b):
    k = big(s)
    s.show(art(s, "hippo", k), a, b, CX, Y(58), enter="bottom", enter_s=0.4, exit="fade",
           exit_s=0.3, hits=s.cues.beats_in(a + 0.3, b), amp=3, z=22)
    for n, t in enumerate(times(s, "chunky", a, b)):
        s.show(s.word("CHUNKY", (PURPLE, GOLD, PINK)[n % 3], font=6, shade=DEEP), t, t + 0.45, CX, Y(20) + n % 3 * 6,
               enter="pop", enter_s=0.08, exit="fade", exit_s=0.1, z=30)
    for n, t in enumerate(times(s, "plumpy", a, b)[::2]):
        s.ring(t, CX, Y(60), (CYAN, GREEN)[n % 2], r=20, width=2, dur=0.4)
    return a, b


def name(s, a):
    end = s.cues.duration - 0.1
    k = big(s)
    t_end = end - 6.0
    for n, t in enumerate(times(s, "say", a, t_end - 1.6)):
        words = (("SAY", GOLD), ("MY", WHITE), ("NAME", RED))
        for j, (w, col) in enumerate(words):
            s.show(s.word(w, col, font=6, shade=DEEP), t + j * 0.25, t + 1.6, CX, Y(18) + j * 10, enter="pop",
                   enter_s=0.1, exit="fade", exit_s=0.2, z=30)
        if n % 2 == 0:
            s.ring(t, CX, Y(30), (GREEN, RED, GOLD)[n % 3], r=24, width=2, dur=0.5)
    s.show(art(s, "hippo", k), t_end, end, CX, Y(60), enter="bottom", enter_s=0.5, exit="fade", exit_s=1.0,
           hits=s.cues.beats_in(t_end, end), amp=2, z=22)
    s.show(art(s, "santa", k), t_end + 0.5, end, CX + 1, Y(60) - 9 * k, enter="top", exit="fade", exit_s=1.0, z=23)
    s.show(art(s, "star", k), t_end, end, CX, Y(7), enter="pop", exit="fade", exit_s=1.2, z=26)
    s.twinkle(t_end, end, (WHITE, GOLD, RED, GREEN), count=20, z=4)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    s.windows = [love(s, 0.2, 28.2), spin(s, 30.0, 37.0), walk(s, 54.0, 71.9), chunky(s, 71.9, 99.3), name(s, 112.4)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
