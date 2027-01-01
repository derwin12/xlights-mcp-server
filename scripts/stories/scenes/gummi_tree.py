"""Gummibar 'Ring The Bells' - moments on the mega trees (--overlay, over the shaders; the shader is cut only in the
windows that need a dark backdrop). Words as stacked letters, objects at most ~half the tree wide. On the super
mega tree (75 high) the characters, letters and pictures are drawn up to 2x taller (same width; user 2026-12-16).

    python matrix_scenes.py stories/scenes/gummi_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/gummi_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro  dark: rainbow string lights hang across the tree one by one, stars twinkle, the gold bell slides up
  v1     a gingerbread man jumps at the foot of the tree on every 'jump', rainbow bars climb on the bars;
         on 'ring' / 'bells' the gold bell drops in and rocks
  hooks  each hook start: white flash, rainbow rings out of the base; R-I-N-G stacked on 'ring', the bell rocking
         with rings on each 'bells' / 'ding'; between them the swing line per beat
  v2     a gold star climbs to the top on 'star' (touch the star), twinkles on 'twinkle', lollipops sway
  pre    up-arrows climbing faster into the hook, dark for the last half beat
  br     snowflakes fall, a sled slides down the tree on 'slide', 'whee' rings, snowflakes burst on 'snowflakes'
  ch3    fireworks bursting up the tree on every other beat
  outro  the gold star on top, a rainbow twinkle fading out
"""
import random
import sys

from PIL import Image
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gummi_common as C  # noqa: E402
from gummi_common import (CYAN, GOLD, GREEN, ICE, LEMON, ORANGE, PINK, PURPLE, RAINBOW, RED, WHITE, bars, beats,
                          bell, first, frames, gingerbread, jumper, lollipop, part, rainbow_rise, sled, snowflake,
                          star5, string_lights, sway, swing_line, times, up_arrows)  # noqa: E402

PREFIX = "gummi_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    end = c.duration - 0.2
    big = W >= 30
    wins = []

    def stack(word, cols):
        keys = [s.word(ch, cols[0], font=6, shade=cols[1]) for ch in word]
        ws = [s.size(k) for k in keys]
        gap = 1
        hh = sum(h for _, h in ws) + gap * (len(ws) - 1)
        ww = max(w for w, _ in ws)

        def draw(d, im):
            y = 0
            for k, (w, h) in zip(keys, ws):
                im.alpha_composite(s.images[k], (round((ww - w) / 2), y))
                y += h + gap
        return s.drawn(f"g_stk_{word}_{cols[0][0]}{cols[1][2]}{cols[1][1]}", ww, hh, draw)

    tall = 2.0 if H >= 70 else 1.0                        # the super mega tree (75 high): characters up to 2x taller

    def T(key):
        """The picture stretched up to 2x taller on the super tree (same width: half the tree stays the limit)."""
        w, h = s.size(key)
        nh = min(round(h * tall), H - 2)
        if nh <= h:
            return key
        return s.drawn(f"{key}_t{nh}", w, nh,
                       lambda d, im: im.alpha_composite(s.images[key].resize((w, nh), Image.NEAREST)))

    def hgt(key):
        return s.size(T(key))[1]

    def jump(gh, a, b, y_floor, hits, height):
        """jumper() with the tall gingerbread: arms up on each hit, down when landed; feet on y_floor."""
        up, dn = T(gingerbread(s, gh, "up")), T(gingerbread(s, gh, "down"))
        y = y_floor - s.size(dn)[1] / 2
        pts = [t for t in hits if a <= t < b - 0.05]
        if not pts or pts[0] > a + 0.05:
            s.pic(dn, a, pts[0] if pts else b, X, y, z=26)
        for i, p in enumerate(pts):
            q = pts[i + 1] if i + 1 < len(pts) else b
            m = p + min(0.2, (q - p) / 2)
            s.pic(up, p, m, X, y, to=(X, y - height), z=26)
            n = min(q, m + 0.2)
            s.pic(up, m, n, X, y - height, to=(X, y), z=26)
            if q - n > 0.02:
                s.pic(dn, n, q, X, y, z=26)

    bw = 14 if big else 12
    bh = hgt(bell(s, bw))

    def bell_ding(t, y, dur=0.9):
        """The bell rocking: tilt left / right / left, rings out of the mouth."""
        for j, tl in enumerate((-2, 2, -1, 1, 0)):
            p = t + j * dur / 5
            s.pic(T(bell(s, bw, tl)), p, p + dur / 5, X, y, z=32)
        s.ring(t, X, y + bh * 0.4, LEMON, r=W * 0.9, width=2, dur=0.6, z=31)
        s.ring(t + 0.12, X, y + bh * 0.4, PINK, r=W * 0.9, width=1, dur=0.6, z=30)

    def drop_hit(t):
        s.wash(t - 0.025, t + 0.12, WHITE, z=45, fade_out=0.08)
        for j, col in enumerate((RED, LEMON, GREEN, CYAN, PURPLE)):
            s.ring(t + j * 0.09, X, H - 2, col, r=H * 0.9, width=2, dur=0.7, z=40 - j)

    # ---------------- intro: string lights hang one by one, the bell rises
    a, b = part("intro")
    rows = 5
    for i in range(rows):
        p = a + 0.4 + i * 0.9
        y = 4 + i * (H - 10) / rows
        frames(s, lambda k: string_lights(s, W, k, sag=3), p, b, X, y, step=0.42, z=18)
    s.twinkle(a + 0.3, b, (LEMON, WHITE), count=10, z=12)
    s.pic(T(bell(s, bw)), b - 2.2, b - 0.2, X, H + bh / 2 + 1, to=(X, max(Y(0.35), bh / 2 + 1)), z=30)
    wins.append((0.0, b))

    # ---------------- v1: the jumping gingerbread man, rainbow bars, the bell on 'ring' / 'bells'
    a, b = part("v1")
    gh = (20 if tall > 1 else 22) if big else 16       # 20 high = 16 wide (the front of the tree)
    jumps = times(s, "jump", a, b) + times(s, "up", a, b) + times(s, "down", a, b)
    jump(gh, a + 0.2, b - 0.2, H - 1, sorted(jumps), H * 0.15)
    rainbow_rise(s, a, b, every=4, head=2, z=11)
    for t in times(s, "ring", a, b) + times(s, "bells", a, b):
        bell_ding(t, max(Y(0.3) if tall == 1 else Y(0.22), bh / 2 + 1))

    # ---------------- hooks
    for t in C.DROPS:
        drop_hit(t)
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        col = C.COLS[name]
        busy = []
        for t in times(s, "ring", a, b):
            q = min(b, t + 1.5)
            s.show(T(stack("RING", (WHITE, col[0]))), t, q, X, Y(0.5), enter="bottom", enter_s=0.2, exit="top",
                   exit_s=0.2, z=34)
            wins.append((t, q))
            busy.append((t, q))
        for t in times(s, "bells", a, b) + times(s, "ding", a, b):
            if any(p <= t < q for p, q in busy):
                continue
            bell_ding(t, Y(0.4), dur=0.45)
        free = [(p, q) for p, q in zip([a] + [q for _, q in busy], [p for p, _ in busy] + [b]) if q - p > 1]
        for p, q in free:
            swing_line(s, p, q, (WHITE, col[1], col[0]), head=4, z=12)
    a, b = part("ch3")
    rnd = random.Random(7)
    for t in beats(s, a + 0.8, b - 1)[::2]:
        y = rnd.uniform(6, H * 0.55)
        x = X + rnd.uniform(-4, 4)
        s.morph(t - 0.45, t, ((x, H - 1), (x, H - 1)), ((x, y), (x, y)), [WHITE, GOLD], head=2, duration=60, z=27)
        s.ring(t, x, y, rnd.choice(RAINBOW), r=W * 0.6, width=1, dur=0.8, z=28)

    # ---------------- v2: star to the top on 'star', twinkle, lollipops
    a, b = part("v2")
    st_t = first(s, "star", a, b, 51.46)
    sk = T(star5(s, 11 if big else 9))
    sy = max(5, s.size(sk)[1] / 2 + 1)
    s.pic(sk, st_t - 1.6, st_t, X, H + sy, to=(X, sy), z=30)
    s.ring(st_t, X, sy, GOLD, r=W, width=2, dur=0.6)
    s.pic(sk, st_t, b - 0.3, X, sy, z=30, fade_out=0.4)
    for t in times(s, "twinkle", a, b):
        s.twinkle(t, t + 1.0, (LEMON, WHITE, CYAN), count=30, steps=10, z=14)
    lw = 10 if big else 8
    lk = lambda k: lollipop(s, lw, k / 12, (PINK, WHITE) if k % 24 < 12 else (GREEN, WHITE))   # noqa: E731
    t1 = first(s, "twinkle", a, b, 57.4) + 2.0
    frames(s, lambda k: T(lk(k)), t1, b - 0.5, X, Y(0.55), step=0.1, z=24)
    swing_line(s, a, b, (C.COLS["v2"][0], WHITE), head=3, z=12, hits=bars(s, a, b))

    # ---------------- pre-choruses: arrows climbing faster, dark before the hook
    def climb(a, b):
        cw = 14 if big else 12
        pts = beats(s, a, b)
        for i, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
            n = 1 + (i * 3) // max(1, len(pts))
            key = up_arrows(s, cw, n, RAINBOW[i % len(RAINBOW)])
            ah = s.size(key)[1]
            y = H - ah / 2 - (i % 5) * (H - ah) / 5
            s.pic(key, p, q, X, y, z=26)
    for name in ("pre1", "pre2"):
        a, b = part(name)
        hook = C.DROPS[1] if name == "pre1" else C.DROPS[2]
        climb(max(a, hook - 7.0), hook - 0.3)
        wins.append((hook - 0.3, hook))
        jumps = times(s, "jump", a, hook - 7.0)
        if jumps:
            jump(gh, a + 0.1, hook - 7.0, H - 1, jumps, H * 0.12)

    # ---------------- bridge: sled down the snowy tree, snowflakes
    a, b = part("br")
    s.snow(a, b, count=10, speed=12, z=13)
    sl_t = first(s, "slide", a, b, 103.47)
    swk = T(sled(s, 14 if big else 12))
    so = s.size(swk)[1] / 2 + 1
    for k, t in enumerate(times(s, "slide", a, b)[:3]):
        s.pic(swk, t, t + 1.2, X + (k - 1) * 3, -so, to=(X + (k - 1) * 3, H + so), z=28)
    wh = first(s, "whee", a, b, 107.56)
    s.pic(swk, wh, wh + 1.0, X, -so, to=(X, H + so), z=28)
    s.ring(wh + 1.0, X, H - 2, WHITE, r=W, width=2, dur=0.5)
    sf = first(s, "snowflakes", a, b, 112.95)
    fk = T(snowflake(s, 11 if big else 9, ICE))
    fo = s.size(fk)[1] / 2 + 1
    for j, (dx, fy) in enumerate(((-0.25, 0.25), (0.25, 0.4), (-0.2, 0.55), (0.2, 0.7), (0.0, 0.85))):
        x = X + dx * W
        s.pic(fk, sf + j * 0.2, sf + 3.0, x, -fo, to=(x, min(H * fy, H - fo)), z=26, fade_out=0.5)
    for t in times(s, "left", a, b) + times(s, "right", a, b):          # left-left-left / right-right-right
        side = -1 if t < 117.5 else 1
        x0, x1 = (W - 1, 0) if side < 0 else (0, W - 1)
        s.morph(t, t + 0.35, ((x0, 0), (x0, H - 1)), ((x1, 0), (x1, H - 1)), [CYAN, WHITE, CYAN], head=3,
                duration=80, z=20)
    for t in times(s, "clap", a, b):
        s.wash(t, t + 0.15, WHITE, z=36, fade_out=0.1)
    wg = times(s, "wiggle", a, b)
    for k, t in enumerate(wg):
        s.ring(t, X, Y(0.5), RAINBOW[k * 2 % len(RAINBOW)], r=W * 0.7, width=2, dur=0.5)
    wins.append((sl_t, b))

    # ---------------- outro: the star on top
    a, b = part("outro")
    sk = T(star5(s, 11 if big else 9))
    sy = max(5, s.size(sk)[1] / 2 + 1)
    s.pic(sk, a, a + 1.5, X, H + sy, to=(X, sy), z=30)
    s.pic(sk, a + 1.5, end, X, sy, z=30, fade_out=1.5)
    s.twinkle(a, end, RAINBOW[:6], count=16, z=13)
    m = first(s, "merry", 150, 157, 153.43)
    for j, col in enumerate((RED, GREEN, LEMON, PINK)):
        s.ring(m + j * 0.15, X, Y(0.4), col, r=H * 0.7, width=2, dur=0.8, z=29 - j)

    s.windows = sorted(wins)
