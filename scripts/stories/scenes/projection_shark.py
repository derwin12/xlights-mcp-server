"""'Baby Shark EDM': the PAINTED projector video, beside the first one (key babyshark in projection_plans.py).

    python projection_shark.py stills OUT.png [t1,t2,..]  |  part OUT.mp4 FROM TO  |  make

A shark family of our own (shark_projection_art.py) swims through painted reefs: big ones on the bare siding, a parade along the roof. Baby comes
when it is called (3.2, 7.4 and 33.5 s: the only words both listening passes agreed on), the others one a bar; the reef is a neon dance floor at the drop.
"""
from projection_paint import *  # noqa: F403
import shark_projection_art as A

NAME = "Baby Shark EDM"
D.XSQ, D.SECS, D.WORK = SHOW / f"{NAME}.xsq", 91.19, local_paths.WORK / "Projection-Playlist/shark"
D.audio = lambda: None
_tr = {e.get("name"): [int(x.get("startTime")) / 1000 for x in e.find("EffectLayer")] for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("type") == "timing"}
SONG.update(beats=np.array(_tr["Beats"]), bars=np.array(_tr["Bars"]), words=[])
D.BEATS = BEATS = SONG["beats"]
BARS = SONG["bars"]
LEFT, RIGHT_ = 31.5, 236.5
GROUND = Ground(A.ART, {"reef": (.74, .10, 0, 1.0), "kelp": (.76, .05, 0, 1.15), "wreck": (.79, .05, 0, 1.0), "neon": (.80, .20, 0, 1.4), "dark": (.482, .02, 0, 1.3),
                        "shore": (.482, .02, 0, .8), "party": (.75, .06, 0, 1.0)})
FAMILY = ("baby", "mommy", "daddy", "grandma", "grandpa")
SIZE = dict(baby=.74, mommy=.92, daddy=1.0, grandma=.92, grandpa=1.0, crab=.8, octopus=.95, turtle=.9, clown=.75)
HUE = dict(baby=(255, 215, 30), mommy=(255, 70, 160), daddy=(30, 130, 255), grandma=(255, 140, 30), grandpa=(150, 230, 60))


@lru_cache(None)
def cutout(name):
    a = cv2.imread(str(A.ART / f"{name}.png"))[..., ::-1].astype(np.float32) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    magenta = a[5, 5, 0] > a[5, 5, 1]
    ex = (np.minimum(r, b) - g) if magenta else (g - np.maximum(r, b))
    al = np.clip(1 - (ex / np.maximum(a.max(2), .05) - .16) / .14, 0, 1)
    n, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8))
    keep = cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), np.ones((3, 3), np.uint8))
    al = cv2.GaussianBlur(cv2.erode(al * keep, np.ones((3, 3), np.uint8)), (0, 0), .8)
    c = a.copy()
    if magenta:
        c[..., 2] = np.minimum(b, np.maximum(g, b * .6))
    else:
        c[..., 1] = np.minimum(g, np.maximum(r, b))
    ys, xs = np.nonzero(al > .3)
    q = np.dstack([c, al])[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
    return q


@lru_cache(None)
def sized(name, wide, left):
    a = cutout(name)
    w = round(wide * SIZE[name] * S)
    a = cv2.resize(a, (w, round(a.shape[0] * w / a.shape[1])), interpolation=cv2.INTER_AREA)
    m = round(w * .10)
    a = cv2.copyMakeBorder(a, m, m, 4, 4, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    return np.ascontiguousarray(a[:, ::-1] if left else a), *np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)


def swim(im, name, x, y, wide, t, left=False, f=1.0, turn=0.0):
    """One of the cast, wide inches long (a grown-up's length); fish bend from the tail, the others bob."""
    if f <= .03:
        return
    a, yy, xx = sized(name, wide, left)
    h, w = a.shape[:2]
    if name in ("crab", "octopus"):
        a = cv2.remap(a, (xx + w * .035 * math.sin(t * 6.7) * (.5 - yy / h) * 2).astype(np.float32), yy, cv2.INTER_LINEAR)
    else:
        u = xx / w if left else 1 - xx / w                           # 0 at the nose, 1 at the tail
        a = cv2.remap(a, xx, (yy + w * .085 * u * u * np.sin(t * 9 - u * 3.2)).astype(np.float32), cv2.INTER_LINEAR)
    paste(im, a, x, y, f / S, 1.0, turn)


BUB = [(R_.uniform(-50, 415), R_.uniform(0, 1), R_.uniform(.7, 1.4), R_.uniform(1.2, 3.6)) for R_ in [np.random.default_rng(8)] for _ in range(60)]


def bubbles(im, t, n=34, speed=17.0):
    lay = np.zeros_like(im)
    for i, (x, y, v, r) in enumerate(BUB[:n]):
        p = (int(SX(x + 3 * math.sin(t * 1.7 * v + i))), int(SY(116 + (y * 100 + speed * v * t) % 100)))
        cv2.circle(lay, p, int(r * S), (.55, .8, .9), 3, cv2.LINE_AA)
        cv2.circle(lay, (p[0] - int(r * S * .35), p[1] - int(r * S * .35)), max(2, int(r * S * .22)), (1., 1., 1.), -1, cv2.LINE_AA)
    im += lay * .9


def water(im, t, k=.3):
    """Moving light through the water, over everything painted."""
    n = np.abs(drift(CURL, t * 9) - drift(CURL, -t * 7, 20))
    im += up(np.clip(1 - n * 8, 0, 1)[..., None] * rgb((150, 240, 255)) * k)


def floor_(im, t, f):
    """Dance lights on the sea floor: soft round spots, a step on every beat."""
    k = max(0, int(np.searchsorted(BEATS, t, "right")) - 1)
    beat = .45 + .55 * env(t, BEATS, .35)
    hue = list(HUE.values())
    im += up(pools(t, [(-30 + 52 * j, (143, 125)[(j + k) % 2], hue[(j * 2 + k) % 5], .75 * beat * f) for j in range(9)]).astype(np.float32))


def spots(im, t, f):
    """Coloured beams that swing over the wall."""
    hue = list(HUE.values())
    im += up(beams(t, [(x, 216, math.pi + .5 * math.sin(t * 1.7 + j * 1.3), hue[(j + int(t / 1.88)) % 5], .8 * f) for j, x in enumerate((-20, 31, 95, 145, 236, 300))], .13, 90).astype(np.float32))


def row(im, t, names, s, speed=30.0, size=44.0, left=False, hop=False):
    """A parade along the roof, on the move all the time."""
    d, k = since(t, BEATS)
    b = math.sin(math.pi * min(1, d / .42))
    gap, n = 64.0, 8
    for i in range(n):
        x = (gap * i + (t - s) * speed) % (gap * n) - 75
        swim(im, names[i % len(names)], 345 - x if left else x, 134 + (5 * b if hop and (i + k) % 2 else 2.5 * math.sin(t * 2 + i * 1.7)), size, t + i * .31, left)


PLAN = [(0.0, "reef"), (16.5, "kelp"), (24.0, "wreck"), (31.5, "dark"), (35.3, "neon"), (50.2, "shore"), (57.55, "party"), (72.55, "dark"), (80.05, "neon")]
STARTS = [p for p, _ in PLAN] + [D.SECS]
FRIENDS = ("crab", "octopus", "turtle", "clown")


def pair(im, t, who, since_, hop=True, wide=58.0, leave=1e9):
    """Two of the cast on the siding, nose to nose: they swim in from outside and hop on the beat."""
    d, k = since(t, BEATS)
    b = math.sin(math.pi * min(1, d / .42)) if hop else .5 + .5 * math.sin(t * 2)
    f, go = ease((t - since_) / .45), ease((t - leave) / .3)
    for i, (x, n) in enumerate(zip((LEFT, RIGHT_), who)):
        if n and go < 1:
            side = -1 if i == 0 else 1
            swim(im, n, x + side * 70 * (1 - f) - side * 75 * go, 183 + (4.5 * b if (i + k) % 2 or not hop else 0), wide, t + i * .4, bool(i), 1.0, side * -5 * b)


def bar(t):
    k = max(0, int(np.searchsorted(BARS, t + 1e-6, "right")) - 1)
    return k, float(BARS[k])


def scene(t, n):
    s, name = PLAN[n]
    e = STARTS[n + 1]
    d, beat = t - s, env(t, BEATS, .3)
    k, b0 = bar(t)
    im = GROUND(name, t, 26 * math.sin(t * .22) if name != "wreck" else 0.0)
    ring = lambda cols, k_=.55: D.echo(t, BARS, 60, 5, 1.2, cols=cols) * k_                                         # noqa: E731
    if n == 0:
        water(im, t)
        bubbles(im, t)
        if t < 9.0:                                                  # baby alone: big when it is called
            if t >= 3.0:
                pair(im, t, ("baby", None), 3.0, False, 74, 7.0)
            if t >= 7.2:
                pair(im, t, ("baby", "baby"), 7.2, True, 74)
        else:                                                        # then one of the family a bar
            i = min(3, int(np.sum((BARS > 9.5) & (BARS <= t + .01))))
            pair(im, t, (FAMILY[i + 1],) * 2, max(9.05, b0))
            for j in range(-1, i):                                   # who has been, swims on along the roof
                swim(im, FAMILY[j + 1], 40 + 62 * (j + 1) + 6 * math.sin(t * .9 + j), 134 + 3 * math.sin(t * 2 + j), 46, t + j * .3, False, ease((t - 9.05 - max(0, j) * 1.87) / .4))
    elif name == "kelp":
        im *= .92 + .14 * beat
        water(im, t, .22)
        bubbles(im, t)
        row(im, t, FAMILY, s - 8, 34)
        q = (k // 1) % 5
        pair(im, t, (FAMILY[q], FAMILY[(q + 2) % 5]), max(s, b0))
    elif name == "wreck":                                            # the treasure: coins of light rise from the chest
        im *= .95 + .12 * beat
        bubbles(im, t, 24)
        im += up(shine(247, 146, 30 + 8 * beat, (255, 190, 50), .35 + .3 * beat).astype(np.float32))
        row(im, t, ("clown", "turtle", "clown", "octopus"), s - 5, 28, 38, True)
        q = k % 5
        pair(im, t, (FAMILY[(q + 1) % 5], FAMILY[(q + 3) % 5]), max(s, b0))
    elif name == "dark" and n == 3:                                  # the break: all dark, baby is called back
        im *= .45 + .25 * math.sin(t * 1.5) ** 2
        bubbles(im, t, 18, 10)
        if t >= 33.4:
            pair(im, t, ("baby", "baby"), 33.4, False, 78)
            im += up(sum(shine(x, 183, 40, HUE["baby"], .25 * ease((t - 33.4) / .6)) for x in (LEFT, RIGHT_)).astype(np.float32))
    elif name == "dark":                                             # the hunt: the little fish in front, the whole family after them
        im *= .8 + .25 * beat
        bubbles(im, t, 40, 40)
        im = np.clip(im + ring([(255, 60, 40), (255, 150, 40)]), 0, 1)
        for j in range(10):
            lead = (d * 62) % 660
            nm, x = (("clown", -90 + lead + 34 * (j % 3)) if j < 3 else (FAMILY[(j - 3) % 5], -170 - 58 * (j - 3) + lead))
            for off in (0, -660) if j > 2 and lead > 330 else (0,):
                xx = x - off if off else x
                if -90 < xx < 440:
                    swim(im, nm, xx, 134 + 5 * math.sin(t * 5 + j), 44 if j > 2 else 34, t * 1.5 + j)
        q = k % 5
        pair(im, t, (FAMILY[q], FAMILY[(q + 1) % 5]), max(s, b0))
    elif name == "neon":                                             # the drop: a dance floor
        im *= .75 + .3 * beat
        floor_(im, t, .8)
        spots(im, t, .75)
        im = np.clip(im + ring(list(HUE.values()), .5), 0, 1)
        bubbles(im, t, 26, 26)
        names = FAMILY if n == 4 else FAMILY + FRIENDS[:3]
        row(im, t, names, s - 9, 16, 48, k // 4 % 2 == 1, True)
        q = k % 5
        pair(im, t, (FAMILY[q], FAMILY[(q + 3) % 5]), max(s, b0))
        if d < .7:
            im = flash(np.clip(im, 0, 1), d, .7, .5)
    elif name == "shore":
        im[SPLIT:] *= np.float32((1.2, 1.0, .66))                    # warm sand
        im *= .95 + .08 * beat
        water(im, t, .2)
        bubbles(im, t, 24)
        row(im, t, ("crab", "turtle", "crab", "octopus"), s - 6, 18, 42, False, True)
        q = k % 5
        pair(im, t, (FAMILY[q], FAMILY[(q + 2) % 5]), max(s, b0))
    else:                                                            # everybody
        im *= .92 + .14 * beat
        spots(im, t, .35)
        bubbles(im, t, 30, 22)
        confetti(im, t, 110, list(HUE.values()))
        row(im, t, ("baby", "crab", "mommy", "octopus", "daddy", "turtle", "grandma", "grandpa"), s - 8, 24, 46, False, True)
        cast = FAMILY + FRIENDS
        pair(im, t, (cast[k % 9], cast[(k + 5) % 9]), max(s, b0))
    return np.clip(im, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, d = scene(t, n), t - STARTS[n]
    if n and d < .4 and PLAN[n][1] != "neon":
        im = scene(t, n - 1) * (1 - ease(d / .4)) + im * ease(d / .4)
    shutters(im, t, .7, list(HUE.values()))
    return im * ease((t + .2) / .8) * (1 - ease((t - 88.4) / 1.5))


use(frame)
if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--master"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [2, 5, 8, 10, 15, 20, 28, 32.5, 34.8, 35.6, 40, 47, 53, 60, 68, 75, 78, 84])
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":                                              # beside the first version until the user has chosen
        make(__file__, local_paths.WORK / "Projection-Playlist/masters painted" / f"{NAME}.mp4", local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
