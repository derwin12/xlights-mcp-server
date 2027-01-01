"""Stella Lefty 'Boston' - the garage doors (story picked by --model). No video (user: a drawn story instead).

  "Matrix Garage Right" 66x44  THE COMPLETE STORY: the train through the snow, arriving in the city, the piano party, dancers,
                               Santa's NICE list (a new version each time), skating on the pond, the train home at night
  "Matrix Garage Left" 48x27   the view next door, no words: a street of brick town houses, a lamp, a tree, falling snow
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
from boston_common import (BLUE, BRICK, CREAM, DENIM, GOLD, GREEN, HAIR, ICE, P, PINE, RED, SNOW, WHITE, WOOD, backdrop, every,  # noqa: E402
                           hot, parts, paste, rgba, said, snowfall, steam, steps, title)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "bos_garL" if "Left" in MODEL else "bos_garR"


def right(s):
    c = s.cues
    W, H = s.W, s.H

    def hills(a, b, col, **kw):
        s.pic(s.drawn(f"hill{col[0]}{col[2]}", W, 14, lambda d, im: (d.ellipse([-20, 2, 44, 40], fill=rgba(col)), d.ellipse([28, 5, 92, 40], fill=rgba(C.dim(col, .85))))),
              a, b, W / 2, H - 7, z=4, **kw)

    def ground(a, b, **kw):
        s.pic(s.drawn("rail", W, 5, lambda d, im: (d.rectangle([0, 1, W, 4], fill=rgba(SNOW)), d.line([(0, 0), (W, 0)], fill=rgba(C.STEEL)),
                                                  [d.rectangle([x, 1, x + 2, 1], fill=rgba(WOOD)) for x in range(0, W, 6)])), a, b, W / 2, H - 2.5, z=6, **kw)

    def ride(nm, a, b, pass_s, x0=2, **kw):
        """The train holds its place, the country slides by."""
        backdrop(s, nm, a, b, .8, **kw)
        hills(a, b, (150, 180, 235), **kw)
        ground(a, b, **kw)
        s.twinkle(a, b, (WHITE, GOLD), count=3, z=2)
        gap = pass_s / 3
        n = int((b - a) / gap)
        for i in range(-2, n):
            t0, t1 = a + i * gap, a + i * gap + pass_s
            h = (17, 24, 13, 20)[i % 4]
            im = C.house_im(13, 20, (BRICK, BLUE)[i // 5 % 2], 0, i) if i % 5 == 3 else C.pine_im(h, 0, i % 4 == 1)
            xa, xb = W + 2, -im.width - 2
            u0, u1 = max(0, (a - t0) / pass_s), min(1, (b - t0) / pass_s)
            tag = f"hs{i // 5 % 2}{i % 3}" if i % 5 == 3 else f"pn{h}{i % 4 == 1}"
            paste(s, tag, im, max(a, t0), min(b, t1), at=(xa + (xb - xa) * u0, H - 5 - im.height), to=(xa + (xb - xa) * u1, H - 5 - im.height), z=5)
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            paste(s, f"tr20_{k % 8}", C.train_im(20, 1, k % 8), p, q, at=(x0 + (W - 54) // 2, H - 23 - (k // 2 % 2)), z=14)
        steam(s, a, b, (W - 54) // 2 + x0 + 45, H - 27, z=13, back=26)

    def arrive(nm, a, b):
        """The city with its name up in lights; the train rolls in along the bottom."""
        backdrop(s, nm, a, b, .9)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            paste(s, f"city{k % 4}", C.city_im(W, 32, k % 4), p, q, at=(0, H - 36), z=5)
        ground(a, b)
        st = steps(c, a, b, 1)
        im_w = C.train_im(14, 2, 0).width
        for k, (p, q) in enumerate(st):
            u0, u1 = k / len(st), (k + 1) / len(st)
            xa, xb = -im_w * .55, W - im_w * .9
            paste(s, f"tr14_{k % 8}", C.train_im(14, 2, k % 8), p, q, at=(xa + (xb - xa) * u0, H - 17), to=(xa + (xb - xa) * u1, H - 17), z=14)
        t = said(c, "boston", a - .5, b)
        t = max(a, t[0]) if t else a
        s.show(title(s, "BOSTON", WHITE, GOLD, 1), t, b, W / 2, 7, enter="pop", enter_s=.2, exit="fade", exit_s=.3, z=40, hits=c.beats_in(t + .4, b - .5)[::2], amp=1)
        for t1 in c.bars_in(t, b - .8):
            s.ring(t1, W / 2, 7, (GOLD, RED, GREEN)[int(t1) % 3], r=34, width=3, dur=.8, z=4)

    def nice(nm, a, b, how, ticks0):
        """The hook word: on every 'nice' something is ticked, dropped or lit."""
        hits = said(c, "nice", a, b)
        backdrop(s, nm, a, b, .7)
        big_ = title(s, "NICE", WHITE, (GREEN, RED, GOLD)[how % 3], 2)
        ww = s.size(big_)[0]
        if how % 3 == 0:                                              # the list, a tick on each word
            marks = [a] + hits + [b]
            for i, (p, q) in enumerate(zip(marks, marks[1:])):
                paste(s, f"list{min(5, ticks0 + i)}", C.list_im(27, 42, min(5, ticks0 + i)), p, q, at=(1, 1), z=8)
            for k, (p, q) in enumerate(every(c, a, b, 1)):
                paste(s, f"lp{k % 3}", C.pine_im(24, k % 3, True), p, q, at=(38, H - 24), z=8)
            wx, wy = 29 + (W - 29) / 2, 10
            word = title(s, "NICE", WHITE, GREEN, 1)
        elif how % 3 == 1:                                            # presents drop and pile up
            t0s = c.beats_in(a, b - .6)
            for i, t in enumerate(t0s[:12]):
                sz = 13
                x = 1 + (i * 26 + (i // 5) * 7) % (W - sz)
                y = H - sz - (i // 5) * 9
                im = C.gift_im(sz, (RED, GREEN, BLUE, (200, 30, 90))[i % 4], (GOLD, WHITE)[i % 2])
                paste(s, f"gf{i % 4}{i % 2}", im, t, min(b, t + .4), at=(x, -sz), to=(x, y), z=10 + i // 5)
                paste(s, f"gf{i % 4}{i % 2}", im, min(b, t + .4), b, at=(x, y), z=10 + i // 5)
            wx, wy, word = W / 2, 10, big_
        else:                                                         # a marquee of running bulbs
            for k, (p, q) in enumerate(steps(c, a, b, 2)):
                def bulbs(d, im, k=k):
                    per = [(x, 0) for x in range(0, W - 2, 4)] + [(W - 2, y) for y in range(0, H - 2, 4)] + \
                          [(x, H - 2) for x in range(W - 2, 0, -4)] + [(0, y) for y in range(H - 2, 0, -4)]
                    for j, (x, y) in enumerate(per):
                        d.rectangle([x, y, x + 1, y + 1], fill=rgba((GOLD, RED, GREEN)[(j - k) % 3]))
                s.pic(s.drawn(f"mq{k % 3}", W, H, bulbs), p, q, W / 2, H / 2, z=8)
            for k, (p, q) in enumerate(every(c, a, b, 1)):
                for j, x in enumerate((7, 26, 45)):
                    im = C.heart_im(13, (RED, GREEN, GOLD)[(j + k) % 3]) if (j + k) % 2 else C.gift_im(13, (RED, GREEN, BLUE)[j], GOLD)
                    paste(s, f"mh{j}{k % 6}", im, p, q, at=(x, H - 18 - (j + k) % 2), z=10)
            wx, wy, word = W / 2, 14, big_
        _ = ww
        for i, t in enumerate(hits):
            e = hits[i + 1] if i + 1 < len(hits) else b
            s.show(word, t, max(t + .3, e - .06), wx, wy, enter="pop", enter_s=.14, exit="fade", exit_s=.2, z=40)
            s.ring(t, wx, wy, (GOLD, WHITE, RED)[i % 3], r=26, width=3, dur=.6, z=30)

    def party(nm, a, b, crowd):
        """The music video: she sits on the piano, friends dance round it; candles, a tree, garlands."""
        backdrop(s, nm, a, b, .55)
        s.pic(s.drawn("floor", W, 5, lambda d, im: d.rectangle([0, 0, W, 5], fill=rgba((110, 60, 30)))), a, b, W / 2, H - 2.5, z=2)

        def garland(d, im):
            for x in range(W):
                y = 2 + round(2.4 * abs(math.sin(math.pi * x / 22)))
                d.rectangle([x, y, x, y + 1], fill=rgba(GREEN))
        s.pic(s.drawn("garl", W, 8, garland), a, b, W / 2, 4, z=3)
        guests = ((1, 24, RED, DENIM, GOLD), (52, 24, GREEN, BLUE, HAIR), (10, 20, GOLD, BLUE, (150, 70, 40)), (45, 20, ICE, RED, GOLD))
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            for j in range(5):
                x = 4 + j * 14
                s.pic(s.drawn(f"gb{(j + k) % 3}", 2, 3, lambda d, im, v=(j + k) % 3: d.rectangle([0, 0, 1, 2], fill=rgba((RED, GOLD, WHITE)[v]))), p, q, x, 6, z=5)
            paste(s, f"pno{k % 6}", C.piano_im(28, 36, k % 6), p, q, at=(19, H - 38 + (0 if k % 2 else -0)), z=12)
            for j, (x, h, top, legs, hr) in enumerate(guests[:crowd]):
                f = (k + j) % 2
                paste(s, f"gst{j}{f}{crowd}", C.person_im(h, f, top, legs, hr, "cheer" if crowd > 3 and j < 2 else "dance"), p, q,
                      at=(x, H - 3 - h - (f if crowd > 2 else 0) - (4 if j > 1 else 0)), z=16 - 6 * (j > 1))
            note = s.drawn(f"nt{k % 3}", 5, 7, lambda d, im, v=k % 3: (d.line([(4, 0), (4, 5)], fill=rgba((GOLD, RED, ICE)[v])), d.rectangle([1, 4, 4, 6], fill=rgba((GOLD, RED, ICE)[v]))))
            if crowd > 2 or k % 2 == 0:
                x = 22 + (k * 9) % 22
                s.pic(note, p, min(b, p + 1.1), x, 18, to=(x + (-8 if k % 2 else 8), 2), z=8, fade_out=.3)

    def dance(nm, a, b, crowd):
        """The dance floor, the star of the loud parts: a step-step-kick-clap routine on the beat; the yard flashes on the claps."""
        backdrop(s, nm, a, b, .45)
        s.pic(s.drawn("dfloor", W, 7, lambda d, im: (d.rectangle([0, 0, W, 7], fill=rgba((130, 70, 34))), d.line([(0, 0), (W, 0)], fill=rgba((200, 130, 70))))), a, b, W / 2, H - 3.5, z=2)
        cl = C.claps(c)
        bars = c.bars_in(a - 2.2, b)
        looks = ((CREAM, DENIM, HAIR, RED, False), (RED, RED, (240, 200, 90), GREEN, True), (GREEN, BLUE, (60, 40, 40), GOLD, False),
                 (GOLD, GREEN, (150, 70, 40), RED, True), (ICE, DENIM, HAIR, GREEN, False))
        half = (a + b) / 2
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            t0 = max([t for t in bars if t <= p + .06], default=p)
            pos = min(3, round((p - t0) / .488))
            side = bars.index(t0) % 2 if t0 in bars else 0
            clap, nxt = (any(abs(t - u) < .12 for t in cl) for u in (p, q))
            dx = ((0, 3, 6, 6), (6, 3, 0, 0))[side][pos] - 3
            pose = "clap" if clap else ("stepR", "stepL", "kick", "stepR")[pos] if side == 0 else ("stepL", "stepR", "kick", "stepL")[pos]
            m = (p + q) / 2
            spans = [(p, m, pose), (m, q, "up")] if nxt and not clap else [(p, q, pose)]
            for j in range(9):                                       # party lights along the top
                s.pic(s.drawn(f"pl{(j + k) % 3}", 3, 3, lambda d, im, v=(j + k) % 3: d.ellipse([0, 0, 2, 2], fill=rgba((RED, GOLD, GREEN)[v]))), p, q, 4 + j * 7.3, 2 + (j % 2), z=5)
            for j, x in enumerate((10, W - 10)):                      # two spotlights swing over the wall, white on a clap
                sw = (6, -6)[(k + j) % 2]
                s.pic(s.drawn(f"sp{j}{sw}{int(clap)}", 34, H - 7, lambda d, im, sw=sw, on=clap: d.polygon([(16, 0), (18, 0), (25 + sw, H - 7), (9 + sw, H - 7)],
                                                                                              fill=rgba((190, 190, 175) if on else (84, 52, 12)))), p, q, x, (H - 7) / 2, z=3)
            n = 4 if crowd > 2 and p >= half - .2 else crowd           # one more friend joins half way through the last one
            h, xs, amp = {2: (36, (6, 36), 1), 3: (32, (1, 21, 42), .6), 4: (27, (0, 15, 31, 46), .4)}[n]
            for u, v, ps in spans:
                for i, x in enumerate(xs):
                    paste(s, f"dn{i}{ps}{h}", C.dancer_im(h, ps, *looks[i]), u, v, at=(x + round(dx * amp), H - 2 - h), z=14 + i)

    def street(nm, a, b):
        """The train crosses behind a row of town houses."""
        backdrop(s, nm, a, b, .8)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            for j, (x, w, h, col) in enumerate(((0, 14, 28, BRICK), (15, 13, 24, BLUE), (38, 13, 25, PINE), (52, 14, 29, BRICK))):
                paste(s, f"sh{j}{k % 3}", C.house_im(w, h, col, k % 3, j), p, q, at=(x, H - 4 - h), z=8)
            paste(s, f"st{k % 3}", C.pine_im(19, k % 3, True), p, q, at=(26, H - 5 - 19), z=9)
        s.pic(s.drawn("walk", W, 5, lambda d, im: d.rectangle([0, 0, W, 5], fill=rgba(SNOW))), a, b, W / 2, H - 2, z=10)
        st = steps(c, a, b, 1)
        for i, (dirn, col, y0) in enumerate(((1, RED, 0), (-1, GREEN, 1))):       # two friends hurry along with their cases
            for k, (p, q) in enumerate(st):
                u0, u1 = k / len(st), (k + 1) / len(st)
                xa, xb = (-12, W - 26) if dirn > 0 else (W, 12)
                paste(s, f"wk{i}{k % 2}", C.person_im(17, k, col, DENIM, (HAIR, GOLD)[i]), p, q, at=(xa + (xb - xa) * u0, H - 19 + y0), to=(xa + (xb - xa) * u1, H - 19 + y0), z=16 + i)
        snowfall(s, a, b, 18, seed=2)

    def pond(nm, a, b):
        """Skating under the skyline; the ice flashes with the drums."""
        backdrop(s, nm, a, b, .9)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            paste(s, f"pcity{k % 4}", C.city_im(W, 24, k % 4), p, q, at=(0, 5), z=4)
            paste(s, f"ptree{k % 3}", C.pine_im(30, k % 3, True), p, q, at=(W // 2 - 12, 2), z=6)
        s.pic(s.drawn("ice", W, 16, lambda d, im: (d.ellipse([-8, 0, W + 7, 28], fill=rgba((120, 190, 245))), d.arc([-8, 0, W + 7, 28], 180, 360, fill=rgba(WHITE)),
                                                  [d.line([(x, 9 + x % 4), (x + 7, 8 + x % 4)], fill=rgba(WHITE)) for x in range(4, W, 13)])), a, b, W / 2, H - 8, z=8)
        looks = ((RED, BLUE, GREEN, 21, 0.0), (GREEN, DENIM, RED, 18, 2.1), (GOLD, RED, BLUE, 16, 4.2))
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            for j, (top, legs, hat, h, ph) in enumerate(looks):
                w0, w1 = p * .8 + ph, q * .8 + ph
                x, x1 = (W / 2 - 8 + (W / 2 - 9) * math.sin(v) for v in (w0, w1))
                y = H - h - 1 - (2 - j) * 0 - j * 3
                face_left = x1 < x
                im = C.skater_im(h, k // 2, top, legs, hat)
                if face_left:
                    im = im.transpose(0)
                paste(s, f"sk{j}{k // 2 % 2}{int(face_left)}", im, p, q, at=(x, y), to=(x1, y), z=20 - j)
        for i, t in enumerate(c.bars_in(a, b - .8)):
            s.ring(t, (12, W - 12, W / 2)[i % 3], (8, 8, 5)[i % 3], (GOLD, RED, WHITE)[i % 3], r=18, width=2, dur=.8, z=5)
        for t in said(c, "nice", a, b):
            s.show(title(s, "NICE", WHITE, RED, 1), t, min(b, t + 1.0), W / 2, 8, enter="pop", enter_s=.14, exit="fade", exit_s=.3, z=40)

    def home(a, b):
        """The quiet last chorus: the train at night, slower; then the city, a heart over it, and the lights go down."""
        m = min(c.beats, key=lambda t: abs(t - 152.9))
        ride("final", a, m, 9.0)
        t = said(c, "boston", a, m)
        if t:
            s.show(title(s, "BOSTON", WHITE, ICE, 1), t[0], t[0] + 3, W / 2, 8, enter="fade", enter_s=.4, exit="fade", exit_s=.6, z=40)
        backdrop(s, "final", m, b, .9, fade_in=.4, fade_out=.8)
        s.twinkle(m, b, (WHITE, GOLD), count=6, z=2)
        paste(s, "hcity", C.city_im(W, 32, 1), m, b, at=(0, H - 32), z=5, fade_in=.4, fade_out=.8)
        for k, (p, q) in enumerate(every(c, m, b, 1)):
            sz = 15 if k % 2 else 13
            paste(s, f"hh{sz}", C.heart_im(sz), p, q, at=((W - sz) // 2 - 7, 8 - sz // 2 + 3), z=14, fade_out=.8 if q >= b else 0)

    b0 = lambda t: min(c.beats, key=lambda x: abs(x - t))  # noqa: E731
    snap_ = lambda *v: [b0(x) if .5 < x < 158 else x for x in v]  # noqa: E731
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16 = snap_(
        .3, 8.2, 15.4, 30.7, 46.25, 52.2, 61.55, 69.2, 76.2, 91.9, 99.6, 107.2, 114.8, 122.75, 129.55, 145.3, C.END)
    ride("intro", a0, a1, 8.0, fade_in=0)
    nice("intro", a1, a2, 0, 0)
    ride("v1", a2, a3, 5.0)
    snowfall(s, a2, a3, 20, z=24)
    party("v1", a3, a4, 2)
    arrive("ch1", a4, a5)
    nice("ch1", a5, a6, 1, 0)
    dance("post1", a6, a7, 2)
    nice("post1", a7, a8, 2, 0)
    ride("v2", a8, a9, 3.6)
    street("v2", a9, a10)
    arrive("ch2", a10, a11)
    nice("ch2", a11, a12, 0, 2)
    dance("post2", a12, a14, 3)
    pond("bridge", a14, a15)
    home(a15, a16)
    _ = (CREAM, P)
    s.windows = [(0.0, c.duration)]


def harbour(s, nm, a, b):
    c = s.cues
    W, H = s.W, s.H
    st = steps(c, a, b, 1)
    xa, xb = (-6, W - 27) if nm != "post2" else (W - 27, -6)
    for k, (p, q) in enumerate(st):
        u0, u1 = k / len(st), (k + 1) / len(st)
        im = C.ship_im(22, k % 6)
        if nm == "post2":
            im = im.transpose(0)
        paste(s, f"ship{k % 6}{int(nm == 'post2')}", im, p, q, at=(xa + (xb - xa) * u0, 1 + k % 2), to=(xa + (xb - xa) * u1, 1 + k % 2), z=8)

        def waves(d, im, v=k % 2):
            d.rectangle([0, 2, W, 6], fill=rgba((20, 80, 190)))
            for x in range(-4, W, 8):
                d.arc([x + v * 4, 0, x + v * 4 + 7, 5], 180, 360, fill=rgba(WHITE))
        s.pic(s.drawn(f"wv{k % 2}", W, 7, waves), p, q, W / 2, H - 3.5, z=12)
    for i, t in enumerate(c.bars_in(a, b - .8)):
        s.ring(t, (8, W - 8)[i % 2], 5, (GOLD, RED, GREEN)[i % 3], r=14, width=2, dur=.8, z=5)
    snowfall(s, a, b, 10, z=26, seed=3)


def left(s):
    c = s.cues
    W, H = s.W, s.H
    row = ((0, 13, 20, BRICK), (13, 11, 17, BLUE), (35, 13, 21, PINE))
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .8, **fd)
        s.twinkle(a, b, (WHITE,), count=3, z=2)
        if nm in ("post1", "post2", "bridge"):                         # the harbour end of the street
            harbour(s, nm, a, b)
            continue
        st = every(c, a, b, 1 if hot(nm) else 2)
        for k, (p, q) in enumerate(st):
            f = C.fades(nm, p <= .3, q >= C.END)
            for j, (x, w, h, col) in enumerate(row):
                kk = (k + j) % 3
                paste(s, f"h{j}{kk}", C.house_im(w, h, col, kk, j), p, q, at=(x, H - 3 - h), z=8, **f)
            paste(s, f"tree{k % 3}", C.pine_im(18, k % 3, True), p, q, at=(23, H - 3 - 18), z=10, **f)

            def lamp(d, im, on=k % 2):
                d.line([(3, 5), (3, 16)], fill=rgba(C.STEEL))
                d.ellipse([0, 0, 6, 6], fill=rgba(GOLD if on or not hot(nm) else CREAM))
                d.rectangle([2, 8, 4, 9], fill=rgba(RED))
            s.pic(s.drawn(f"lamp{k % 2 or not hot(nm)}", 7, 17, lamp), p, q, 26 - 6, H - 3 - 8.5, z=12, **f)
        s.pic(s.drawn("snowline", W, 4, lambda d, im: d.rectangle([0, 0, W, 4], fill=rgba(SNOW))), a, b, W / 2, H - 1.5, z=14, **fd)
        if hot(nm):                                                    # little sledges and carollers cross in the loud parts
            for i, t in enumerate(c.bars_in(a, b - 3.6)[::2]):
                dirn = 1 if i % 2 else -1
                im = C.skater_im(13, i, (RED, GREEN, GOLD)[i % 3], DENIM, (GREEN, RED, BLUE)[i % 3])
                if dirn < 0:
                    im = im.transpose(0)
                xa, xb = (-11, W + 1) if dirn > 0 else (W + 1, -11)
                paste(s, f"cr{i % 6}", im, t, t + 3.4, at=(xa, H - 15), to=(xb, H - 15), z=20)
        snowfall(s, a, b, max(4, int((b - a) / 1.1)), z=26, seed=int(a))
    s.windows = [(0.0, c.duration)]


def build(s):
    (left if "Left" in MODEL else right)(s)
