"""'Its Raining Tacos' (Christmas version): the PAINTED projector video, beside the first one (key tacos in projection_plans.py).

    python projection_tacos.py stills OUT.png [t1,t2,..]  |  part OUT.mp4 FROM TO  |  make

Tacos fall over the whole house, from the eave to the gutter, from the first time the word is sung. Taco Santa, his taco reindeer and their friends
(taco_projection_art.py) dance through snow, fiesta and a land of cheese; the quiet part floats by moonlight; at the end the roof fills up with tacos.
"""
from projection_paint import *  # noqa: F403
import taco_projection_art as A

NAME = "Its Raining Tacos"
D.XSQ, D.SECS, D.WORK = SHOW / f"{NAME}.xsq", 97.47, local_paths.WORK / "Projection-Playlist/tacos"
D.audio = lambda: None
_b = []
for _x in next(e for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("name") == "Beats").find("EffectLayer"):
    _s = int(_x.get("startTime")) / 1000
    if not _b or _s - _b[-1] > .3:
        _b.append(_s)
BEATS = np.array(_b)
SONG.update(beats=BEATS, bars=BEATS[1::4], words=[])
D.BEATS, BARS = BEATS, SONG["bars"]
LEFT, RIGHT_, MIDDLE = 31.5, 236.5, 182.5
GROUND = Ground(A.ART, {"village": (.59, .27, 0, 1.0), "room": (.75, .38, 0, .8, .5, LEFT, 1.62), "fiesta": (.77, .28, 0, 1.0), "sky": (.62, .15, .5, 1.1),
                        "street": (.77, .33, 0, .9), "workshop": (.78, .2, 0, 1.0), "cheese": (.60, .14, 1, 1.0), "square": (.73, .15, 0, 1.2, .5, MIDDLE, .6)})
CAST = Cast(A.ART, dict(taco=1.0, happy=.92, santa=1.0, deer=.95, elf=1.0, avocado=1.0, tomato=.95, sauce=1.0, cheesy=.9, sleigh=1.0, truck=1.0, stocking=1.0, tree=1.0, bell=.95))
YELLOW, RED, GREEN, CREAM, PINK, SKYB = (255, 205, 40), (235, 40, 40), (60, 200, 70), (255, 240, 200), (255, 90, 170), (70, 170, 255)
PLAN = [(0.0, "village"), (7.0, "room"), (14.05, "fiesta"), (20.9, "sky"), (27.95, "street"), (33.5, "square"), (42.8, "workshop"), (48.83, "room"), (52.3, "village"), (55.7, "fiesta"),
        (57.5, "cheese"), (59.5, "sky"), (67.0, "cheese"), (73.6, "fiesta"), (77.5, "street"), (80.9, "cheese"), (85.7, "square")]
STARTS = [p for p, _ in PLAN] + [D.SECS]
# sung at (the sequence's own word track)
CUES = [(11.1, 13.0, "stocking"), (13.05, 14.4, "tree"), (33.6, 37.5, "bell"), (83.3, 85.6, "cheesy")]
HOS = [43.0, 43.15, 43.38, 43.55, 44.8, 44.95, 45.17, 48.85, 49.3, 49.75, 50.2, 52.35, 52.8, 53.25, 53.7]
YUMS = [30.52, 31.0, 31.48, 31.93, 32.88, 37.62, 38.08, 38.42, 38.83, 39.92]
CHEESES = [57.55, 57.92, 58.38, 58.85, 59.23, 84.03, 84.47, 84.9, 85.35]
RT = [(14.88, 15.57, 17.3), (28.8, 29.57, 30.45), (60.12, 60.88, 63.3), (63.67, 64.47, 66.8), (67.15, 67.83, 70.2), (72.4, 73.1, 73.95), (74.05, 74.75, 76.4), (77.6, 78.3, 79.8),
      (86.15, 86.83, 87.7), (87.97, 88.62, 90.0)]
TITLE = [([("RAINING", a), ("TACOS", b)], c) for a, b, c in RT] + [([("HO", h) for h in HOS[i:j]], e) for i, j, e in ((0, 4, 44.7), (4, 7, 46.4), (7, 11, 50.9), (11, 15, 54.3))] + [
    ([("YUM", h) for h in YUMS[i:i + 4]], e) for i, e in ((0, 33.4), (5, 40.5))] + [([("CHEESE", a)], b) for a, b in ((57.55, 59.6), (84.03, 85.7))] + [([("MERRY", 90.12), ("CHRISTMAS", 90.55)], 92.5)]
TITLE.sort(key=lambda v: v[0][0][1])
BUSY = [(w[0][1] - .15, e) for w, e in TITLE]

# how hard it rains (share of the tacos) and how fast they fall, in inches a second
TIMES = np.arange(0, 100, .05)
HARD = np.interp(TIMES, [0, 2.9, 3.4, 7, 8, 13.5, 14.5, 20, 21, 27, 28, 30, 31, 42, 43, 55, 55.7, 57.5, 59.5, 72, 73.5, 85, 86, 94], [0, 0, .5, .6, .25, .25, .8, .8, .35, .35, .8, .8, .4, .4, .3, .3, 1, 1, .5, .5, 1, 1, 1, 1])
SPEED = np.interp(TIMES, [0, 57, 59.5, 72, 73.5, 100], [40, 40, 17, 17, 46, 46])
GONE = np.concatenate([[0], np.cumsum(SPEED[:-1]) * .05])               # inches fallen since the start
RAIN = np.random.default_rng(4).random((44, 5))
SHOTS = [(float(b), (LEFT, RIGHT_)[i % 2] + 9 * math.sin(i * 2.3), 190 + 5 * math.sin(i * 1.7), (YELLOW, GREEN, PINK, SKYB)[i % 4], 25, i) for i, b in enumerate(BEATS[(BEATS > 88.5) & (BEATS < 94.5)])]
_p = np.random.default_rng(9)
PILE = [(-62 + 29 * j + 14 * (r % 2) + _p.uniform(-4, 4), 109 + 8.5 * r + _p.uniform(-2, 2), _p.uniform(-28, 28), 86.2 + r * 2.0 + _p.uniform(0, 2.2)) for r in range(4) for j in range(18)]


def rain(im, t):
    """A taco appears above the eave only while it rains, so a shower starts at the top and ends at the gutter."""
    fallen = np.interp(t, TIMES, GONE)
    for i, (x, y, v, r, c) in enumerate(RAIN):
        tall, way = (10, 14, 19)[i % 3], 150.0
        pace = (.8, 1.0, 1.25)[i % 3] * (.9 + .2 * v)
        n, d = divmod(fallen * pace + y * way, way)
        born = np.interp(fallen - d / pace, GONE, TIMES)
        if fallen * pace < d or np.interp(born, TIMES, HARD) <= c:
            continue
        px = -52 + (x * 470 + n * 137.5) % 470
        CAST(im, "taco", px + 4 * math.sin(t * 1.4 + i), 216 - d, tall, 0, 1.0, 32 * math.sin(t * (1.2 + r) + i * 2), 0)


def hop_(t):
    d, k = since(t, BEATS)
    return math.sin(math.pi * min(1, d / .42)), k


def row(im, t, names, s, speed=20.0, tall=33.0, kick=5.0):
    """Dancers along the roof, always on the move, up on every other beat; they make room for the words."""
    f = min([1.0] + [max(1 - ease((t - a + .2) / .2), ease((t - b) / .3)) for a, b in BUSY]) * ease((t - s + .2) / .3)
    b, k = hop_(t)
    gap, n = 47.0, 11
    for i in range(n if f > .03 else 0):
        up_ = (i + k) % 2
        CAST(im, names[i % len(names)], (gap * i + (t - s) * speed) % (gap * n) - 80, 118 + (kick * b if up_ else 0), tall, t + i * .5, f, (7 if i % 2 else -7) * b * up_)


def pop(q):
    return ease(q / .2) * (1.12 - .12 * ease((q - .18) / .2))


def pair(im, t, who, s, tall=50.0):
    b, k = hop_(t)
    for i, (x, n) in enumerate(zip((LEFT, RIGHT_), who)):
        CAST(im, n, x, 157 + (3.5 * b if (i + k) % 2 else 0), tall, t + i * .7, pop(t - s), (4 if i else -4) * b)


def shout(im, t, name, times, tall=48.0):
    """Both jump on every shouted word, and grow a little."""
    d = min([t - h for h in times if h <= t] or [9])
    j = math.sin(math.pi * min(1, d / .34))
    for i, x in enumerate((LEFT, RIGHT_)):
        CAST(im, name, x, 157 + 4 * j, tall, t * .6 + i, 1 + .08 * j, (5 if i else -5) * j)


def moon(im, x, y, r):
    im += up(shine(x, y, r * 1.7, (255, 215, 110), .5).astype(np.float32))
    c = lambda u, v: (int(SX(x + u * r) * 8), int(SY(y + v * r) * 8))                                              # noqa: E731
    cv2.circle(im, c(0, 0), int(r * S * 8), (1., .90, .45), -1, cv2.LINE_AA, 3)
    for u, v, q in ((-.4, .3, .2), (.35, -.35, .26), (.3, .45, .12), (-.3, -.5, .13)):
        cv2.circle(im, c(u, v), int(q * r * S * 8), (.95, .78, .32), -1, cv2.LINE_AA, 3)


def lamps(im, t, cols, f):
    im += up(beams(t, [(x, 216, math.pi + .45 * math.sin(t * 1.5 + j * 1.3), cols[(j + int(t / 1.75)) % len(cols)], f) for j, x in enumerate((-25, 31, 95, 150, 236, 300))], .13, 95).astype(np.float32))


def crunch(im, t, s):
    """Bits of shell fly when it crunches."""
    d = t - s
    if not 0 <= d < 1.1:
        return
    r = np.random.default_rng(3)
    for x in (LEFT, RIGHT_):
        for a, v, q in zip(r.uniform(0, math.tau, 34), r.uniform(20, 62, 34), r.uniform(1.2, 3.2, 34)):
            px, py = x + math.cos(a) * v * d, 182 + math.sin(a) * v * d - 40 * d * d
            z = [(int(SX(px + q * math.cos(a * 3 + d * 6 + w))), int(SY(py + q * math.sin(a * 3 + d * 6 + w)))) for w in (0, 2.1, 4.2)]
            cv2.fillPoly(im, [np.array(z, np.int32)], tuple(float(c) for c in rgb((YELLOW, (255, 170, 30), GREEN)[int(v) % 3])), cv2.LINE_AA)


def scene(t, n):
    s, name = PLAN[n]
    beat = env(t, BEATS, .3)
    k = max(0, int(np.searchsorted(BARS, t + 1e-6, "right")) - 1)
    bar0 = max(s, float(BARS[k]))
    im = GROUND(name, t, 5 * (t - s) if name == "sky" else 0.0) * (.92 + .12 * beat)
    who, shout_ = None, None
    if n in (3, 11):
        moon(im, RIGHT_, 184, 24)
    if name in ("village", "street", "square"):
        snow(im, t, 130, 1.0)
    if name == "room":
        im[SPLIT:] *= np.array([1.2, .84, .8], np.float32)           # honey, not olive
        im += up(shine(LEFT, 166, 24 + 3 * math.sin(t * 9), (255, 130, 30), .3).astype(np.float32))
    if name == "fiesta":
        lamps(im, t, [YELLOW, PINK, SKYB, GREEN], .4)
    if n in (10, 15):                                                # yellow friends stand out on a darker land of cheese
        im *= np.array([.80, .62, .55], np.float32)
    rain(im, t)
    if n == 0:
        CAST(im, "truck", -75 + t * 78, 117 + abs(2 * math.sin(t * 14)), 37, t, 1.0, math.sin(t * 14), 0)
        if t > 3.4:
            who = ("happy", "happy")
            bar0 = 3.4 if t < 5.35 else bar0
            row(im, t, ("happy", "elf", "deer"), 5.3, 20)
    elif n == 1:
        row(im, t, ("happy", "stocking", "elf", "tree"), s, 16)
        who = (("santa", "happy"), ("elf", "santa"))[k % 2]
    elif n == 2:
        row(im, t, ("tomato", "happy", "avocado", "sauce", "cheesy"), s, 24, 33, 6)
        who = (("happy", "avocado"), ("sauce", "happy"), ("tomato", "cheesy"))[k % 3]
    elif n == 3:                                                     # the sleigh over the clouds
        x = -75 + (t - s) * 62
        for j in range(3):
            CAST(im, "deer", x + 68 + 42 * j, 122 + 4 * math.sin(t * 7.2 + j * 1.4), 30, t + j, 1.0, 5 * math.sin(t * 7.2 + j))
        CAST(im, "sleigh", x, 118 + 3 * math.sin(t * 3.6), 36, t, 1.0, 3 * math.sin(t * 3.6), 0)
        CAST(im, "santa", LEFT, 158 + 2 * math.sin(t * 3.6), 48, t, pop(t - s))
    elif n == 4:
        if t > 30.5:
            shout_ = ("happy", YUMS)
        else:
            who = ("avocado", "tomato")
            bar0 = s
    elif n == 5:
        if t < 37.5:
            CAST(im, "truck", -90 + (t - 33.4) * 108, 117 + abs(2 * math.sin(t * 14)), 37, t, 1.0, math.sin(t * 14), 0)
        elif t < 40.55:
            shout_ = ("elf", YUMS)
        else:
            row(im, t, ("taco", "happy", "taco", "elf"), 40.55, 22, 30)
            if t < 41.65:
                who, bar0 = ("taco", "taco"), 40.6
            crunch(im, t, 41.65)
    elif n in (6, 7, 8):
        row(im, t, (("elf", "deer", "santa"), ("stocking", "santa", "tree"), ("deer", "santa", "happy"))[n - 6], s, 22, 33, 6)
        shout_ = ("santa", HOS)
        if 46.4 < t < 48.8 or t > 54.3:
            shout_, who = None, (("elf", "deer"), ("deer", "elf"))[k % 2]
    elif n in (9, 13):
        confetti(im, t, 130, [YELLOW, RED, GREEN, PINK, SKYB])
        row(im, t, ("santa", "tomato", "deer", "avocado", "elf", "sauce", "cheesy"), s, 30, 34, 7)
        who = (("santa", "deer"), ("avocado", "tomato"), ("happy", "sauce"))[k % 3]
    elif n in (10, 15):
        if 57.5 <= t < 59.5 or 84.0 <= t:
            shout_ = ("cheesy", CHEESES)
        else:
            row(im, t, ("cheesy", "happy", "cheesy", "santa"), s, 26, 33, 6)
            who = (("happy", "cheesy"), ("cheesy", "santa"))[k % 2]
    elif n == 11:                                                    # quiet: one taco asleep in the moonlight, the others float
        CAST(im, "happy", LEFT, 160 + 2.5 * math.sin(t * 1.5), 46, t * .25, ease((t - s) / .8), 5 * math.sin(t * .9))
    elif n == 12:                                                    # taco boats on the cheese lake
        f = min(1.0, max(ease((t - 70.0) / .6), 0)) * (1 - ease((t - 72.1) / .3))
        for i, c in enumerate(("santa", "happy", "deer", "elf", "happy", "tomato", "avocado")):
            CAST(im, c, (62 * i + 9 * (t - s)) % 434 - 70, 121 + 2.5 * math.sin(t * 1.7 + i), 30, t * .25, f, 6 * math.sin(t * 1.3 + i))
        CAST(im, "deer", LEFT, 158 + 2 * math.sin(t * 1.5), 46, t * .25, ease((t - s) / .8), 4 * math.sin(t))
        CAST(im, "elf", RIGHT_, 158 - 2 * math.sin(t * 1.5), 48, t * .25, ease((t - s) / .8), -4 * math.sin(t))
    elif n == 14:
        row(im, t, ("avocado", "happy", "tomato", "elf", "sauce"), s, 32, 34, 7)
        who = (("elf", "happy"), ("tomato", "avocado"))[k % 2]
    else:                                                            # the roof fills up with tacos
        rockets(im, t, SHOTS)
        for x, y, a, b in PILE:
            if t > b:
                CAST(im, "taco", x, y + 110 * max(0, 1 - (t - b) / .55), 19, 0, 1.0, a, 0)
        who = ("santa", "deer") if t > 90.1 else (("santa", "elf"), ("deer", "happy"))[k % 2]
        bar0 = 90.1 if t > 90.1 else bar0
    cue = next((c for c in CUES if c[0] <= t < c[1]), None)
    if cue and cue[2] == "bell":                                     # the bells swing from the eave
        for i, x in enumerate((LEFT, RIGHT_)):
            CAST(im, "bell", x + 5 * math.sin(t * 7.2 + i * math.pi), 159, 49, 0, pop(t - cue[0]), 15 * math.sin(t * 7.2 + i * math.pi), 0)
    elif cue and not shout_:
        pair(im, t, (cue[2], cue[2]), cue[0], 52)
    elif shout_:
        shout(im, t, *shout_)
    elif who:
        pair(im, t, who, max([bar0] + [c[1] for c in CUES if s < c[1] <= t]))
    for words, end in TITLE:
        roof_line(im, t, words, end, {"HO": (CREAM, (255, 90, 80)), "CHEESE": (CREAM,)}.get(words[0][0], (YELLOW, CREAM)), (70, 6, 20))
    return np.clip(im, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, d = scene(t, n), t - STARTS[n]
    if n and d < .35:
        im = scene(t, n - 1) * (1 - ease(d / .35)) + im * ease(d / .35)
    shutters(im, t, .7, [RED, YELLOW, GREEN])
    return im * ease((t + .1) / 1.0) * (1 - ease((t - 95.2) / 1.9))


use(frame)
if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--master"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [(a + b) / 2 for a, b in zip(STARTS, STARTS[1:])])
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":                                              # beside the first version until the user has chosen
        make(__file__, local_paths.WORK / "Projection-Playlist/masters painted" / f"{NAME}.mp4", local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
