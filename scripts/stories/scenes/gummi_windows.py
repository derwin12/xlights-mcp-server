"""Gummibar 'Ring The Bells' - the three windows, each its own story.

    python matrix_scenes.py stories/scenes/gummi_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/gummi_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/gummi_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1  THE CANDY JAR: a candy cane swaying in the verses, a lollipop spinning in the hooks (colour per hook),
           gumdrops piling up a candy per 'jump' in the pre-choruses, snowflakes in the bridge
  Upper-3  THE PRESENT: a present hopping on every 'jump'; on each hook start and every 'ding' the lid pops and
           rainbow sparks fly out; in the bridge it turns into a snowman
  Seeds    THE TREE: a Christmas tree in the window, a bauble lit per bar, the star on 'star', twinkling on
           'twinkle'; hooks: the gold bell swings in front of it on the beats with rings on 'ding'; the bridge: a sled
           crossing the window on 'slide', snowflakes; pre-choruses: the rainbow dance floor
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gummi_common as C  # noqa: E402
from gummi_common import (CYAN, GOLD, GREEN, ICE, LEMON, ORANGE, PINK, PURPLE, RAINBOW, RED, WHITE, bars, beats,
                          bell, cane, dance_floor, first, frames, gumdrop, hop, lollipop, part, present, sled,
                          snowflake, snowman, star5, sway, swing_line, times, xtree)  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
WHICH = "u1" if "Upper-1" in M else "u3" if "Upper-3" in M else "seeds"
PREFIX = f"gummi_win_{WHICH}"


def frame_border(s, a, b, col):
    W, H = s.W, s.H
    k = s.drawn(f"g_wf{W}x{H}{col[0]}{col[1]}{col[2]}", W, H,
                lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=col + (255,)))
    s.pic(k, a, b, W / 2, H / 2, z=40, fade_in=0.3, fade_out=0.3)


def candy_jar(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        frame_border(s, a, b, col[0])
        if kind in ("intro", "verse", "outro"):
            sway(s, cane(s, 7, 20), a, b, X, H / 2 + 1, amp=1, every=2, z=20)
            s.twinkle(a, b, (col[0], WHITE), count=3, z=1)
        elif kind == "chorus":
            cc = (RED, WHITE) if name == "ch1" else (PINK, WHITE) if name == "ch2" else (GREEN, LEMON)
            frames(s, lambda k: lollipop(s, 11, k / 12, cc), a, b, X, H / 2, step=0.08, z=20)
            for t in C.hooks(s, a, b):
                s.ring(t, X, 6, col[1], r=14, width=1, dur=0.5, z=22)
        elif kind == "pre":
            jumps = times(s, "jump", a, b) + times(s, "can", a, b)
            pile = [(t, k) for k, t in enumerate(sorted(jumps))]
            for t, k in pile[:10]:
                gk = gumdrop(s, 5, RAINBOW[k % len(RAINBOW)])
                x = 3 + (k % 3) * 3.5
                y = H - 3 - (k // 3) * 4
                s.pic(gk, t, t + 0.25, x, -3, to=(x, y), z=20)
                s.pic(gk, t + 0.25, b, x, y, z=20)
        elif kind == "bridge":
            s.snow(a, b, count=4, speed=8, z=2)
            sway(s, snowflake(s, 9, ICE), a, b, X, H / 2, amp=1, every=2, z=20)


def gift_box(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        frame_border(s, a, b, col[1])
        py = H - 8
        if kind == "bridge":
            s.snow(a, b, count=4, speed=8, z=2)
            sway(s, snowman(s, 20), a, b, X, H - 11, amp=1, every=2, z=20)
            continue
        box = present(s, 13, 12, col[0], LEMON if col[0] != LEMON else RED)
        pops = sorted(set([t for t in C.DROPS if a - 0.05 <= t < b] + times(s, "ding", a, b) +
                          times(s, "bells", a, b))) if kind == "chorus" else []
        jumps = times(s, "jump", a, b) + times(s, "up", a, b)
        marks = [a] + [t for t in pops] + [b]
        for p, q in zip(marks, marks[1:]):
            if p in pops:
                op = present(s, 13, 12, col[0], LEMON if col[0] != LEMON else RED, 1.0)
                m = min(q, p + 0.4)
                s.pic(op, p, m, X, py, z=20)
                for j, rc in enumerate(RAINBOW[::2]):
                    s.morph(p, p + 0.5, ((X, py - 5), (X, py - 5)), ((2 + j * 4, 1), (2 + j * 4, 1)), [rc, WHITE],
                            head=2, duration=60, z=22)
                p = m
            if q - p > 0.05:
                hop(s, box, p, q, X, py, [t for t in jumps if p <= t < q], height=5, z=20)
        s.twinkle(a, b, (col[0], col[1]), count=3, z=1)


def tree_window(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    tw, th = 22, 32
    ty = H - th / 2 - 1
    st_t = first(s, "star", 45, 60, 51.46)
    nbar = 0
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        frame_border(s, a, b, col[0])
        if kind == "pre":
            frames(s, lambda k: dance_floor(s, W, 14, k, tile=5), a, b, X, H - 7, step=60 / 144, z=3)
            rb = beats(s, a, b)
            for k, t in enumerate(rb):
                rc = RAINBOW[k % len(RAINBOW)]
                s.morph(t, t + 0.45, ((0, H - 15), (W - 1, H - 15)), ((0, 0), (W - 1, 0)), [rc, rc], head=2,
                        duration=70, z=4)
            continue
        if kind == "bridge":
            s.snow(a, b, count=8, speed=10, z=2)
            hill = s.drawn(f"g_whill{W}x{H}", W, 8, lambda d, im: d.rectangle([0, 0, W - 1, 7],
                                                                               fill=(225, 235, 255, 255)))
            s.pic(hill, a, b, X, H - 4, z=3)
            sk = sled(s, 12)
            for t in times(s, "slide", a, b)[:3] + times(s, "whee", a, b):
                s.pic(sk, t, t + 1.0, -7, H - 11, to=(W + 7, H - 11), z=20)
            t = first(s, "snowflakes", a, b, 112.95)
            for j in range(3):
                s.pic(snowflake(s, 9, (WHITE, ICE, CYAN)[j]), t + j * 0.2, t + 3.0, 5 + j * 9, -5,
                      to=(5 + j * 9, 8 + j * 7), z=22, fade_out=0.4)
            continue
        bb = [a] + bars(s, a + 0.3, b) + [b]
        for i, (p, q) in enumerate(zip(bb, bb[1:])):
            nbar += 1
            lit = min(1.0, 0.15 + nbar / 40)
            s.pic(xtree(s, tw, th, lit, star=p >= st_t or kind == "chorus", phase=nbar), p, q, X, ty, z=8)
        if kind == "chorus":
            sway(s, bell(s, 12), a, b, X, 9, amp=2, every=2, z=24)
            for t in times(s, "ding", a, b) + times(s, "bells", a, b):
                s.ring(t, X, 14, LEMON, r=24, width=2, dur=0.5, z=23)
        if name == "v2":
            s.pic(star5(s, 7), st_t - 1.0, st_t, 3, H - 4, to=(X, ty - th / 2 + 2), z=26)
            s.ring(st_t, X, ty - th / 2 + 2, GOLD, r=20, width=2, dur=0.6)
            for t in times(s, "twinkle", a, b):
                s.twinkle(t, t + 1.0, (LEMON, WHITE, CYAN, PINK), count=40, steps=8, z=9)
        s.twinkle(a, b, (WHITE, LEMON), count=3, z=1)


def build(s):
    {"u1": candy_jar, "u3": gift_box, "seeds": tree_window}[WHICH](s)
