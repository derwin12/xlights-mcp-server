"""I Gotta Feeling (2026) - storybook scenes on the mega trees (--overlay, over the replaced shaders).

    python matrix_scenes.py stories/scenes/igf_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/igf_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

Objects stay at most ~half the tree wide; words are vertical letter stacks.
1. intro, last 4 bars: the moon climbs the tree to the top, stars come out around it
2. hook 1: GOOD / NIGHT drop down the middle on the two 'night's, a firework from the top on each
3. chant 1 (half): the mirror ball hangs at the top and turns, beams sweep down the tree on the bars
4. verse 2: a bottle pours into a tall glass at the foot of the tree (user 2026-12-19: "should we pour in from the
   side/top?"), topped up on 'fill up'; bubbles; a white flash + sparkle on each toast word
5. bridge: the weekday names drop in one by one, a ring on each
6. final hook, last 4 'night's to the end: fireworks from the top; then a lit Christmas tree with its star
(everything else is left to the shaders + igf_tree_layers.py)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import vstack  # noqa: E402
from igf_art import dance, disco, glass, moon, pour, pour_plan, xmas_tree  # noqa: E402
from igf_common import (BEAT, CHANT1, CHANT2, CYAN, DAYS, GOLD, GREEN, HOOKS, INTRO, MAGENTA, NAVY, NEON, RAP, RED,  # noqa: E402
                        UV, VERSE1A, VERSE2, WHITE, cups, days, nights, rnd)

PREFIX = "igf_tree"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    big = H >= 70
    windows = []

    # 1. the moon climbs the tree
    bb = c.bars_in(*INTRO)
    a, b = (bb[-4] if len(bb) >= 4 else INTRO[0]), HOOKS[0][0]
    m = moon(s, 6 if big else 5)
    s.wash(a, b, (4, 6, 30), z=1, fade_in=0.5)
    s.pic(m, a, b - 0.3, cx, H + 7, to=(cx, 8), z=20)
    s.pic(m, b - 0.3, b, cx, 8, fade_out=0.3, z=20)
    s.twinkle(a, b, (WHITE, (255, 230, 160)), count=12, z=3)
    windows.append((a, b))

    # 2. hook 1: GOOD / NIGHT
    a, b = HOOKS[0]
    ns = nights(s, a, b)
    for n, t in enumerate(ns[:2]):
        word = ("GOOD", "NIGHT")[n % 2]
        key = vstack(s, word, (GOLD, WHITE)[n % 2], (RED, NAVY)[n % 2])
        w, h = s.size(key)
        t0, t1 = t - 0.7, min(t + 2.4, b)
        s.wash(t0, t1, (4, 6, 30), z=1, fade_in=0.2, fade_out=0.3)
        s.pic(key, t0, t0 + 0.5, cx, -h / 2, to=(cx, H / 2), z=30)
        s.pic(key, t0 + 0.5, t1, cx, H / 2, fade_out=0.3, z=30)
        for k, col in enumerate((GOLD, RED, NEON)):
            s.ring(t + k * 0.2, cx, 6, col, r=H * 0.5, width=3, dur=0.8, z=25)
        windows.append((t0, t1))

    # 3. chant 1: the mirror ball
    a = CHANT1[0] + 0.3
    b = a + 8 * 4 * BEAT if CHANT1[1] - a > 8 * 4 * BEAT else CHANT1[1] - 4
    r = 7 if big else 6
    s.wash(a, b, (14, 4, 40), z=1, fade_in=0.4, fade_out=0.4)
    beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(disco(s, r, k), p, q, cx, r + 2, z=20)
    for k, t in enumerate(c.bars_in(a, b)):
        s.sweep(t, t + 0.9, (CYAN, MAGENTA, NEON, UV)[k % 4], "top", z=10)
    s.twinkle(a, b, (CYAN, MAGENTA, NEON, WHITE), count=25, steps=10, z=3)
    # dancers under the ball (user 2026-12-18, ~1:35): a girl and a guy taking turns every 2 bars, shuffling (one
    # figure at a time - two side by side would wrap round the cone)
    bb = [a] + c.bars_in(a + 0.1, b - 0.1) + [b]
    turns = bb[::2] + ([b] if bb[::2][-1] != b else [])
    for k, (p, q) in enumerate(zip(turns, turns[1:])):
        dance(s, p, q, [cx + (-1 if k % 2 else 1) * 0.5], H - 1, "shuffle",
              (((NEON, MAGENTA), (CYAN, UV))[k % 2],), sy=2.0 if big else 1.5, z=26, female=k % 2 == 0,
              offset=k * 8)
    windows.append((a, b))

    # 4. verse 2: the glass fills
    a, b = VERSE2
    gw, gh = (15, 30) if big else (13, 22)
    gy = H - gh / 2 - 1
    s.wash(a, b, (24, 8, 18), z=1, fade_in=0.4, fade_out=0.4)
    bb = [a] + c.bars_in(a + 0.5, b - 0.5) + [b]
    pours, level = pour_plan(s, a, b)
    pour(s, pours, level, cx, round(H - gh - 1) - (17 if big else 10), H - gh - 1, gh, (10, 20) if big else (9, 13), GOLD)
    for k, (p, q) in enumerate(zip(bb, bb[1:])):
        half = [p] + c.beats_in(p + 0.1, q - 0.1) + [q]
        for j, (u, v) in enumerate(zip(half, half[1:])):
            s.pic(glass(s, gw, gh, level(v), GOLD, (k * 2 + j // 2) % 5 + 1), u, v, cx, gy, fade_in=0.4 if k == j == 0 else 0,
                  fade_out=0.4 if v == b else 0, z=20)
    for t in cups(s):
        if a <= t < b:
            s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
            s.twinkle(t, t + 1.2, (WHITE, GOLD), count=50, steps=8, z=25)
    windows.append((a, b))

    # 5. the weekdays
    a, b = DAYS
    ds = [(t, d) for t, d in days(s) if t < b]
    if ds:
        a = ds[0][0] - 0.3
        b2 = min(b, ds[-1][0] + 2.0)
        s.wash(a, b2, (8, 6, 30), z=1, fade_in=0.2, fade_out=0.3)
        for n, (t, d) in enumerate(ds):
            t1 = ds[n + 1][0] if n + 1 < len(ds) else b2
            key = vstack(s, d, (WHITE, NEON, CYAN, MAGENTA, GOLD, RED, GOLD)[n % 7], UV)
            w, h = s.size(key)
            s.pic(key, t, min(t + 0.15, t1), cx, -h / 2, to=(cx, H * 0.4), z=30)
            s.pic(key, min(t + 0.15, t1), t1, cx, H * 0.4, z=30)
            s.ring(t, cx, H * 0.4, (NEON, MAGENTA, CYAN)[n % 3], r=W * 0.8, width=2, dur=0.5, z=25)
        windows.append((a, b2))

    # 5b. a dancer on the tree (user 2026-12-18: more activity on the trees, "2 mins or so"): shuffle in the first
    # post-chorus, party moves through hook 2 (~2:00), the shuffle again through chant 2 and the rap; one figure front and centre (a 360 tree shows half its width),
    # drawn taller on the tall tree, a new outfit every 4 bars
    sy = 2.0 if big else 1.5
    outfits = ((NEON, MAGENTA), (CYAN, UV), (MAGENTA, NEON), (GOLD, UV))
    for (a, b), rt in (((VERSE1A[0] + 0.2, VERSE1A[1]), "shuffle"), ((HOOKS[1][0] + 0.2, HOOKS[1][1]), "party"),
                       ((CHANT2[0], RAP[1]), "shuffle")):
        dance(s, a, b, [cx], H - 1, rt, outfits, sy=sy, z=26)
        # behind the dancer (user 2026-12-18): a night backdrop with twinkle, snow falling in hook 2
        s.wash(a, b, (4, 4, 22), z=1, fade_in=0.4, fade_out=0.4)
        party = rt == "party"
        s.twinkle(a, b, (WHITE, GOLD, RED, GREEN) if party else (NEON, CYAN, MAGENTA, WHITE),
                  count=10 if party else 14, steps=30, z=3)
        if party:
            s.snow(a, b, count=8 if big else 6, speed=10, z=4)
        windows.append((a, b))

    # 6. the finale: fireworks on the last 'night's, then the lit Christmas tree
    a, b = HOOKS[-1]
    ns = nights(s, a, b)
    last = ns[-4:] if len(ns) >= 4 else ns
    if last:
        f0 = last[0] - 0.5
        s.wash(f0, end, (4, 6, 30), z=1, fade_in=0.3, fade_out=1.5)
        for n, t in enumerate(last):
            fy = 6 + 10 * rnd(t, 3)
            for k, col in enumerate(((GOLD, RED), (NEON, CYAN), (MAGENTA, WHITE), (RED, GOLD))[n % 4]):
                s.ring(t + k * 0.2, cx, fy, col, r=H * 0.45, width=3, dur=0.8, z=25)
            s.burst(t, t + 1.0, (GOLD, WHITE, RED), n=8, at=(cx, fy), z=22)
        t = last[-1] + 1.2
        tw, th = (17, 48) if big else (15, 34)
        s.show(xmas_tree(s, tw, th), t, end, cx, H - th / 2 - 1, enter="bottom", enter_s=0.6, exit="fade",
               exit_s=1.0, z=20)
        s.twinkle(t, end, (GOLD, WHITE, RED, NEON), count=25, steps=14, z=3)
        windows.append((f0, end))

    s.windows = windows
