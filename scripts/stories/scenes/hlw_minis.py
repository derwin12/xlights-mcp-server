"""'This Is Halloween' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: Halloween Town's citizens
crossing from one window to the other, a new cast every song part, on purple / green night backdrops.

    python matrix_scenes.py stories/scenes/hlw_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro       bats stream across both windows under a crescent of moon light
  verse 1     a black cat (left) and a jack-o'-lantern (right); the cat hops on each 'halloween'
  hook runs   a ghost flies from one window to the other on each 'halloween'; both windows flash toxic green on 'scream'
  verse 2     a spider drops into each window on the beats from 'spiders', cobwebs in the outer corners
  pre         a lantern in each window swings on the beats, the moon rises behind on 'moon'
  verse 3     Oogie's dice tumble across both windows; the witch flies across on 'shadow'
  King        flames leap in both windows on the beats, blood-red / orange rings on 'king'
  outro       two skulls bob to the la-las, candy corn rains down
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import (BLOOD, GHOST, KING, MOONY, ORANGE, OUTRO, PRE1, PURPLE, TOXIC, VERSE1, VERSE2,  # noqa: E402
                        VERSE3, art, choruses, sky, times)

PREFIX = "hlw_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACKS = [((25, 0, 45), (80, 20, 120)), ((0, 35, 15), (20, 100, 45))]


def grass(st):
    def draw(d, im):
        for x in range(st.W):
            d.line([(x, 1 - (x % 3 == 1)), (x, 2)], fill=((40, 130, 20) if x % 2 else TOXIC) + (255,))
    return st.drawn(f"hlw_mgrass{st.W}", st.W, 3, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    xl = s.center(L)[0]
    xr = s.center(R)[0]
    ys = s.center(L)[1] - H / 2
    hooks = choruses(s)

    marks = sorted({0.3, end} | {x for h in hooks for x in (h["a"], h["z"])} |
                   {VERSE1[0], VERSE2[0], PRE1[0], VERSE3[0], KING[0], OUTRO[0]})
    for n, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        for k, st in enumerate(both):
            st.pic(sky(st, f"hlw_mb{(n + k) % 2}", *BACKS[(n + k) % 2]), a, b, W / 2, H / 2,
                   fade_in=0.5 if a < 1 else 0, fade_out=0.5 if b >= end else 0, z=1)
            st.twinkle(a, b, (GHOST, MOONY), count=3, z=2)

    def cross(name, t0, t1, y, flip=False, z=10):
        key = art(s, name, 1, flip=flip)
        w, _ = s.size(key)
        x0, x1 = (-w, SW + w) if not flip else (SW + w, -w)
        s.glide(key, [(t0, x0, ys + y), (t1, x1, ys + y)], z=z)

    # intro: bats stream across
    a, b = 0.3, VERSE1[0]
    for j in range(int((b - a - 2) / 1.1)):
        t0 = a + 0.8 + j * 1.1
        cross(("bat", "bat2")[j % 2], t0, t0 + 2.4, (6, 12, 9)[j % 3], flip=bool(j % 2))

    # verse 1: cat (left) and jack-o'-lantern (right); the cat hops on 'halloween'
    a, b = VERSE1
    hal = times(s, "halloween", a, b)
    for st in both:
        st.pic(grass(st), a + 0.2, b - 0.2, W / 2, H - 1.5, fade_in=0.4, fade_out=0.4, z=3)
    ct = art(sl, "cat", 1)
    _, ch = sl.size(ct)
    sl.show(ct, a + 0.4, b - 0.2, W / 2, H - 3 - ch / 2, enter="left", exit="fade", hits=hal, amp=4, z=8)
    pk = art(sr, "pumpkin", 1)
    _, ph = sr.size(pk)
    sr.show(pk, a + 0.8, b - 0.2, W / 2, H - 3 - ph / 2, enter="bottom", exit="fade", hits=hal, amp=1, z=8)

    # hook runs: a ghost changes windows on each 'halloween'; green flash on 'scream'
    gh = art(s, "ghost", 1)
    gw, ghh = s.size(gh)
    for n, h in enumerate(hooks):
        if h["a"] >= KING[0]:
            continue
        for k, t in enumerate(h["town"]):
            x0, x1 = (xl, xr) if (n + k) % 2 == 0 else (xr, xl)
            y = ys + H / 2
            s.glide(gh, [(t - 0.5, x0, y), (t - 0.1, (x0 + x1) / 2, y - 5), (t + 0.3, x1, y)], z=12)
            s.pic(gh, t + 0.3, t + 1.0, x1, y, fade_out=0.3, z=12)
        for t in h["scream"]:
            for st in both:
                st.wash(t, t + 0.4, TOXIC, z=20, fade_out=0.3)

    # verse 2: spiders drop on the beats from 'spiders', cobwebs in the outer corners
    a, b = VERSE2
    sp0 = (times(s, "spider", a, b) or [a + 9])[0] - 0.2
    stop = min(b - 0.2, sp0 + 5)
    for k, st in enumerate(both):
        wb = st.drawn(f"hlw_mweb{k}", 8, 8, lambda d, im, k=k: [d.line([(0 if k == 0 else 7, 0), (7 if k == 0 else 0, 7)],
                                                                           fill=(170, 170, 190, 255)),
                                                                    d.arc([-7 if k == 0 else 0, -7, 7 if k == 0 else 14, 7],
                                                                          0, 180, fill=(170, 170, 190, 255))])
        st.pic(wb, a + 0.5, stop, 4 if k == 0 else W - 4, 4, fade_in=0.4, fade_out=0.4, z=4)
    for j, t in enumerate(c.beats_in(sp0, stop - 1.0)[:6]):
        st = both[j % 2]
        spd = art(st, "spider", 1)
        _, sh = st.size(spd)
        x = (8, 16, 12)[(j // 2) % 3]
        st.glide(spd, [(t, x, -sh), (t + 0.4, x, 6 + (j // 2) * 4)], z=10 + j)
        st.pic(spd, t + 0.4, stop, x, 6 + (j // 2) * 4, fade_out=0.4, z=10 + j)

    # pre: a lantern swings in each window, the moon rises on 'moon'
    a, b = PRE1
    mo = (times(s, "moon", a, b) or [a + 5])[0]
    beats = [a + 0.2] + c.beats_in(a + 0.4, b - 0.4) + [b - 0.2]
    for k, st in enumerate(both):
        st.pic(art(st, "moon", 1), mo - 0.2, b - 0.2, W / 2, 8, fade_in=0.6, fade_out=0.4, z=3)
        ln = art(st, "lantern", 1)
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            dx = 1 if (j + k) % 2 else -1
            st.pic(ln, p, q, W / 2 + dx, H - 7, fade_in=0.3 if j == 0 else 0,
                   fade_out=0.3 if q == beats[-1] else 0, z=8)

    # verse 3: Oogie's dice tumble across, the witch flies across on 'shadow'
    a, b = VERSE3
    for j in range(int((b - a - 6) / 3.5)):
        t0 = a + 0.5 + j * 3.5
        for d_, dy in (("dice", 0), ("dice2", 9)):
            key = art(s, d_ if j % 2 == 0 else ("dice2" if d_ == "dice" else "dice"), 1)
            pts = [(t0 + 0.4 * f, -6 + (SW + 12) * f / 8, ys + H - 5 - dy - (2 if f % 2 else 0)) for f in range(9)]
            s.glide(key, [(t, x, y) for t, x, y in pts], z=9)
    for t in times(s, "shadow", a, b)[:1]:
        cross("witch", t - 0.4, t + 2.6, 7, flip=False, z=14)

    # the Pumpkin King: flames on the beats, rings on 'king'
    a, b = KING[0], KING[1] + 1.0
    kings = times(s, "king", a - 1, b)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for k, st in enumerate(both):
        fl = art(st, "flame", 2)
        _, fh = st.size(fl)
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            st.pic(fl, p, q, W / 2 + (1 if (j + k) % 2 else -1), H - fh / 2 - (j % 2), fade_in=0.2 if j == 0 else 0,
                   fade_out=0.4 if q == b else 0, z=10)
        for t in kings:
            st.ring(t, W / 2, H - 8, BLOOD, r=16, width=2, dur=0.7)
            st.ring(t + 0.2, W / 2, H - 8, ORANGE, r=12, width=2, dur=0.6)

    # outro: two skulls bob to the la-las, candy corn rains
    a, b = OUTRO
    beats = [a + 0.3] + c.beats_in(a + 0.5, b - 0.5) + [b - 0.2]
    for k, st in enumerate(both):
        sk = art(st, "skull", 1)
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            st.pic(sk, p, q, W / 2, H / 2 + (1 if (j + k) % 2 else -1), fade_in=0.4 if j == 0 else 0,
                   fade_out=0.5 if q == beats[-1] else 0, z=10)
    cc = art(s, "candycorn", 1)
    for j in range(int((b - a - 2) / 0.6)):
        t0 = a + 0.4 + j * 0.6
        x = (j * 11 + 4) % SW
        s.glide(cc, [(t0, x, ys - 4), (t0 + 1.8, x, ys + H + 4)], z=6)
    _ = PURPLE
    s.windows = [(0.0, c.duration)]
