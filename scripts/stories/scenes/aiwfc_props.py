"""All I Want for Christmas Is You - window / Seeds / minis / columns / 2R stories (one story per prop; thin wrappers
aiwfc_window_soldier.py, aiwfc_window_wish.py, aiwfc_seeds_toyland.py, aiwfc_minis.py, aiwfc_columns.py, aiwfc_2r.py).
Scenes key off single hook words.

  Window Frame-Upper-1 Matrix 13x27  a toy soldier on guard: he salutes on the beats in the choruses, his wind-up key
        turns on the bars; snow in the verses, gold sparkle on the stage at the end
  Window Frame-Upper-3 Matrix 17x27  the girl's wish: a night sky, the wishing star crosses on each 'wish', a gift on
        'presents', a stocking on 'stocking', bells swing in the bridge, a star at the end
  Matrix Seeds 28x27 (prod 28x41)    snowy toyland: toy soldiers march back and forth on the bars (on the beats in the
        choruses), the polar bear, a tree; Santa crosses on 'santa', the reindeer on 'reindeer'
  Matrix-mini-left / right 25x24     Mariah in the left window, the toys (soldier + bear) in the right; hearts fly
        across on 'christmas' in the choruses, a gift on 'presents', the sleigh crosses both on 'sleigh'
  Matrix - ColL / ColR               the hook words CHRISTMAS, WISH, SNOW, SANTA, BELLS, LIGHTS, GIFTS
  Matrix - 2R 48x32                  the video: the night street and toy-shop window with the girl, the snowy
        toyland march, CHRISTMAS / the wishing star in the choruses, the bridge's lights and sleigh, the gold stage
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from aiwfc_common import (BRIDGE, CHORUS, CREAM, DEEP, GOLD, GREEN, ICE, INTRO, NIGHT, OUTRO, RED, SILVER,  # noqa: E402
                          WHITE, art, first, march, times)


def parts(s):
    end = s.cues.duration - 0.2
    (c1a, c1z), (c2a, c2z), (c3a, c3z) = CHORUS
    return [("intro", 0.4, INTRO[1]), ("verse1", INTRO[1], c1a), ("chorus1", c1a, c1z), ("verse2", c1z, c2a),
            ("chorus2", c2a, c2z), ("bridge", BRIDGE[0], BRIDGE[1]), ("chorus3", c3a, c3z),
            ("outro", OUTRO[0], end)]


def loud(name):
    return name.startswith("chorus") or name == "outro"


def window_soldier(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    sol, key = art(s, "soldier"), art(s, "key")
    for name, a, b in parts(s):
        s.wash(a, b, (8, 10, 24) if not loud(name) else (30, 6, 4), z=0, fade_in=0.4, fade_out=0.4)
        hits = c.beats_in(a + 0.2, b) if loud(name) else c.bars_in(a, b)
        s.show(sol, a, b, cx, s.H - 9, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        pts = [(a, cx, s.H - 17)] + [(t, cx + ((k % 2) * 2 - 1), s.H - 17) for k, t in enumerate(c.bars_in(a, b))]
        s.glide(key, pts + [(b, cx, s.H - 17)], z=18)
        if loud(name):
            s.twinkle(a, b, (GOLD, WHITE), count=3, z=3)
        else:
            s.snow(a, b, count=3, speed=5, z=3)
    s.windows = [(0.0, c.duration)]


def window_wish(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    s.wash(0.4, end, NIGHT, z=0, fade_in=1.5, fade_out=1.5)
    s.twinkle(0.4, end, (WHITE, SILVER), count=4, z=2)
    for t in times(s, "wish"):
        s.glide(art(s, "wish"), [(t - 0.3, -4, s.H - 4), (t + 1.6, s.W + 4, 2)], z=24)
        s.ring(t + 0.8, cx, s.H // 2, GOLD, r=10, width=1, dur=0.6, z=22)
    for word, sprite in (("presents", "gift"), ("stocking", "stocking"), ("tree", "tree"), ("snow", "star_s")):
        for t in times(s, word):
            s.show(art(s, sprite), t, t + 4.0, cx, s.H - 7, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.4,
                   z=20)
    a, b = BRIDGE
    bell = art(s, "bell")
    pts = [(a, cx, 10)] + [(t, cx + ((k % 2) * 2 - 1), 10) for k, t in enumerate(c.beats_in(a, b))]
    s.glide(bell, pts + [(b, cx, 10)], z=20)
    s.show(art(s, "star"), OUTRO[0], end, cx, 6, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5,
           hits=c.bars_in(OUTRO[0] + 1, end - 2), amp=1, z=24)
    s.windows = [(0.0, c.duration)]


def seeds_toyland(s):
    c = s.cues
    end = c.duration - 0.2
    cx, H = s.W // 2, s.H
    fy = H - 8
    s.wash(0.4, end, (14, 16, 30), z=0, fade_in=1.0, fade_out=1.5)

    def ground(d, im):
        d.rectangle([0, 0, s.W - 1, 2], fill=(230, 235, 250, 255))
    s.pic(s.drawn(f"aw_snowground{s.W}", s.W, 3, ground), 0.6, end, cx, H - 1, fade_in=1.0, fade_out=1.5, z=6)
    s.show(art(s, "tree"), 0.8, end, 5, fy - 2, enter="fade", enter_s=1.0, exit="fade", exit_s=1.5, z=8)
    sol = art(s, "soldier_s")
    for name, a, b in parts(s):
        beat_step = loud(name)
        ts = c.beats_in(a, b) if beat_step else c.bars_in(a, b)
        for j in range(3):                          # three little soldiers marching back and forth
            pts = [(a, 10 + j * 5, fy)]
            for k, t in enumerate(ts):
                pts.append((t, 10 + j * 5 + (k % 8 if (k // 8) % 2 == 0 else 7 - k % 8), fy - (k % 2)))
            s.glide(sol, pts + [(b, 10 + j * 5, fy)], z=20 + j)
        if loud(name):
            s.twinkle(a, b, (GOLD, WHITE), count=4, z=3)
        else:
            s.snow(a, b, count=5, speed=6, z=3)
    s.show(art(s, "bear"), INTRO[1], end, s.W - 5, fy - 1, enter="fade", enter_s=0.6, exit="fade", exit_s=1.5, z=18)
    for t in times(s, "santa"):
        s.glide(art(s, "santa"), [(t, -6, 8), (t + 3.0, s.W + 6, 8)], z=26)
    for t in times(s, "reindeer"):
        s.glide(art(s, "reindeer"), [(t, s.W + 6, 9), (t + 2.5, -6, 6)], z=26)
    s.windows = [(0.0, c.duration)]


def minis(s, L="Matrix-mini-left", R="Matrix-mini-right"):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    for m in (L, R):
        s.on(m).wash(0.4, end, (14, 16, 30), z=0, fade_in=1.5, fade_out=1.5)
    mariah, sol, bear = art(s, "mariah"), art(s, "soldier", flip=True), art(s, "bear")

    def across(key, t, x0, x1, dur=1.2, lift=8, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - 6 - lift), (t + dur, x1, y - 6)], z=z)

    for name, a, b in parts(s):
        hits = c.beats_in(a + 0.3, b - 0.3)[::2] if loud(name) else c.bars_in(a, b)
        s.show(mariah, a, b, lx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        s.show(sol, a, b, rx - 4, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits[1:], amp=1, z=20)
        s.show(bear, a, b, rx + 6, y + 3, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, z=19)
        for m in (L, R):
            if loud(name):
                s.on(m).twinkle(a, b, (GOLD, WHITE), count=3, z=3)
            else:
                s.on(m).snow(a, b, count=3, speed=5, z=3)
        if name.startswith("chorus"):
            for k, t in enumerate(times(s, "christmas", a, b)):
                across(art(s, "heart"), t, *((lx + 4, rx - 4) if k % 2 == 0 else (rx - 4, lx + 4)))
    for t in times(s, "presents"):
        across(art(s, "gift"), t, rx - 4, lx + 4, dur=1.6)
    for t in times(s, "sleigh"):
        s.glide(art(s, "sleigh"), [(t, lx - 16, ly - 6), (t + 3.0, rx + 16, ly - 8)], z=26)
    s.windows = [(0.0, c.duration)]


def columns(s, L="Matrix - ColL", R="Matrix - ColR"):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    for prefix, text, col, sh in (("wish", "WISH", GOLD, DEEP), ("snow", "SNOW", WHITE, (60, 80, 160)),
                                  ("santa", "SANTA", RED, WHITE), ("bells", "BELLS", GOLD, DEEP),
                                  ("lights", "LIGHTS", GOLD, RED), ("presents", "GIFTS", RED, GOLD),
                                  ("reindeer", "DEER", GOLD, DEEP), ("christmas", "CHRISTMAS", RED, WHITE)):
        for t in times(s, prefix):
            t1 = t + 1.3
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
    s.windows = [(0.0, c.duration)]


def m2r(s):
    c = s.cues
    end = c.duration - 0.1
    cx = s.W // 2

    def street(a, b):
        s.wash(a, b, (10, 8, 20), z=0, fade_in=0.8, fade_out=0.4)
        s.snow(a, b, count=6, speed=5, z=3)
        s.twinkle(a, b, (GOLD, CREAM), count=10, z=2)          # the street's fairy lights

        def shop(d, im):
            d.rectangle([0, 0, im.width - 1, im.height - 1], outline=(255, 190, 60, 255))
            d.rectangle([1, 1, im.width - 2, im.height - 2], fill=(70, 35, 12, 255))
        s.pic(s.drawn("aw_shop2r", 26, 20, shop), a, b, 30, 13, fade_in=0.6, fade_out=0.4, z=8)
        s.show(art(s, "soldier"), a + 0.8, b, 24, 15, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4, z=12)
        s.show(art(s, "bear"), a + 1.2, b, 36, 17, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4, z=12)
        s.show(art(s, "girl", 2), a + 0.4, b, 9, s.H - 10, enter="left", enter_s=1.0, exit="fade", exit_s=0.4, z=16)
        for t in times(s, "wish", a, b):
            s.glide(art(s, "wish"), [(t - 0.3, 2, s.H - 4), (t + 1.6, s.W - 4, 2)], z=24)
        for t in times(s, "presents", a, b):
            s.show(art(s, "gift"), t, b, 30, 18, enter="pop", enter_s=0.3, exit="fade", exit_s=0.4, z=13)

    def toyland(a, b, loud_=False):
        s.wash(a, b, (16, 18, 34), z=0, fade_in=0.4, fade_out=0.4)
        s.snow(a, b, count=8, speed=6, z=3)
        ground = s.drawn("aw_ground48", s.W, 3, lambda d, im: d.rectangle([0, 0, s.W - 1, 2],
                                                                          fill=(230, 235, 250, 255)))
        s.pic(ground, a, b, cx, s.H - 1, fade_in=0.4, fade_out=0.4, z=6)
        sol = art(s, "soldier")
        for j in range(4):
            march(s, sol, a + j * 0.4, b, -6 - j * 10, s.W + 6 + (3 - j) * 10, s.H - 9, z=20 + j)
        for word, sprite in (("santa", "santa"), ("reindeer", "reindeer"), ("snow", "bear"),
                             ("stocking", "stocking"), ("mistletoe", "mistletoe"), ("tree", "tree")):
            for t in times(s, word, a, b):
                s.show(art(s, sprite), t, min(t + 4, b), cx, 9, enter="pop", enter_s=0.3, exit="fade", exit_s=0.4,
                       z=24)

    def chorus(n, a, b):
        col = (RED, SILVER, GOLD)[n]
        s.wash(a, b, (24, 4, 6) if n != 1 else (8, 10, 26), z=0, fade_in=0.3, fade_out=0.3)
        s.twinkle(a, b, (WHITE, col), count=12, z=3)
        s.show(art(s, "mariah", 2), a + 0.3, b, 10, s.H - 15, enter="left", enter_s=0.5, exit="fade", exit_s=0.3,
               hits=c.beats_in(a + 0.8, b)[::2], amp=1, z=20)
        for t in times(s, "christmas", a, b):
            s.show(s.word("CHRISTMAS", col, font=5, shade=DEEP), t, t + 1.6, 30, 6, enter="top", enter_s=0.25,
                   exit="fade", exit_s=0.2, z=24)
        for t in times(s, "wish", a, b):
            s.glide(art(s, "wish"), [(t - 0.3, 20, s.H - 2), (t + 1.6, s.W - 4, 2)], z=26)
        for k, t in enumerate(c.bars_in(a, b)):
            s.ring(t, 34, 20, (col, WHITE)[k % 2], r=12, width=1, dur=0.5, z=8)

    def bridge(a, b):
        s.wash(a, b, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
        s.show(art(s, "tree", 2), a, b, cx, s.H - 9, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.3, z=12)
        tl = first(s, "lights", a, b, a + 1)
        for n, t in enumerate(t for _, t, _ in c.words if tl <= t < b):
            s.ring(t, cx + ((n * 5) % 9 - 4) * 2, s.H - 9 + ((n * 3) % 5 - 2) * 2, (RED, GOLD, WHITE, GREEN)[n % 4],
                   r=3, width=1, dur=0.5, z=14)
        tsl = first(s, "sleigh", a, b) or first(s, "bells", a, b)
        if tsl:
            s.glide(art(s, "reindeer"), [(tsl - 0.5, -4, 6), (tsl + 3.5, s.W + 16, 3)], z=20)
            s.glide(art(s, "sleigh"), [(tsl - 0.5, -16, 7), (tsl + 3.5, s.W + 4, 4)], z=20)

    def stage(a, end_):
        s.wash(a, end_, (40, 22, 0), z=0, fade_in=0.6, fade_out=1.5)
        s.twinkle(a, end_, (GOLD, CREAM, WHITE), count=24, z=2)
        for x, fl in ((5, False), (s.W - 6, True)):
            s.show(art(s, "cane", 2, flip=fl), a, end_, x, s.H - 9, enter="bottom", enter_s=0.6, exit="fade",
                   exit_s=1.5, z=14)
        s.show(art(s, "mariah", 2), a + 0.4, end_, cx, s.H - 15, enter="bottom", enter_s=0.6, exit="fade",
               exit_s=1.5, hits=c.beats_in(a + 1, end_ - 2)[::2], amp=1, z=20)
        for t in times(s, "christmas", a, end_):
            s.ring(t, cx, 14, (GOLD, RED, WHITE)[int(t) % 3], r=30, width=2, dur=0.7, z=22)
        s.show(art(s, "star"), end_ - 6, end_, cx, 5, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=26)

    (c1a, c1z), (c2a, c2z), (c3a, c3z) = CHORUS
    street(0.4, INTRO[1])
    toyland(INTRO[1], c1a)
    chorus(0, c1a, c1z)
    toyland(c1z, c2a)
    chorus(1, c2a, c2z)
    bridge(BRIDGE[0], BRIDGE[1])
    chorus(2, c3a, c3z)
    toyland(OUTRO[0], 222.0, loud_=True)
    stage(222.0, end)
    s.windows = [(0.0, c.duration)]
