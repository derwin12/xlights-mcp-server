"""Teknova 'Popcorn 2k18' - the two upper windows and Matrix Seeds (one file, the story picks by size).

    python matrix_scenes.py stories/scenes/popcorn_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/popcorn_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/popcorn_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - stringing the garland: a thread hangs down the window; on every note a piece of popcorn (every 3rd a
  cranberry) drops onto it and the string grows up from the bottom; it starts again each song part; the outro keeps
  a full string with a star on top.
Upper-3 (17x27) - the pot on the stove: the lid hops on the beats in the builds, flies off on each drop and popcorn
  pops out on the notes; the breaks simmer with steam; a Santa hat on the lid at the end.
Seeds (28x27; 28x41 prod) - the big striped bucket: pieces rain into it on the notes and the heap rises through each
  drop; the breaks drizzle butter; a red bow on the bucket at the end. Centres itself in a taller window.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import (BREAKS, BUILDS, BUTTER, DEEP, DROPS, GOLD, GREEN, INTRO, NIGHT, OUTRO, RED,  # noqa: E402
                            WHITE, art, piece, popfly, pops, rnd, stripes_bg)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "popcorn_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def parts(s):
    end = s.cues.duration - 0.2
    marks = sorted({INTRO[0] + 0.4, *[t for p in DROPS + BREAKS + BUILDS for t in p], OUTRO[0], end})
    return [(a, b) for a, b in zip(marks, marks[1:]) if b - a > 1]


def string(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    s.wash(0, end, NIGHT, z=0)
    s.pic(s.drawn(f"pc_thread{H}", 1, H, lambda d, im: d.line([(0, 0), (0, H - 1)], fill=(150, 150, 160, 255))),
          0.4, end, cx, H / 2, fade_in=1.0, fade_out=1.0, z=5)
    berry = art(s, "cranberry")
    for a, b in parts(s):
        if a >= OUTRO[0]:
            break
        notes = pops(s, a, b) or c.beats_in(a, b)
        notes = notes[:max(1, (H - 2) // 3)]
        for i, t in enumerate(notes):
            y = H - 2 - i * 3
            key = berry if i % 3 == 2 else piece(s, i)
            s.glide(key, [(t - 0.4, cx, -3), (t, cx, y)], z=20)
            s.pic(key, t, b, cx, y, fade_out=0.3, z=20)
    a = OUTRO[0]
    for i in range((H - 6) // 3):
        y = H - 2 - i * 3
        s.pic(berry if i % 3 == 2 else piece(s, i), a, end, cx, y, fade_in=0.5, fade_out=1.5, z=20)
    s.show(art(s, "star"), a, end, cx, 3, enter="top", exit="fade", exit_s=1.5, z=22)
    s.windows = [(0.0, end)]


def pot(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    s.wash(0, end, NIGHT, z=0)
    s.pic(art(s, "flame"), 0.4, end, cx, H - 1, fade_in=1.0, fade_out=1.0, z=5)
    s.pic(art(s, "pot"), 0.4, end, cx, H - 5, fade_in=1.0, fade_out=1.0, z=10)
    lid, lid_y = art(s, "lid"), H - 9
    for a, b in parts(s):
        drop = any(abs(a - d[0]) < 0.1 for d in DROPS)
        brk = any(abs(a - d[0]) < 0.1 for d in BREAKS)
        if drop:
            s.glide(lid, [(a, cx, lid_y), (a + 0.4, cx - 4, 2), (a + 0.9, -6, 8)], z=12)
            for t in sorted(set(pops(s, a, b)) | set(c.beats_in(a + 0.5, b))):
                popfly(s, t, cx, H - 9, up=16, spread=7, dur=1.1, z=20)
        else:
            hits = c.beats_in(a + 0.3, b - 0.3) if not brk else []
            s.show(lid, a, b, cx, lid_y, enter="top", enter_s=0.4, exit=None, hits=hits, amp=2, z=12)
            if brk or a < 1:
                for i, t in enumerate(c.beats_in(a, b)[::2]):
                    x = cx + (-3, 3)[i % 2]
                    s.glide(art(s, "pc1"), [(t, x, H - 12), (t + 1.2, x + (-1, 1)[i % 2], H - 20)], z=8)
    s.show(art(s, "santa"), OUTRO[0], end, cx + 1, lid_y - 3, enter="top", exit="fade", exit_s=1.5, z=13)
    s.windows = [(0.0, end)]


def bucket(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    top = (H - 27) // 2

    def Y(v):
        return top + v
    s.wash(0, end, NIGHT, z=0)
    bw, bh = 18, 13

    def draw_bucket(d, im):
        for x in range(bw):
            col = (200, 15, 25) if (x // 3) % 2 == 0 else (245, 240, 230)
            inset = 0
            d.line([(x, 0), (x, bh - 1)], fill=col + (255,))
        for y in range(bh):           # taper: cut the lower corners
            cut = y * 2 // bh
            for x in list(range(cut)) + list(range(bw - cut, bw)):
                im.putpixel((x, y), (0, 0, 0, 0))
    bk = s.drawn("pc_bucket", bw, bh, draw_bucket)
    s.pic(bk, 0.4, end, cx, Y(26 - bh / 2), fade_in=1.0, fade_out=1.0, z=10)
    rim = Y(26 - bh)
    for a, b in DROPS:
        notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a, b)[::2]))
        for n, t in enumerate(notes):
            x = cx + (rnd(t) - 0.5) * (bw - 4)
            s.glide(piece(s, n), [(t - 0.5, x, Y(-3)), (t, x, rim - 1)], z=12)
        steps = c.bars_in(a, b)[::2]
        for i, t in enumerate(steps):
            lvl = min(9, 1 + i)
            heap = s.drawn(f"pc_bheap{lvl}", bw - 2, lvl, lambda d, im, lvl=lvl: [
                d.point((x, y), fill=((255, 250, 230) if (x * 7 + y * 3) % 5 else (255, 200, 40)) + (255,))
                for x in range(bw - 2) for y in range(lvl) if y > 0 or x % 2 == 0])
            nxt = steps[i + 1] if i + 1 < len(steps) else b
            s.pic(heap, t, nxt, cx, rim - lvl / 2 + 0.5, z=9)
    for a, b in BREAKS:
        for i, t in enumerate(c.beats_in(a, b)):
            x = cx + (rnd(t, 3) - 0.5) * (bw - 6)
            s.pic(s.drawn("pc_drip", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(255, 200, 40, 255))),
                  t, t + 0.8, x, Y(0), to=(x, rim), z=13)
    bow = s.drawn("pc_bow", 7, 4, lambda d, im: (d.polygon([(0, 0), (3, 2), (0, 3)], fill=(230, 20, 30, 255)),
                                                 d.polygon([(6, 0), (3, 2), (6, 3)], fill=(230, 20, 30, 255)),
                                                 d.point((3, 2), fill=(255, 200, 40, 255))))
    s.show(bow, OUTRO[0], end, cx, Y(26 - bh / 2), enter="pop", exit="fade", exit_s=1.5, z=14)
    s.twinkle(OUTRO[0], end, (RED, GREEN, GOLD), count=5, z=2)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        string(s)
    elif s.W == 17 or "Upper-3" in m:
        pot(s)
    else:
        bucket(s)
