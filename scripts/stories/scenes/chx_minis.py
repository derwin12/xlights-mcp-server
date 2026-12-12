"""Jonas Brothers 'Coming Home This Christmas' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: the
two windows of the train going home. Each song part the scenery slides past both windows right to left (the train
heading right), so things pass from one window into the other; the windows keep a train-blue frame.

    python matrix_scenes.py stories/scenes/chx_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro      night, snow falling past the windows
  verse      the city slides past, more windows lit from 'lights'
  pre        snowy pines in the dark; a star pops in each window on 'shout'
  chorus 1   the Christmas market: peppermint swirls, presents and lit trees go by; on each 'home' a house with lit
             windows passes
  chorus 2   snowy hills under the moon; a pink heart crosses on 'miss'
  sax break  gold notes bounce from window to window on the beats
  last       the flash mob: rows of Santa hats bouncing on the beats; gold sparks on the last 'home'
  outro      the train stops: home, a lit house in the left window, the Christmas tree in the right
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import (BRASS, CH1, CH2, CH3, INTRO, OUTRO, PINE, PRE, SAX, TRAIN, VERSE, WARM, WHITE,  # noqa: E402
                        art, rows_of, PAL, skyline, sky, swirl, times)

PREFIX = "chx_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def strip(s, key, w, h, items, ground=None):
    """A wide scenery picture: items = [(art name, x, y_bottom)], optional ground colour row at the bottom."""
    def draw(d, im):
        if ground:
            d.rectangle([0, h - 2, w - 1, h - 1], fill=ground + (255,))
        for name, x, yb in items:
            rows = rows_of(name)
            for yy, row in enumerate(rows):
                for xx, ch in enumerate(row):
                    if ch in PAL:
                        d.point((x + xx, yb - len(rows) + yy), fill=PAL[ch] + (255,))
    return s.drawn(f"chx_strip{key}{w}x{h}", w, h, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    xl, xr = s.center(L)[0], s.center(R)[0]
    y0 = s.center(L)[1] - H / 2                    # top of the windows on the stage

    def slide(key, a, b, y=None):
        """Slide a wide picture right -> left across the stage over [a, b]."""
        w, h = s.size(key)
        yy = y0 + (y if y is not None else H - h / 2)
        s.pic(key, a, b, SW + w / 2, yy, to=(-w / 2, yy), z=6)

    def scroll(key, a, b, y=None, period=4.0):
        t = a
        while t < b - 0.3:
            slide(key, t, min(b, t + period * 1.6), y)
            t += period

    # backdrops + frame per part
    backs = {"intro": ((0, 4, 30), (4, 20, 70)), "verse": ((0, 6, 40), (10, 30, 90)), "pre": ((0, 10, 30), (4, 40, 50)),
             "ch1": ((40, 8, 10), (90, 20, 24)), "ch2": ((0, 8, 40), (20, 30, 90)), "sax": ((10, 4, 30), (40, 10, 60)),
             "ch3": ((0, 14, 40), (8, 50, 110)), "outro": ((0, 6, 40), (20, 30, 80))}
    spans = {"intro": (0.3, INTRO[1]), "verse": VERSE, "pre": PRE, "ch1": CH1, "ch2": CH2, "sax": SAX, "ch3": CH3,
             "outro": (OUTRO[0], end)}
    frame = None
    for k, (name, (a, b)) in enumerate(spans.items()):
        for st in both:
            st.pic(sky(st, f"chx_mb{name}", *backs[name]), a, b, W / 2, H / 2,
                   fade_in=0.5 if a < 1 else 0, fade_out=0.6 if b >= end else 0, z=1)
            if frame is None:
                def fr(d, im):
                    d.rectangle([0, 0, W - 1, H - 1], outline=TRAIN + (255,))
                    for x, y in ((1, 1), (W - 2, 1), (1, H - 2), (W - 2, H - 2)):
                        d.point((x, y), fill=TRAIN + (255,))
                frame = st.drawn("chx_mframe", W, H, fr)
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.5 if a < 1 else 0, fade_out=0.6 if b >= end else 0, z=30)

    # intro: snow streaming past (the train moving)
    a, b = 0.3, INTRO[1]
    for st in both:
        st.snow(a, b, count=6, speed=10, z=4)

    # verse: the city slides by, lit up more from 'lights'
    a, b = VERSE
    lt = (times(s, "light", a, b) or [a + 9])[0]
    scroll(skyline(s, "m", SW, 14, lit=0.15, seed=5), a, lt, period=3.0)
    scroll(skyline(s, "m", SW, 14, lit=0.6, seed=5), lt, b, period=3.0)

    # pre: snowy pines; stars on 'shout'
    a, b = PRE
    pines = strip(s, "pines", SW, 16, [("tree", x, 15) for x in range(2, SW - 10, 14)], ground=(220, 230, 240))
    scroll(pines, a, b, period=3.5)
    for st in both:
        st.snow(a, b, count=4, speed=8, z=4)
    for t in times(s, "shout", a, b):
        for st in both:
            st.show(art(st, "star", 1), t - 0.05, t + 1.0, W / 2, 6, enter="pop", exit="fade", z=14)

    # chorus 1: the Christmas market; a house on each 'home'
    a, b = CH1
    market = strip(s, "market", SW, 16, [("gift", 3, 15), ("tree", 18, 15), ("gift2", 34, 15), ("tree", 46, 15)],
                   ground=(200, 200, 210))
    scroll(market, a, b, period=3.0)
    t, k = a, 0
    while t < b - 0.3:                                    # swirls riding along the top
        sw = swirl(s, 7, k * 0.6)
        s.pic(sw, t, min(b, t + 0.12), SW - (t - a) * SW / 6 % SW, y0 + 5, z=8)
        t, k = t + 0.12, k + 1
    for t in times(s, "home", a, b):
        hs = art(s, "house", 1)
        hw, hh = s.size(hs)
        s.pic(hs, t - 0.3, t + 2.0, SW + hw / 2, y0 + H - hh / 2 - 1, to=(-hw / 2, y0 + H - hh / 2 - 1), z=10)

    # chorus 2: hills under the moon; a heart on 'miss'
    a, b = CH2

    def hills(d, im):
        import math
        for x in range(SW):
            top = round(10 + 3 * math.sin(x / 6.0))
            d.line([(x, top), (x, 15)], fill=(220, 230, 245, 255))
    scroll(s.drawn(f"chx_hills{SW}", SW, 16, hills), a, b, period=4.0)
    for st in both:
        st.pic(art(st, "moon", 1), a + 0.3, b - 0.3, W - 7, 6, fade_in=0.5, fade_out=0.5, z=5)
        st.snow(a, b, count=3, speed=6, z=4)
    for t in times(s, "miss", a, b)[:1]:
        hk = art(s, "heart", 1)
        s.pic(hk, t - 0.2, t + 2.2, -6, y0 + 10, to=(SW + 6, y0 + 8), z=14)

    # sax break: notes bounce window to window on the beats
    a, b = SAX
    beats = c.beats_in(a + 0.2, b - 0.3)
    nt = art(s, "note2", 2)
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
        yy = y0 + H / 2 + (k % 3 - 1) * 3
        s.glide(nt, [(p, x0, yy), ((p + q) / 2, (x0 + x1) / 2, yy - 6), (q, x1, yy)], z=12)
    for st in both:
        st.twinkle(a, b, (BRASS, WHITE), count=5, z=3)

    # last chorus: the flash mob - rows of Santa hats bouncing on the beats
    a, b = CH3
    hat = art(s, "santahat", 1)
    hw, hh = s.size(hat)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for row, yb in enumerate((H - 2, H - 10)):
        for x in range(2 + row * 5, SW, hw + 6):
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                up = 2 if (k + row + x // (hw + 6)) % 2 else 0
                s.pic(hat, p, q, x + hw / 2, y0 + yb - hh / 2 - up, fade_in=0.3 if k == 0 else 0,
                      fade_out=0.3 if q == b else 0, z=10 + row)
    hm = times(s, "home", a, b)
    if hm:
        for st in both:
            st.ring(hm[-1], W / 2, H / 2, BRASS, r=16, width=2, dur=0.8, z=20)
            st.twinkle(hm[-1], hm[-1] + 1.5, (BRASS, WHITE), count=20, steps=10, z=21)

    # outro: home
    a, b = OUTRO[0], end
    hs = art(sl, "house", 1)
    _, hh = sl.size(hs)
    sl.show(hs, a, b, W / 2, H - hh / 2 - 1, enter="right", exit="fade", z=10)
    tr = art(sr, "tree", 1)
    _, th = sr.size(tr)
    sr.show(tr, a + 0.4, b, W / 2, H - th / 2 - 1, enter="right", exit="fade", z=10)
    for st in both:
        st.snow(a, b, count=4, speed=5, z=4)
        st.twinkle(a, b, (WARM, WHITE), count=4, z=3)
    s.windows = [(0.0, c.duration)]
