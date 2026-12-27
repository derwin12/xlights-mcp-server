"""The End Of The World - Matrix Seeds (28x27): the last star over a little house.

    python matrix_scenes.py stories/scenes/eotw_seeds.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ

A slow window scene. A small house sleeps under a sky full of stars and a moon that wanes with every verse. Stars fall
on the bars, more of them on the title lines; the lamp goes on at 'wake'. On the key change the stars fly back up, and
after the last goodbye they go out one by one until a single star is left.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import GOLD, ICE, NIGHT, STEEL, T, VIOLET, WHITE, blob, img, line, moon, poly, star, washes  # noqa: E402

PREFIX = "eotw_seeds"


def house(s, lit):
    def f(d, im):
        poly(d, [(0, 5), (6, 0), (12, 5)], (170, 70, 90))
        d.rectangle([9, 0, 10, 3], fill=(130, 90, 100, 255))
        d.rectangle([1, 5, 11, 11], fill=(96, 104, 170, 255))
        d.rectangle([3, 7, 5, 9], fill=((255, 200, 70) if lit else (40, 50, 100)) + (255,))
        d.rectangle([8, 8, 9, 11], fill=(150, 90, 60, 255))
    return img(s, f"house{int(lit)}", 13, 12, f)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    washes(s, [(0, NIGHT), (T["h1"], (24, 10, 60)), (T["v2"], (4, 14, 50)), (T["h2"], (24, 10, 60)),
               (T["morning"], (50, 26, 60)), (T["cant"], (4, 14, 50)), (T["h3"], (24, 10, 60)),
               (T["key"], (54, 34, 90)), (T["h4"], (24, 10, 60)), (T["hush"], NIGHT)], end)
    hill = img(s, "hill", W, 7, lambda d, im: (blob(d, [-8, 0, 22, 16], (16, 70, 60)), blob(d, [8, 2, 40, 18], (12, 54, 54))))
    s.pic(hill, 0.3, end, W / 2, H - 3.5, z=14, fade_in=1.2, fade_out=2.0)
    lamp = [(0.3, T["wake"], False), (T["wake"], T["cant"], True), (T["cant"], T["life"], False), (T["life"], T["bye2"], True),
            (T["bye2"], end, False)]
    for a, b, lit in lamp:                                                   # the lamp goes out on the last goodbye
        s.pic(house(s, lit), a, b, 9, H - 9.5, z=16, fade_in=1.2 if a < 1 else 0, fade_out=2.0 if b == end else 0)
        if lit:
            for t in c.bars_in(a, b - 2.5):
                puff = img(s, "puff", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(130, 140, 190, 255)))
                s.glide(puff, [(t, 13, H - 16), (t + 2.2, 17, H - 22)], z=12)
    phases = [(0.6, 0), (T["v2"], 0.3), (T["wake"], 0.5), (T["v3"], 0.68), (T["key"], 0), (T["h4"], 0.68)]
    for (a, ph), b in zip(phases, [t for t, _ in phases[1:]] + [T["swell"]]):
        s.show(moon(s, 3, ph), a, b, 22, 5, enter="fade", enter_s=1.0, exit="fade", exit_s=1.0, z=6)

    spots = [(3, 2), (8, 5), (14, 3), (14, 9), (3, 9), (20, 12), (26, 11), (17, 1)]
    out = c.bars_in(T["hush"], end - 4)
    for k, (x, y) in enumerate(spots):
        last = k == 2                                                        # this one never goes out
        t1 = end if last else out[min(k, len(out) - 1)]
        s.show(star(s, k % 3 == 2, WHITE if last else (ICE, STEEL, GOLD)[k % 3]), 0.8 + 0.45 * k, t1, x, y,
               enter="fade", enter_s=0.8, exit="fade", exit_s=1.8 if last else 0.8, hits=(), z=5)
    trail = img(s, "shoot", 7, 5, lambda d, im: (line(d, [(0, 0), (4, 3)], (80, 110, 190)), line(d, [(3, 2), (5, 3)], ICE),
                                                 d.rectangle([5, 3, 6, 4], fill=(255, 255, 255, 255))))
    rise = img(s, "rise", 7, 5, lambda d, im: (line(d, [(0, 4), (4, 1)], (150, 90, 60)), line(d, [(3, 2), (5, 1)], GOLD),
                                               d.rectangle([5, 0, 6, 1], fill=(255, 255, 255, 255))))
    busy = [(T["h1"], 33.3), (T["h2"], T["h2z"]), (T["h3"], T["key"]), (T["h4"], T["hush"])]
    n = 0
    for t in c.beats_in(6.0, T["swell"]):
        hot = any(a <= t < b for a, b in busy)
        if T["key"] - 0.1 <= t < T["h4"] - 0.5:                              # the stars fly back up into the sky
            n += 1
            x = (n * 11) % 24
            s.glide(rise, [(t, x, H - 8), (t + 0.9, x + 16, -5)], z=8)
        elif t in c.bars and (hot or c.bars.index(t) % 2 == 0) or (hot and c.beats.index(t) % 4 == 2):
            n += 1
            x = (n * 13) % 22 - 2
            s.glide(trail, [(t, x, -3), (t + 0.8, x + 18, 15)], z=8)
    s.ring(T["key"], W / 2, H / 2, VIOLET, r=22, width=2, dur=1.0, z=9)
