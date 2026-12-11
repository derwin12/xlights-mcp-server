"""*NSYNC 'Merry Christmas, Happy Holidays' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: the
video's big Christmas party, things crossing from one window to the other; a new cast every song part, on bright
red / green backdrops.

    python matrix_scenes.py stories/scenes/nsy_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro       snow falls on a present in each window
  hook runs   presents change hands - a gift hops from one window to the other on each 'holiday' (the video's gift
              swap), the reindeer gallop across on the run's first 'merry'
  verse 1     the mantel: a stocking drops onto it per bar, left and right in turn ('stockings hung')
  pre 1 / 2   presents pile up in alternate windows on the beats from 'gifts'; a heart on 'family'
  verse 2     a pair of bells in each window, swinging opposite each other on the beats
  bridge      hearts float across from left to right, a star in each window on 'celebrate'
  last run    party bulbs across both windows; the sleigh crosses at the end, a star in each window on the last
              'holiday'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nsy_common import (AMBER, BRIDGE, FINAL, PRE1, PRE2, SCARLET, VERSE1, VERSE2, WHITE, XGREEN, art,  # noqa: E402
                        bulbs, choruses, sky, snowfield, times)

PREFIX = "nsy_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACKS = [((90, 0, 10), (190, 30, 30)), ((0, 70, 30), (30, 160, 80))]


def mantel(st):
    def draw(d, im):
        d.rectangle([0, 0, st.W - 1, 1], fill=(130, 84, 48, 255))
        for x in range(0, st.W, 3):
            d.point((x, 2), fill=(30, 120, 50, 255))
    return st.drawn(f"nsy_mantel{st.W}", st.W, 3, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    gy = H - 4
    xl = s.center(L)[0]
    xr = s.center(R)[0]
    ys = s.center(L)[1] - H / 2
    hooks = choruses(s)

    marks = sorted({0.3, end} | {x for h in hooks for x in (h["a"], h["z"])} | {VERSE1[0], PRE1[0], VERSE2[0],
                                                                               PRE2[0], BRIDGE[0]})
    for n, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        for k, st in enumerate(both):
            st.pic(sky(st, f"nsy_mb{(n + k) % 2}", *BACKS[(n + k) % 2]), a, b, W / 2, H / 2,
                   fade_in=0.5 if a < 1 else 0, fade_out=0.5 if b >= end else 0, z=1)
            st.twinkle(a, b, (WHITE, AMBER), count=4, z=2)

    def cross(name, t0, t1, y, flip=False, z=10):
        key = art(s, name, 1, flip=flip)
        w, _ = s.size(key)
        x0, x1 = (-w, SW + w) if not flip else (SW + w, -w)
        s.glide(key, [(t0, x0, ys + y), (t1, x1, ys + y)], z=z)

    # intro: snow on a present in each window
    a, b = 0.3, hooks[0]["a"]
    for k, st in enumerate(both):
        st.pic(snowfield(st, "nsy_msnow", rows=4), a, b, W / 2, H - 2, fade_in=0.5, fade_out=0.4, z=3)
        st.snow(a, b, count=4, speed=8, z=4)
        g = art(st, ("gift", "gift2")[k], 1)
        _, gh = st.size(g)
        st.show(g, a + 1.0 + k * 0.5, b, W / 2, H - 4 - gh / 2, enter="bottom", exit="fade", z=5)

    # hook runs: gifts change hands on 'holiday', the reindeer gallop across on the first 'merry'
    for n, h in enumerate(hooks):
        for k, t in enumerate(times(s, "holiday", h["a"], h["z"])):
            g = art(s, ("gift", "gift2", "gift3")[(n + k) % 3], 1)
            gw, gh = s.size(g)
            y = ys + gy - gh / 2
            x0, x1 = (xl, xr) if (n + k) % 2 == 0 else (xr, xl)
            s.glide(g, [(t - 0.5, x0, y), (t - 0.15, (x0 + x1) / 2, y - 6), (t + 0.2, x1, y)], z=12)
            s.pic(g, t + 0.2, t + 1.2, x1, y, fade_out=0.3, z=12)
        if h["santa"] and h["a"] < FINAL[0]:
            cross("reindeer", h["santa"][0] - 0.4, h["santa"][0] + 2.6, 8, flip=bool(n % 2))

    # verse 1: the mantel; a stocking drops onto it per bar, left / right in turn
    a, b = VERSE1
    for st in both:
        st.pic(mantel(st), a + 0.2, b - 0.2, W / 2, 6, fade_in=0.4, fade_out=0.4, z=5)
    slots = [(st, x) for x in (6, 18) for st in both] + [(st, 12) for st in both]
    for k, t in enumerate(c.bars_in(a + 0.5, b - 2.0)[:6]):
        st, x = slots[k]
        sk = art(st, "stocking", 1)
        _, sh = st.size(sk)
        st.glide(sk, [(t, x, -sh), (t + 0.35, x, 8 + sh / 2)], z=8)
        st.pic(sk, t + 0.35, b - 0.2, x, 8 + sh / 2, fade_out=0.4, z=8)

    # pre-choruses: presents pile up in alternate windows from 'gifts'; a heart on 'family'
    for a, b in (PRE1, PRE2):
        g0 = (times(s, "gift", a, b) or [a + 8])[0]
        fam = (times(s, "family", a, b) or [b - 2])[0]
        stop = min(b - 0.2, fam + 1.6)
        piles = {0: 0, 1: 0}
        for k, t in enumerate(c.beats_in(g0 - 0.1, fam - 0.2)[:8]):
            side = k % 2
            st = both[side]
            g = art(st, ("gift", "gift2", "gift3")[k % 3], 1)
            gw, gh = st.size(g)
            n = piles[side]
            x = (7, 17, 12, 9)[n % 4]
            y = H - 2 - gh / 2 - (n // 2) * (gh - 1)
            st.glide(g, [(t, x, -gh), (t + 0.3, x, y)], z=10 + n)
            st.pic(g, t + 0.3, stop, x, y, fade_out=0.4, z=10 + n)
            piles[side] += 1
        for st in both:
            st.show(art(st, "heart", 1), fam, stop, W / 2, 6, enter="pop", exit="fade", z=16)

    # verse 2: bells swinging opposite each other on the beats
    a, b = VERSE2
    beats = [a + 0.2] + c.beats_in(a + 0.4, b - 0.4) + [b - 0.2]
    for k, st in enumerate(both):
        bl = art(st, "bells", 1)
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            dx = 1 if (j + k) % 2 else -1
            st.pic(bl, p, q, W / 2 + dx, H / 2 - 2, fade_in=0.3 if j == 0 else 0,
                   fade_out=0.3 if q == beats[-1] else 0, z=8)

    # bridge: hearts float across, a star in each window on 'celebrate'
    a, b = BRIDGE
    hk = art(s, "heart", 1)
    for k in range(int((b - a - 2) / 2.2)):
        t0 = a + 0.5 + k * 2.2
        y = ys + (6, 12, 9)[k % 3]
        s.glide(hk, [(t0, -6, y), (t0 + 3.2, SW + 6, y - 2)], z=10)
    for t in times(s, "celebrat", a, b):
        for st in both:
            st.show(art(st, "star", 1), t, t + 1.4, W / 2, 7, enter="pop", exit="fade", z=14)
            st.ring(t, W / 2, 7, AMBER, r=14, width=2, dur=0.7)

    # last run: party bulbs; the sleigh crosses at the end; a star in each window on the last 'holiday'
    a, b = FINAL
    for st in both:
        st.pic(bulbs(st, "nsy_mbulbs", colors=(SCARLET, AMBER, XGREEN, WHITE)), a, end, W / 2, 2.5,
               fade_in=0.5, fade_out=0.5, z=3)
    hol = times(s, "holiday", a, b)
    if hol:
        cross("santasleigh", hol[-1] + 1.0, hol[-1] + 5.0, 12)
        for st in both:
            st.show(art(st, "star", 1), hol[-1], min(end, hol[-1] + 2.0), W / 2, 8, enter="pop", exit="fade", z=14)
    s.windows = [(0.0, c.duration)]
