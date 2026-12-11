"""Jackson 5 'Santa Claus Is Coming To Town' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: things
travel from one window to the other (the user likes things crossing between neighbouring matrices); a new cast each
song part, all from the video's night.

    python matrix_scenes.py stories/scenes/j5_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro / hook 0  the violet starry night; the sleigh streaks across both windows
  verse 1         a cardinal hops across on the bars ('watch out')
  chorus 1/2/3    presents change hands: a gift hops from the left window to the right on each 'town' (the video's
                  street where everyone swaps presents); the reindeer gallop across between lines
  verse 2         letters to Santa fly over to the right window on 'list' / 'twice'; a tick on 'nice'
  bridge          left: the moon over a sleeping house, zzz; right: the North Pole sign in the snow
  break           the rooftop concert: a snowman (left) and a gingerbread man (right) dance on alternate beats
  chorus 4        gifts drop into alternate windows on each 'town' and stack
  verse 3         the toys parade across the stage on their words
  last choruses   the sleigh crosses back and forth, a star pops in each window on 'town'
  outro           a star in each window
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from j5_common import (BREAK, BRIDGE, CHORUS4, FINAL, ICEP, VERSE1, VERSE2, VERSE3, art, bulbs, choruses,  # noqa: E402
                       first, fit, sky, snowfield, times)

PREFIX = "j5_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACKS = [((20, 50, 150), (90, 160, 240)), ((40, 30, 140), (130, 110, 240)), ((10, 70, 160), (80, 190, 240)),
         ((30, 60, 170), (150, 180, 250))]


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

    # night backdrops per song part with a sprinkle of stars; the concert bulbs in the last choruses
    marks = [0.3, VERSE1[0], VERSE2[0], BRIDGE[0], BREAK[0], CHORUS4[0], VERSE3[0], FINAL[0] - 11.2, end]
    for n, (a, b) in enumerate(zip(marks, marks[1:])):
        for st in both:
            st.pic(sky(st, f"j5_mb{n % 4}", *BACKS[n % 4]), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
            st.twinkle(a, b, (ICEP, (255, 255, 255)), count=6, z=2)
    for st in both:
        st.pic(bulbs(st, "j5_mbulbs"), FINAL[0] - 11.2, end, W / 2, 2.5, fade_in=0.5, fade_out=0.5, z=3)
        st.pic(snowfield(st, "j5_msnow", rows=4), 0.3, VERSE1[0], W / 2, H - 2, fade_in=0.5, fade_out=0.5, z=2)
        st.snow(0.3, VERSE1[0], count=4, speed=8, z=4)

    def cross(name, t0, t1, y, flip=False, z=10, scale=1):
        key = art(s, name, scale, flip=flip)
        w, _ = s.size(key)
        x0, x1 = (-w, SW + w) if not flip else (SW + w, -w)
        s.glide(key, [(t0, x0, ys + y), (t1, x1, ys + y)], z=z)

    # intro / hook 0: the sleigh streaks across
    cross("santasleigh", 1.0, 5.5, 9)

    # verse 1: the cardinal hops across on the bars
    a, b = VERSE1
    bars = c.bars_in(a, b - 0.5)
    cd = art(s, "cardinal", 1)
    cw, ch = s.size(cd)
    pts = [(a - 0.2, -cw, ys + gy - 6)]
    for k, t in enumerate(bars):
        x = -cw + (SW + 2 * cw) * (k + 1) / (len(bars) + 1)
        pts += [(t, x, ys + gy - 6), (t + 0.2, x + 2, ys + gy - 9), (t + 0.4, x + 4, ys + gy - 6)]
    pts.append((b - 0.2, SW + cw, ys + gy - 6))
    s.glide(cd, pts, z=10)

    # choruses 1-3: presents change hands on 'town'; reindeer gallop between lines
    hooks = choruses(s)
    for h in hooks[1:4]:
        for k, t in enumerate(h["town"]):
            g = art(s, ("gift", "gift2", "gift3")[k % 3], 1)
            gw, gh = s.size(g)
            y = ys + gy - gh / 2
            s.glide(g, [(t - 0.5, xl, y), (t - 0.15, (xl + xr) / 2, y - 6), (t + 0.2, xr, y)], z=12)
            s.pic(g, t + 0.2, t + 1.2, xr, y, fade_out=0.3, z=12)
        if h["santa"]:
            cross("reindeer", h["santa"][0] - 0.4, h["santa"][0] + 2.6, 8, flip=bool(hooks.index(h) % 2))

    # verse 2: letters fly to the right window on 'list' / 'twice'; a tick on 'nice'
    a, b = VERSE2
    for k, t in enumerate(times(s, "list", a, b) + times(s, "twice", a, b)):
        e = art(s, "envelope", 1)
        s.glide(e, [(t - 0.2, xl - 4, ys + 14), (t + 0.8, (xl + xr) / 2, ys + 6), (t + 1.6, xr + 2, ys + 12)], z=12)
    nice = first(s, "nice", a, b + 1, 38.0)
    sr.show(art(sr, "tick", 1), nice, nice + 1.4, W / 2, 11, enter="pop", exit="fade", z=12)

    # bridge: the moon over a sleeping house (left), the North Pole sign in the snow (right)
    a, b = BRIDGE
    hs = art(sl, "house", 1)
    _, hh = sl.size(hs)
    sl.show(hs, a + 0.2, b - 0.2, W / 2, gy - hh / 2 + 2, enter="bottom", exit="fade", z=10)
    sl.show(art(sl, "moon", 1), a + 0.4, b - 0.2, W - 5, 6, enter="fade", exit="fade", z=9)
    for k in range(4):
        t0 = a + 1.0 + k * 2.6
        sl.glide(art(sl, "zzz", 1), [(t0, W / 2 + 2, gy - hh), (t0 + 2.0, W / 2 + 6, 2)], z=11)
    for st in both:
        st.pic(snowfield(st, "j5_msnow", rows=4), a, b, W / 2, H - 2, fade_in=0.5, fade_out=0.5, z=2)
    npk = art(sr, "northpole", 1)
    _, nh = sr.size(npk)
    sr.show(npk, a + 0.6, b - 0.2, W / 2, gy - nh / 2 + 1, enter="bottom", exit="fade",
            hits=c.bars_in(a + 1.5, b - 1), amp=1, z=10)
    sr.snow(a, b, count=4, speed=6, z=4)

    # break: the rooftop concert - snowman and gingerbread man dance on alternate beats
    a, b = BREAK
    sm, gm = art(sl, "snowman", 1), art(sr, "ginger", 1)
    _, smh = sl.size(sm)
    _, gmh = sr.size(gm)
    sl.show(sm, a + 0.3, b - 0.2, W / 2, gy - smh / 2 + 1, enter="bottom", exit="fade",
            hits=c.beats_in(a + 1, b - 0.6)[::2], amp=2, z=10)
    sr.show(gm, a + 0.5, b - 0.2, W / 2, gy - gmh / 2 + 1, enter="bottom", exit="fade",
            hits=c.beats_in(a + 1, b - 0.6)[1::2], amp=2, z=10)

    # chorus 4: gifts drop into alternate windows on each 'town' and stack
    a, b = CHORUS4
    stack = [0, 0]
    for k, t in enumerate(times(s, "town", a, b)[:6]):
        side = k % 2
        st = both[side]
        g = art(st, ("gift", "gift2", "gift3")[k % 3], 1)
        gw, gh = st.size(g)
        y = gy - stack[side] - gh / 2 + 1
        x = W / 2 + (-4, 4, 0)[(k // 2) % 3]
        st.glide(g, [(t, x, -gh), (t + 0.4, x, y)], z=12 + k)
        st.pic(g, t + 0.4, b - 0.3, x, y, fade_out=0.6, z=12 + k)
        stack[side] += gh - 1

    # verse 3: the toys parade across the stage on their words
    a, b = VERSE3
    for word, name in (("horn", "horn"), ("drum", "drum"), ("doll", "doll"), ("elephant", "elephant"),
                       ("boat", "boat"), ("car", "toycar")):
        for t in times(s, word, a, b)[:1]:
            cross(name, t - 0.3, t + 3.2, gy - 5, z=12)

    # last choruses: the sleigh back and forth, stars pop in each window on 'town'
    for k, h in enumerate(hooks[5:]):
        if h["santa"]:
            cross("santasleigh", h["santa"][0] - 0.3, h["santa"][0] + 3.5, 9, flip=bool(k % 2), z=14)
        for j, t in enumerate(h["town"]):
            st = both[j % 2]
            st.show(art(st, "star", 1), t, t + 1.2, W / 2, 12, enter="pop", exit="fade", z=16)

    # outro: a star in each window
    a = end - 1.4
    for st in both:
        st.show(fit(st, "star", 20), a, end, W / 2, H / 2 - 2, enter="pop", exit="fade", z=20)
    s.windows = [(0.0, c.duration)]
