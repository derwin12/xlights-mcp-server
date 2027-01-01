"""Sia 'Round and Round' - the two garage doors (no video: the video is one still), one story across both. Run once
per door; things that cross leave the left door's right edge and enter the right door's left edge.

    python matrix_scenes.py stories/scenes/sia_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/sia_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  intro  wrapping paper scrolling, a bow pops on each door
  v1     a peppermint wheel rolls across both doors on 'wheel' and again along the snowy ground on 'ground'; pink
         rings on each 'round round round'; hearts on 'love' / 'hearts', notes flying across; a big peppermint
         spins on 'spinning'; presents pop on 'found'
  pre1   night: the moon and a string of lights (left), a Ferris wheel turning (right), faster on 'round';
         snow falls on 'snow' and a snowball rolls across both doors growing
  ch1    a record spinning (left) throwing notes across to a carousel (right); bows on 'strong'; presents pop
         one by one on 'found found found'
  v2     spinning tops racing along the ground on 'wheel' / 'ground', hearts, a clock whose hands spin on
         'spinning', presents
  pre2   the earth going round the sun (left), the Ferris wheel in the snow (right)
  ch2    swapped: the carousel on the left, the record on the right, wrapping paper behind
  tag    notes on 'find a song', a big heart wrapped with a ribbon, a last bow, sparks, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sia_common as C  # noqa: E402
from sia_common import (GOLD, GREEN, MINT, NIGHT, PINK, RED, WHITE, art, part, sky, times)  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"sia_garage_{SIDE}"
L = SIDE == "left"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    SC = 2 if H >= 40 else 1
    G = H - 3 * SC                      # the snowy ground line

    def spr(name, **kw):
        return art(s, name, SC, **kw)

    def bg(key, a, b, top, bot, fi=0.4, fo=0.4):
        s.pic(sky(s, key, top, bot), a, b, X, H / 2, fade_in=fi, fade_out=fo, z=1)

    def ground(a, b, col=WHITE):
        g = s.drawn(f"sia_g_ground{W}_{col[0]}", W, 3 * SC, lambda d, im: (
            d.rectangle([0, 0, W - 1, 3 * SC - 1], fill=col + (255,)),
            [d.point((x, 0), fill=(200, 220, 255, 255)) for x in range(0, W, 3)]))
        s.pic(g, a, b, X, H - 1.5 * SC, fade_in=0.3, fade_out=0.3, z=3)

    def cross_span(t0, t1):
        """The half of [t0, t1] this door shows (left first)."""
        tm = (t0 + t1) / 2
        return (t0, tm) if L else (tm + 0.05, t1)

    def roll(fn, t0, t1, y, d, step=0.08, z=20, spin=1):
        """fn(ang) -> key; rolled across this door's half of [t0, t1], turning as it goes."""
        a, b = cross_span(t0, t1)
        n = max(1, int((b - a) / step))
        for k in range(n):
            p, q = a + k * step, a + (k + 1) * step
            u0, u1 = k / n, (k + 1) / n
            x0 = -d / 2 + (W + d) * u0
            x1 = -d / 2 + (W + d) * u1
            s.pic(fn((k * 30 * spin) % 360), p, q, x0, y, to=(x1, y), z=z)

    def cross(key, t0, t1, y, z=20):
        w, h = s.size(key)
        a, b = cross_span(t0, t1)
        s.pic(key, a, b, -w / 2, y, to=(W + w / 2, y), z=z)

    def rings(ts, col=PINK, y=None):
        for t in ts:
            for k in range(3):
                s.ring(t + 0.45 * k, X, H / 2 if y is None else y, (col, WHITE, col)[k], r=W * 0.45, width=SC,
                       dur=0.5, z=22)

    def pops(key, ts, b, xs, y, hits=()):
        for t, x in zip(ts, xs):
            s.show(key, t, b, x, y, enter="pop", exit="fade", hits=hits, amp=SC, z=18)

    def paper(a, b, cols=(RED, WHITE), fi=0.3, fo=0.3):
        """Wrapping paper scrolling diagonally."""
        st = 3 * SC
        t, k = a, 0
        while t < b - 0.02:
            q = min(b, t + 0.15)
            s.pic(C.wrapping(s, W, H, cols, st, key="gp", shift=k), t, q, X, H / 2,
                  fade_in=fi if t == a else 0, fade_out=fo if q >= b - 0.02 else 0, z=2)
            t, k = q, k + 1

    def baubles(t0, t1, cols, n):
        """Baubles hanging from the top edge on strings, twirling, dropping in one by one, bobbing on the beats."""
        dd = 7 * SC
        for k in range(n):
            x = W * (k + 0.5) / n
            y = H * (0.3 + 0.12 * (k % 2))
            col, st = cols[k % len(cols)]
            string = s.drawn(f"sia_gstr{round(y)}", 1, round(y - dd / 2), lambda d_, im: d_.line(
                [(0, 0), (0, im.height - 1)], fill=(150, 150, 160, 255)))
            a0 = t0 + 0.2 * k
            s.pic(string, a0, t1, x, (y - dd / 2) / 2, fade_in=0.2, fade_out=0.3, z=11)
            C.spinner(s, lambda j, col=col, st=st: C.bauble(s, dd, j * 30 + k * 40, col, st), a0, t1, x, y + 1,
                      step=0.1, steps=12, z=12, fade_out=0.3)

    # ---------------- intro: wrapping paper, a bow
    a, b = part("intro")
    paper(0.2, b + 0.3)
    s.show(spr("bow"), 0.9 if L else 1.4, b + 0.3, X, H / 2, enter="pop", exit="fade", hits=c.beats_in(1.5, b),
           amp=SC, z=20)

    # ---------------- v1: the wheel goes round, along the ground
    a, b = part("v1")
    bg("gv1", a, b, (10, 14, 40), (40, 30, 70))
    ground(a, b)
    s.snow(a, b, count=3 if L else 5, speed=6, z=2)
    d = 11 if L else 17
    t_wheel = C.first(s, "wheel", a, b, a + 0.7)
    t_ground = C.first(s, "ground", a, b, a + 10.8)
    roll(lambda ang: C.peppermint(s, d, ang), t_wheel - 0.2, t_ground - 0.6, H * 0.45, d)
    roll(lambda ang: C.peppermint(s, d, ang, (GREEN, WHITE)), t_ground - 0.3, t_ground + 4.0, G - d / 2, d)
    rings(C.triples(s, a, b), PINK)
    hrt = spr("heart")
    t_love = C.first(s, "love", t_ground + 1, b, a + 16)
    for j, t in enumerate(times(s, "love", t_ground + 1, a + 24) + times(s, "heart", a, b)):
        if L == (j % 2 == 0):
            s.show(hrt, t - 0.05, t + 1.6, W * (0.3 if L else 0.7), H * 0.4, enter="pop", exit="fade",
                   hits=c.beats_in(t + 0.3, t + 1.4), amp=SC, z=20)
    nt = spr("note")
    for j, t in enumerate(times(s, "song", a, b) + times(s, "brand", a, b)):
        cross(nt, t, t + 2.6, H * (0.3 + 0.15 * (j % 3)))
        cross(nt, t + 0.4, t + 3.0, H * (0.55 - 0.1 * (j % 2)))
    t_spin = C.first(s, "spinn", t_love, b, a + 26)
    t_found = C.first(s, "found", t_spin, b, b - 3)
    baubles(t_ground + 3.2, t_spin - 0.3, [(RED, WHITE), (GREEN, GOLD), (PINK, WHITE), (GOLD, RED)], 3 if L else 4)
    if L:
        tops = spr("top")
        C.spinner(s, lambda k: art(s, "top", SC, flip=k % 2 == 1), t_spin - 0.1, t_found - 0.1, X, G - s.size(tops)[1] / 2,
                  step=0.12)
    else:
        C.spinner(s, lambda k: C.peppermint(s, 31, k * 30), t_spin - 0.1, t_found - 0.1, X, H * 0.45, step=0.08,
                  steps=12, z=16)
    pr = spr("present") if L else spr("present2")
    pw, ph = s.size(pr)
    xs = [W * 0.3, W * 0.7] if L else [W * 0.2, W * 0.5, W * 0.8]
    pops(pr, [t_found + 0.15 * k for k in range(len(xs))], b, xs, G - ph / 2, hits=c.beats_in(t_found + 0.5, b))

    # ---------------- pre: night lights going round, snow
    def pre(a, b, second):
        bg(f"gpre{int(second)}", a, b, NIGHT, (24, 20, 60))
        ground(a, b)
        t_lights = C.first(s, "light", a, b, a + 2.3)
        t_snow = C.first(s, "snow", a, b, a + 9.8)
        t_say = C.first(s, "say", a, b, b - 1.0)
        rnd = C.triples(s, a, b) + times(s, "round", a, b)
        fast = rnd[0] if rnd else a + 5
        if L and not second:
            moon = s.drawn("sia_gmoon", 9, 9, lambda d_, im: (d_.ellipse([0, 0, 8, 8], fill=(250, 245, 215, 255)),
                                                             d_.ellipse([3, -1, 10, 7], fill=(0, 0, 0, 0))))
            s.pic(moon, a + 0.2, b, W * 0.8, H * 0.7, to=(W * 0.8, H * 0.25), fade_in=0.6, fade_out=0.4, z=6)
            bulbs = (RED, GREEN, GOLD, PINK, MINT)
            for k in range(8):                     # a string of lights swagged across, lit on 'lights'
                x = W * (k + 0.5) / 8
                y = 3 + abs(4 - k) * 0.6
                col = bulbs[k % len(bulbs)]
                key = s.drawn(f"sia_gbulb_{col[0]}{col[1]}", 2, 3, lambda d_, im, col=col: (
                    d_.rectangle([0, 0, 1, 0], fill=(80, 80, 90, 255)), d_.rectangle([0, 1, 1, 2], fill=col + (255,))))
                s.show(key, t_lights + 0.06 * k, b, x, y, enter="pop", exit="fade",
                       hits=c.beats_in(t_lights + 1, b)[k % 2::2], amp=1, z=12)
        elif L:
            C.spinner(s, lambda k: C.earth_orbit(s, 40, 22, k / 24), a + 0.3, b - 0.2, X, H / 2, step=0.12,
                      steps=24, z=10)
        else:
            dd = 30
            wy = H * 0.42
            C.spinner(s, lambda k: C.wheel(s, dd, k * 15), a + 0.3, fast, X, wy, step=0.2, steps=24, z=10)
            C.spinner(s, lambda k: C.wheel(s, dd, k * 15), fast, b - 0.2, X, wy, step=0.07, steps=24, z=10,
                      fade_out=0.3)
            s.twinkle(a, b, (GOLD, WHITE, PINK), count=8, z=4)
        s.snow(t_snow - 0.2, b, count=6 if L else 10, speed=8, z=14)
        ball = s.drawn("sia_gball", 5, 5, lambda d_, im: d_.ellipse([0, 0, 4, 4], fill=(235, 245, 255, 255)))
        a2, b2 = cross_span(t_snow, t_say - 0.2)
        n = 10
        for k in range(n):                          # the ball of snow grows as it rolls
            p, q = a2 + (b2 - a2) * k / n, a2 + (b2 - a2) * (k + 1) / n
            sc = round(100 * (1 + (k / n + (0 if L else 1)) * 0.6))
            s.pic(ball, p, q, -3 + (W + 6) * k / n, G - 2 - (k / n) * 2, to=(-3 + (W + 6) * (k + 1) / n,
                  G - 2 - ((k + 1) / n) * 2), scale=(sc, sc), z=18)
        s.wash(t_say, t_say + 0.25, WHITE, z=26, fade_out=0.2)

    pre(*part("pre1"), False)
    pre(*part("pre2"), True)

    # ---------------- choruses: record -> notes -> carousel; bows; presents
    def chorus(a, b, swap):
        rec_here = L != swap
        if swap:
            paper(a, b, (DARK_R, (60, 0, 20)), fi=0.3, fo=0.3)
        else:
            bg("gch", a, b, (30, 4, 20), (70, 10, 40))
        ground(a, b, (150, 20, 40))
        if rec_here:
            dd = 21 if H < 40 else 33
            C.spinner(s, lambda k: C.record(s, dd, k * 30, PINK if swap else RED), a + 0.1, b - 0.1, X, H * 0.45,
                      step=0.06, steps=12, z=10)
        else:
            cw, ch_ = (min(W - 4, 44), round(H * 0.8))
            C.spinner(s, lambda k: C.carousel(s, cw, ch_, k / 25), a + 0.1, b - 0.1, X, H - ch_ / 2 - 1, step=0.1,
                      steps=25, z=10)
        nt = art(s, "note", 1)
        for j, t in enumerate(c.bars_in(a, b - 1.5)):
            cross(nt, t, t + 1.8, H * (0.25 + 0.1 * (j % 3)), z=22)
        rings(C.triples(s, a, b), WHITE if swap else PINK, y=H * 0.45)
        for t in times(s, "strong", a, b):
            s.show(spr("bow"), t, t + 2.0, W * (0.2 if L else 0.85), H * 0.25, enter="pop", exit="fade", z=24)
        fd = times(s, "found", a, b)
        pr = spr("present2" if swap else "present")
        pw, ph = s.size(pr)
        k0 = 0 if L else 1
        for j, t in enumerate(fd[:3]):
            if (j == 0) == L:                         # first 'found' on the left, the next two on the right
                x = X if L else W * (0.3 + 0.4 * (j - 1))
                s.show(pr, t - 0.05, min(b, t + 3.5), x, G - ph / 2, enter="bottom", exit="fade", z=24)
        _ = k0

    DARK_R = (90, 6, 16)
    chorus(*part("ch1"), False)
    chorus(*part("ch2"), True)

    # ---------------- v2: spinning tops on the ground, a clock
    a, b = part("v2")
    bg("gv2", a, b, (6, 24, 14), (30, 60, 40))
    ground(a, b)
    s.snow(a, b, count=3 if L else 5, speed=6, z=2)
    t_wheel = C.first(s, "wheel", a, b, a + 0.9)
    t_ground = C.first(s, "ground", a, b, a + 11)
    th = s.size(art(s, "top", SC))[1]
    for k in range(3):
        roll(lambda ang, k=k: art(s, "top", SC, flip=(ang // 30) % 2 == 1), t_wheel - 0.2 + 0.7 * k,
             t_ground - 0.5 + 0.7 * k, G - th / 2 - 1, 11 * SC, step=0.1)
    roll(lambda ang: C.peppermint(s, 9 if L else 13, ang, (PINK, WHITE)), t_ground - 0.2, t_ground + 4.0,
         G - (9 if L else 13) / 2, 13)
    rings(C.triples(s, a, b), MINT)
    for j, t in enumerate(times(s, "love", t_ground + 1, a + 24) + times(s, "heart", a, b)):
        if L != (j % 2 == 0):
            s.show(hrt, t - 0.05, t + 1.6, W * (0.3 if L else 0.7), H * 0.4, enter="pop", exit="fade",
                   hits=c.beats_in(t + 0.3, t + 1.4), amp=SC, z=20)
    for j, t in enumerate(times(s, "song", a, b)):
        cross(nt, t, t + 2.6, H * 0.35)
    t_spin = C.first(s, "spinn", a, b, a + 26)
    t_found = C.first(s, "found", t_spin, b, b - 3)
    baubles(t_ground + 3.2, t_spin - 0.3, [(GREEN, WHITE), (PINK, GOLD), (MINT, RED), (RED, GOLD)], 3 if L else 4)
    if L:                                             # a peppermint pinwheel on a stick, blown round
        C.spinner(s, lambda k: C.peppermint(s, 17, k * 40, (PINK, WHITE, GREEN), arms=4), t_spin - 0.1,
                  t_found - 0.1, X, H * 0.42, step=0.06, steps=9, z=16)
        stick = s.drawn("sia_gstick", 1, 10, lambda d_, im: d_.line([(0, 0), (0, 9)], fill=GOLD + (255,)))
        s.pic(stick, t_spin - 0.1, t_found - 0.1, X, H * 0.42 + 12, z=15)
    else:
        n = int((t_found - 0.1 - t_spin) / 0.06)
        for k in range(n):                            # the clock's hands spin round
            p = t_spin + k * 0.06
            s.pic(C.clock(s, 29, (k * 7.5) % 60, (k * 0.6) % 12), p, p + 0.06, X, H * 0.45, z=16)
    pr = spr("present2") if L else spr("present")
    pw, ph = s.size(pr)
    xs = [W * 0.3, W * 0.7] if L else [W * 0.2, W * 0.5, W * 0.8]
    pops(pr, [t_found + 0.15 * k for k in range(len(xs))], b, xs, G - ph / 2, hits=c.beats_in(t_found + 0.5, b))

    # ---------------- tag: notes, a wrapped heart, a bow, out
    a, b = part("tag")
    b = end
    bg("gtag", a, b, (30, 6, 24), (80, 20, 50), fo=1.0)
    finds = times(s, "find", a, b)
    for j, t in enumerate(finds):
        cross(nt, t, t + 2.4, H * (0.3 + 0.2 * (j % 2)))
    t_love = C.first(s, "for", a + 3, b, a + 4.3)
    hb = C.art_big(s, "heart", 3.0 if L else 5.0)
    hw, hh = s.size(hb)
    s.show(hb, t_love, b, X, H * 0.48, enter="pop", exit="fade", exit_s=1.0, hits=c.beats_in(t_love + 0.5, b - 1.5),
           amp=SC, z=18)
    t_last = C.first(s, "yeah", a, b, b - 6)
    s.show(spr("bow"), t_last, b, X, H * 0.48 - hh / 2, enter="pop", exit="fade", exit_s=1.0, z=21)
    C.sparks(s, t_last + 0.1, X, H * 0.45, n=14, spread=W * 0.4, dur=1.2, seed=3 if L else 4)
    s.twinkle(a, b, (PINK, GOLD, WHITE), count=8, z=4)
    s.windows = [(0.0, c.duration)]
