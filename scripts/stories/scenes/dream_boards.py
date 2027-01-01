"""Aerosmith 'Dream On' - the smaller matrices (the story is picked by --model).

  "Matrix - 2R" 48x32              8-BIT RHYTHM GAME: gems fall down five lanes and burst on the line on every beat;
                                   score; JAM / WOW in the drops, HI SCORE at the end;
                                   the player on screen changes: all five band members in turn
  "Matrix - 1L" 48x32 --overlay    the singing face; where nobody sings (>= 3 s) close-ups of the players
  "Window Frame-Upper-1 Matrix" 13x27   a lava lamp, all song, another colour pair per part
  "Window Frame-Upper-3 Matrix" 17x27   the years: an hourglass that runs out and turns over in each drop
  "Matrix Seeds" 28x41             a dreamer asleep; the dream bubble shows the five faces of the band; he wakes with the guitar
  "Matrix - ColL,Matrix - ColR"    two electric guitars, strings flashing; DREAM / ON, SING / YEAR stacked
  "Matrix-mini-left,Matrix-mini-right"  guitar duel: lead against rhythm guitar, trading riffs; notes fly over the wall
"""

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
import dream_piano as piano  # noqa: E402
from dream_common import (ACID, AQUA, COLS, FUCH, HOT, LOUD, PARTS, SUN, TANG, VIO, WHITE,  # noqa: E402
                          art, fit, guitar, hero, hourglass, ons, steps, times, trip, vtext)
from dream_band import BAND, ROCK, act, bust, leave, put, sung, tall_im  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "dream_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]


def game(s):
    c = s.cues
    W, H = s.W, s.H
    lanes = [4 + 6 * k for k in range(5)]
    cols = (ACID, FUCH, SUN, AQUA, TANG)
    line = H - 5
    score = 0

    def board(phase, hot):
        def draw(d, im):
            d.rectangle([0, 0, 31, H - 1], fill=(22, 8, 56, 255))
            for y in range(-8 + phase * 2 % 8, H, 8):
                d.rectangle([1, y, 30, y + 3], fill=(36, 14, 84, 255))
            for x in lanes:
                d.line([(x + 1, 0), (x + 1, H)], fill=(78, 58, 150, 255))
            d.rectangle([0, line - 1, 31, line + 2], outline=(SUN if hot else (150, 130, 220)) + (255,))
            d.line([(32, 0), (32, H)], fill=(FUCH if hot else VIO) + (255,))
        return s.drawn(f"dream_board{phase % 4}{int(hot)}", 33, H, draw)

    def gem(cc):
        def draw(d, im):
            d.rectangle([0, 0, 4, 2], fill=cc + (255,))
            d.line([(1, 0), (3, 0)], fill=WHITE + (255,))
        return s.drawn(f"dream_gem{cols.index(cc)}", 5, 3, draw)

    def burst(cc):
        def draw(d, im):
            d.ellipse([0, 0, 6, 6], fill=cc + (255,))
            d.ellipse([2, 2, 4, 4], fill=WHITE + (255,))
        return s.drawn(f"dream_pop{cols.index(cc)}", 7, 7, draw)
    gems, pops = [gem(x) for x in cols], [burst(x) for x in cols]
    rnd = random.Random(73)
    for nm, (a, b) in PARTS:
        a = max(a, 0.3)
        hot = nm in LOUD
        s.wash(a, b, tuple(int(v * 0.16) for v in COLS[nm][0]), z=0, fade_out=1.0 if nm == "outro" else 0)
        if nm == "outro":
            for w_, y, col in (("HI", 7, SUN), ("SCORE", 15, WHITE), (str(score), 24, AQUA)):
                s.show(C.title(s, w_, WHITE, col), a + 0.4, b, W / 2, y, enter="pop", exit="fade", exit_s=1.0, z=34)
            s.twinkle(a, b, (SUN, FUCH, AQUA), count=5, z=2)
            break
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            s.pic(board(k, hot), p, q, 16, H / 2, z=2)
        fall = 0.9 if hot else 1.5
        for t, _ in steps(c, a, b - 0.1, 2 if hot else 1):
            for n in rnd.sample(range(5), 2 if hot and rnd.random() < 0.45 else 1):
                if t - fall > 0.3:
                    s.pic(gems[n], t - fall, t, lanes[n] + 1.5, -2, to=(lanes[n] + 1.5, line + 0.5), z=8)
                s.pic(pops[n], t, t + 0.16, lanes[n] + 1.5, line, fade_out=0.06, z=12)
        bars = [a] + c.bars_in(a + 0.5, b - 0.8) + [b]
        for k, (p, q) in enumerate(zip(bars, bars[1:])):
            score += 10 if hot else 5
            s.show(C.title(s, str(score), WHITE, (AQUA, SUN, HOT)[k % 3]), p, q, 40.5, 5, enter=None, exit=None, z=30)
            if hot:
                s.show(C.title(s, ("JAM", "X4", "WOW", "X8")[k % 4], WHITE, (SUN, ACID, AQUA, HOT)[k % 4]), p, q, 40.5, 13,
                       enter="pop", enter_s=0.12, exit=None, z=30)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):               # "choose your player": a new face every 8 beats
            who = BAND[(k // 8 + len(nm)) % 5]
            key = bust(s, who, k // 4 % 4 if hot and k % 8 in (4, 5) else None, sung(s, (p + q) / 2) if who == "singer" else 0, 1)
            s.pic(key, p, q, 40.5, H - s.size(key)[1] / 2 + k % 2, z=20)
    s.windows = [(0.0, c.duration)]


def sung_gaps(c, min_gap=3.0):
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.1
    for a, b in ts + [(C.END, C.END)]:
        if a - last >= min_gap:
            out.append((last + 0.3, a - 0.3))
        last = max(last, b)
    return out


def closeup(s):
    c = s.cues
    W, H = s.W, s.H
    gaps = sung_gaps(c)
    look = [("tunnel", "calm"), ("melt", "hot"), ("flower", "ice"), ("spiral", "acid"), ("rays", "warm"), ("wave", "full")]
    for k, (a, b) in enumerate(gaps):
        if k == 0:                                                   # the intro: him at the piano
            piano.solo_close(s, a, b)
            continue
        hot = C.part_of((a + b) / 2) in LOUD
        trip(s, a, b, *look[k % 6], 0.6 if hot else 0.4, 4 if hot else 2, z=2, fade=0.3, spots=((W / 2, 15),))
        cast = ("lead", "rhythm", "bass")
        last = C.P["outro"][0]
        if a < last < b:                                             # the last chord: the player melts away
            leave(s, "lead", W / 2, last, 4.0, "wind", 1.5, 1, z=12)
            b = last
        cuts = [a] + [t for t in c.bars_in(a + 2, b - 2)[1::2]] + [b]   # a new player every two bars
        for i, (p, q) in enumerate(zip(cuts, cuts[1:])):
            act(s, p, q, cast[(k + i) % 3], W / 2, ROCK if hot else ("lean", "dn", "nod", "up"), (None, None, None, i % 4) if hot else (None,),
                f=1.5, top=1, z=12, fade=0.3 if len(cuts) == 2 else 0)
    s.windows = gaps


def lava(s):
    c = s.cues
    W, H = s.W, s.H
    pairs = [(FUCH, (60, 0, 110)), (ACID, (0, 50, 110)), (SUN, (120, 10, 90)), (AQUA, (60, 10, 130)), (HOT, (30, 20, 120)), (TANG, (90, 0, 100))]
    blobs = [(5.5, 0.0, 2.2), (7.5, 0.37, 1.8), (6.0, 0.68, 2.5), (7.0, 0.15, 1.4)]
    n = 24

    def lamp(i, pi):
        hot, cold = pairs[pi]

        def draw(d, im):
            for y in range(4, 21):
                half = 2.6 + 2.6 * math.sin(math.pi * (y - 2) / 22)
                x0, x1 = math.ceil(6 - half), math.floor(6 + half)
                for x in range(x0, x1 + 1):
                    v = sum(r * r / max(0.4, (x - bx + 0.5) ** 2 + (y - 12 - 7.5 * math.sin(2 * math.pi * (i / n + ph))) ** 2)
                            for bx, ph, r in blobs)
                    d.point((x, y), fill=(WHITE if v > 6 else hot if v > 1 else cold) + (255,))
            d.polygon([(4, 0), (8, 0), (9, 3), (3, 3)], fill=(170, 170, 200, 255))
            d.polygon([(2, 21), (10, 21), (8, 23), (10, 26), (2, 26), (4, 23)], fill=(170, 170, 200, 255))
        return s.drawn(f"dream_lava{pi}_{i}", 13, 27, draw)
    s.wash(0.3, C.END, (14, 4, 40), z=0, fade_in=1, fade_out=1.5)
    k = 0
    for j, (nm, (a, b)) in enumerate(PARTS):
        for p, q in steps(c, max(a, 0.3), b, 2 if nm in LOUD else 1):
            s.pic(lamp(k % n, j % 6), p, q, W / 2, H / 2, z=10, fade_out=0.6 if q == C.END else 0)
            k += 1
    s.windows = [(0.0, c.duration)]


def years(s):
    c = s.cues
    W, H = s.W, s.H
    s.wash(0.3, C.END, (30, 6, 46), z=0, fade_in=1, fade_out=1.5)
    cuts = [0.3] + [a for a, _ in C.DROPS] + [C.END]
    for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
        st = steps(c, a, b, 1)
        for k, (p, q) in enumerate(st):
            s.pic(hourglass(s, 15, 25, k / len(st), (AQUA, HOT, ACID, FUCH, SUN)[j % 5]), p, q, W / 2, H / 2, z=10,
                  fade_out=0.6 if q == C.END else 0)
        if j:
            s.ring(a, W / 2, H / 2, WHITE, r=20, width=3, dur=0.8, z=20)
    s.twinkle(0.5, C.END - 0.5, (VIO, HOT), count=3, z=2)
    s.windows = [(0.0, c.duration)]


def dreamer(s):
    c = s.cues
    W, H = s.W, s.H
    wake = C.END - 5

    def room(d, im):
        d.rectangle([0, 0, W, H], fill=(34, 14, 74, 255))
        d.rectangle([0, H - 4, W, H], fill=(96, 40, 70, 255))
        d.rectangle([1, H - 14, 2, H - 3], fill=(190, 110, 60, 255))
        d.rectangle([W - 3, H - 9, W - 2, H - 3], fill=(190, 110, 60, 255))
        d.rectangle([3, H - 9, W - 4, H - 5], fill=(240, 240, 255, 255))
    s.pic(s.drawn("dream_room", W, H, room), 0.3, C.END, W / 2, H / 2, fade_in=1.2, fade_out=1.5, z=1)

    def sleeper(up):
        def draw(d, im):
            d.rectangle([0, 3, 5, 8], fill=WHITE + (255,))
            d.rectangle([2, 2, 7, 7], fill=(246, 196, 160, 255))
            d.rectangle([1, 1, 7, 2], fill=(130, 74, 46, 255))
            d.rectangle([1, 1, 2, 6], fill=(130, 74, 46, 255))
            d.line([(5, 5), (6, 5)], fill=(90, 40, 60, 255))
            d.polygon([(8, 8), (8, 4), (12, 3 - up), (19, 4), (21, 8)], fill=FUCH + (255,))
            for x in (11, 15, 19):
                d.line([(x, 4), (x, 8)], fill=SUN + (255,))
        return s.drawn(f"dream_sleep{up}", 22, 10, draw)

    def bubble(d, im):
        puffs = ((7, 12, 7), (18, 12, 7), (12, 7, 7), (12, 17, 7), (20, 8, 5), (5, 7, 5), (20, 17, 5), (5, 17, 5))
        for grow, col in ((0, WHITE), (1, (24, 6, 66))):
            for x, y, r in puffs:
                d.ellipse([x - r + grow, y - r + grow, x + r - grow, y + r - grow], fill=col + (255,))

    def dot(r):
        return s.drawn(f"dream_dot{r}", r, r, lambda d, im: d.ellipse([0, 0, r - 1, r - 1], fill=WHITE + (255,)))
    s.show(s.drawn("dream_bubble", 26, 25, bubble), 2.0, wake, 14, 13, enter="pop", exit="fade", exit_s=1, z=4)
    s.pic(dot(2), 1.4, wake, 8, 29, z=4)
    s.pic(dot(3), 1.7, wake, 10, 26.5, z=4)
    k = 0
    for nm, (a, b) in PARTS:
        hot = nm in LOUD
        for p, q in steps(c, max(a, 2.4), min(b, wake), 1):
            who = BAND[k // 8 % 5]                                    # he dreams of the band, one face after another
            s.pic(bust(s, who, k % 4 if hot and k % 4 == 3 else None, sung(s, p + 0.1) if who == "singer" else 0), p, q, 14, 12 + k % 2, z=8)
            k += 1
    for i, (p, q) in enumerate(steps(c, 0.3, wake, 1)):
        s.pic(sleeper(i // 2 % 2), p, q, W / 2, H - 11, z=12)
    sit = hero(s, "dn", 0, 0.5)                                       # he wakes with the guitar, the sun is up
    s.show(sit, wake, C.END, W / 2, H - 5 - s.size(sit)[1] / 2, enter="pop", exit="fade", exit_s=1.5, z=12)
    s.show(fit(s, "sun", 14), wake, C.END, W / 2, 9, enter="bottom", exit="fade", exit_s=1.5, z=10)
    for a, b in C.DROPS:
        s.twinkle(a, b, (SUN, FUCH, AQUA), count=6, steps=15, z=3)
    s.windows = [(0.0, c.duration)]


def columns(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    busy = []

    sm, tall = (cl, cr) if cl.H < cr.H else (cr, cl)                 # production: ColL 16x20, ColR 8x40

    def pop(st, text, t0, t1, cols, shade):
        key = vtext(st, text, cols, shade)
        h = st.size(key)[1]
        if h <= st.H:
            st.show(key, t0, t1, st.W / 2, st.H / 2, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        else:
            st.glide(key, [(t0, st.W / 2, st.H + h / 2), (t0 + max(1.2, t1 - t0), st.W / 2, -h / 2)], z=30)
    ev = [(t, "DREAM", u, "ON", u + 1.0) for t, u in ons(s)]
    for t in times(s, "sing"):
        y = [(u, w) for pre, w in (("year", "YEAR"), ("laughter", "HAHA"), ("tear", "TEAR"), ("today", "NOW")) for u in times(s, pre, t, t + 2.6)]
        if y:
            ev.append((t, "SING", min(y)[0], min(y)[1], min(y)[0] + 0.9))
    for t, w1, u, w2, q in sorted(ev):
        if busy and t < busy[-1][1] - 0.6:
            continue
        pop(tall, w1, t, u, (SUN, WHITE), HOT)
        pop(tall, w2, u, q - 0.05, (WHITE, ACID), AQUA)
        busy.append((t, q))
    for nm, (a, b) in PARTS:
        a = max(a, 0.3)
        hot = nm in LOUD
        for j, st in enumerate((cl, cr)):
            trip(st, a, b, ("wave", "tunnel")[j] if hot else "wave", ("full", "acid")[j] if hot else "calm", (0.6 if st is sm else 0.28) if hot else 0.35,
                 4 if hot else 1, z=2)
            if st is sm:                                              # the short column is too squat for a guitar
                for k, (p, q) in enumerate(steps(c, a, b, 1)):
                    im = tall_im("singer", k if hot else (1, 3)[k % 2], k // 8 % 4 if hot and k % 8 == 7 else None,
                                 sung(s, (p + q) / 2)).crop((1, 2, 17, 22))
                    key = put(st, im, f"colsing{k % 4 if hot else 4 + k % 2}{k // 8 % 4 if hot and k % 8 == 7 else ''}_{sung(s, (p + q) / 2)}")
                    st.pic(key, p, q, st.W / 2, st.H - st.size(key)[1] / 2, z=12, fade_out=0.3 if q == C.END else 0)
                continue
            if nm == "intro":                                        # the piano keys, standing up
                piano.keyboard(st, a, b, st.W, st.H, st.W / 2, st.H / 2, vertical=True, z=12, dim=0.5, fade=1.0)
                continue
            cols = (C.GTR_RED, SUN, C.GTR_RED, AQUA) if hot else (C.GTR_RED,)
            gw = 12 if st.W > 10 else 8
            if nm == "outro":
                st.pic(guitar(st, gw, min(st.H, 30), C.GTR_RED, -1), a, a + 4.2, st.W / 2, st.H / 2, z=12, fade_out=3.8)
                continue
            for k, (p, q) in enumerate(steps(c, a, b, 2)):
                if any(p < z - 0.05 and q > t + 0.05 for t, z in busy):
                    continue
                lit = (k + j) % 6 if (k + j) % (2 if hot else 4) == 0 else -1
                st.pic(guitar(st, gw, min(st.H, 30), cols[(k // 4 + j) % len(cols)], lit), p, q, st.W / 2, st.H / 2, z=12,
                       fade_out=0.3 if q == C.END else 0)
    s.windows = [(0.0, c.duration)]


def minis(s):
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    xl, xr = s.center(L)[0], s.center(R)[0]
    y0 = s.center(L)[1] - H / 2
    nt = art(s, "note", 0.9)
    look = (("wave", "calm"), ("melt", "ice"), ("rays", "hot"), ("tunnel", "calm"), ("flower", "warm"))
    for i, (nm, (a, b)) in enumerate(PARTS):
        a = max(a, 0.3)
        hot = nm in LOUD
        if nm == "intro":
            piano.halves(sl, sr, a, b)
            continue
        for j, st in enumerate((sl, sr)):
            sty, ramp = look[(i + j) % 5]
            trip(st, a, b, sty, ("full", "acid")[j] if hot else ramp, 0.6 if hot else 0.35, 4 if hot else 2, z=1, spots=((W / 2, 6),))
        if nm == "outro":
            leave(sl, "lead", W / 2, a, 4.0, "wind", top=1, z=14)
            leave(sr, "rhythm", W / 2, a, 4.6, "wind", top=1, z=14, flip=True)
            break
        cut = [a] + c.bars_in(a + 0.6, b - 0.6) + [b]
        for k, (p, q) in enumerate(zip(cut, cut[1:])):             # they trade bars; in the drops both play
            for j, st in enumerate((sl, sr)):
                who = ("lead", "rhythm")[j]
                mine = k % 2 == j                                      # his turn: he leans into it, the other keeps time
                act(st, p, q, who, W / 2, ROCK if hot else ("lean", "up") if mine else ("nod", "dn"),
                    (None, None, None, j + k % 2) if hot else (None,), top=1, z=14, flip=j == 1, start=2 * j)
                if hot:
                    st.ring(p, W / 2, H / 2, WHITE, r=20, width=3, dur=0.5, z=10)
            if not hot and q - p > 1.6:
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(nt, [(p + 0.4, x0, y0 + 8), (p + 0.95, (x0 + x1) / 2, y0 + 3), (p + 1.5, x1, y0 + 8)], z=18)
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    (game if "2r" in m else closeup if "1l" in m else lava if "upper-1" in m else years if "upper-3" in m else dreamer if "seeds" in m
     else columns if "col" in m else minis)(s)
