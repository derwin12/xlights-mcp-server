"""The End Of The World - Matrix - 2R (48x32): the sun, the sea and a little boat.

    python matrix_scenes.py stories/scenes/eotw_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

One seascape all song long that the words change: sunrise on 'sun', the tide on 'sea', gulls on 'birds', night on
'stars', a new day on 'morning', the sun beating as a heart, rain on 'cry', and the boat sailing away on 'goodbye'.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import (AMBER, GOLD, ICE, ROSE, STEEL, T, WHITE, beatpulse, blob, fly, heart, img,  # noqa: E402
                         line, moon, poly, star, sun, tear, washes)

PREFIX = "eotw_2r"
SEA = 21                                    # the horizon row


def wave(s, name, col, crest, phase):
    import math

    def f(d, im):
        for x in range(64):
            y = round(1.5 + 1.4 * math.sin((x + phase) * math.pi / 8))
            d.line([(x, y), (x, 13)], fill=tuple(col) + (255,))
            d.point((x, y), fill=tuple(crest) + (255,))
    return img(s, name, 64, 14, f)


def boat(s):
    def f(d, im):
        line(d, [(6, 0), (6, 10)], (200, 170, 130))
        poly(d, [(7, 1), (7, 8), (12, 8)], WHITE)
        poly(d, [(5, 3), (5, 8), (1, 8)], ROSE)
        poly(d, [(0, 10), (13, 10), (11, 13), (2, 13)], (190, 110, 60))
    return img(s, "boat", 14, 14, f)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    DAWN, DAY, DUSK, DARK, GREY = (60, 20, 50), (20, 70, 150), (90, 28, 40), (4, 8, 40), (26, 36, 66)
    washes(s, [(0, DARK), (5.5, DAWN), (T["sun"], DAY), (T["h1"], DUSK), (T["v2"], DAY), (42.5, DARK),
               (T["wake"] - 1, DAWN), (T["morning"], DAY), (T["cant"], DARK), (T["life"], DAY), (97.2, GREY),
               (T["key"], (110, 50, 20)), (T["h4"], DUSK), (T["hush"], DARK)], end)

    # the sea: two rows of waves drifting opposite ways, a bar at a time
    back, front = wave(s, "wave_b", (10, 60, 130), (60, 130, 220), 0), wave(s, "wave_f", (6, 36, 96), (90, 190, 230), 5)
    bars = [0.2] + c.bars_in(1.5, end - 1.5) + [end]
    for k, (a, b) in enumerate(zip(bars, bars[1:])):
        sg = 1 if k % 2 else -1
        fi, fo = (1.2 if k == 0 else 0), (1.2 if k == len(bars) - 2 else 0)
        s.pic(back, a, b, W / 2 - 3 * sg, SEA + 6, to=(W / 2 + 3 * sg, SEA + 6), z=10, fade_in=fi, fade_out=fo)
        s.pic(front, a, b, W / 2 + 4 * sg, SEA + 11, to=(W / 2 - 4 * sg, SEA + 11), z=16, fade_in=fi, fade_out=fo)

    def sunlit(t0, t1, x, y):
        """The sun with its rays turning on each beat."""
        ts = [t0] + c.beats_in(t0 + 0.2, t1 - 0.4) + [t1]
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            s.pic(sun(s, 5, rot=0.39 * (k % 2)), a, b, x, y, z=6, fade_out=0.3 if k == len(ts) - 2 else 0)

    ball = sun(s, 5, rays=False)
    s.glide(ball, [(5.5, 24, SEA + 7), (T["sun"], 24, 9)], z=6)
    sunlit(T["sun"], T["h1"], 24, 9)
    s.ring(T["sun"], 24, 9, GOLD, r=18, width=2, dur=0.9, z=5)
    foam = wave(s, "wave_big", (20, 110, 170), WHITE, 2)                       # the sea rushing in
    s.glide(foam, [(T["sea"] - 0.4, W / 2 - 60, SEA + 3), (T["shore"], W / 2, SEA + 3), (18.6, W / 2, SEA + 3),
                   (20.4, W / 2 + 6, H + 8)], z=18)
    s.glide(ball, [(T["h1"], 24, 9), (T["v2"] - 0.6, 24, SEA + 7)], z=6)       # it sinks through the title line

    sunlit(T["v2"], 42.4, 37, 7)
    for k, (dt, y) in enumerate(((0, 8), (0.5, 13), (1.1, 5), (2.2, 11))):
        fly(s, T["birds"] + dt, T["birds"] + dt + 3.6, (-6, y + 4), (54, y - 3), (WHITE, ICE)[k % 2], z=20)
    s.show(moon(s, 4), 42.8, T["wake"] - 1, 39, 7, enter="fade", enter_s=0.8, exit="fade", exit_s=0.8, z=6)
    spots = [(6, 5), (14, 12), (22, 4), (29, 10), (10, 16), (18, 8), (26, 16), (33, 15)]
    for k, (t, (x, y)) in enumerate(zip(c.beats_in(T["stars"] - 0.1, 50), spots)):
        fall = 53.6 + k * 0.95                                                # one by one they fall in the sea
        st = star(s, k % 2 == 0)
        s.show(st, t, fall, x, y, enter="pop", z=7)
        s.glide(st, [(fall, x, y), (fall + 0.6, x + 4, SEA + 1)], z=7)
        s.ring(fall + 0.6, x + 4, SEA + 2, ICE, r=5, width=1, dur=0.5, z=17)

    s.glide(ball, [(T["wake"] - 1, 10, SEA + 7), (T["morning"], 12, 8)], z=6)  # morning again
    s.ring(T["morning"], 12, 8, GOLD, r=16, width=2, dur=0.8, z=5)
    sunlit(T["morning"], T["same"], 12, 8)
    bt = boat(s)
    def sail(t0, t1, xa, xb, fade=0.0):
        """The boat bobbing along, up and down on alternate beats."""
        ts = [t0] + c.beats_in(t0 + 0.3, t1 - 0.3) + [t1]
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            u, v = (a - t0) / (t1 - t0), (b - t0) / (t1 - t0)
            s.pic(bt, a, b, xa + (xb - xa) * u, SEA - 3 + k % 2, to=(xa + (xb - xa) * v, SEA - 3 + (k + 1) % 2), z=13,
                  fade_out=fade if k == len(ts) - 2 else 0)
    sail(T["wake"], T["cant"], -8, 26)
    s.glide(ball, [(T["same"], 12, 8), (72.4, 30, 5), (T["cant"], 44, SEA + 7)], z=6)   # one whole day goes by
    sail(T["cant"], T["life"], 26, 26)
    s.show(moon(s, 4, 0.55), T["cant"] + 0.4, T["life"], 38, 7, enter="fade", exit="fade", z=6)
    for k, (x, y) in enumerate(spots[:6]):
        s.show(star(s, k % 2 == 1), T["cant"] + 0.4 + k * 0.4, T["life"], x, y, enter="fade", exit="fade", z=7)
    s.glide(ball, [(T["life"], 6, SEA + 7), (86.3, 38, 8)], z=6)
    sunlit(86.3, T["heart"], 38, 8)
    sail(T["life"], 104.3, 26, 22)
    beatpulse(s, heart(s, 1), heart(s, 2), T["heart"], 97.2, 38, 9)           # the sun is a beating heart
    cloud = img(s, "cloud", 26, 8, lambda d, im: (blob(d, [0, 3, 10, 7], (130, 145, 185)), blob(d, [5, 0, 17, 7], (165, 180, 215)),
                                                  blob(d, [14, 2, 25, 7], (130, 145, 185))))
    s.show(cloud, 97.2, 113.8, 24, 5, enter="left", enter_s=1.6, exit="fade", exit_s=1.0, z=9)
    for k, t in enumerate(c.beats_in(T["eyes"] - 0.2, 112.6)):
        for j in range(2):
            x = 14 + (k * 7 + j * 11) % 21
            s.glide(tear(s), [(t + j * 0.28, x, 9), (t + j * 0.28 + 0.75, x, SEA + 2)], z=8)
    sail(104.3, 116.8, 22, 58)                                                # the boat leaves
    s.show(s.word("BYE", WHITE, font=6, shade=STEEL), T["bye1"], 116.8, 14, 8, enter="fade", exit="fade", z=30)

    sunlit(T["key"], T["h4"], 24, 10)
    s.ring(T["key"], 24, 10, GOLD, r=30, width=3, dur=1.2, z=5)
    for k, b in enumerate(c.bars_in(T["key"] + 0.5, 128.8)):
        fly(s, b, b + 3.2, (-6, 6 + k * 4 % 12), (54, 3 + k * 5 % 12), (WHITE, GOLD, ICE)[k % 3], big=k % 2 == 0, z=20)
    s.twinkle(T["key"], T["h4"], (GOLD, AMBER, WHITE), count=6, z=17)
    s.glide(ball, [(T["h4"], 24, 10), (T["bye2"], 24, SEA + 2), (T["hush"], 24, SEA + 8)], z=6)   # the last sunset
    sail(T["bye2"] - 4, T["hush"], 14, 57)
    s.show(moon(s, 5), T["hush"] + 0.5, end, 24, 8, enter="fade", enter_s=1.5, exit="fade", exit_s=3.0, z=6)
    path = img(s, "path", 9, 8, lambda d, im: [line(d, [(4 - w, y), (4 + w, y)], (190, 205, 250))
                                              for y, w in ((0, 1), (2, 3), (4, 2), (6, 4))])
    s.show(path, T["hush"] + 1.5, end, 24, SEA + 6, enter="fade", enter_s=1.5, exit="fade", exit_s=3.0, z=18)
    for k, (t, (x, y)) in enumerate(zip(c.bars_in(T["swell"], end - 4), [p for p in spots if not 15 < p[0] < 33] + [(43, 13), (38, 4)])):
        s.show(star(s, k % 2 == 0), t, end, x, y, enter="fade", enter_s=0.5, exit="fade", exit_s=2.0, z=7)
