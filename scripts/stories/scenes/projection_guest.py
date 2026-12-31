"""'Be Our Guest': the PAINTED projector video, beside the first one (key guest in projection_plans.py).

    python projection_guest.py stills OUT.png [t1,t2,..]  |  part OUT.mp4 FROM TO  |  make

A dinner show in a castle: the curtain opens on the ballroom, every dish comes up when it is sung, tableware of our own design
(guest_projection_art.py) dances along the roof; the lonely verse is a dusty hall in moonlight; at the end fireworks, and the curtain closes.
"""
from projection_paint import *  # noqa: F403
import guest_projection_art as A

NAME = "Be Our Guest - Beauty and the Beast"
D.XSQ, D.SECS, D.WORK = SHOW / f"{NAME}.xsq", 224.79, local_paths.WORK / "Projection-Playlist/guest"
D.audio = lambda: None
_b = next([int(x.get("startTime")) / 1000 for x in e.find("EffectLayer")] for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("name") == "Beat Count")
BEATS = np.array(_b)
SONG.update(beats=BEATS, bars=BEATS[1::4], words=[])
D.BEATS, BARS = BEATS, SONG["bars"]
LEFT, RIGHT_ = 31.5, 236.5
GROUND = Ground(A.ART, {"castle": (.725, .04, 1, 1.5, .53, LEFT, .455), "curtain": (.77, .0, 0, 1.0), "hall": (.73, .04, .25, 1.0), "table": (.60, .14, 0, 1.2),
                        "sunset": (.755, .02, 1, 1.4, .36, LEFT, .62), "sweets": (.78, .08, 0, 1.0), "dusty": (.74, .06, .2, 1.2), "kitchen": (.80, .06, 0, 1.0),
                        "tea": (.74, .04, 0, 1.0)}, {"curtain": .045})
CAST = Cast(A.ART, dict(candle=1.0, teapot=.82, cup=.62, plate=.9, fork=1.0, spoon=1.0, clock=.9, soup=.86, stew=.86, cheese=.7, souffle=.9, pie=.62, pudding=.78, cake=.9,
                        glass=.95, napkin=.62))
CRIM, GOLD, ROYAL, CREAM, PINK = (200, 20, 50), (255, 190, 50), (40, 80, 220), (255, 235, 190), (255, 120, 180)
# when each thing is sung (the sequence's own word tracks)
CUES = [(29.3, "napkin"), (33.5, "soup"), (42.0, "plate"), (60.3, "stew"), (61.45, "cheese"), (61.95, "souffle"), (62.65, "pie"), (63.2, "pudding"), (87.4, "glass"),
        (141.9, "glass"), (144.3, "napkin"), (146.1, "pudding"), (147.3, "teapot"), (150.1, "cup"), (187.8, "soup"), (189.2, "stew"), (190.9, "souffle"), (192.1, "pie"),
        (192.8, "pudding"), (193.3, "cheese"), (194.3, "cake"), (204.2, "cake")]
CUES = [(s, min(s + 2.3, CUES[i + 1][0] if i + 1 < len(CUES) else 1e9), n) for i, (s, n) in enumerate(CUES)]
TITLE = [([("BE", 21.6), ("OUR", 22.9), ("GUEST", 24.5)], 26.4), ([("BE", 94.8), ("OUR", 95.0), ("GUEST", 95.3)], 99.3), ([("BE", 169.2), ("OUR", 169.4), ("GUEST", 169.6)], 171.0),
         ([("BE", 206.6), ("OUR", 206.8), ("GUEST", 207.1)], 209.6), ([("BE", 210.7), ("OUR", 212.0), ("GUEST", 213.3)], 219.5)]
PLAN = [(0.0, "castle"), (4.6, "curtain"), (21.6, "hall"), (33.4, "table"), (46.0, "sunset"), (50.4, "hall"), (60.2, "sweets"), (69.0, "curtain"), (82.0, "hall"), (99.7, "dusty"),
        (134.6, "kitchen"), (151.4, "tea"), (169.2, "hall"), (187.6, "sweets"), (197.6, "table"), (209.7, "castle")]
STARTS = [p for p, _ in PLAN] + [D.SECS]
R = np.random.default_rng(6)
SHOTS = [(float(b), (LEFT, RIGHT_)[i % 2] + R.uniform(-8, 8), R.uniform(186, 198), (GOLD, PINK, (90, 200, 255), CREAM)[i % 4], R.uniform(23, 29), i)
         for i, b in enumerate(BEATS[(BEATS > 209.8) & (BEATS < 216.6)])]


def hop_(t):
    d, k = since(t, BEATS)
    return math.sin(math.pi * min(1, d / .42)), k


def row(im, t, names, s, speed=20.0, tall=33.0, kick=5.0):
    """Dancers along the roof, always on the move, up on every other beat."""
    b, k = hop_(t)
    gap, n = 47.0, 11
    for i in range(n):
        up_ = (i + k) % 2
        CAST(im, names[i % len(names)], (gap * i + (t - s) * speed) % (gap * n) - 80, 118 + (kick * b if up_ else 0), tall, t + i * .5, 1.0, (6 if i % 2 else -6) * b * up_)


def pair(im, t, who, s, tall=50.0):
    """One on each bare piece of siding: pops up at s, then bounces on the beat."""
    b, k = hop_(t)
    q = ease((t - s) / .22)
    f = q * (1.10 - .10 * ease((t - s - .2) / .2))
    for i, (x, n) in enumerate(zip((LEFT, RIGHT_), who)):
        CAST(im, n, x, 157 + (3.5 * b if (i + k) % 2 else 0), tall, t + i * .7, f, (3 if i else -3) * b)
        if n == "candle":
            for j in range(3):
                im += up(shine(x - 14 + 14 * j, 200, 9 + 1.5 * math.sin(t * 9 + j * 2 + i), GOLD, .35).astype(np.float32))


def lamps(im, t, cols, f, y=216):
    im += up(beams(t, [(x, y, math.pi + .45 * math.sin(t * 1.5 + j * 1.3), cols[(j + int(t / 2.4)) % len(cols)], f) for j, x in enumerate((-25, 31, 95, 150, 236, 300))], .13, 95).astype(np.float32))


def curtain(im, t, open_):
    """The velvet curtain over the picture, drawn aside by open_ 0..1."""
    if open_ >= 1:
        return im
    c, o, m = GROUND("curtain", t), int(open_ * W * .5), W // 2
    wave = 1 + .06 * np.sin(XS[:1] * .05 + t * 6) * (0 < open_)
    im = im.copy()
    if o < m:
        im[:, :m - o] = (c[:, o:m] * wave[:, o:m, None])
        im[:, m + o:] = (c[:, m:W - o] * wave[:, m:W - o, None])
    return im


def sparkle(im, t, n, col, size=1.0):
    """Motes of light that float up."""
    lay = np.zeros((H // 2, W // 2, 3), np.float32)
    for i, (x, y, v) in enumerate(DROPS[600:600 + n]):
        p = (int(SX(-60 + (x * 500 + 5 * math.sin(t * v + i)) % 500) / 2), int(SY(116 + (y * 100 + 7 * v * t) % 100) / 2))
        cv2.circle(lay, p, max(1, round(1.6 * size * v)), tuple(float(c) * (.55 + .45 * math.sin(t * 3 * v + i)) for c in rgb(col)), -1, cv2.LINE_AA)
    im += up(lay + 1.2 * cv2.GaussianBlur(lay, (0, 0), 3))


def scene(t, n):
    s, name = PLAN[n]
    d, beat = t - s, env(t, BEATS, .3)
    k = max(0, int(np.searchsorted(BARS, t + 1e-6, "right")) - 1)
    bar0 = max(s, float(BARS[k]))
    im = GROUND(name, t)
    who = None
    if n == 0:
        sparkle(im, t, 40, CREAM)
    elif name == "curtain" and n == 1:                               # the host in his spotlight
        im *= .62
        im += up(sum(shine(x, 180, 34, (255, 225, 160), .55 * ease((t - 4.8) / .8)) for x in (LEFT, RIGHT_)).astype(np.float32))
        who = ("candle", "candle")
        if t > 16.2:
            row(im, t, ("spoon", "fork"), 0, 0, 30 * ease((t - 16.2) / .8) + .1, 4)
    elif name == "hall":
        im *= .88 + .16 * beat
        sparkle(im, t, 50, GOLD)
        if n == 2:
            if t > 26.4:
                row(im, t, ("plate", "cup"), s, 16)
            who = (("candle", "clock"), ("clock", "candle"))[k % 2]
        elif n == 5:
            row(im, t, ("spoon", "plate", "fork", "cup"), s, 22)
            who = (("plate", "candle"), ("candle", "teapot"), ("clock", "plate"))[k % 3]
        elif n == 8:
            lamps(im, t, [GOLD, PINK, CREAM], .4)
            if t < 94.6:
                row(im, t, ("glass", "candle", "plate", "candle"), s, 26, 34, 7)
            else:
                confetti(im, t - 94.6, 160, [GOLD, CREAM, CRIM, ROYAL], 1.0)
            who = (("candle", "teapot"), ("plate", "candle"), ("spoon", "fork"))[k % 3]
        else:                                                        # everybody is back; by candle light at 181
            low = on(t, 180.8, 185.2, .5, .8)
            im *= 1 - .6 * low
            if t > 171.0:
                row(im, t, ("teapot", "fork", "cup", "plate", "clock", "spoon", "cup"), s, 24, 34, 6)
            lamps(im, t, [GOLD, PINK, (90, 160, 255)], .4 * (1 - low))
            who = ("candle", "candle") if low > .05 else (("teapot", "candle"), ("clock", "plate"), ("fork", "spoon"), ("cup", "teapot"))[k % 4]
            if low:
                bar0 = 180.8
    elif name == "table":
        im *= .9 + .14 * beat
        im += up(sum(shine(x, 172, 13 + 2 * math.sin(t * 8 + x), GOLD, .22) for x in range(-40, 340, 38)).astype(np.float32))
        if n == 3:
            row(im, t, ("plate", "spoon", "cup", "fork"), s, 18, 33, 6 if t > 43 else 4)
            who = (("spoon", "fork"), ("plate", "cup"))[k % 2]
        else:
            confetti(im, t, 140, [GOLD, CREAM, CRIM, PINK])
            if t < 206.4:
                row(im, t, ("candle", "cake", "teapot", "glass", "plate", "pudding", "clock"), s, 26, 34, 6)
            who = (("candle", "teapot"), ("clock", "cup"))[k % 2]
    elif name == "sunset":
        sparkle(im, t, 30, CREAM)
        who = (None, "candle")
    elif name == "sweets":
        im *= .94 + .1 * beat
        if n == 6:
            row(im, t, ("stew", "cheese", "souffle", "pie", "pudding"), s, 30, 32, 6)
            if 63.9 < t < 66.4:                                      # up in flames, then gone
                fl = on(t, 63.9, 66.4, .25, 1.3)
                im = np.clip(im * (1 - .5 * fl) + up(fire(t, .5 * fl).astype(np.float32)) * .5 * fl, 0, 1.2)
            who = (("cake", "souffle"), ("pudding", "pie"), ("candle", "cake"))[k % 3]
        else:
            row(im, t, ("soup", "stew", "souffle", "pie", "pudding", "cake"), s, 34, 32, 6)
            who = ("cake", "cake")
    elif name == "curtain":                                          # cabaret: the candles juggle their flames
        im *= .7 + .12 * beat
        lamps(im, t, [PINK, GOLD, (90, 160, 255)], .65)
        who = ("candle", "candle")
        bar0 = s
        row(im, t, ("clock", "fork", "cup", "spoon"), s, 14, 31, 6)
        if t > 77.6:
            for j in range(6):
                q = ((t - 77.6) * .55 + j / 6) % 1
                x, y = LEFT + 12 + (RIGHT_ - LEFT - 24) * (q if j % 2 else 1 - q), 172 + 118 * q * (1 - q)
                im += up((shine(x, min(y, 206), 7, (255, 120, 20), .9) + shine(x, min(y, 206), 3, (255, 240, 160), .9)).astype(np.float32))
    elif name == "dusty":                                            # alone; the good old days shine through once
        old = on(t, 111.0, 118.6, 1.6, 1.4)
        if old:
            im = im * (1 - .8 * old) + GROUND("hall", t) * .8 * old
        im = im * (.85 + .1 * math.sin(t * .8))
        if old > .3:
            row(im, t, ("plate", "cup", "candle"), 111, 12, 32 * min(1, old * 1.2), 3)
        sparkle(im, t * .6, 60, (170, 205, 255), .9)
        b = .5 + .5 * math.sin(t * 1.6)
        CAST(im, "candle", LEFT, 157 + b, 50, t * .25, ease(d / 1.2))
        im += up(shine(LEFT, 196, 22 + 2 * math.sin(t * 7), GOLD, .4 * ease(d / 1.5)).astype(np.float32))
        if t > 119.5:
            CAST(im, "clock", RIGHT_, 157 + 1 - b, 46, t * .25, ease((t - 119.5) / .8))
        return np.clip(im, 0, 1)
    elif name == "kitchen":                                          # the kitchen wakes up
        im *= .9 + .14 * beat
        im += up(sum(shine(x, 164, 20 + 3 * math.sin(t * 9 + x), (255, 130, 30), .35) for x in (64, 188)).astype(np.float32))
        row(im, t, ("cup", "spoon", "cup", "fork"), s, 20, 33 * ease((t - 136) / .8) + .1, 6)
        who = ("teapot", "teapot") if t > 138.0 else None
        bar0 = 138.0 if t < 141 else bar0
    elif name == "tea":
        im *= .92 + .12 * beat
        row(im, t, ("cup", "teapot", "cup", "cup"), s, 22, 34, 7)
        for i in range(26):                                          # soap bubbles
            x, y, v = DROPS[900 + i]
            c = (int(SX(-55 + 420 * x + 5 * math.sin(t * v + i))), int(SY(118 + (y * 96 + 15 * v * t) % 96)))
            cv2.circle(im, c, int((2 + 2.4 * v) * S), (.95, .9, 1.), 3, cv2.LINE_AA)
            cv2.circle(im, (c[0] - 5, c[1] - 6), 4, (1., 1., 1.), -1, cv2.LINE_AA)
        who = (("teapot", "cup"), ("cup", "teapot"), ("spoon", "teapot"))[k % 3]
    else:                                                            # the last word: fireworks over the castle
        rockets(im, t, SHOTS)
        confetti(im, t - s, 170, [GOLD, CREAM, PINK, (90, 200, 255)], on(t, s, 218, .2, 2))
    cue = next((c for c in CUES if c[0] <= t < c[1]), None)
    if cue:
        if who or n in (3,):
            pair(im, t, (cue[2], cue[2]), cue[0], 48)
    elif who:
        since_cue = max([c[1] for c in CUES if c[1] <= t and c[1] > s] or [s])
        a, b_ = who
        pair(im, t, (a or b_, b_ or a), max(bar0, since_cue)) if a and b_ else CAST(im, a or b_, RIGHT_ if b_ else LEFT, 157, 50, t, ease(d / .4))
    for words, end in TITLE:
        roof_line(im, t, words, end, (GOLD, CREAM, GOLD), (60, 4, 24))
    if n == 2:
        im = curtain(im, t, ease(d / 2.0))
    elif n == len(PLAN) - 1 and t > 216.6:
        im = curtain(im, t, 1 - ease((t - 216.6) / 2.2))
    return np.clip(im, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, d = scene(t, n), t - STARTS[n]
    fade = 1.2 if PLAN[n][1] == "dusty" else .45
    if n and n != 2 and d < fade:
        im = scene(t, n - 1) * (1 - ease(d / fade)) + im * ease(d / fade)
    shutters(im, t, .35 if PLAN[n][1] == "dusty" else .7, [ROYAL, (90, 120, 200)] if PLAN[n][1] == "dusty" else [CRIM, GOLD, ROYAL])
    return im * ease((t + .1) / 1.2) * (1 - ease((t - 219.2) / 2.2))


use(frame)
if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--master"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [(a + b) / 2 for a, b in zip(STARTS, STARTS[1:])] + [c[0] + .5 for c in CUES])
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":                                              # beside the first version until the user has chosen
        make(__file__, local_paths.WORK / "Projection-Playlist/masters painted" / f"{NAME}.mp4", local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
