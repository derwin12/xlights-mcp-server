"""Pentatonix 'Meet Me Next Christmas' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: things
travel from one window to the other (the user likes things crossing between neighbouring matrices); a new Christmas
cast each song part.

    python matrix_scenes.py stories/scenes/mmnc_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro/verse 1  the stage's bulb string; a cardinal hops across on the bars; a star pops on 'wish'
  pre 1          a letter flies over to the other window on 'checklist' and on 'box'
  chorus 1       a car drives across in the snow, a plane the other way on 'flight'; on 'hand' the mittens meet
                 at the gap with a heart
  verse 2        mistletoe hangs in both windows, hearts float across on 'kiss'
  pre 2          a snowman (left) and a gingerbread man (right) hop on the beats
  chorus 2       the radio on the left sends notes across - crossed out; bells swing on 'jingle'
  breath         a candle in each window
  groove         Santa's sleigh and the reindeer cross back and forth; the toy train every other pass
  final          the yellow cab across, the plane back; hearts on 'hand'
  tag            a gift drops into alternate windows on each 'meet' and stacks up
  outro          a star in each window
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import (fit, BREATH, CHORUS1, CHORUS2, FINAL, GROOVE, PRE1, PRE2, TAG, VERSE2, art, bulbs, first,  # noqa
                         sky, snowfield, times)

PREFIX = "mmnc_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACKS = [((0, 0, 30), (10, 20, 90)), ((30, 4, 10), (80, 20, 30)), ((10, 0, 40), (60, 10, 80)),
         ((0, 10, 40), (20, 60, 100))]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W                                             # the whole stage
    gy = H - 4
    xl = s.center(L)[0]
    xr = s.center(R)[0]
    ys = s.center(L)[1] - H / 2                          # stage y of the windows' top row

    # backdrops change with the song part; the bulb string from the video's stage hangs on top
    marks = [0.3, PRE1[0], CHORUS1[0], VERSE2[0], PRE2[0], CHORUS2[0], BREATH[0], GROOVE[0], FINAL[0], TAG[0], end]
    for n, (a, b) in enumerate(zip(marks, marks[1:])):
        for st in both:
            st.pic(sky(st, f"mmnc_mb{n % 4}", *BACKS[n % 4]), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
            st.pic(bulbs(st, "mmnc_mbulbs"), a, b, W / 2, 2.5, fade_in=0.5, fade_out=0.5, z=3)
    for a, b in ((CHORUS1[0], CHORUS1[1]), (FINAL[0], FINAL[1])):
        for st in both:
            st.pic(snowfield(st, "mmnc_msnow", rows=4), a, b, W / 2, H - 2, fade_in=0.5, fade_out=0.5, z=2)
            st.snow(a, b, count=4, speed=8, z=4)

    def cross(name, t0, t1, y, flip=False, z=10):
        key = art(s, name, 1, flip=flip)
        w, _ = s.size(key)
        x0, x1 = (-w, SW + w) if not flip else (SW + w, -w)
        s.glide(key, [(t0, x0, ys + y), (t1, x1, ys + y)], z=z)

    # intro / verse 1: the cardinal hops across on the bars; a star on 'wish'
    bars = c.bars_in(2.0, PRE1[0] - 0.5)
    cd = art(s, "cardinal", 1)
    cw, ch = s.size(cd)
    pts = [(bars[0] - 0.5, -cw, ys + gy - 6)]
    for k, t in enumerate(bars):
        x = -cw + (SW + 2 * cw) * (k + 1) / (len(bars) + 1)
        pts += [(t, x, ys + gy - 6), (t + 0.2, x + 2, ys + gy - 9), (t + 0.4, x + 4, ys + gy - 6)]
    pts.append((PRE1[0] - 0.4, SW + cw, ys + gy - 6))
    s.glide(cd, pts, z=10)
    for k, t in enumerate(times(s, "wish", 9, 13)):
        (sr, sl)[k % 2].show(art(sr, "star", 1), t, t + 1.6, W / 2, 9, enter="pop", exit="fade", z=12)

    # pre 1: the letter flies over on 'checklist' / 'box'
    for k, t in enumerate(times(s, "checklist", PRE1[0], PRE1[1]) + times(s, "box", PRE1[0], PRE1[1])):
        cross("envelope", t - 0.2, t + 1.8, 11, flip=bool(k % 2))
    for t in times(s, "tick", PRE1[0], PRE1[1]):
        sr.show(art(sr, "tick", 1), t, t + 1.4, W / 2, 11, enter="pop", exit="fade", z=12)

    # chorus 1 / final: the car (cab) across, the plane back; mittens + heart on 'hand'
    def drive(car, a, flight, hand, heart):
        cross(car, a, a + 4.0, gy - 3)
        cross("plane", flight - 0.2, flight + 2.6, 7, flip=True)
        m = art(sl, "mitten", 1)
        mf = art(sr, "mitten", 1, flip=True)
        mw, mh = sl.size(m)
        sl.glide(m, [(hand - 0.6, -mw, 13), (hand, W - mw / 2, 13), (hand + 1.8, W - mw / 2, 13)], z=12)
        sr.glide(mf, [(hand - 0.6, W + mw, 13), (hand, mw / 2, 13), (hand + 1.8, mw / 2, 13)], z=12)
        hk = art(s, heart, 1)
        s.show(hk, hand + 0.1, hand + 1.8, (xl + xr) / 2, ys + 5, enter="pop", exit="fade", z=14)
    drive("car", first(s, "snow", 36, 42, 39.0) - 1.0, first(s, "flight", 40, 43, 40.7),
          first(s, "hand", 47, 50, 48.25), "heart")
    drive("taxi", first(s, "snow", 130, 134, 132.2) - 1.0, first(s, "flight", 132, 135, 133.35),
          first(s, "hand", 139, 142, 140.85), "heartP")

    # verse 2: mistletoe in both windows; hearts float across on 'kiss'
    a, b = VERSE2
    for st in both:
        ms = fit(st, "mistletoe", 18)
        st.show(ms, first(s, "mistletoe", a, b, a + 4) - 0.3, b - 0.3, W / 2, 7, enter="top", exit="fade",
                hits=c.bars_in(a + 4, b - 1), amp=1, z=10)
    for t in times(s, "kiss", a, b) + times(s, "miss", a, PRE2[1]):
        for k in range(3):
            hk = art(s, ("heart", "heartP")[k % 2], 1)
            s.glide(hk, [(t + k * 0.3, xl, ys + 16), (t + 1.8 + k * 0.3, xr, ys + 12 - k * 2)], z=12)

    # pre 2: snowman left, gingerbread man right, hopping on the beats
    a, b = PRE2
    sm, gm = art(sl, "snowman", 1), art(sr, "ginger", 1)
    _, smh = sl.size(sm)
    _, gmh = sr.size(gm)
    sl.show(sm, a + 0.3, b - 0.2, W / 2, gy - smh / 2 + 1, enter="bottom", exit="fade",
            hits=c.beats_in(a + 1, b - 0.6)[::2], amp=2, z=10)
    sr.show(gm, a + 0.5, b - 0.2, W / 2, gy - gmh / 2 + 1, enter="bottom", exit="fade",
            hits=c.beats_in(a + 1, b - 0.6)[1::2], amp=2, z=10)

    # chorus 2: the radio sends notes across, crossed out; bells on 'jingle'; flakes on 'snow'
    a, b = CHORUS2
    rd = fit(sl, "radio", 22)
    radio = first(s, "radio", a, b, 86.8)
    sl.show(rd, a + 0.3, radio + 2.0, W / 2, 14, enter="pop", exit="fade", z=10)
    for k, t in enumerate(c.beats_in(a + 0.8, radio + 0.4)):
        nk = art(s, ("note", "note2")[k % 2], 1)
        s.glide(nk, [(t, xl + 4, ys + 9), (t + 1.6, xr + (k % 3 - 1) * 5, ys + 6 + (k % 2) * 4)], z=12)
    sl.show(fit(sl, "nogo", 20), radio + 0.2, radio + 2.0, W / 2, 14, enter="pop", exit="fade", z=14)
    jb = first(s, "jingle", a, b, 88.75)
    bl = fit(sr, "bells", 22)
    sr.show(bl, jb - 0.1, b - 0.3, W / 2, 12, enter="top", exit="fade", hits=c.beats_in(jb + 0.3, b - 0.5),
            amp=2, z=10)
    for t in times(s, "snow", a, b):
        for k, st in enumerate(both):
            fl = art(st, "flake", 1)
            st.glide(fl, [(t + k * 0.2, W / 2 - 6 + 12 * k, -4), (t + 2.2, W / 2 - 4 + 8 * k, H + 4)], z=14)

    # breath: a candle in each window
    a, b = BREATH
    for st in both:
        cn = art(st, "candle", 1)
        _, chh = st.size(cn)
        st.show(cn, a + 0.2, b - 0.2, W / 2, gy - chh / 2 + 2, enter="fade", exit="fade", enter_s=0.8, z=10)

    # groove: the sleigh with the reindeer back and forth; the toy train every other pass
    a, b = GROOVE
    bars = c.bars_in(a + 0.3, b - 4)[::3]
    for k, t in enumerate(bars):
        flip = bool(k % 2)
        if k % 3 == 2:
            cross("train", t, t + 5.5, gy - 4, flip=flip)
        else:
            rn = art(s, "reindeer", 1, flip=flip)
            sg = art(s, "sleigh", 1, flip=flip)
            rw, _ = s.size(rn)
            sw, _ = s.size(sg)
            lead, tail = (rw / 2 + 1, -sw / 2 - 1) if not flip else (-rw / 2 - 1, sw / 2 + 1)
            x0, x1 = (-rw - sw, SW + rw + sw) if not flip else (SW + rw + sw, -rw - sw)
            for key, dx, y in ((rn, lead, 9), (sg, tail, 11)):
                s.glide(key, [(t, x0 + dx, ys + y + 2), (t + 2.7, (x0 + x1) / 2 + dx, ys + y - 3),
                              (t + 5.5, x1 + dx, ys + y + 2)], z=12)

    # tag: gifts drop into alternate windows on each 'meet' and stack up
    a, b = TAG
    stack = [0, 0]
    for k, t in enumerate(times(s, "meet", a, b)[::2][:6]):
        side = k % 2
        st = both[side]
        g = art(st, ("gift", "gift2", "gift3")[k % 3], 1)
        gw, gh = st.size(g)
        y = gy - stack[side] - gh / 2 + 1
        x = W / 2 + (-4, 4, 0)[(k // 2) % 3]
        st.glide(g, [(t, x, -gh), (t + 0.4, x, y)], z=12 + k)
        st.pic(g, t + 0.4, end - 4.6, x, y, fade_out=0.6, z=12 + k)
        stack[side] += gh - 1

    # outro: a star in each window
    a = end - 4.5
    for st in both:
        st.show(fit(st, "star", 20), a, end, W / 2, H / 2 - 2, enter="pop", exit="fade",
                hits=c.beats_in(a + 0.5, end - 0.6), amp=1, z=20)
    s.windows = [(0.0, c.duration)]
