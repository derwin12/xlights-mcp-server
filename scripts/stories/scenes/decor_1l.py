"""Bob Rivers 'Decorations' - Matrix - 1L (48x32) while nobody sings (the singing face gives way to pictures; user
2026-12-04 on Frozen: faces only while singing).

    python matrix_scenes.py stories/scenes/decor_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

--overlay clears the face and its background inside each window.
  intro     the plug goes into the wall socket - a spark - and a string of C9 bulbs lights up one by one
  3 a.m.    the alarm clock reads 3:00 and rattles on the beats under the moon (the neighbour's shout)
  easter    coloured eggs bounce in, the bunny's ears pop up
  drummer   the little drum, the sticks hitting it on every beat
  sunset    the sun sinks into the sea after the fa-la-las
  the end   the Earth from space, glowing with the lights, a ring on every bar
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import (C9, FIRE, SURF, TINSEL, WHITE, art, beach, bulb_string, earth, sky, sun)  # noqa: E402

PREFIX = "decor_1l"
G_INTRO = (0.0, 6.9)
G_3AM = (58.2, 65.7)
G_EASTER = (87.3, 90.6)
G_DRUM = (107.1, 110.2)
G_SUNSET = (124.0, 127.0)
G_END = 140.3


def socket(s, key="dc_socket"):
    w, h = 9, 13

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(235, 230, 215, 255))
        for y in (2, 7):
            d.rectangle([2, y, 2, y + 2], fill=(30, 30, 30, 255))
            d.rectangle([6, y, 6, y + 2], fill=(30, 30, 30, 255))
            d.point((4, y + 3), fill=(30, 30, 30, 255))
    return s.drawn(key, w, h, draw)


def plug_side(s, key="dc_plugside"):
    """The plug from the side: a black body and two prongs pointing right, the cord trailing left."""
    w, h = 16, 5

    def draw(d, im):
        d.line([(0, 2), (8, 2)], fill=(40, 120, 40, 255))
        d.rectangle([9, 0, 13, 4], fill=(30, 30, 34, 255))
        d.line([(14, 1), (15, 1)], fill=(200, 200, 210, 255))
        d.line([(14, 3), (15, 3)], fill=(200, 200, 210, 255))
    return s.drawn(key, w, h, draw)


SEG = {"3": "abgcd", "0": "abcdef"}


def digit(d, ch, x, y, col):
    """A 3x5 seven-segment digit at (x, y)."""
    on = SEG[ch]
    pts = {"a": [(x, y), (x + 2, y)], "b": [(x + 2, y), (x + 2, y + 2)], "c": [(x + 2, y + 2), (x + 2, y + 4)],
           "d": [(x, y + 4), (x + 2, y + 4)], "e": [(x, y + 2), (x, y + 4)], "f": [(x, y), (x, y + 2)],
           "g": [(x, y + 2), (x + 2, y + 2)]}
    for sgm in on:
        d.line(pts[sgm], fill=col)


def alarm_clock(s, key="dc_alarm"):
    w, h = 22, 15

    def draw(d, im):
        d.ellipse([0, 0, 5, 4], fill=(200, 200, 210, 255))               # bells
        d.ellipse([w - 6, 0, w - 1, 4], fill=(200, 200, 210, 255))
        d.rounded_rectangle([1, 3, w - 2, h - 2], radius=3, fill=(60, 60, 70, 255))
        d.rectangle([3, 5, w - 4, h - 4], fill=(10, 10, 14, 255))
        red = (255, 40, 40, 255)
        digit(d, "3", 5, 6, red)
        d.point((9, 7), fill=red)
        d.point((9, 9), fill=red)
        digit(d, "0", 11, 6, red)
        digit(d, "0", 15, 6, red)
        d.line([(3, h - 1), (5, h - 2)], fill=(60, 60, 70, 255))         # feet
        d.line([(w - 4, h - 1), (w - 6, h - 2)], fill=(60, 60, 70, 255))
    return s.drawn(key, w, h, draw)


def sticks(s, down, key="dc_sticks"):
    w, h = 13, 6

    def draw(d, im):
        c = (230, 200, 140, 255)
        if down:
            d.line([(0, 0), (4, 5)], fill=c)
            d.line([(12, 0), (8, 5)], fill=c)
        else:
            d.line([(0, 3), (5, 0)], fill=c)
            d.line([(12, 3), (7, 0)], fill=c)
    return s.drawn(f"{key}{'d' if down else 'u'}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2

    # intro: plug in, spark, the string lights up
    a, b = G_INTRO
    s.pic(sky(s, "dc_1lwall", (24, 18, 30), (50, 36, 40)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.4, z=1)
    s.show(socket(s), a, b, W - 8, 9, enter="fade", enter_s=0.5, exit="fade", exit_s=0.4, z=4)
    plug_in = a + 2.0
    p = plug_side(s)
    s.glide(p, [(a + 0.5, -8, 9), (plug_in, W - 8 - 4.5 - 8 + 2, 9), (b, W - 8 - 4.5 - 8 + 2, 9)], z=6)
    s.ring(plug_in, W - 12, 9, TINSEL, r=8, width=1, dur=0.4)
    s.show(art(s, "spark"), plug_in, plug_in + 0.4, W - 12, 7, enter="pop", exit="fade", exit_s=0.15, z=8)
    bars = [plug_in + 0.2] + c.beats_in(plug_in + 0.3, b - 0.2) + [b]
    n_bulbs = len(range(1, W, 3))
    for k, (t0, t1) in enumerate(zip(bars, bars[1:])):
        n = min(n_bulbs, round((k + 1) * n_bulbs / max(1, len(bars) - 2)))
        s.pic(bulb_string(s, W, n, sag=3), t0, t1, W / 2, 22, fade_out=0.4 if t1 == b else 0, z=5)

    # 3 a.m.: the alarm clock rattles
    a, b = G_3AM
    s.pic(sky(s, "dc_1lnight", (2, 2, 14), (14, 12, 40)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    s.show(art(s, "moon", 2), a, b, 7, 9, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4, z=3)
    clk = alarm_clock(s)
    beats = c.beats_in(a + 0.5, b - 0.5)
    s.show(clk, a, b, W / 2 + 6, H / 2 + 4, enter="pop", exit="fade", exit_s=0.4, hits=beats, amp=2, z=8)
    for t in beats[::2]:
        s.ring(t, W / 2 + 6, H / 2 + 4, FIRE, r=14, width=1, dur=0.35)
    s.twinkle(a, b, (WHITE,), count=4, z=2)

    # easter: eggs bounce in, the bunny's ears pop up
    a, b = G_EASTER
    s.pic(sky(s, "dc_1lspring", (90, 160, 225), (170, 225, 170)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.3, z=1)
    grass = s.drawn(f"dc_1lgrass{W}", W, 5, lambda d, im: d.rectangle([0, 0, W - 1, 4], fill=(40, 160, 60, 255)))
    s.pic(grass, a, b, W / 2, H - 2.5, fade_in=0.4, fade_out=0.3, z=2)
    for k, (x, e) in enumerate(((6, "egg_p"), (14, "egg_t"), (34, "egg_y"), (42, "egg_p"))):
        t = a + 0.2 + k * 0.35
        s.glide(art(s, e, 2), [(t, x, -5), (t + 0.4, x, H - 8), (t + 0.55, x, H - 12), (t + 0.7, x, H - 8),
                               (b, x, H - 8)], z=6)
    bun = art(s, "bunny", 2)
    s.glide(bun, [(a + 1.2, 24, H + 10), (a + 1.6, 24, H - 8), (b, 24, H - 8)], z=5)

    # the drummer boy's drum
    a, b = G_DRUM
    s.pic(sky(s, "dc_1lbeth", (2, 2, 20), (24, 16, 50)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    s.show(art(s, "drum", 3), a, b, W / 2, H / 2 + 5, enter="pop", exit="fade", exit_s=0.3, z=6)
    marks = [a] + c.beats_in(a + 0.2, b - 0.1) + [b]
    for k, (t0, t1) in enumerate(zip(marks, marks[1:])):
        s.pic(sticks(s, False), t0, t0 + (t1 - t0) * 0.6, W / 2, H / 2 - 7, z=8)
        s.pic(sticks(s, True), t0 + (t1 - t0) * 0.6, t1, W / 2, H / 2 - 5, z=8)
        if k:
            s.ring(t0, W / 2, H / 2 - 2, TINSEL, r=10, width=1, dur=0.3)
    s.show(art(s, "star"), a + 0.3, b, W / 2, 4, enter="top", enter_s=0.4, exit="fade", exit_s=0.3, z=4)

    # sunset on the beach
    a, b = G_SUNSET
    s.pic(sky(s, "dc_1lsunset", (60, 30, 90), (250, 140, 60)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    sea = s.drawn(f"dc_1lsea{W}", W, 12, lambda d, im: (d.rectangle([0, 0, W - 1, 11], fill=(20, 60, 110, 255)),
                                                        [d.point((x, y), fill=(250, 170, 90, 255))
                                                         for y in range(1, 12, 3) for x in range(W // 2 - 4 + y % 2,
                                                                                                W // 2 + 4, 2)]))
    s.glide(sun(s, 6), [(a, W / 2, 6), (b, W / 2, H - 10)], z=3)
    s.pic(sea, a, b, W / 2, H - 6, fade_in=0.4, fade_out=0.4, z=5)

    # the end: the Earth from space, glowing
    a, b = G_END, end
    s.pic(sky(s, "dc_1lspace", (0, 0, 6), (4, 4, 20)), a, b, W / 2, H / 2, fade_in=0.8, fade_out=2.0, z=1)
    s.twinkle(a, b, (WHITE,), count=6, z=2)
    s.show(earth(s, 11, 0.0), a, a + 2.0, W / 2, H / 2, enter="fade", enter_s=0.8, exit=None, z=6)
    s.show(earth(s, 11, 1.0), a + 2.0, b, W / 2, H / 2, enter=None, exit="fade", exit_s=2.0, z=6)
    for t in c.bars_in(a + 2.0, b - 2.0):
        s.ring(t, W / 2, H / 2, TINSEL, r=20, width=1, dur=0.9)
    s.windows = [G_INTRO, G_3AM, G_EASTER, G_DRUM, G_SUNSET, (G_END, c.duration)]
