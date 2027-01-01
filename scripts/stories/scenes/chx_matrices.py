"""Jonas Brothers 'Coming Home This Christmas' - picture scenes on the singing matrices while their singer is quiet
(--overlay; the drawn faces JonasNick on Matrix - 1L / JonasJoe on Matrix - 2R show only while singing).

    python matrix_scenes.py stories/scenes/chx_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/chx_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

Gaps (from the singers' lyric tracks, phrases < 3 s apart merged):
  1L Nick  4.1-7.2 / 71.3-79.0 / 83.0-85.6 / 95.3-99.3 / 104.1-end
  2R Joe   4.1-34.7 (Nick's verse) / 71.3-79.0 / 83.0-85.6 / 95.3-99.3 / 104.1-end
Scenes:
  ticket     the station ticket machine prints a ticket that reads HOME (pink stamp)
  arrive     the blue train pulls into the platform and stops, windows lit, snow
  market     the Christmas market: peppermint swirls turning, presents hopping on the beats
  suitcase   a suitcase rolls across the station floor to the gate
  sax        Kenny G's sax rocking on the beats, notes rising (1L)
  staff      a brass music staff, the solo's notes stepping along it per beat (2R)
  burst      a gold star burst
  paris      the train window with PARIS on its sign, the crowd's red hats in the window (1L)
  heart      the overhead shot: red dots (the Santa flash mob) run together into a heart (2R)
  liftoff    the train climbs out of the top in gold sparks (1L); HOME in brass, twinkling (2R)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import (BRASS, NAVY, PEPPER, SRED, TRAIN, WARM, WHITE, art, sky, swirl, train)  # noqa: E402

PREFIX = "chx_matrices"
GAPS = {"Matrix - 1L": [(4.1, 7.2, "market"), (71.3, 79.0, "sax"), (83.0, 85.6, "suitcase"), (95.3, 99.3, "paris"),
                        (104.1, None, "liftoff")],
        "Matrix - 2R": [(4.1, 11.8, "ticket"), (11.8, 19.6, "arrive"), (19.6, 27.5, "market"), (27.5, 34.7, "suitcase"),
                        (71.3, 79.0, "staff"), (83.0, 85.6, "burst"), (95.3, 99.3, "heart"), (104.1, None, "homeword")]}


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    gaps = GAPS.get(s.model or "", GAPS["Matrix - 1L"])
    wins = []
    for a, b, kind in gaps:
        b = b or end
        s.pic(sky(s, f"chx_mx{kind}", (0, 4, 28), (6, 26, 80)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
        globals()["sc_" + kind](s, c, a + 0.1, b - 0.1)
        wins.append((a, b))
    s.windows = wins


def sc_ticket(s, c, a, b):
    W, H = s.W, s.H
    mach = s.drawn("chx_tmach", 30, 22, lambda d, im: (d.rectangle([0, 0, 29, 21], fill=(60, 70, 96, 255)),
                                                       d.rectangle([4, 3, 25, 9], fill=(20, 90, 160, 255)),
                                                       d.rectangle([8, 17, 21, 18], fill=(10, 14, 30, 255))))
    s.pic(mach, a, b, W / 2, H - 11, fade_in=0.3, fade_out=0.3, z=4)
    tk = s.drawn("chx_ticket", 18, 9, lambda d, im: d.rectangle([0, 0, 17, 8], fill=(245, 236, 210, 255)))
    word = s.word("HOME", SRED)
    t0 = a + 0.8
    s.pic(tk, t0, t0 + 1.2, W / 2, H - 4, to=(W / 2, H - 16), z=6)
    s.pic(tk, t0 + 1.2, b, W / 2, H - 16, fade_out=0.3, z=6)
    s.pic(word, t0 + 1.2, b, W / 2, H - 16, fade_out=0.3, z=7)
    stamp = s.drawn("chx_stamp", 5, 5, lambda d, im: d.ellipse([0, 0, 4, 4], outline=PEPPER + (255,)))
    s.show(stamp, t0 + 2.0, b, W / 2 + 12, H - 21, enter="pop", exit="fade", z=8)
    s.twinkle(a, b, (WHITE,), count=3, z=2)


def sc_arrive(s, c, a, b):
    W, H = s.W, s.H
    plat = s.drawn("chx_plat", W, 4, lambda d, im: (d.rectangle([0, 0, W - 1, 3], fill=(120, 120, 136, 255)),
                                                    d.line([(0, 0), (W - 1, 0)], fill=BRASS + (255,))))
    s.pic(plat, a, b, W / 2, H - 2, fade_in=0.3, fade_out=0.3, z=3)
    tr = train(s, cars=1)
    tw, th = s.size(tr)
    stop = W - tw / 2 + 2
    s.pic(tr, a, a + 3.0, -tw / 2, H - 4 - th / 2, to=(stop, H - 4 - th / 2), z=6)
    s.pic(tr, a + 3.0, b, stop, H - 4 - th / 2, fade_out=0.3, z=6)
    s.ring(a + 3.0, stop, H - 4 - th / 2, WARM, r=20, width=1, dur=0.6, z=8)
    s.snow(a, b, count=6, speed=6, z=9)


def sc_market(s, c, a, b):
    W, H = s.W, s.H
    t, k = a, 0
    while t < b - 0.05:
        q = min(b, t + 0.12)
        for x in (9, W - 9):
            s.pic(swirl(s, 11, k * 0.5 * (1 if x < W / 2 else -1)), t, q, x, 8, fade_in=0.3 if k == 0 else 0,
                  fade_out=0.3 if q >= b else 0, z=5)
        t, k = q, k + 1
    beats = c.beats_in(a + 0.2, b - 0.4)
    for j, (name, x) in enumerate((("gift", 10), ("gift2", W / 2), ("gift", W - 10))):
        g = art(s, name, 1)
        gw, gh = s.size(g)
        s.hold(g, a, b, x, H - 1 - gh / 2, hits=beats[j::3], amp=2, fade_in=0.3, fade_out=0.3, z=6)
    s.twinkle(a, b, (BRASS, WHITE), count=5, z=2)


def sc_suitcase(s, c, a, b):
    W, H = s.W, s.H
    floor = s.drawn("chx_floor", W, 3, lambda d, im: [d.point((x, 1 + x % 2), fill=(150, 140, 120, 255))
                                                     for x in range(0, W, 2)])
    s.pic(floor, a, b, W / 2, H - 2, fade_in=0.3, fade_out=0.3, z=3)
    gate = s.drawn("chx_gate", 10, 18, lambda d, im: (d.rectangle([0, 0, 9, 17], outline=BRASS + (255,)),
                                                      d.rectangle([2, 2, 7, 6], fill=TRAIN + (255,))))
    s.pic(gate, a, b, W - 7, H - 12, fade_in=0.3, fade_out=0.3, z=4)
    sc = art(s, "suitcase", 1)
    sw, sh = s.size(sc)
    beats = [a] + c.beats_in(a + 0.3, b - 1.0) + [b - 0.8]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        f0, f1 = k / (len(beats) - 1), (k + 1) / (len(beats) - 1)
        x0, x1 = -sw / 2 + f0 * (W - 12 + sw / 2), -sw / 2 + f1 * (W - 12 + sw / 2)
        s.pic(sc, p, q, x0, H - 3 - sh / 2 - (k % 2), to=(x1, H - 3 - sh / 2 - ((k + 1) % 2)), z=6)
    s.show(art(s, "heart", 1), b - 0.8, b, W - 7, 4, enter="pop", exit="fade", z=8)


def sc_sax(s, c, a, b):
    W, H = s.W, s.H
    sx = art(s, "sax", 2)
    sw, sh = s.size(sx)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(sx, p, q, 16 + (1 if k % 2 else 0), H / 2 + 2, fade_in=0.3 if k == 0 else 0,
              fade_out=0.3 if q == b else 0, z=5)
    for k, t in enumerate(beats[1:-1]):
        nt = art(s, ("note", "note2")[k % 2], 1)
        s.glide(nt, [(t, 24, H / 2 - 4), (t + 1.6, 30 + (k % 4) * 4, -4)], z=7)
    s.twinkle(a, b, (BRASS,), count=4, z=2)


def sc_staff(s, c, a, b):
    W, H = s.W, s.H
    staff = s.drawn("chx_staff", W, 13, lambda d, im: [d.line([(0, y), (W - 1, y)], fill=BRASS + (255,))
                                                      for y in range(0, 13, 3)])
    s.pic(staff, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=3)
    nt = art(s, "note", 1)
    beats = c.beats_in(a + 0.2, b - 0.3)
    for k, t in enumerate(beats):
        x = 4 + (k * 6) % (W - 8)
        y = H / 2 + 4 - (k * 5 % 9)
        s.show(nt, t, min(b, t + 1.8), x, y, enter="pop", exit="fade", z=6)
    s.twinkle(a, b, (WHITE, BRASS), count=4, z=2)


def sc_burst(s, c, a, b):
    W, H = s.W, s.H
    s.show(art(s, "star", 2), a, b, W / 2, H / 2, enter="pop", exit="fade", z=6)
    for k, col in enumerate((BRASS, WHITE)):
        s.ring(a + 0.2 * k, W / 2, H / 2, col, r=W * 0.6, width=2, dur=0.8, z=8)


def sc_paris(s, c, a, b):
    W, H = s.W, s.H

    def win(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=TRAIN + (255,))
        d.rectangle([4, 9, W - 5, H - 6], fill=(40, 10, 14, 255))
        d.rectangle([0, H - 4, W - 1, H - 3], fill=BRASS + (255,))
        d.rectangle([12, 1, W - 13, 7], fill=NAVY + (255,))
    s.pic(s.drawn("chx_pwin", W, H, win), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=3)
    s.pic(s.word("PARIS", BRASS), a, b, W / 2, 4, fade_in=0.3, fade_out=0.3, z=5)
    hat = art(s, "santahat", 1)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for j, x in enumerate((10, 20, 30, 40)):
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(hat, p, q, x, H - 10 - ((j + k) % 2), fade_in=0.3 if k == 0 else 0,
                  fade_out=0.3 if q == b else 0, z=6)


def sc_heart(s, c, a, b):
    W, H = s.W, s.H
    import math
    dot = s.drawn("chx_santadot", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=SRED + (255,)))
    n = 28
    meet = a + (b - a) * 0.55
    for k in range(n):
        u = 2 * math.pi * k / n
        hx = W / 2 + 10 * math.sin(u) ** 3
        hy = H / 2 - (8 * math.cos(u) - 3 * math.cos(2 * u) - 1.5 * math.cos(3 * u) - math.cos(4 * u)) * 0.85
        sx, sy = (k * 17) % W, (k * 11) % H
        s.glide(dot, [(a, sx, sy), (meet, hx, hy)], z=6)
        s.pic(dot, meet, b, hx, hy, fade_out=0.3, z=6)
    s.ring(meet, W / 2, H / 2, PEPPER, r=20, width=1, dur=0.7, z=8)


def sc_liftoff(s, c, a, b):
    W, H = s.W, s.H
    nose = art(s, "nose", 1)
    nw, nh = s.size(nose)
    s.glide(nose, [(a, W / 2, H - nh / 2 - 2), (a + 1.0, W / 2, H - nh / 2 - 2), (a + 3.0, W / 2 + 6, -nh)], z=6)
    dot = s.drawn("chx_mspark", 1, 1, lambda d, im: d.point((0, 0), fill=BRASS + (255,)))
    for j in range(18):
        tj = a + 1.0 + 0.1 * j
        x = W / 2 - 6 + (j * 5) % 13
        y = H - 2 - (H + nh) * (tj - a - 1.0) / 2.0
        s.glide(dot, [(tj, x, y), (tj + 0.8, x + (j % 3 - 1) * 2, y + 8)], z=5)
    s.show(art(s, "house", 2), a + 3.2, b, W / 2, H / 2 + 2, enter="fade", exit="fade", z=4)
    s.snow(a + 3.0, b, count=5, speed=5, z=7)


def sc_homeword(s, c, a, b):
    W, H = s.W, s.H
    s.show(s.word("HOME", BRASS, font=6, shade=SRED, scale=2), a + 0.3, b, W / 2, H / 2, enter="pop", exit="fade",
           hits=c.beats_in(a + 0.8, b - 0.6)[::2], z=6)
    s.twinkle(a, b, (WHITE, BRASS), count=8, z=3)
