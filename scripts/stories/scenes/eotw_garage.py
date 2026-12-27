"""The End Of The World - Matrix Garage Right (48x27): the concert on the round stage.

    python matrix_scenes.py stories/scenes/eotw_garage.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ

The video plays on the left door. This door draws the same stage from its own angles, following the song: blue wall and
silhouettes, the singer on the pale stage, and the ring of players turning seen from above. Notes rise from the harp,
petals fall on the key change, and the light closes in at the end.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import (AMBER, DEEP, GOLD, HAIR, ICE, NIGHT, ROSE, SKIN, SLATE, STEEL, T, WHITE, blob, img, line,  # noqa: E402
                         poly, washes)

PREFIX = "eotw_garage"


def silhouettes(s, k, warm=False):
    """Blue wall, black figures: harp, singer, two violins, cello. k = bow / arm position."""
    top, bot = ((90, 30, 90), (255, 130, 60)) if warm else ((16, 44, 120), (80, 140, 235))
    B = (0, 0, 0)

    def f(d, im):
        for y in range(24):
            u = y / 23
            d.line([(0, y), (47, y)], fill=tuple(round(a + (b - a) * u) for a, b in zip(top, bot)) + (255,))
        d.rectangle([0, 24, 47, 26], fill=(12, 14, 30, 255))
        line(d, [(11, 4), (11, 23)], B, 2)                                   # harp: pillar, neck, body, strings
        line(d, [(1, 9), (3, 8), (5, 9), (8, 6), (11, 4)], B, 2)
        line(d, [(1, 9), (8, 23)], B, 2)
        for x, y in ((4, 14), (6, 18), (8, 21)):
            line(d, [(x + 1, 9 if x < 6 else 7), (x + 1, y)], (30, 60, 130))
        blob(d, [16, 4, 19, 7], B)                                           # singer
        d.rectangle([15, 5, 16, 10], fill=B + (255,))
        poly(d, [(16, 8), (19, 8), (19, 13), (16, 13)], B)
        poly(d, [(16, 13), (19, 13), (24, 23), (12, 23)], B)
        for x, y in ((12, 19), (24, 19), (13, 16), (22, 16)):
            d.point((x, y), fill=B + (255,))
        line(d, [(19, 9), (22, 10 - 2 * k), (24, 7 - k)], B)
        for x in (28, 35):                                                   # violins
            blob(d, [x, 10, x + 2, 13], B)
            d.rectangle([x, 13, x + 2, 18], fill=B + (255,))
            d.rectangle([x - 2, 18, x + 2, 19], fill=B + (255,))
            line(d, [(x - 2, 19), (x - 2, 23)], B)
            line(d, [(x + 2, 19), (x + 2, 23)], B)
            line(d, [(x - 4, 14), (x, 13)], B)
            line(d, [(x - 4 + 2 * k, 11), (x - 1, 16 - k)], B)
        blob(d, [42, 8, 44, 11], B)                                          # cello
        d.rectangle([42, 11, 45, 18], fill=B + (255,))
        d.rectangle([42, 18, 46, 23], fill=B + (255,))
        line(d, [(43, 10), (39, 21)], B, 2)
        blob(d, [37, 16, 41, 22], B)
        line(d, [(36, 17 + k * 2), (43, 15 - k)], B)
    return img(s, f"sil_{k}_{int(warm)}", 48, 27, f)


def singer(s, arms):
    """The singer up close: dark hair, slate ruffled dress. arms: 0 down, 1 out, 2 raised, 3 hands at the heart."""
    def f(d, im):
        poly(d, [(12, 10), (16, 10), (17, 15), (24, 24), (4, 24), (11, 15)], SLATE)
        for y, x0, x1 in ((16, 10, 18), (19, 8, 20), (22, 5, 23)):           # ruffles
            for x in range(x0, x1 + 1):
                d.point((x, y + (x % 2)), fill=(150, 156, 220, 255))
        d.rectangle([11, 8, 17, 9], fill=SKIN + (255,))
        d.rectangle([10, 9, 18, 10], fill=(150, 156, 220, 255))
        blob(d, [10, 0, 18, 8], HAIR)
        d.rectangle([10, 4, 11, 9], fill=HAIR + (255,))
        d.rectangle([17, 4, 18, 9], fill=HAIR + (255,))
        d.rectangle([12, 3, 16, 7], fill=SKIN + (255,))
        d.point([(13, 4), (15, 4)], fill=(50, 40, 70, 255))
        d.point((14, 6), fill=(220, 60, 80, 255))
        d.point([(11, 7), (17, 7)], fill=WHITE + (255,))
        for sg in (-1, 1):
            x = 14 + sg * 4
            pts = {0: [(x, 10), (x + sg * 3, 14), (x + sg * 4, 17)], 1: [(x, 10), (x + sg * 5, 11), (x + sg * 9, 9)],
                   2: [(x, 10), (x + sg * 5, 7), (x + sg * 7, 2)], 3: [(x, 10), (x + sg, 13), (14 + sg, 12)]}[arms]
            line(d, pts, SLATE, 2 if arms != 3 else 1)
            d.point(pts[-1], fill=SKIN + (255,))
    return img(s, f"singer_{arms}", 29, 25, f)


def overhead(s, rot):
    """The stage from the ceiling: pale circle, the ring of players, the dress and its long shadow."""
    def f(d, im):
        blob(d, [0, 0, 26, 26], (28, 40, 84))
        blob(d, [3, 3, 23, 23], (150, 170, 215))
        a0 = rot * math.pi / 32
        poly(d, [(13, 13), (13 + 8 * math.cos(1 + a0), 13 + 8 * math.sin(1 + a0)),
                 (13 + 8 * math.cos(1.5 + a0), 13 + 8 * math.sin(1.5 + a0))], (80, 100, 160))
        for k in range(16):
            a = k * math.pi / 8 + a0
            x, y = 13 + 11.6 * math.cos(a), 13 + 11.6 * math.sin(a)
            d.rectangle([round(x), round(y), round(x) + (k % 2), round(y)], fill=(AMBER if k % 2 else GOLD) + (255,))
        blob(d, [10, 10, 16, 16], SLATE)
        blob(d, [12, 12, 14, 14], HAIR)
    return img(s, f"over_{rot}", 27, 27, f)


def stage(s, c=(150, 170, 215)):
    return img(s, "stage" + "%02x%02x%02x" % tuple(c), 48, 13,
               lambda d, im: (blob(d, [-6, 0, 53, 24], tuple(v // 2 for v in c)), blob(d, [-5, 1, 52, 25], c)))


def note(s, c):
    return img(s, "note%02x%02x%02x" % tuple(c), 4, 6, lambda d, im: (
        line(d, [(3, 0), (3, 4)], c), line(d, [(2, 0), (3, 0)], c), d.rectangle([1, 4, 3, 5], fill=tuple(c) + (255,))))


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    washes(s, [(0, NIGHT), (T["key"], (26, 10, 40)), (T["h4"], NIGHT)], end)

    def bowing(t0, t1, warm=False):
        """Swap the two bow positions on every other beat; fade at both ends."""
        ts = [t0] + c.beats_in(t0 + 0.8, t1 - 0.8)[::2] + [t1]
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            s.pic(silhouettes(s, k % 2, warm), a, b, W / 2, H / 2, z=10,
                  fade_in=0.7 if k == 0 else 0, fade_out=0.7 if k == len(ts) - 2 else 0)
        for j, b in enumerate(c.bars_in(t0 + 0.8, t1 - 2.4)):                # notes rising from the harp
            x = 7 + (j * 5) % 11
            s.glide(note(s, (WHITE, GOLD, ICE)[j % 3]), [(b, x, 10), (b + 2.2, x + 6, -5)], z=16)

    def close(t0, t1, poses, col=(150, 170, 215)):
        """The singer on the pale stage; `poses` = [(time, arms)]."""
        s.pic(stage(s, col), t0, t1, W / 2, H - 6, fade_in=0.7, fade_out=0.7, z=8)
        s.twinkle(t0, t1, (ICE, STEEL), count=4, z=2)
        ts = [t0] + [t for t, _ in poses[1:]] + [t1]
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            key = singer(s, poses[k][1])
            s.pic(key, a, b, W / 2, H - s.size(key)[1] / 2 - 1, z=14, fade_in=0.7 if k == 0 else 0,
                  fade_out=0.7 if k == len(ts) - 2 else 0)

    def empty(t0, t1):
        """The pale stage with nobody on it, for the word GOODBYE."""
        s.pic(stage(s), t0, t1, W / 2, H - 6, fade_in=0.4, fade_out=0.7, z=7)
        s.twinkle(t0, t1, (ICE, GOLD), count=5, z=2)

    def above(t0, t1):
        """Two frames a beat of slow turning; the pattern repeats every 4 frames (one player's spacing)."""
        ts = [t0]
        while ts[-1] < t1 - 0.45:
            ts.append(ts[-1] + 0.3)
        ts[-1] = t1
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            s.pic(overhead(s, k % 8), a, b, W / 2, H / 2, z=10, fade_in=0.29 if k == 0 else 0,
                  fade_out=0.29 if k == len(ts) - 2 else 0)

    def words(rows, t1):
        for t, txt, y, col, sh in rows:
            s.show(s.word(txt, col, font=6, shade=sh), t, t1, W / 2, y, enter="fade", enter_s=0.3, exit="fade", z=30)

    close(0.6, 21.0, [(0, 0), (T["sun"], 2), (12.6, 0), (T["sea"], 1), (19, 3)])
    above(21.2, 27.0)
    bowing(27.2, 33.6)
    close(33.8, 48.9, [(0, 1), (T["birds"], 2), (40.6, 0), (T["stars"], 2), (47, 0)])
    bowing(49.1, 61.2)
    close(61.4, 75.8, [(0, 0), (T["morning"], 2), (67.6, 3), (70.98, 1)])
    above(76.0, 82.7)
    close(82.9, 104.3, [(0, 1), (87.9, 0), (T["heart"], 3), (97.6, 0), (T["eyes"], 3)])
    bowing(104.5, 111.0)
    close(111.2, T["bye1"], [(0, 1), (113.0, 2)])
    empty(T["bye1"] - 0.5, 116.9)
    bowing(T["key"], 125.0, warm=True)
    close(125.2, 132.5, [(0, 1), (127.5, 2), (130, 1)], (235, 150, 110))
    for j, b in enumerate(c.beats_in(T["key"], 130.5)):                      # rose petals on the key change
        x = (j * 17) % 46 + 1
        p = img(s, f"petal{j % 2}", 2, 2, lambda d, im: d.rectangle([0, 0, 1, j % 2], fill=((ROSE, (255, 170, 190))[j % 2]) + (255,)))
        s.glide(p, [(b, x, -2), (b + 2.4, x + (4 if j % 2 else -4), 28)], z=18)
    above(132.7, 139.0)
    close(139.2, T["bye2"], [(0, 0), (141.5, 2)])
    empty(T["bye2"] - 0.5, 149.6)
    bowing(T["swell"], 159.4)
    above(159.6, 165.4)
    close(165.6, 169.2, [(0, 3)], DEEP)
    words([(53.2, "THE END", 23, WHITE, STEEL)], 55.2)
    words([(108.9, "THE END", 23, WHITE, STEEL)], 111.0)
    words([(T["bye1"], "GOODBYE", 7, GOLD, ROSE)], 116.8)
    words([(T["bye2"], "GOODBYE", 7, GOLD, ROSE)], 147.4)
