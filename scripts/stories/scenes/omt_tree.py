"""One More Time - storybook scenes on the mega trees: the Christmas tree is a construction site (--overlay).

    python matrix_scenes.py stories/scenes/omt_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/omt_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

Objects stay at most ~half the tree wide; words are vertical letter stacks.
1. intro + groove: scaffolding goes up the tree one level per bar, caution tape at the foot; a crane hook lowers a
   gold star in the last bars and sets it on top as the vocal starts (a flash)
2. hook 2, first 4 'one more time's: the tree wears a hard hat (on top, bouncing on the beats); ONE / MORE / TIME
   drop down the middle under it, letter by letter
3. breakdown: the site at night - the work lamps go out one level at a time (coffee break), then all snap back on
   with a flash when the filtered vocal comes in; a beacon on top, snow
4. build, last 8 bars: caution stripes race up the tree, faster each 2 bars
5. final, last 8 bars to the end: the worker (gold vest) climbs the scaffold to the top and the tree lights up -
   green body, red / gold baubles, the star
(everything else is left to the shaders + omt_tree_layers.py)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import (BEAT, BREAKDOWN, BUILD, FILTERED, GOLD, GREEN, GROOVE, HIVIS, HOOKS, INTRO, ORANGE, RED,  # noqa: E402
                        WHITE, omt, rnd)
from omt_worker import HAT, HAT_D, MOVES, pin, worker  # noqa: E402

PREFIX = "omt_tree"
GREY, GREY_D = (150, 150, 165), (80, 80, 95)

# the hard hat, front view (user 2026-12-18: the first one was a flat half-oval) - domed shell, raised centre ridge,
# lit left / shaded right, a dark band and the peaked brim. 13 wide for the 28-wide tree, 16 for the 32-wide one.
HAT_ART = {
    1: """
....OOOOO....
...OOOYOOo...
..OLOOYOOoo..
..OLOOYOOoo..
.OLLOOYOOOoo.
.OOOOOYOOOoo.
.ddddddddddd.
BBBBBBBBBBBBB
.bbbbbbbbbbb.""",
    2: """
......OOOO......
....OOOYYOOo....
...OLOOYYOOoo...
..OLLOOYYOOOoo..
..OLLOOYYOOOoo..
.OLLOOOYYOOOOoo.
.OLOOOOYYOOOOoo.
.OOOOOOYYOOOOoo.
.dddddddddddddd.
BBBBBBBBBBBBBBBB
BBBBBBBBBBBBBBBB
.bbbbbbbbbbbbbb.""",
}
HAT_PAL = {"O": (255, 128, 0), "o": (205, 90, 0), "L": (255, 200, 110), "Y": (255, 165, 45), "d": (150, 60, 0),
           "B": (235, 110, 0), "b": (140, 55, 0)}


def hard_hat(s, k):
    rows = [r for r in HAT_ART[k].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in HAT_PAL:
                    d.point((x, y), fill=HAT_PAL[ch] + (255,))
    return s.drawn(f"omt_hardhat{k}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    CX = W // 2
    k = 2 if H >= 70 else 1
    end = c.duration - 0.2
    sw = 5 * k                   # scaffold half width
    lv = 7 * k                   # level height
    levels = max(3, (H - 8 * k) // lv)
    top_y = H - 1 - levels * lv

    def scaffold(n, lamps=None, on=None):
        """lamps = blink phase (alternate levels lit); on = how many levels (from the bottom) have both lamps lit."""
        def draw(d, im):
            for i in range(n + 1):
                y = H - 1 - i * lv
                d.line([CX - sw, y, CX + sw, y], fill=GREY + (255,))
            yt = H - 1 - n * lv
            for x in (CX - sw, CX + sw):
                d.line([x, yt, x, H - 1], fill=GREY + (255,))
            for i in range(n):        # cross braces
                y0, y1 = H - 1 - i * lv, H - 1 - (i + 1) * lv
                a, b = (CX - sw, CX + sw) if i % 2 else (CX + sw, CX - sw)
                d.line([a, y0, b, y1], fill=GREY_D + (255,))
            if lamps is not None or on is not None:
                for i in range(n):
                    if (on is not None and i < on) or (on is None and (i + lamps) % 2 == 0):
                        y = H - 1 - i * lv - lv // 2
                        d.rectangle([CX + sw + 1, y, CX + sw + k, y + k - 1], fill=ORANGE + (255,))
                        d.rectangle([CX - sw - k, y - 2, CX - sw - 1, y - 2 + k - 1], fill=HIVIS + (255,))
            pin(im)
        return s.drawn(f"omt_scaf{W}x{H}_{n}_{lamps}_{on}", W, H, draw)

    def tape(phase=0):
        def draw(d, im):
            for x in range(W):
                if ((x + phase) // (2 * k)) % 2 == 0:
                    d.rectangle([x, 0, x, 2 * k - 1], fill=HIVIS + (255,))
            pin(im)
        return s.drawn(f"omt_tape{W}_{phase}", W, 2 * k, draw)

    def star(col=GOLD):
        r = 3 * k
        pts = []
        import math
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((r + rr * math.cos(a), r + rr * math.sin(a)))
        return s.drawn(f"omt_star{k}_{col[0]}", 2 * r + 1, 2 * r + 1, lambda d, im: d.polygon(pts, fill=col + (255,)))

    windows = []

    # 1. intro + groove: scaffold rises a level per bar, a crane lowers the star
    a, b = INTRO[0] + 0.3, HOOKS[0][0] + 1.2
    s.wash(a, b, (8, 8, 18), z=1, fade_in=1.0)
    bars = c.bars_in(a, HOOKS[0][0])
    s.pic(tape(0), a, b, W / 2, H - k, fade_in=1.0, z=14)
    for i, t in enumerate(bars[:levels]):
        t2 = bars[i + 1] if i + 1 < min(levels, len(bars)) else b
        s.pic(scaffold(i + 1), t, t2, W / 2, H / 2, z=10)
        s.ring(t, CX, H - 1 - (i + 1) * lv, HIVIS, r=6 * k, width=1, dur=0.35)
    star_t0 = bars[max(0, len(bars) - 4)] if bars else a
    land = HOOKS[0][0]
    sk = star()
    hook_x = CX
    s.glide(sk, [(star_t0, hook_x, -4 * k), (land, hook_x, top_y - 3 * k)], z=20)
    cable = s.drawn(f"omt_cable{H}", 1, H, lambda d, im: d.line([0, 0, 0, H - 1], fill=GREY_D + (255,)))
    s.glide(cable, [(star_t0, hook_x, -H / 2 - 4 * k - 3 * k), (land, hook_x, top_y - 3 * k - 3 * k - H / 2)], z=19)
    s.wash(land, land + 0.2, WHITE, z=3, fade_out=0.15)
    s.pic(sk, land, b, CX, top_y - 3 * k, fade_out=0.6, z=20)
    windows.append((a, b))

    # 2. hook 2: ONE / MORE / TIME drop down the middle, letter by letter
    ha, hb = HOOKS[1]
    hits = omt(s, ha, hb)[:4]
    if hits:
        a2 = hits[0] - 0.1
        b2 = min(hb, (hits[-1] + 3.0))
        s.wash(a2, b2, (10, 6, 30), z=1, fade_in=0.2, fade_out=0.3)
        hat = hard_hat(s, k)
        hat_h = s.size(hat)[1]
        ws = c.words
        for t in hits:
            i = next(j for j, (w, st, _) in enumerate(ws) if abs(st - t) < 1e-6)
            trio = ws[i:i + 3]
            for j, (w, st, en) in enumerate(trio):
                word = ("ONE", "MORE", "TIME")[j]
                nxt = trio[j + 1][1] if j + 1 < len(trio) else en + 0.5
                col = (HIVIS, ORANGE, WHITE)[j]
                lh = 7 * k
                y0 = (hat_h + 2 + H) / 2 - len(word) * lh / 2 + lh / 2       # centred below the hat
                for li, ch in enumerate(word):
                    key = s.word(ch, col, font=6, scale=k, shade=(60, 20, 10))
                    s.pic(key, st + li * 0.05, max(st + li * 0.05 + 0.1, nxt), CX, y0 + li * lh, z=30)
        # the tree wears the hard hat: on top, where the cone is narrow (user 2026-12-18: at the foot of the 360 tree
        # it spread into a flat striped arc); it drops on from above and bounces on the beats
        s.show(hat, a2, b2, CX, hat_h / 2 + 2 * k, enter="top", exit="fade", hits=c.beats_in(a2 + 0.3, b2 - 0.4),
               amp=k, z=25)
        windows.append((a2, b2))

    # 3. breakdown: the site at night - every work lamp lit, then they go out one level at a time from the top
    # (the crew's coffee break); when the filtered vocal comes in they all snap back on together, with a flash
    a3, b3 = BREAKDOWN
    fb = c.bars_in(FILTERED[0] - 0.1, FILTERED[1])
    b3x = fb[2] if len(fb) > 2 else FILTERED[0] + 8 * BEAT
    s.wash(a3, b3x, (6, 4, 22), z=1, fade_in=0.8, fade_out=0.8)
    bars3 = c.bars_in(a3, b3)
    n_off = levels
    first_off = len(bars3) // 4                    # a quarter of the way in
    step = max(1, (len(bars3) - first_off - 2) // n_off)
    marks = [a3] + [bars3[min(len(bars3) - 1, first_off + j * step)] for j in range(n_off)] + [b3]
    for j, (p, q) in enumerate(zip(marks, marks[1:])):
        s.pic(scaffold(levels, on=levels - j), p, q, W / 2, H / 2, z=10)
    s.pic(scaffold(levels, on=levels), b3, b3x, W / 2, H / 2, fade_out=0.5, z=10)
    s.wash(b3, b3 + 0.2, WHITE, z=3, fade_out=0.15)
    beacon = s.drawn(f"omt_beacon{k}", 3 * k, 2 * k, lambda d, im: d.rectangle([0, 0, 3 * k - 1, 2 * k - 1],
                                                                               fill=ORANGE + (255,)))
    for t in c.bars_in(a3, b3x):
        s.pic(beacon, t, t + BEAT, CX, top_y - k, fade_out=BEAT * 0.8, z=22)
        s.ring(t, CX, top_y - k, ORANGE, r=8 * k, width=1, dur=0.5)
    s.snow(a3, b3, count=8, speed=8, z=6)
    windows.append((a3, b3x))

    # 4. build: caution stripes race up the tree, faster each 2 bars
    bb = c.bars_in(*BUILD)
    a4 = bb[-8] if len(bb) >= 8 else BUILD[0]
    b4 = BUILD[1]
    period = 4 * k

    def stripes(ph):
        def draw(d, im):
            for y in range(H):
                for x in range(W):
                    if ((x + y + ph) // (2 * k)) % 2 == 0:
                        im.putpixel((x, y), HIVIS + (255,))
                    else:
                        im.putpixel((x, y), (16, 16, 16, 255))
        return s.drawn(f"omt_stripes{W}x{H}_{ph}", W, H, draw)

    t = a4
    n = 0
    while t < b4 - 0.01:
        rate = 1 + int((t - a4) / (4 * BEAT * 2))        # 1, 2, 3, 4 steps per beat
        dt = BEAT / (1 + rate)
        s.pic(stripes(n % period), t, min(b4, t + dt), W / 2, H / 2, z=10)
        t += dt
        n += 1
    windows.append((a4, b4))

    # 5. final: the worker climbs the scaffold, the tree lights up
    fa, fz = HOOKS[-1]
    fb = c.bars_in(fa, fz)
    a5 = fb[-8] if len(fb) >= 8 else fa
    b5 = end
    fh = 18 if k == 1 else 24          # <= ~half the tree wide (sprite width = 2/3 of its height)
    s.wash(a5, b5, (4, 30, 10), z=1, fade_in=0.5, fade_out=1.0)
    s.pic(scaffold(levels), a5, fz, W / 2, H / 2, fade_out=0.5, z=10)
    climb = c.beats_in(a5, fz - 2 * BEAT)
    for i, t in enumerate(climb):
        t2 = climb[i + 1] if i + 1 < len(climb) else fz - 2 * BEAT
        f0, f1 = i / max(1, len(climb)), (i + 1) / max(1, len(climb))
        y0 = H - fh / 2 - 1 - f0 * (H - fh - top_y)
        y1 = H - fh / 2 - 1 - f1 * (H - fh - top_y)
        key = f"omt_tw{fh}_{('hands_up', 'hands_up2')[i % 2]}_gold{i % 3}"
        key = s.image(key, worker(("hands_up", "hands_up2")[i % 2], fh, "gold", frame=i % 3))
        s.pic(key, t, t2, CX, y0, to=(CX, y1), z=24)
    # on top: star jumps, the star appears, tree lights
    yt = top_y + fh / 2 - 2 * k
    tops = MOVES["star"]
    bt = c.beats_in(fz - 2 * BEAT, b5)
    for i, t in enumerate(bt):
        t2 = bt[i + 1] if i + 1 < len(bt) else b5
        key = f"omt_tw{fh}_{tops[i % 2]}_gold{i % 3}"
        key = s.image(key, worker(tops[i % 2], fh, "gold", frame=i % 3))
        s.pic(key, t, t2, CX, yt, fade_out=1.0 if i == len(bt) - 1 else 0, z=24)
    s.wash(fz - 2 * BEAT, fz - 2 * BEAT + 0.25, WHITE, z=3, fade_out=0.2)
    s.pic(sk, fz - 2 * BEAT, b5, CX, max(3 * k, top_y - fh // 2 - 2 * k), fade_out=1.0, z=26)
    s.twinkle(fz - 2 * BEAT, b5, (RED, GOLD, WHITE, GREEN), count=18, z=4)
    windows.append((a5, b5))

    s.windows = windows
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
