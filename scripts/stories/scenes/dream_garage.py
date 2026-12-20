"""Aerosmith 'Dream On' - the garage doors (no music video).

    python matrix_scenes.py stories/scenes/dream_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ
    python matrix_scenes.py stories/scenes/dream_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ

RIGHT DOOR = THE COMPLETE STORY: the 8-bit guitarist plays the quiet intro, sees his years in the mirror, the dusk and
the dawn, pays his dues (coins), rolls the dice (LOSE / WIN), an hourglass, the book, the fool and the wizard; every
chorus: the neon tunnel opens, SING / YEAR / LAUGH / TEAR / TODAY, and he flies off on wings; a solo; the three title
waves (one, two, then SEVEN guitarists, one more per sung title); the scream; the whole stage jumping; a last bow.
LEFT DOOR = the side of the stage, no words: the amplifier wall and the second guitarist.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
from dream_common import (ACID, AQUA, FUCH, HOT, OLD, P, PURP, SUN, TANG, VIO, WHITE,  # noqa: E402
                          amp, art, book, die, fit, hero, hourglass, ons, steps, times, trip)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Garage Right"
LEFT = "Left" in MODEL
PREFIX = "dream_garage_l" if LEFT else "dream_garage_r"
CHORUS = ("dn", "up", "wind", "dn")
POP = ("wind", "dn", "jump", "up")


def build(s):
    (left if LEFT else right)(s)
    s.windows = [(0.0, s.cues.duration)]


def play(s, a, b, x, f, poses=CHORUS, ways=(0,), div=1, z=20, flip=False, every=1, fade=0.0):
    """The guitarist on his feet at x, a new pose per beat (part), a new colourway every `every` steps."""
    st = steps(s.cues, a, b, div)
    for k, (p, q) in enumerate(st):
        key = hero(s, poses[k % len(poses)], ways[(k // every) % len(ways)], f, flip=flip)
        s.pic(key, p, q, x, s.H - s.size(key)[1] / 2, z=z, fade_in=fade if fade and k == 0 else 0,
              fade_out=fade if fade and k == len(st) - 1 else 0)


def right(s):
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2

    def say(text, t0, t1, y=8, col=WHITE, shade=FUCH, scale=2, enter="pop", x=mid, z=34, **kw):
        key = C.title(s, text, col, shade, scale)
        if s.size(key)[0] > W:
            key = C.title(s, text, col, shade, 1)
        s.show(key, t0, t1, x, y, enter=enter, enter_s=0.15, exit="fade", exit_s=0.2, z=z, **kw)

    def icon(nm, t0, t1, x, y, w, h=99):
        s.show(fit(s, nm, w, h, fmax=4), t0, t1, x, y, enter="pop", exit="fade", z=24)

    # ------------------------------------------------------------ intro: alone in a slow dream
    a, b = P["intro"]
    trip(s, 0.3, 12.4, "wave", "calm", 0.35, 1, fade=1.2)
    trip(s, 12.4, 25.0, "flower", "calm", 0.40, 1)
    trip(s, 25.0, b, "tunnel", "calm", 0.45, 1)
    play(s, 1.6, b, mid, 1.15, ("dn", "dn", "up", "dn", "up", "dn"), fade=0.8)
    nt = art(s, "note", 1.0)
    for k, t in enumerate(c.beats_in(2.4, b - 2.4)[::3]):
        d = 1 if k % 2 else -1
        s.pic(nt, t, t + 2.2, mid + 14 * d, H * 0.55, to=(mid + 27 * d, 2), fade_out=0.5, z=22)

    # ------------------------------------------------------------ verse 1: the mirror, dusk and dawn, the dues
    a, b = P["verse1"]
    gone = (times(s, "past", a, b) or [51.5])[0]
    dusk = (times(s, "dusk", a, b) or [58.6])[0]
    dues = (times(s, "dues", a, b) or [67.5])[0]
    trip(s, a, gone, "melt", "ice", 0.38, 2)
    play(s, a, gone, 17, 1.05, ("dn", "up"), z=20)
    # the mirror: the same man, and as the lines get clearer his hair turns white
    face = (times(s, "face", a, b) or [46.2])[0]
    mw, mh = 30, 40

    def frame(d, im):
        d.rectangle([0, 0, mw - 1, mh - 1], fill=SUN + (255,))
        d.rectangle([2, 2, mw - 3, mh - 3], fill=(70, 96, 170, 255))
        for k in range(3):
            d.line([(4, 12 + 5 * k), (12 + 5 * k, 4)], fill=(150, 190, 240, 255))
    s.show(s.drawn("dream_mirror", mw, mh, frame), a + 0.2, gone, W - mw / 2 - 1, H / 2, enter="right", exit="fade", z=14)
    for k, (p, q) in enumerate(steps(c, a + 0.7, gone)):
        key = hero(s, ("dn", "up")[k // 2 % 2], OLD if p >= face - 0.2 else 0, 0.82, flip=True)
        s.pic(key, p, q, W - mw / 2 - 1, H / 2 + 4, z=16)
    s.ring(face - 0.2, W - mw / 2, H * 0.35, WHITE, r=18, width=3, dur=0.8, z=18)
    # it goes by like a day: sun down, night, sun up
    dawn = 62.2
    trip(s, gone, dawn, "wave", "warm", 0.45, 2)
    s.wash(dusk, dusk + 1.5, (10, 6, 60), z=3, fade_in=0.4, fade_out=0.5)
    sun, moon = fit(s, "sun", 22), fit(s, "moon", 18)
    s.pic(sun, gone + 0.2, dusk, W * 0.2, 11, to=(W * 0.2, H + 11), z=8)
    s.pic(moon, dusk - 0.3, dusk + 1.4, W * 0.8, H * 0.6, to=(W * 0.8, 10), fade_in=0.3, fade_out=0.3, z=8)
    s.pic(sun, dusk + 1.1, dawn, W * 0.8, H + 11, to=(W * 0.8, 11), z=8)
    play(s, gone, dawn, mid, 1.0, ("dn", "up"), z=20)
    trip(s, dawn, b, "spiral", "acid", 0.35, 2)
    play(s, dawn, b, 17, 1.05, ("up", "dn"), z=20)
    coin = fit(s, "coin", 12)
    ch = s.size(coin)[1]
    for k, t in enumerate(c.beats_in(dues - 3.0, b - 0.9)[:6]):
        x, y = W - 21 + 14 * (k % 2), H - ch / 2 - 1 - (k // 2) * 14
        s.pic(coin, t, t + 0.35, x, -ch, to=(x, y), z=22)
        s.pic(coin, t + 0.35, b, x, y, z=22)

    # ------------------------------------------------------------ pre: nobody knows; the dice; LOSE / WIN
    a, b = P["pre1"]
    lose = (times(s, "lose", a, b) or [84.4])[0]
    win = (times(s, "win", a, b + 1.5) or [86.2])[0]
    trip(s, a, win, "rays", "hot", 0.5, 2)
    for k, t in enumerate(c.beats_in(a, 79.9)):
        s.show(C.title(s, "?", (SUN, ACID, AQUA, WHITE)[k % 4], FUCH, 3), t, min(t + 1.5, 80.2),
               W * (0.18, 0.5, 0.82)[k % 3], H * (0.3, 0.66, 0.4)[k % 3], enter="pop", exit="fade", z=24)
    for k, (p, q) in enumerate(steps(c, 80.2, lose, 4)):
        last = q >= lose - 0.8
        for j, x in enumerate((W * 0.28, W * 0.72)):
            n = 1 if last else (k * (5, 3)[j] + j) % 6 + 1
            s.pic(die(s, n, 22), p, q, x, H * 0.55 + (0 if last else (-9, -4, 0, -5)[(k + j) % 4]), z=24)
    wend = win + 2.2
    say("LOSE", lose, win - 0.05, H / 2, HOT, TANG, 2)
    say("WIN!", win, wend, H * 0.24, WHITE, SUN, 2, hits=c.beats_in(win + 0.3, wend - 0.2), amp=3)
    icon("cup", win, wend, mid, H * 0.7, 24, 22)

    # ------------------------------------------------------------ break: the hourglass
    a, b = win, P["break1"][1]
    trip(s, a, b, "melt", "calm", 0.5, 2)
    st = steps(c, wend + 0.1, b, 2)
    for k, (p, q) in enumerate(st):
        s.pic(hourglass(s, 24, 38, k / len(st)), p, q, W * 0.74, H / 2, z=20)
    play(s, wend + 0.1, b, 18, 1.1, ("lean", "dn", "lean", "up"), z=22)

    # ------------------------------------------------------------ verse 2: the book, the fool and the wizard
    a, b = P["verse2"]
    live = (times(s, "live", a, b) or [106.0])[0]
    fools = (times(s, "fools", a, b) or [108.3])[0]
    sages = (times(s, "sages", a, b) or [110.2])[0]
    true = (times(s, "true", a, b) or [114.3])[0]
    trip(s, a, live, "wave", "acid", 0.45, 2)
    s.ring(a, mid, H / 2, WHITE, r=50, width=5, dur=0.9, z=30)
    for k, (p, q) in enumerate(steps(c, a, live, 2)):
        s.pic(book(s, 52, 30, k % 4), p, q, mid, H - 16, z=20)
    for k, t in enumerate(c.beats_in(a + 0.4, live - 1.4)):
        s.pic(nt, t, t + 1.4, mid + (-12, 10, 0)[k % 3], H - 24, to=(mid + (-24, 22, 4)[k % 3], 2), fade_out=0.4, z=24)
    trip(s, live, true, "tunnel", "warm", 0.45, 2)
    play(s, live, fools - 0.1, mid, 1.1, ("dn", "up"), z=20)
    for nm, t0, t1 in (("jester", fools - 0.1, sages - 0.1), ("wizard", sages - 0.1, true)):
        hat = fit(s, nm, 20)
        for k, (p, q) in enumerate(steps(c, t0, t1, 1)):
            key = hero(s, ("dn", "up")[k % 2], 2 if nm == "jester" else 1, 0.95)
            hh = s.size(key)[1]
            s.pic(key, p, q, mid, H - hh / 2, z=20)
            s.pic(hat, p, q, mid - 1.5, H - hh + 6 - s.size(hat)[1] / 2, z=26)
    trip(s, true, b, "spiral", "ice", 0.5, 2, rev=True)
    play(s, true, b, mid, 1.15, ("up", "dn"), z=20)

    # ------------------------------------------------------------ the rise into the drop
    a, b = P["rise1"]
    trip(s, a, b, "rays", "warm", 0.6, 4)
    play(s, a, b, mid, 1.2, ("wind", "dn"), ways=(0, 2), div=2, z=20)

    # ------------------------------------------------------------ the choruses
    def chorus(a, b, style, ramps, dim, n, flyend):
        """The tunnel at full brightness; hook words; n guitarists in pop-art colours."""
        cuts = [a] + c.bars_in(a + 1.0, b - 1.5)[1::2] + [b]
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            trip(s, p, q, style[k % len(style)], ramps[k % len(ramps)], dim, 4, rev=k % 2 == 1)
        fly = times(s, "away", a, b + 0.5)[:1] if flyend else []
        z1 = fly[0] - 0.2 if fly else b
        xs = {1: (mid,), 2: (17, W - 17), 3: (12, mid, W - 12)}[n]
        for j, x in enumerate(xs):
            play(s, a, z1, x, 0.85, POP, ways=(j + 1, j + 3, j + 5), z=20 + (j == 1), flip=n == 2 and j == 1)
        for t in c.bars_in(a, b - 0.5):
            s.ring(t, mid, H * 0.5, WHITE, r=W * 0.75, width=4, dur=0.7, z=12)
        ev = []
        for w_, pic, col in (("year", "star", SUN), ("laughter", "laugh", ACID), ("tear", "tear", AQUA), ("today", "sun", SUN),
                             ("tomorrow", "moon", HOT)):
            ev += [(t, {"laughter": "LAUGH"}.get(w_, w_.upper()), pic, col) for t in times(s, w_, a, b)]
        ev += [(t, "SING", "note", WHITE) for t in times(s, "sing", a, b)]
        ev.sort()
        for k, (t, w_, pic, col) in enumerate(ev):
            q = min(ev[k + 1][0] if k + 1 < len(ev) else z1, t + 1.5, z1)
            if q - t < 0.15:
                continue
            say(w_, t, q, 8, WHITE, col if col != WHITE else (SUN, HOT, AQUA)[k % 3], 2)
            if pic != "note" and q - t > 0.5:
                icon(pic, t, q, (8, W - 8)[k % 2], 24, 13, 13)
        if fly:                                                       # on wings, up and out
            for kk, dx in ((hero(s, "jump", 0, 1.0), 0), (fit(s, "wing", 17), -15), (fit(s, "wing", 17, flip=True), 13)):
                s.pic(kk, z1, b, mid + dx, H * 0.62, to=(mid + dx, -22), z=26 if dx else 28)
            cl = fit(s, "cloud", 22)
            for x, y in ((12, 12), (W - 13, 20), (mid, 36)):
                s.pic(cl, z1, b, x, y - 20, to=(x, y + 34), z=24)

    a, b = P["drop1"]
    e1 = 137.4
    chorus(a, e1, ("tunnel", "spiral"), ("full", "acid", "hot"), 0.62, 1, True)
    trip(s, e1, b, "flower", "full", 0.6, 4)
    play(s, e1, b, mid, 1.25, ("lean", "wind", "lean", "jump"), ways=(0, 3, 0, 5), z=20)

    # ------------------------------------------------------------ solo: one man, his shadows in colour
    a, b = P["solo"]
    cuts = [a, 148.17, 154.16, b]
    for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
        trip(s, p, q, ("melt", "wave", "spiral")[k], ("calm", "ice", "hot")[k], 0.42, 2)
    for dx, way in ((-19, 1), (19, 3)):
        play(s, 148.17, b, mid + dx, 0.95, ("lean", "lean", "dn", "up"), ways=(way,), z=14)
    play(s, a, b, mid, 1.2, ("lean", "up", "lean", "dn"), z=20)
    for k, t in enumerate(c.beats_in(a, b - 1.5)[::2]):
        s.pic(nt, t, t + 1.5, W * (0.15, 0.85)[k % 2], H * 0.7, to=(W * (0.05, 0.95)[k % 2], 2), fade_out=0.4, z=24)

    a, b = P["drop2"]
    e2 = 177.7
    chorus(a, e2, ("flower", "tunnel", "rays"), ("hot", "full", "acid"), 0.65, 2, True)
    trip(s, e2, b, "rays", "full", 0.65, 4)
    play(s, e2, b, mid, 1.25, ("wind", "dn"), ways=(0, 2), div=2, z=20)

    # ------------------------------------------------------------ the title, three waves
    for nm, style, ramp, dim in (("wave1", "tunnel", "ice", 0.5), ("wave2", "flower", "acid", 0.58), ("wave3", "spiral", "full", 0.65)):
        a, b = P[nm]
        trip(s, a, b, style, ramp, dim, 4)
        oo = ons(s, a - 0.3, b)
        for k, (t, u) in enumerate(oo):
            nxt = oo[k + 1][0] if k + 1 < len(oo) else (min(times(s, "dream", u, b) + [t + 1.5]))
            q = min(nxt, t + 1.6)
            col, sh = ((WHITE, AQUA), (SUN, HOT), (WHITE, ACID), (SUN, FUCH))[k % 4]
            say("DREAM", t, q, 8, col, sh, 2)
            say("ON", u, q, 23, SUN if col != SUN else WHITE, sh, 2)
            s.ring(t, mid, 12, (AQUA, SUN, HOT)[k % 3], r=W * 0.7, width=3, dur=0.6, z=12)
            if nm == "wave3":                                        # one more guitarist for every sung title
                m = k + 1
                for j in range(m):
                    play(s, t, oo[k + 1][0] if k + 1 < len(oo) else b, W * (j + 0.5) / m, 0.62, (POP[j % 4], POP[(j + 1) % 4]),
                         ways=(j,), div=2, z=20 + j)
        if nm != "wave3":
            play(s, a, b, mid if nm == "wave1" else 18, 0.72, POP, ways=(0, 1, 3) if nm == "wave1" else (2, 5), z=20)
            if nm == "wave2":
                play(s, a, b, W - 18, 0.72, ("dn", "wind", "up", "jump"), ways=(4, 6), z=20, flip=True)
            un, tr = times(s, "until", a, b), times(s, "true", a, b)
            if un and tr:
                say("COME", un[0] + 0.3, tr[0], 10, WHITE, AQUA, 2)
                say("TRUE", tr[0], min(tr[0] + 2.4, b), 10, WHITE, SUN, 2, hits=c.beats_in(tr[0] + 0.5, tr[0] + 2.2), amp=2)
                s.burst(tr[0], tr[0] + 1.4, (SUN, FUCH), n=12, z=14)

    # ------------------------------------------------------------ the scream: he grows, the bands race
    a, b = P["scream"]
    trip(s, a, b, "rays", "ice", 0.75, 6)
    for k, (p, q) in enumerate(steps(c, a, b, 2)):
        u = (p - a) / (b - a)
        key = hero(s, "wind" if k % 2 else "lean", k % 7, 0.9 + 0.75 * u)
        s.pic(key, p, q, mid + (1 if k % 2 else -1), H - s.size(key)[1] / 2 + 10 * u, z=20)
    s.letters("AAAH!", a + 0.1, b - 0.9, mid, 7, shade=PURP, color=SUN, motion="wave", hits=c.beats_in(a + 1.2, b - 1),
              enter="drop", stagger=0.12, z=34)

    # ------------------------------------------------------------ the last choruses: everything
    a, b = P["drop3"]
    chorus(a, 234.49, ("spiral", "flower"), ("full", "hot"), 0.72, 3, False)
    chorus(234.49, 246.9, ("tunnel", "rays", "spiral"), ("full", "acid", "full"), 0.75, 3, False)
    trip(s, 246.9, b, "flower", "full", 0.75, 4)
    for j, x in enumerate((12, mid, W - 12)):
        play(s, 246.9, b, x, 1.0 + 0.25 * (j == 1), ("wind", "dn"), ways=(j * 2, j * 2 + 1), div=2, z=20 + (j == 1), flip=j == 2)

    # ------------------------------------------------------------ the last chord: a bow under the moon
    a, b = P["outro"]
    trip(s, a, b, "wave", "calm", 0.35, 1, fade=0.5)
    s.ring(a, mid, H / 2, WHITE, r=60, width=6, dur=1.2, z=30)
    s.pic(moon, a + 1, b, W - 13, 12, fade_in=0.8, fade_out=1.5, z=10)
    play(s, a, b, 18, 1.1, ("wind", "wind") + ("dn",) * 12, z=20, fade=0.4)
    for w_, y, col in (("DREAM", 27, AQUA), ("ON", 38, HOT)):
        s.show(C.title(s, w_, WHITE, col, 1), a + 2.2, b, W - 17, y, enter="fade", enter_s=0.8, exit="fade", exit_s=1.5, z=30)


def left(s):
    """The amplifier wall; the second guitarist (colourway 4) answers and comes alive in the drops."""
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2
    style = {"intro": ("wave", "calm", 0.3, 1), "verse1": ("melt", "ice", 0.32, 2), "pre1": ("wave", "hot", 0.45, 2),
             "break1": ("tunnel", "calm", 0.4, 2), "verse2": ("flower", "warm", 0.4, 2), "rise1": ("rays", "acid", 0.6, 4),
             "drop1": ("spiral", "hot", 0.65, 4), "solo": ("flower", "calm", 0.4, 2), "drop2": ("tunnel", "acid", 0.65, 4),
             "wave1": ("rays", "ice", 0.55, 4), "wave2": ("melt", "acid", 0.6, 4), "wave3": ("tunnel", "full", 0.65, 4),
             "scream": ("spiral", "ice", 0.75, 6), "drop3": ("flower", "full", 0.75, 4), "outro": ("wave", "calm", 0.3, 1)}
    cols = (FUCH, ACID, SUN, AQUA, HOT, TANG)
    for nm, (a, b) in C.PARTS:
        a = max(a, 0.3)
        loud = nm in C.LOUD
        sty, ramp, dim, div = style[nm]
        soft = nm in ("intro", "outro")
        trip(s, a, b, sty, ramp, dim, div, fade=1.0 if soft else 0)
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            pump = nm != "outro" and k % (2 if loud else 4) == 0
            for j, x in enumerate((7, W - 7)):
                s.pic(amp(s, 13, 25, pump, cols[(k // 4 + j) % 6] if loud else (VIO, AQUA)[j]), p, q, x, H - 12.5, z=10,
                      fade_out=0.3 if nm == "outro" and q == b else 0)
        play(s, a, b, mid, 0.76, POP if loud else ("up", "dn", "dn", "up"), ways=(4, 6, 1, 5) if loud else (4,),
             div=2 if nm in ("scream", "rise1") else 1, z=20, flip=True, fade=0.6 if soft else 0)
        if loud:
            for k, t in enumerate(c.bars_in(a, b - 0.5)):
                s.ring(t, (7, W - 7)[k % 2], H * 0.5, WHITE, r=34, width=3, dur=0.6, z=14)
