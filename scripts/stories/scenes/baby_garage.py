"""Justin Bieber 'Baby' - Matrix Garage Right (66x44): the story door (the music video plays on Garage Left).
Big pictures, a scene per part, echoing the video's night out:
  intro  the bowling lanes full size: the ball rolls into the pins - STRIKE on each 'oh' run
  v1     the mall at night, neon signs on the buildings (BOWL / ARCADE / CINEMA) flickering; a present at the kerb
         opens on 'there' and hearts float up on 'love' / 'heart'; two half hearts meet on 'apart'
  pre1   the video's grey diamond backdrop, young Justin (2x) standing; the ring on 'item'; the heart cracks on 'broke'
  chorus the dance-off: him in the middle, two friends either side, a pose per beat; B-A-B-Y letters hop on each
         'baby'; the boy and girl drop in on 'mine'
  v2     a shop window: bags pile up on 'anything', the ring in its box sparkles on 'ring', snow on 'cool'
  pre2   the escalator, an arrow sliding down on each 'down'; the heart in pieces; the moon + zz on 'dream'
  rap    a picture book of the verse: 13 candles, the star, the coffee crossed out, the beating heart, the swing,
         the calendar, a sparkle burst, the breaking heart
  outro  the snowy street: the car drives away on each 'gone'; a lit Christmas tree with presents at the end

    python matrix_scenes.py stories/scenes/baby_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baby_common as B  # noqa: E402
from baby_common import (GOLD, GREEN, ICE, LANE, LAV, NAVY, NIGHT, PINK, RED, SILVER, WHITE, art, calendar,  # noqa: E402
                         diamonds, escalator, half_heart, lanes, neon, sky, stars_bg, swing, times)
from bieber_common import skyline  # noqa: E402

PREFIX = "bb_garage"
FRIEND = {"V": "G", "v": "g", "D": "k", "d": "k"}          # a friend in green, dark hair
FRIEND2 = {"V": "P", "v": "p", "D": "Y", "d": "b"}         # a friend in pink, blonde


def build(s):
    c = s.cues
    W, H = s.W, s.H
    G = H - 2
    end = c.duration - 0.2

    def bg(key, a, b, top, bot):
        s.pic(sky(s, key, top, bot), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)

    def beatbg(make, a, b, z=2):
        pts = [a] + c.beats_in(a + 0.1, b)
        for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
            if q - p > 0.05:
                s.pic(make(k), p, q, W / 2, H / 2, fade_in=0.3 if k == 0 else 0, fade_out=0.3 if q >= b else 0, z=z)

    def dancer(a, b, x, scale=1, recolor=None, still=False, z=12, off=0):
        beats = c.beats_in(a, b) or [a]
        for k, t in enumerate(beats):
            t1 = beats[k + 1] if k + 1 < len(beats) else b
            name, flip = (("bb_stand", k % 2 == 1) if still else B.KID_ROUTINE[(k + off) % len(B.KID_ROUTINE)])
            key = art(s, name, scale, flip=flip, recolor=recolor)
            h = s.size(key)[1]
            s.pic(key, max(a, t), t1, x, G - h / 2 + (scale if k % 2 else 0), fade_in=0.3 if k == 0 else 0,
                  fade_out=0.3 if t1 >= b else 0, z=z)

    def breaks(t, a, b, x=None, y=None, k=3):
        x = W / 2 if x is None else x
        y = H / 2 if y is None else y
        L, R = half_heart(s, "l", k), half_heart(s, "r", k)
        lw = s.size(L)[0]
        s.pic(L, a, t, x - lw / 2, y, fade_in=0.3, z=16)
        s.pic(R, a, t, x + lw / 2, y, fade_in=0.3, z=16)
        s.pic(L, t, b, x - lw / 2, y, to=(x - lw / 2 - 6, y + 14), fade_out=0.4, z=16)
        s.pic(R, t, b, x + lw / 2, y, to=(x + lw / 2 + 6, y + 18), fade_out=0.4, z=16)

    def popw(pic, t, dur, x, y, scale=2, z=16, **kw):
        s.show(art(s, pic, scale, **kw), t - 0.05, t + dur, x, y, enter="pop", exit="fade", exit_s=0.25, z=z)

    for name, (a, b) in B.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = B.KIND[name]
        if kind == "intro":
            s.pic(lanes(s, W, H, n=6, key="glanes"), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.3, z=2)
            ohs = times(s, "oh", a, b)
            hits = [ohs[0], ohs[-1]] if ohs else [a + 5, b - 2]
            pin = art(s, "bb_pin", 2)
            ball = art(s, "bb_ball", 2)
            t0 = a + 0.3
            for hit in hits:
                for j, x in enumerate((W / 2 - 12, W / 2 - 4, W / 2 + 4, W / 2 + 12)):
                    s.pic(pin, t0, hit, x, 13, fade_in=0.3, z=10)
                    s.pic(pin, hit, hit + 0.6, x, 13, to=(x + (j - 1.5) * 14, -14), z=10)
                s.pic(ball, max(t0, hit - 1.8), hit, W / 2 + 16, H + 10, to=(W / 2, 18), z=12)
                s.ring(hit, W / 2, 14, WHITE, r=40, width=2, dur=0.6, z=14)
                s.show(s.word("STRIKE", WHITE, 2, shade=RED, font=6), hit + 0.2, min(b, hit + 2.2), W / 2, H / 2 + 6,
                       enter="pop", exit="fade", z=18)
                t0 = hit + 0.8
        elif name == "v1":
            bg("gv1", a, b, NIGHT, (40, 20, 80))
            s.pic(skyline(s, W, 30, seed=21, lit=0.4), a, b, W / 2, H - 15, fade_in=0.4, fade_out=0.4, z=2)
            for j, (txt, col, glow, x) in enumerate((("BOWL", PINK, (90, 10, 60), 12), ("ARCADE", ICE, LANE, 33),
                                                     ("CINEMA", GOLD, (110, 60, 0), 54))):
                s.pic(neon(s, txt, col, glow), a + 0.4 + 0.3 * j, b, x, 6 + (j % 2) * 7, fade_in=0.3, fade_out=0.3,
                      z=8)
                for t in c.beats_in(a + 1, b)[j::5]:
                    s.pic(neon(s, txt, WHITE, col), t, t + 0.12, x, 6 + (j % 2) * 7, z=9)
            there = (times(s, "there", a, b) or [a + 7])[0]
            gift = art(s, "bb_gift", 2)
            s.show(gift, a + 0.5, there, W / 2, G - 8, enter="bottom", exit=None,
                   hits=c.beats_in(a + 1, there - 0.3), amp=2, z=12)
            s.pic(gift, there, there + 0.5, W / 2, G - 8, scale=(100, 160), fade_out=0.5, z=12)
            hs = art(s, "bb_heart", 1)
            for j, t in enumerate([there] + times(s, "love", there, b) + times(s, "heart", a, b)):
                x = W / 2 + (j % 3 - 1) * 14
                s.glide(hs, [(t, x, G - 8), (t + 3.0, x + 3, -6)], z=14)
            ap = (times(s, "apart", a, b + 1) or [b - 1.2])[0]
            Lh, Rh = half_heart(s, "l", 2), half_heart(s, "r", 2)
            lw = s.size(Lh)[0]
            s.pic(Lh, ap - 0.6, ap, -lw, H / 2, to=(W / 2 - lw / 2, H / 2), z=16)
            s.pic(Rh, ap - 0.6, ap, W + lw, H / 2, to=(W / 2 + lw / 2, H / 2), z=16)
            s.pic(Lh, ap, b, W / 2 - lw / 2, H / 2, fade_out=0.3, z=16)
            s.pic(Rh, ap, b, W / 2 + lw / 2, H / 2, fade_out=0.3, z=16)
        elif kind == "pre":
            if name == "pre1":
                beatbg(lambda k: diamonds(s, W, H, k / 4, key="gdia"), a, b)
                dancer(a + 0.3, b - 0.2, W / 2, scale=2, still=True)
                for t in times(s, "item", a, b):
                    popw("ring", t, 2.2, W / 2 + 20, 14)
                    s.twinkle(t, t + 2.2, (WHITE, GOLD), count=10, z=17)
                for t in times(s, "broke", a, b + 1):
                    breaks(t, t - 0.7, min(b + 0.3, t + 1.8), x=W / 2 - 20, y=14, k=2)
            else:
                bg("gpre2", a, b, (20, 6, 40), (60, 20, 90))
                pts = [a + (b - a) * k / 40 for k in range(41)]
                for k, (p, q) in enumerate(zip(pts, pts[1:])):
                    s.pic(escalator(s, W, H, (k % 4) / 4, key="gesc"), p, q, W / 2, H / 2,
                          fade_in=0.3 if k == 0 else 0, fade_out=0.3 if k == 39 else 0, z=2)
                for t in times(s, "pieces", a, b):
                    breaks(t, t - 0.6, t + 1.8, x=W / 2, y=12, k=2)
                for t in times(s, "dream", a, b):
                    popw("bb_moon", t - 0.2, 2.0, 14, 12, scale=2)
                    s.pic(art(s, "bb_zz", 2), t, t + 2.0, 30, 22, to=(34, 6), fade_out=0.3, z=17)
                for t in times(s, "down", a, b):
                    s.pic(art(s, "bb_down", 2), t, t + 0.6, W - 12, -10, to=(W - 12, H + 10), z=16)
        elif kind == "chorus":
            beatbg(lambda k: diamonds(s, W, H, k / 4, key="gdiac"), a, b)
            dancer(a + 0.2, b - 0.2, W / 2, scale=2)
            dancer(a + 0.4, b - 0.2, 11, recolor=FRIEND, off=2, z=11)
            dancer(a + 0.4, b - 0.2, W - 11, recolor=FRIEND2, off=4, z=11)
            bb = times(s, "baby", a, b)
            groups = [bb[i:i + 3] for i in range(0, len(bb), 3)]
            for g in groups:
                t1 = min(b - 0.2, g[-1] + 1.0)
                s.letters("BABY", g[0] - 0.05, t1, W / 2, 6, color=PINK, shade=WHITE, font=6, scale=1,
                          motion="alternate", hits=g, amp=2, exit="fade", z=20)
            for t in times(s, "mine", a, b):
                lk = art(s, "bb_couple", 1)                 # the boy and girl (user: no padlock), top right
                s.pic(lk, t - 0.1, t + 0.4, W - 9, -10, to=(W - 9, 11), z=22)
                s.pic(lk, t + 0.4, t + 1.8, W - 9, 11, fade_out=0.3, z=22)
                s.ring(t + 0.4, W - 9, 5, PINK, r=14, width=1, dur=0.6, z=23)
        elif name == "v2":
            bg("gv2", a, b, (20, 10, 40), (60, 30, 80))
            win = s.drawn("bb_shopwin", W - 8, H - 8, lambda d, im: (
                d.rectangle([0, 0, W - 9, H - 9], outline=(200, 200, 220, 255)),
                d.rectangle([1, 1, W - 10, 3], fill=(224, 16, 42, 255)),
                d.line([(1, H - 12), (W - 10, H - 12)], fill=(120, 90, 60, 255))))
            s.pic(win, a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=3)
            bag = art(s, "bb_bag", 1)
            an = (times(s, "anything", a, b + 2) or [b - 2])[0]
            for j, x in enumerate((14, 24, W - 24, W - 14)):
                t = an - 0.2 + 0.2 * j
                s.pic(bag, t, t + 0.4, x, -10, to=(x, H - 13), z=12)
                s.pic(bag, t + 0.4, b, x, H - 13, fade_out=0.3, z=12)
            rgs = times(s, "ring", a, b + 2)
            box = s.drawn("bb_ringbox", 12, 7, lambda d, im: (d.rectangle([0, 0, 11, 6], fill=(30, 30, 60, 255)),
                                                            d.rectangle([2, 0, 9, 2], fill=(200, 30, 60, 255))))
            s.pic(box, a + 0.5, b, W / 2, H - 15, fade_in=0.3, fade_out=0.3, z=10)
            for t in rgs:
                popw("ring", t, 2.4, W / 2, H - 24)
                s.twinkle(t, t + 2.4, (WHITE, GOLD, ICE), count=12, z=17)
            for t in times(s, "cool", a, b):
                s.snow(t - 0.3, min(b, t + 3), count=6, speed=10, z=5)
                popw("bb_flake", t, 1.8, W / 2, 14)
            for t in times(s, "together", a, b):
                popw("bb_heart", t, 1.8, W / 2, 14)
        elif kind == "rap":
            bg("grap", a, b, (30, 20, 0), (60, 20, 60))
            spot = s.drawn("bb_gspot", 30, H, lambda d, im: d.polygon([(12, 0), (18, 0), (29, H - 1), (0, H - 1)],
                                                                      fill=(255, 240, 200, 60)))
            s.pic(spot, a, b, 14, H / 2, fade_in=0.4, fade_out=0.4, z=3)
            dancer(a + 0.3, b - 0.2, 14, scale=2)
            X2, Y2 = 44, H / 2 + 2
            book = [("thirteen", "bb_cake", 2.6), ("starst", "bb_star", 2.2), ("starb", "bb_cup", 2.2),
                    ("pound", "bb_heart", 2.4), ("playground", None, 2.4), ("weekend", None, 2.4),
                    ("amazin", None, 1.8), ("breakin", None, 2.0)]
            for w, pic, dur in book:
                for t in times(s, w, a, b + 0.5)[:1]:
                    dur = min(dur, b - t)
                    if pic == "bb_heart":
                        s.show(art(s, pic, 2), t - 0.1, t + dur, X2, Y2, enter="pop", exit="fade",
                               hits=[t + 0.4 + 0.47 * k for k in range(4)], amp=2, z=16)
                    elif pic:
                        popw(pic, t, dur, X2, Y2)
                    if w == "thirteen":
                        s.pic(s.word("13", GOLD, 2, shade=RED, font=6), t + 0.3, t + dur, X2, 8, fade_out=0.3, z=17)
                    elif w == "starst":
                        s.ring(t + 0.3, X2, Y2, GOLD, r=24, width=2, dur=0.6, z=17)
                        s.twinkle(t, t + dur, (GOLD, WHITE), count=12, z=15)
                    elif w == "starb":
                        s.pic(art(s, "bb_cross", 3), t + 0.5, t + dur, X2, Y2, fade_out=0.3, z=17)
                    elif w == "playground":
                        for k in range(int(dur / 0.25)):
                            tt = t + k * 0.25
                            s.pic(swing(s, 26, 26, [-.8, -.4, 0, .4, .8, .4, 0, -.4][k % 8]), tt, tt + 0.25, X2, Y2,
                                  fade_in=0.2 if k == 0 else 0, z=16)
                    elif w == "weekend":
                        for k in range(7):
                            tt = t - 0.2 + k * 0.3
                            s.pic(calendar(s, 26, 20, min(6, k * 2), key="gcal"), tt, tt + 0.3, X2, Y2,
                                  fade_in=0.2 if k == 0 else 0, fade_out=0.25 if k == 6 else 0, z=16)
                    elif w == "amazin":
                        s.burst(t, t + dur, (GOLD, PINK, ICE, WHITE), n=12, at=(X2, Y2), z=16)
                    elif w == "breakin":
                        breaks(t + 0.5, t - 0.1, t + dur, x=X2, y=Y2, k=2)
        elif kind == "outro":
            s.pic(stars_bg(s, W, H, seed=33, base=NAVY), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            s.pic(s.drawn("bb_road", W, 6, lambda d, im: (d.rectangle([0, 0, W - 1, 5], fill=(40, 40, 60, 255)),
                                                         [d.line([(x, 3), (x + 3, 3)], fill=(255, 220, 80, 255))
                                                          for x in range(1, W, 8)])),
                  a, b, W / 2, H - 3, fade_in=0.4, fade_out=0.4, z=3)
            s.snow(a, b, count=10, speed=8, z=4)
            car = art(s, "bb_car", 2)
            cw = s.size(car)[0]
            gs = times(s, "gone", a, b)
            for t in gs[:-1]:
                s.pic(car, t - 0.3, t + 1.8, -cw / 2, H - 11, to=(W + cw / 2, H - 11), z=14)
            if gs:
                s.show(art(s, "bb_tree", 3), gs[-1] - 0.5, b, W / 2, H / 2 - 1, enter="bottom", exit="fade", z=10)
                for j, x in enumerate((W / 2 - 14, W / 2 + 14)):
                    s.show(art(s, "bb_gift", 1), gs[-1] + 0.2 * j, b, x, H - 9, enter="pop", exit="fade", z=12)
    s.windows = [(0.0, c.duration)]
    _ = (GREEN, LAV, SILVER, ICE)
