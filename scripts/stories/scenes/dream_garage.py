"""Aerosmith 'Dream On' - the garage doors (no music video).

    python matrix_scenes.py stories/scenes/dream_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ
    python matrix_scenes.py stories/scenes/dream_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ

RIGHT DOOR = THE COMPLETE STORY, v4 with the five-piece 8-bit band (dream_band.py): the singer alone at a white grand piano,
the lead guitarist walks on at 0:24 (dream_piano.py); the mirror, dusk and dawn, the dues (coins), the dice (LOSE /
WIN), the hourglass, the book, the bassist as the fool and the rhythm guitarist as the wise man; the choruses grow from
two on stage to three to the whole band, SING / YEAR / LAUGH / TEAR / TODAY, and the singer flies off on wings; a solo in
close-ups; the title waves, the last one with one more member per sung title; the scream: the camera rushes into the
singer's mouth; the whole band; the last
chord with the singer standing on the piano.
LEFT DOOR = the side of the stage, no words: the piano keys close up, then amplifiers and the bassist until the drums come in on the record (1:08,
2:02), then the drummer, hitting what the drum stem hits.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
import dream_piano as piano  # noqa: E402
from dream_common import (ACID, AQUA, FUCH, HOT, P, PURP, SUN, TANG, VIO, WHITE,  # noqa: E402
                          amp, art, book, die, drumming, fit, hourglass, ons, steps, times, trip)
from dream_band import FRONT, ROCK, act, leave, member, stage, sung  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Garage Right"
LEFT = "Left" in MODEL
PREFIX = "dream_garage_l" if LEFT else "dream_garage_r"


def build(s):
    (left if LEFT else right)(s)
    s.windows = [(0.0, s.cues.duration)]


def right(s):
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2

    def say(text, t0, t1, y=8, col=WHITE, shade=FUCH, scale=2, enter="pop", x=mid, z=34, plate=False, **kw):
        key = C.title(s, text, col, shade, scale)
        if s.size(key)[0] > W:
            key = C.title(s, text, col, shade, 1)
        if plate:                                                    # over the drummer: a dark plate, so the word reads
            w_, h_ = s.size(key)
            s.pic(s.drawn(f"dream_plate{w_}", w_ + 2, h_ + 2, lambda d, im: d.rectangle([0, 0, w_ + 2, h_ + 2], fill=C.INK + (255,))),
                  t0, t1, x, y, z=z - 1)
        s.show(key, t0, t1, x, y, enter=enter, enter_s=0.15, exit="fade", exit_s=0.2, z=z, **kw)

    def icon(nm, t0, t1, x, y, w, h=99):
        s.show(fit(s, nm, w, h, fmax=4), t0, t1, x, y, enter="pop", exit="fade", z=24)

    # ------------------------------------------------------------ intro: alone at the white piano
    a, b = P["intro"]
    piano.door(s, a, b)
    nt = art(s, "note", 1.0)

    # ------------------------------------------------------------ verse 1: the mirror, dusk and dawn, the dues
    a, b = P["verse1"]
    gone = (times(s, "past", a, b) or [51.5])[0]
    dusk = (times(s, "dusk", a, b) or [58.6])[0]
    dues = (times(s, "dues", a, b) or [67.5])[0]
    trip(s, a, gone, "melt", "ice", 0.38, 2, spots=((17, 9),))
    act(s, a, gone, "singer", 17, ("sing", "sing", "sing", "point"))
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
        key = member(s, "singer", "point" if k % 4 == 3 else "sing", "old" if p >= face - 0.2 else None, 0.88,
                     sung(s, (p + q) / 2), (2, -1, -2, 1)[k % 4], flip=True)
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
    act(s, gone, dawn, "singer", mid, ("sing", "arms", "sing", "point"))
    trip(s, dawn, b, "spiral", "acid", 0.35, 2, spots=((17, 9),))
    act(s, dawn, b, "singer", 17, ("sing", "tilt", "point", "sing"))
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
    trip(s, a, b, "melt", "calm", 0.5, 2, spots=((18, 9),))
    st = steps(c, wend + 0.1, b, 2)
    for k, (p, q) in enumerate(st):
        s.pic(hourglass(s, 24, 38, k / len(st)), p, q, W * 0.74, H / 2, z=20)
    act(s, wend + 0.1, b, "lead", 18, ("lean", "dn", "lean", "up"), z=22)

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
    trip(s, live, true, "tunnel", "warm", 0.45, 2, spots=((mid, 9),))
    act(s, live, fools - 0.1, "singer", mid, ("sing", "point"))
    for nm, t0, t1 in (("jester", fools - 0.1, sages - 0.1), ("wizard", sages - 0.1, true)):
        hat = fit(s, nm, 13)
        who = "bass" if nm == "jester" else "rhythm"
        for k, (p, q) in enumerate(steps(c, t0, t1, 1)):
            key = member(s, who, ("dn", "up")[k % 2])
            hh = s.size(key)[1]
            s.pic(key, p, q, mid, H - hh / 2 + 3, z=20)
            s.pic(hat, p, q, mid, H - hh + 9 - s.size(hat)[1] / 2, z=26)
    trip(s, true, b, "spiral", "ice", 0.5, 2, rev=True, spots=((mid, 10),))
    act(s, true, b, "singer", mid, ("arms", "sing", "tilt", "arms"))

    # ------------------------------------------------------------ the rise into the drop
    a, b = P["rise1"]
    trip(s, a, 121.0, "rays", "warm", 0.55, 4, spots=((mid, 12),))
    act(s, a, 121.0, "singer", mid, FRONT, div=1, z=20)
    trip(s, 121.0, b, "rays", "warm", 0.7, 4, spots=((mid, 20),))      # the drums crash in
    act(s, 121.0, b, "drums", mid, f=1.25, top=2)

    # ------------------------------------------------------------ the choruses
    def chorus(a, b, style, ramps, dim, n, flyend):
        """The tunnel at full brightness; hook words over the heads; n = 2, 3 on stage, 5 = the whole band. Their own
        outfits, with a pop-art flip on every fourth bar."""
        fly = times(s, "away", a, b + 0.5)[:1] if flyend else []
        z1 = fly[0] - 0.2 if fly else b
        xs = {2: (16, W - 17), 3: (mid, 11, W - 10), 5: ()}[n]
        cuts = [a] + c.bars_in(a + 1.0, b - 1.5)[1::2] + [b]
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            trip(s, p, q, style[k % len(style)], ramps[k % len(ramps)], dim, 4, rev=k % 2 == 1,
                 spots=[(x, 7) for x in xs] or ((mid, 25),))
        own = (None,) * 3
        if n == 5:
            stage(s, a, z1, own + (0, None, None, None, 2), every=8)
        else:
            for j, (who, x) in enumerate(zip(("singer", "lead", "bass"), xs)):
                act(s, a, z1, who, x, FRONT if who == "singer" else ROCK, own + (j, None, None, None, j + 1), every=4,
                    top=15, z=20 + (j == 0), start=j)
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
            say(w_, t, q, 8, WHITE, col if col != WHITE else (SUN, HOT, AQUA)[k % 3], 2, plate=n == 5)
            if pic != "note" and q - t > 0.5:
                icon(pic, t, q, (8, W - 8)[k % 2], 24, 13, 13)
        if fly:                                                       # on wings, up and out
            for kk, dx in ((member(s, "singer", "arms", None, 1.0, 2, 1), 0), (fit(s, "wing", 17), -14), (fit(s, "wing", 17, flip=True), 14)):
                s.pic(kk, z1, b, mid + dx, H * 0.62, to=(mid + dx, -22), z=26 if dx else 28)
            cl = fit(s, "cloud", 22)
            for x, y in ((12, 12), (W - 13, 20), (mid, 36)):
                s.pic(cl, z1, b, x, y - 20, to=(x, y + 34), z=24)

    a, b = P["drop1"]
    e1 = 137.4
    chorus(a, e1, ("tunnel", "spiral"), ("hot", "warm"), 0.62, 2, True)
    trip(s, e1, b, "flower", "hot", 0.6, 4, spots=((16, 8), (50, 8)))
    act(s, e1, b, "lead", 16, ROCK, (None, None, 0, None), every=2)
    act(s, e1, b, "rhythm", 50, ROCK, (None, None, None, 1), every=2, start=3)

    # ------------------------------------------------------------ solo: one man, his shadows in colour
    a, b = P["solo"]
    cuts = [a, 148.17, 154.16, b]
    for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
        two = k == 1
        trip(s, p, q, ("melt", "wave", "spiral")[k], ("calm", "ice", "hot")[k], 0.42, 2,
             spots=((16, 8), (50, 8)) if two else ((mid, 17),))
        if two:
            act(s, p, q, "lead", 16, ("lean", "up", "lean", "dn"))
            act(s, p, q, "rhythm", 50, ("dn", "up", "nod", "up"))
        else:
            m = (p + q) / 2
            m = min(c.beats_in(p, q), key=lambda v: abs(v - m))
            first, second = ("lead", "lead") if k == 0 else ("bass", "lead")
            act(s, p, m, first, mid, ("lean", "dn", "up", "nod"), f=2, top=0)
            act(s, m, q, second, mid, ("lean", "dn", "wind2", "up"), f=2 if k else 1, top=0 if k else None)
    for k, t in enumerate(c.beats_in(a, b - 1.5)[::2]):
        s.pic(nt, t, t + 1.5, W * (0.15, 0.85)[k % 2], H * 0.7, to=(W * (0.05, 0.95)[k % 2], 2), fade_out=0.4, z=24)

    a, b = P["drop2"]
    e2 = 177.7
    chorus(a, e2, ("flower", "tunnel", "rays"), ("acid", "ice"), 0.65, 3, True)
    trip(s, e2, b, "rays", "acid", 0.65, 4, spots=((mid, 22),))
    act(s, e2, b, "drums", mid, None, (None, None, 3, None), f=1.25, top=2, every=2)

    # ------------------------------------------------------------ the title, three waves
    for nm, style, ramp, dim in (("wave1", "tunnel", "ice", 0.5), ("wave2", "flower", "acid", 0.58), ("wave3", "spiral", "full", 0.65)):
        a, b = P[nm]
        trip(s, a, b, style, ramp, dim, 4, spots=((11, 7), (W - 11, 7)) if nm != "wave3" else ((mid, 24),))
        oo = ons(s, a - 0.3, b)
        for k, (t, u) in enumerate(oo):
            nxt = oo[k + 1][0] if k + 1 < len(oo) else (min(times(s, "dream", u, b) + [t + 1.5]))
            q = min(nxt, t + 1.6)
            col, sh = ((WHITE, AQUA), (SUN, HOT), (WHITE, ACID), (SUN, FUCH))[k % 4]
            full = nm == "wave3" and k >= 4                          # one word at a time, over the heads
            say("DREAM", t, u, 8, col, sh, 2, plate=full)
            say("ON", u, q, 8, SUN if col != SUN else WHITE, sh, 2, plate=full)
            s.ring(t, mid, 12, (AQUA, SUN, HOT)[k % 3], r=W * 0.7, width=3, dur=0.6, z=12)
            if nm == "wave3":                                        # one more guitarist for every sung title
                e = oo[k + 1][0] if k + 1 < len(oo) else b
                if k < 5:
                    line = ("singer", "lead", "bass", "rhythm", "drums")[: k + 1]
                    pos = {1: (0.5,), 2: (0.36, 0.7), 3: (0.5, 0.14, 0.86)}.get(k + 1)
                    if pos:
                        for j, (who, x) in enumerate(zip(line, pos)):
                            act(s, t, e, who, W * x, ("arms",) if who == "singer" else ("jump", "wind", "dn"), top=15, z=20 + j)
                    else:
                        stage(s, t, e, only=k + 1)
                else:                                                # all five are on: the outfits explode into colour
                    stage(s, t, e, (0, 2, 1, 3) if k == 5 else (3, 1, 0, 2), every=2)
        if nm != "wave3":
            act(s, a, b, "singer" if nm == "wave1" else "bass", 11, FRONT if nm == "wave1" else ROCK, top=15, z=20)
            act(s, a, b, "lead" if nm == "wave1" else "rhythm", W - 11, ROCK, top=15, z=20, start=3)
            un, tr = times(s, "until", a, b), times(s, "true", a, b)
            if un and tr:
                say("COME", un[0] + 0.3, tr[0], 10, WHITE, AQUA, 2)
                say("TRUE", tr[0], min(tr[0] + 2.4, b), 10, WHITE, SUN, 2, hits=c.beats_in(tr[0] + 0.5, tr[0] + 2.2), amp=2)
                s.burst(tr[0], tr[0] + 1.4, (SUN, FUCH), n=12, z=14)

    # ------------------------------------------------------------ the scream: he grows, the bands race
    a, b = P["scream"]
    trip(s, a, b, "rays", "ice", 0.75, 6, spots=((mid, 15),))
    st = steps(c, a, b, 2)
    for k, (p, q) in enumerate(st):                                  # the camera rushes in on the open mouth
        f = (1, 1, 1.5, 2, 2, 3, 3, 4, 4, 5, 6)[min(10, k * 11 // len(st))]
        key = member(s, "singer", "scream", (None, 0, None, 1, None, 2)[k % 6] if f < 4 else None, f, 2, (-2, 2)[k % 2])
        w_, h_ = s.size(key)
        s.pic(key, p, q, mid + (17 - 15) * f + (1 if k % 2 else -1), h_ / 2 + (H * 0.6 - 12.5 * f if f > 1 else H - h_), z=20)
    s.letters("AAAH!", a + 0.1, a + 4.2, mid, 7, shade=PURP, color=SUN, motion="wave", hits=c.beats_in(a + 1.2, a + 4),
              enter="drop", stagger=0.12, z=34)

    # ------------------------------------------------------------ the last choruses: everything
    a, b = P["drop3"]
    chorus(a, 234.49, ("spiral", "flower"), ("full", "hot"), 0.72, 5, False)
    m = 240.4                                                        # a cut to three in front, then all five again
    chorus(234.49, m, ("tunnel", "rays"), ("full", "acid"), 0.75, 3, False)
    chorus(m, 246.9, ("spiral", "rays"), ("full", "acid"), 0.75, 5, False)
    top = c.bars_in(248.5, 250)[0]                                    # then up on the piano, through the last chord
    cuts = [246.9] + c.beats_in(247.1, top - 0.3) + [top]           # the finish: a new face every beat
    trip(s, 246.9, top, "flower", "full", 0.75, 4, spots=((mid, 16),))
    trip(s, top, b, "rays", "full", 0.6, 4, spots=((20, 9), (54, 8)))
    piano.on_piano(s, top, b, C.END)
    for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
        who = ("lead", "drums", "bass", "singer", "rhythm")[k % 5]
        if who == "drums":
            act(s, p, q, who, mid, f=1.5, top=-1)
        else:
            act(s, p, q, who, mid, ("arms", "scream") if who == "singer" else ("wind", "lean"), (None, k % 4), 2, 2, 0)

    # ------------------------------------------------------------ the last chord: he stands on the piano (on_piano)
    a, b = P["outro"]
    trip(s, a, b, "wave", "calm", 0.35, 1, fade=0.5)
    s.ring(a, mid, H / 2, WHITE, r=60, width=6, dur=1.2, z=30)
    for w_, y, col in (("DREAM", 11, AQUA), ("ON", 22, HOT)):
        s.show(C.title(s, w_, WHITE, col, 1), a + 3.4, b, W - 17, y, enter="fade", enter_s=0.8, exit="fade", exit_s=1.5, z=30)


def left(s):
    """The rhythm section: the bassist between his amplifiers, and the drummer whenever the record has drums."""
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2
    style = {"intro": ("wave", "calm", 0.3, 1), "verse1": ("melt", "ice", 0.32, 2), "pre1": ("wave", "hot", 0.45, 2),
             "break1": ("tunnel", "calm", 0.4, 2), "verse2": ("flower", "warm", 0.4, 2), "rise1": ("rays", "warm", 0.6, 4),
             "drop1": ("spiral", "hot", 0.6, 4), "solo": ("flower", "calm", 0.4, 2), "drop2": ("tunnel", "acid", 0.6, 4),
             "wave1": ("rays", "ice", 0.55, 4), "wave2": ("melt", "warm", 0.6, 4), "wave3": ("tunnel", "full", 0.6, 4),
             "scream": ("spiral", "ice", 0.7, 6), "drop3": ("flower", "full", 0.7, 4), "outro": ("wave", "calm", 0.3, 1)}
    on = [(a, b) for a, b in C.DRUMS["on"]]
    for nm, (a, b) in C.PARTS:
        a = max(a, 0.3)
        if nm == "intro":
            piano.close(s, a, b)
            continue
        loud = nm in C.LOUD
        sty, ramp, dim, div = style[nm]
        soft = nm in ("intro", "outro")
        cuts = [a] + sorted(v for sp in on for v in sp if a + 0.6 < v < b - 0.6) + [b]
        cuts = [a] + [min(c.beats_in(v - 0.6, v + 0.6) or [v], key=lambda u, v=v: abs(u - v)) for v in cuts[1:-1]] + [b]
        for p, q in zip(cuts, cuts[1:]):
            kit = drumming((p + q) / 2)
            trip(s, p, q, sty, ramp, dim, div, fade=1.0 if soft and len(cuts) == 2 else 0, spots=((mid, 17 if kit else 8),))
            if kit:
                act(s, p, q, "drums", mid, None, (None, None, None, 0, None, None, None, 2) if loud else (None,), top=-1, every=8)
                continue
            if nm == "outro":                                        # the drummer fades; nobody comes back on
                leave(s, "drums", mid, p, 3.0, "", top=-1)
                continue
            for k, (u, v) in enumerate(steps(c, p, q, 2)):
                for j, x in enumerate((7, W - 7)):
                    s.pic(amp(s, 13, 25, nm != "outro" and k % 4 == 0, (VIO, AQUA)[j]), u, v, x, H - 12.5, z=10,
                          fade_out=0.3 if nm == "outro" and v == b else 0)
            act(s, p, q, "bass", mid, ("dn", "nod", "up", "nod"), top=1, fade=0.6 if soft else 0)
