"""Chicken Techno - storybook scenes on the mega trees (--overlay; 32x75 AAA / AA Super, 28x50 AA Mega).

    python matrix_scenes.py stories/scenes/chicken_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/chicken_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

Objects stay at most ~half the tree wide (a 360 tree shows the street about half its strings).
1. intro + groove + break 1: a big egg sits in a nest at the foot of the tree; it wobbles on every cluck, cracks in
   break 1 and HATCHES on drop 1 - the chick pops out and hops up the tree on the clucks (first 4 bars of drop 1)
2. break 2: the hen pecks at the foot of the tree, one peck per cluck, corn kernels falling from the top
3. drop 3 (first half): eggs drop from the star into the nest on the clucks, BAWK down the middle every 2 bars
4. break 3: the rooster on top of a fence crows on the clucks (note rings from his beak)
5. outro: the hen in a Santa hat in the nest with her chick, a gold star on top, red / green twinkle
(drop 2, drop 4 and the rest are left to the shaders + chicken_tree_layers.py)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import (BREAKS, CHICK, COMB, CYAN, DEEP, DROPS, GOLD, GREEN, INTRO, MAGENTA, OUTRO, RED,  # noqa: E402
                            STRAW, WHITE, art, clucks, rnd)

PREFIX = "chicken_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 1      # 2x pictures are wider than the front of the tree (~17 of 32 strings) and wrap round the cone


def egg_scene(s, a, b):
    """The egg wobbles, cracks and hatches; the chick climbs."""
    k = big(s)
    c = s.cues
    hatch = DROPS[0][0]
    ny = Y(73) - k
    s.wash(a, hatch, (30, 18, 4), z=1, fade_in=1.5)
    s.pic(art(s, "nest", k), a, hatch + 0.8, CX, ny, fade_in=1.0, fade_out=0.6, z=12)
    ey = ny - 6 * k
    calm = [t for t in clucks(s, a, BREAKS[0][0])]
    s.show(art(s, "bigegg", k), a, BREAKS[0][0], CX, ey, enter="fade", enter_s=1.0, exit=None, hits=calm, amp=k,
           z=11)
    s.show(art(s, "crackegg", k), BREAKS[0][0], hatch, CX, ey, enter=None, exit=None,
           hits=clucks(s, BREAKS[0][0], hatch), amp=2 * k, z=11)
    # hatch: a flash, the shell halves fly apart, the chick pops up
    s.wash(hatch, hatch + 0.25, WHITE, z=4, fade_out=0.2)
    s.ring(hatch, CX, ey, CHICK, r=14 * k, width=2, dur=0.5)
    s.pic(art(s, "shell", k), hatch, hatch + 0.8, CX, ey + 2 * k, fade_out=0.6, z=11)
    for side in (-1, 1):
        s.glide(art(s, "egg", k), [(hatch, CX, ey - 2 * k), (hatch + 0.6, CX + side * 8 * k, ey - 14 * k),
                                    (hatch + 1.0, CX + side * 12 * k, ey + 4 * k)], z=13)
    # the chick hops up the tree one step per cluck for 4 bars
    end = (c.bars_in(hatch, DROPS[0][1]) + [DROPS[0][1]])[min(4, len(c.bars_in(hatch, DROPS[0][1])))]
    steps = [hatch] + clucks(s, hatch + 0.3, end - 0.4)
    y = ey - 2 * k
    top = Y(10)
    for i, t in enumerate(steps):
        t1 = steps[i + 1] if i + 1 < len(steps) else end - 0.4
        y1 = y - (ey - top) / max(1, len(steps))
        key = art(s, "chick" if i % 2 == 0 else "chick2", k, flip=i % 4 >= 2)
        s.glide(key, [(t, CX, y), (t + 0.12, CX, y1 - 2 * k), (t + 0.25, CX, y1), (max(t1, t + 0.26), CX, y1)], z=20)
        y = y1
    s.pic(art(s, "chick", k), end - 0.4, end, CX, y, fade_out=0.35, z=20)
    for i, ch in enumerate("PEEP"):
        s.show(s.word(ch, CHICK, font=6, shade=DEEP), end - 1.6 + i * 0.08, end - 0.2, CX, Y(6) + i * 8, enter="pop",
               exit="fade", z=30)
    return a, end


def peck(s, a, b):
    """Break 2: the hen pecks at corn falling from the top."""
    k = big(s)
    hy = Y(72) - 6 * k
    s.wash(a, b, (20, 40, 8), z=1, fade_in=0.3, fade_out=0.3)
    marks = [a] + clucks(s, a + 0.1, b - 0.2) + [b]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        down = min(q, p + 0.18) if i else p
        if i:
            s.pic(art(s, "henpeck", k), p, down, CX, hy, z=20)
        s.pic(art(s, "hen", k), down, q, CX, hy, fade_in=0.3 if i == 0 else 0, fade_out=0.3 if q == b else 0, z=20)
    kern = s.drawn("ck_kernel", 1, 1, lambda d, im: d.point((0, 0), fill=STRAW + (255,)))
    for t in s.cues.beats_in(a, b):
        x = CX + 3 * k + (rnd(t) - 0.5) * 6 * k
        s.pic(kern, t, t + 0.8, x, 0, to=(x, hy + 4 * k), z=18)
    return a, b


def egg_drop(s, a, b):
    """Drop 3 first half: eggs fall from the star into a nest; BAWK down the middle."""
    k = big(s)
    c = s.cues
    ny = Y(73) - k
    s.pic(art(s, "nest", k), a, b, CX, ny, fade_in=0.3, fade_out=0.4, z=12)
    for n, t in enumerate(clucks(s, a, b - 0.6)):
        x = CX + (rnd(t, 3) - 0.5) * 6 * k
        s.glide(art(s, "egg", k), [(t, x, Y(6)), (t + 0.6, x, ny - 3 * k)], z=20)
        s.ring(t + 0.6, x, ny - 3 * k, (MAGENTA, CYAN, CHICK)[n % 3], r=6 * k, width=1, dur=0.3)
    for n, t in enumerate(c.bars_in(a, b)[::2]):
        # a vertical stack of letters - a 4-letter word across would wrap round the cone
        for i, ch in enumerate("BAWK"):
            s.show(s.word(ch, (CHICK, WHITE, MAGENTA)[n % 3], font=6, shade=DEEP), t + i * 0.08,
                   min(b, t + 1.4), CX, Y(18) + i * 8 * k, enter="pop", exit="fade", exit_s=0.2, z=30)
    return a, b


def rooster(s, a, b):
    """Break 3: the rooster on the fence crows on the clucks."""
    k = big(s)
    fy = Y(72) - 2 * k
    s.wash(a, b, (8, 10, 40), z=1, fade_in=0.3, fade_out=0.3)
    fence = s.drawn(f"ck_treefence{s.W}{k}", s.W, 4 * k, lambda d, im: [
        d.rectangle([0, k, s.W - 1, 2 * k - 1], fill=(240, 240, 240, 255)),
        [d.rectangle([x, 0, x + k - 1, 4 * k - 1], fill=(240, 240, 240, 255)) for x in range(1, s.W, 5)]])
    s.pic(fence, a, b, s.W / 2, fy, fade_in=0.3, fade_out=0.3, z=12)
    ry = fy - 9 * k
    marks = [a] + clucks(s, a + 0.1, b - 0.2) + [b]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        crow = min(q, p + 0.25)
        if i:
            s.pic(art(s, "rooster_crow", k), p, crow, CX, ry, z=20)
            s.ring(p, CX + 6 * k, ry - 5 * k, (GOLD, WHITE, CYAN)[i % 3], r=10 * k, width=1, dur=0.5)
        s.pic(art(s, "rooster", k), crow if i else p, q, CX, ry, fade_in=0.3 if i == 0 else 0,
              fade_out=0.3 if q == b else 0, z=20)
    return a, b


def christmas(s, a):
    k = big(s)
    end = s.cues.duration - 0.1
    ny = Y(73) - k
    s.pic(art(s, "nest", k), a, end, CX, ny, fade_in=0.4, fade_out=1.0, z=12)
    hy = ny - 7 * k
    s.show(art(s, "hen", k), a, end, CX - k, hy, enter="bottom", exit="fade", exit_s=1.0,
           hits=clucks(s, a + 0.6, end), amp=k, z=20)
    s.show(art(s, "minisanta", k), a + 0.5, end, CX, hy - 7 * k, enter="top", exit="fade", exit_s=1.0, z=21)
    s.show(art(s, "chick", k), a + 1.0, end, CX + 6 * k, ny - 3 * k, enter="pop", exit="fade", exit_s=1.0, z=22)
    s.show(art(s, "star", k), a, end, CX, Y(5), enter="pop", exit="fade", exit_s=1.0, z=26)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=18, z=4)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    d3 = DROPS[2]
    half = (s.cues.bars_in(d3[0], d3[1]) or [d3[0]])
    half = half[min(len(half) - 1, 3)]
    s.windows = [egg_scene(s, INTRO[0] + 0.3, DROPS[0][1]), peck(s, *BREAKS[1]), egg_drop(s, d3[0], half),
                 rooster(s, *BREAKS[2]), christmas(s, OUTRO[0])]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
