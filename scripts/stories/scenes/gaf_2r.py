"""Gene Autry 'Frosty The Snowman' - Matrix - 2R (48x32): a tour of the video's places.

    python matrix_scenes.py stories/scenes/gaf_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  verse 1     the snowy field under the pastel sky, pines along the back; FROSTY in snow-white letters on the first
              'frosty', the letters hopping on the bars
  the magic   Frosty in the middle of the field dancing on the beats, the three kids beside him, gold sparkles
  break       night falls: the moon rises over the pines, stars twinkle, a shooting star on every other bar
  village     the pink-brick street with a lamp post: Frosty walks through with his broom on 'broomstick', the
              little car drives by on 'traffic', the cop's STOP paddle pops up on 'stop'
  goodbye     the red-brick bridge: Frosty and the kids on top, a heart on 'cry'
  finale      back in the field: dancing, footprints on the 'thump's, Frosty walks off over the hill, smaller and
              smaller, on 'hills'
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import (BREAK, FINAL, GOODBYE, MAGIC, MUSTARD, SKY, VERSE2, WHITE, art, frosty, pines,  # noqa: E402
                        sky, snowfield, times)

PREFIX = "gaf_2r"
DAY = ((90, 140, 190), (196, 222, 244))
NIGHT = ((6, 12, 30), (30, 48, 86))


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def field(s, a, b, night=False):
    W, H = s.W, s.H
    s.pic(sky(s, "gaf_2rnight" if night else "gaf_2rsky", *(NIGHT if night else DAY)), a, b, W / 2, H / 2,
          fade_in=0.8, fade_out=0.8, z=1)
    s.pic(pines(s, "gaf_2rpines", h=9, color=(40, 64, 96) if night else (70, 104, 140)), a, b, W / 2, H - 10.5,
          fade_in=0.8, fade_out=0.8, z=2)
    s.pic(snowfield(s, "gaf_2rsnow", rows=7), a, b, W / 2, H - 3.5, fade_in=0.8, fade_out=0.8, z=3)


def town(s):
    W, H = s.W, s.H

    def draw(d, im):
        brick, brick_d, roof, win = (228, 142, 156), (170, 90, 104), (246, 249, 255), (255, 236, 160)
        for x0, w, h in ((0, 14, 18), (15, 11, 22), (27, 12, 16), (40, 8, 20)):
            top = H - 6 - h
            d.rectangle([x0, top, x0 + w - 1, H - 6], fill=brick)
            d.line([(x0, top), (x0 + w - 1, top)], fill=roof)                   # snow on the roof
            for yy in range(top + 2, H - 7, 3):
                d.line([(x0, yy), (x0 + w - 1, yy)], fill=brick_d)              # brick courses
            for wx in range(x0 + 2, x0 + w - 2, 4):
                for wy in range(top + 3, H - 9, 6):
                    d.rectangle([wx, wy, wx + 1, wy + 2], fill=win)             # lit windows
        d.rectangle([0, H - 6, W - 1, H - 1], fill=(200, 210, 225))               # the street
        d.line([(0, H - 6), (W - 1, H - 6)], fill=(246, 249, 255))
        d.rectangle([33, H - 22, 33, H - 6], fill=(36, 66, 122))                  # lamp post
        d.rectangle([32, H - 24, 34, H - 22], fill=(255, 236, 160))
    return s.drawn("gaf_2rtown", W, H, draw)


def bridge(s):
    W, H = s.W, s.H

    def draw(d, im):
        brick, brick_d = (206, 54, 84), (140, 30, 56)
        d.rectangle([0, H - 4, W - 1, H - 1], fill=(80, 130, 170))                # the river
        top = H - 14
        d.rectangle([0, top, W - 1, H - 4], fill=brick)
        for yy in range(top + 2, H - 4, 3):
            d.line([(0, yy), (W - 1, yy)], fill=brick_d)
        for cx in (10, 24, 38):                                                    # arches
            d.ellipse([cx - 5, H - 11, cx + 5, H + 1], fill=(80, 130, 170))
        d.line([(0, top), (W - 1, top)], fill=(246, 249, 255))                    # snow on the parapet
    return s.drawn("gaf_2rbridge", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.1
    gy = H - 5
    kids = [art(s, f"kid{k}", 1) for k in (1, 2, 3)]
    kw, kh = s.size(kids[0])
    fr = frosty(s, 1.0)
    fw, fh = s.size(fr)
    fy = gy - fh / 2 + 1

    # verse 1: the field, FROSTY in snow letters
    a, b = 0.4, MAGIC[0]
    field(s, a, b)
    s.snow(a, b, count=4, speed=6, z=4)
    t = first(s, "frosty", a, b, 6.0)
    s.letters("FROSTY", t, t + 14.0, W / 2, 9, color=WHITE, shade=SKY, motion="wave",
              hits=c.bars_in(t + 0.5, t + 13.5), amp=1, enter="top", exit="fade", z=20)
    # the magic: Frosty dances in the field, the kids beside him
    a, b = MAGIC
    field(s, a, b)
    s.snow(a, b, count=4, speed=6, z=4)
    s.show(fr, a, b, W / 2, fy, enter="bottom", exit="fade", hits=c.beats_in(a + 0.5, b - 0.5), amp=1, z=10)
    for k, kid in enumerate(kids):
        x = (6, 13, W - 7)[k]
        s.show(kid, a + 0.3 * k, b, x, gy - kh / 2, enter="fade", exit="fade", hits=c.beats_in(a + 0.5, b)[k % 2::2],
               amp=2, z=9)
    sp = art(s, "sparkle", 1)
    for k, bt in enumerate(c.bars_in(a, b - 1.0)):
        x = (8, 40, 20, 30, 14)[k % 5]
        s.glide(sp, [(bt, x, -4), (bt + 1.6, x, gy - 6)], z=12)

    # break: the moonlit night
    a, b = BREAK
    field(s, a, b, night=True)
    moon = s.drawn("gaf_2rmoon", 7, 7, lambda d, im: (d.ellipse([0, 0, 6, 6], fill=(246, 240, 214, 255)),
                                                       d.ellipse([3, 0, 8, 5], fill=(0, 0, 0, 0))))
    s.glide(moon, [(a + 0.5, W - 8, H - 10), (a + 12, W - 10, 6), (b, W - 12, 5)], z=3)
    s.twinkle(a + 1, b - 0.5, ((246, 249, 255), (126, 182, 212)), count=10, steps=50, z=2)
    for k, bt in enumerate(c.bars_in(a + 2, b - 2)[::2]):
        y = 3 + (k * 5) % 10
        p0, p1 = (W - 1 - (k * 7) % 12, y), ((k * 5) % 16, y + 6)
        s.morph(bt, bt + 0.7, (p0, p0), (p1, p1), WHITE, tail=SKY, head=2, duration=30, z=6)

    # the village
    a, b = VERSE2[0], GOODBYE[0]
    s.pic(sky(s, "gaf_2rdusk", (40, 60, 100), (150, 160, 200)), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.6, z=1)
    s.pic(town(s), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.6, z=2)
    s.snow(a, b, count=4, speed=8, z=5)
    sun_t = first(s, "sun", a, b, 97.8)
    sun = art(s, "sun", 1)
    s.glide(sun, [(sun_t - 0.5, 8, -8), (sun_t + 1.0, 8, 7), (sun_t + 5.0, 8, 7), (sun_t + 6.0, 8, -8)], z=3)
    broom = first(s, "broom", a, b, 109.0)
    stop = first(s, "stop", a, b, 126.9)
    walker = frosty(s, 0.85)
    ww, wh = s.size(walker)
    br = art(s, "broom", 1)
    wy = H - 6 - wh / 2
    s.glide(walker, [(broom - 0.5, -ww, wy), (stop, W / 2 - 6, wy), (b, W / 2 - 6, wy)], z=10)
    s.glide(br, [(broom - 0.5, -ww + 7, wy + 2), (stop, W / 2 + 1, wy + 2), (b, W / 2 + 1, wy + 2)], z=11)
    traffic = first(s, "traffic", a, b, 120.9)
    car = art(s, "car", 1)
    cw, chh = s.size(car)
    s.glide(car, [(traffic, W + cw, H - 3 - chh / 2), (stop, W - 9, H - 3 - chh / 2), (b, W - 9, H - 3 - chh / 2)],
            z=12)
    s.show(art(s, "stop", 1), stop - 0.1, b, W - 9, 9, enter="pop", exit="fade", z=14)

    # goodbye: on the bridge
    a, b = GOODBYE[0], FINAL[0]
    s.pic(sky(s, "gaf_2rsky", *DAY), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    s.pic(bridge(s), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=2)
    top = H - 14
    small = frosty(s, 0.7)
    sw_, sh_ = s.size(small)
    s.show(small, a + 0.3, b, W / 2 + 6, top - sh_ / 2 + 1, enter="fade", exit="fade", hits=c.bars_in(a + 1, b), amp=1,
           z=10)
    for k, kid in enumerate(kids):
        s.show(kid, a + 0.6 + 0.3 * k, b, 6 + k * 7, top - kh / 2 + 1, enter="fade", exit="fade",
               hits=c.beats_in(a + 1, b)[k % 3::3], amp=2, z=9)
    cry = first(s, "cry", a, b, 136.2)
    s.show(art(s, "heart", 1), cry, cry + 3.5, W - 6, 6, enter="pop", exit="fade", z=12)

    # finale: back in the field; footprints on the thumps; Frosty off over the hill
    a, b = FINAL[0], end
    field(s, a, b)
    s.snow(a, b, count=5, speed=6, z=4)
    leave = first(s, "hill", a, b, b - 3.5)
    s.show(fr, a, leave, W / 2, fy, enter="bottom", hits=c.beats_in(a + 0.5, leave)[::2], amp=1, z=10)
    s.pic(fr, leave, b, W / 2, fy, to=(W - 10, H - 14), scale=(100, 25), fade_out=0.8, z=10)
    for k, kid in enumerate(kids):
        x = (6, 13, W - 7)[k]
        s.show(kid, a, b, x, gy - kh / 2, enter=None, exit="fade", exit_s=1.0, hits=c.beats_in(a, b)[k % 2::2],
               amp=2, z=9)
    foot = art(s, "foot", 1)
    thumps = times(s, "thump", a, b)
    for k, tt in enumerate(thumps):
        x = 4 + (W - 8) * k / max(1, len(thumps))
        s.pic(foot, tt, b, x, gy + (1 if k % 2 else -1), fade_out=0.6, z=6)
    s.windows = [(0.0, end)]
    _ = MUSTARD, math
