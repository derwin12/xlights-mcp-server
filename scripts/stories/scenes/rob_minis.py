"""Boney M. 'Rivers of Babylon' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: the shore of the
video, seen through two windows. Scenery slides right -> left across both windows each song part (so things pass from
one window into the other), the sea rolling along the bottom; a palm-green frame.

    python matrix_scenes.py stories/scenes/rob_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro    dawn over the sea; the sun comes up in the right window
  hooks    the schooner sails across both windows on every 'river' line; fish jump on the beats between
  verse    night: the stepped tower and palms slide past under the moon; chains snap on 'captivity'
  break    the market: the fruit basket and steel drums slide by, the drums hopping on the beats
  bridge   still water, a candle in each window, a heart crossing on 'heart'
  outro    the sunset, the schooner sailing out of the left window
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import (HIB, NIGHT, PAL, PALM, SUN, WHITE, art, rows_of, sky, sunset, times,  # noqa: E402
                        water)

PREFIX = "rob_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"

BACKS = {"intro": ((40, 10, 40), (170, 70, 60)), "ch": ((10, 60, 140), (60, 150, 200)),
         "v": (NIGHT, (14, 40, 100)), "inst": ((20, 90, 170), (110, 180, 220)), "br": (NIGHT, (24, 24, 70)),
         "outro": ((60, 16, 40), (190, 80, 50))}


def back_for(name):
    for k, v in BACKS.items():
        if name.startswith(k):
            return k, v
    return "ch", BACKS["ch"]


def strip(s, key, w, h, items):
    """A wide scenery picture: items = [(art name, x, y_bottom)]."""
    def draw(d, im):
        for name, x, yb in items:
            rows = rows_of(name)
            for yy, row in enumerate(rows):
                for xx, ch in enumerate(row):
                    if ch in PAL:
                        d.point((x + xx, yb - len(rows) + yy), fill=PAL[ch] + (255,))
    return s.drawn(f"rob_mstrip{key}{w}x{h}", w, h, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    y0 = s.center(L)[1] - H / 2                    # top of the windows on the stage
    SEA_Y = H - 5                                  # water line inside a window

    def slide(key, a, b, y):
        w, h = s.size(key)
        s.pic(key, a, b, SW + w / 2, y0 + y, to=(-w / 2, y0 + y), z=6)

    def scroll(key, a, b, y, period=4.0):
        t = a
        while t < b - 0.3:
            slide(key, t, min(b, t + period * 1.6), y)
            t += period

    frame = None
    for n, (a, b) in RC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.3:
            continue
        kind, (top, bot) = back_for(n)
        for st in both:
            st.pic(sky(st, f"mb{kind}", top, bot), a, b, W / 2, H / 2, fade_in=0.5 if a < 1 else 0,
                   fade_out=0.6 if b >= end else 0, z=1)
            if frame is None:
                def fr(d, im):
                    d.rectangle([0, 0, W - 1, H - 1], outline=PALM + (255,))
                frame = st.drawn("rob_mframe", W, H, fr)
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.5 if a < 1 else 0, fade_out=0.6 if b >= end else 0, z=30)
    # the sea along the bottom of both windows, all song
    for st in both:
        t, k = 0.3, 0
        while t < end - 0.05:
            q = min(end, t + 0.2)
            st.pic(water(st, W, 5, (k % 12) / 12, key="mw"), t, q, W / 2, H - 2.5, fade_in=0.5 if k == 0 else 0,
                   fade_out=0.6 if q >= end else 0, z=5)
            t, k = q, k + 1

    boat = art(s, "boat", 1, flip=True)                 # heading left (the scenery moves right -> left)
    bw, bh = s.size(boat)
    fish = art(s, "fish", 1)
    for n, (a, b) in RC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.5:
            continue
        if n == "intro":
            sun = art(sr, "sun", 1)
            sr.pic(sun, a, b, W / 2, SEA_Y, to=(W / 2, 7), fade_in=1.0, z=3)
            for st in both:
                st.twinkle(a, b, (SUN,), count=3, z=2)
        elif n.startswith("ch"):
            rivers = times(s, "river", a, b) or [a + 0.2]
            for t in rivers:
                s.pic(boat, t, t + 4.5, SW + bw / 2, y0 + SEA_Y - bh / 2, to=(-bw / 2, y0 + SEA_Y - bh / 2), z=8)
            for j, t in enumerate(c.bars_in(a + 0.5, b - 0.8)):
                if any(r <= t < r + 4.5 for r in rivers):
                    continue
                st = both[j % 2]
                x = 6 + (j * 7) % (W - 12)
                st.glide(fish, [(t, x, H), (t + 0.35, x + 3, SEA_Y - 6), (t + 0.7, x + 6, H)], z=7)
            for t in times(s, "zion", a, b):
                for st in both:
                    st.show(art(st, "star", 1), t - 0.05, t + 1.5, W / 2, 6, enter="pop", exit="fade", z=14)
        elif n.startswith("v"):
            items = [("tower", 4, 19), ("palm", 28, 19), ("tower", 44, 19), ("palm", 66, 19)]
            scroll(strip(s, "night", 80, 20, items), a, b, SEA_Y - 10, period=4.5)
            for st in both:
                st.pic(art(st, "moon", 1), a, b, W - 5, 5, fade_in=0.6, fade_out=0.6, z=3)
                st.twinkle(a, b, (WHITE,), count=4, z=2)
            ch = art(s, "chainL", 1)
            for t in times(s, "captiv", a, b) + times(s, "wicked", a, b):
                for st, sgn in ((sl, 1), (sr, -1)):
                    st.pic(ch, t, t + 0.5, W / 2 - sgn * 3, 9, z=12)
                    st.pic(ch, t + 0.5, t + 1.3, W / 2 - sgn * 3, 9, to=(W / 2 - sgn * 14, 15), z=12)
                    st.ring(t + 0.5, W / 2, 9, WHITE, r=8, width=1, dur=0.5, z=13)
        elif n.startswith("inst"):
            items = [("basket", 2, 19), ("drum", 22, 19), ("palm", 40, 19), ("drum", 58, 19), ("basket", 74, 19)]
            scroll(strip(s, "market", 90, 20, items), a, b, SEA_Y - 10, period=4.0)
            dr = art(s, "drum", 1)
            for j, t in enumerate(c.beats_in(a + 0.3, b - 0.5)[::2]):
                st = both[j % 2]
                st.pic(dr, t, t + 0.12, W / 2, 9, to=(W / 2, 7), z=12)
                st.pic(dr, t + 0.12, t + 0.3, W / 2, 7, to=(W / 2, 9), z=12)
        elif n.startswith("br"):
            for st in both:
                cd = art(st, "candle", 1)
                cw, chh = st.size(cd)
                st.pic(cd, a, b, W / 2, SEA_Y - chh / 2, fade_in=0.6, fade_out=0.6, z=8)
                st.twinkle(a, b, (SUN,), count=3, z=2)
            hrt = art(s, "heart", 1)
            hw, hh = s.size(hrt)
            for t in times(s, "heart", a, b):
                s.pic(hrt, t, t + 2.5, SW + hw / 2, y0 + 7, to=(-hw / 2, y0 + 7), z=12)
        elif n == "outro":
            for st in both:
                st.pic(sunset(st, W, H - 5, key="mss"), a, b, W / 2, (H - 5) / 2, fade_in=1.0, fade_out=0.6, z=2)
            s.pic(boat, a, b, SW + bw / 2, y0 + SEA_Y - bh / 2, to=(-bw / 2, y0 + SEA_Y - bh / 2), z=8)
    s.windows = [(0.0, c.duration)]
