"""'Youve Got a Friend in Me': the PAINTED projector video, beside the first one (key friend in projection_plans.py).

    python projection_toys.py stills OUT.png [t1,t2,..]  |  part OUT.mp4 FROM TO  |  make

A toy box of our own design (toys_projection_art.py), nobody from a film: a patchwork bear and a penguin start at opposite ends of a moonlit room,
ride a train over felt hills, stack blocks, meet in a blanket fort, play musical statues at a party and fall asleep side by side.
"""
from projection_paint import *  # noqa: F403
import toys_projection_art as A

NAME, SEQ = "Youve Got a Friend in Me", "Youve Got a Friend in Me - Randy Newman"
D.XSQ, D.SECS, D.WORK = SHOW / f"{SEQ}.xsq", 124.2, local_paths.WORK / "Projection-Playlist/friend"
D.audio = lambda: None
_t = {e.get("name"): [int(x.get("startTime")) / 1000 for x in e.find("EffectLayer")] for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("type") == "timing"}
BEATS, BARS = np.array(_t["Beats"]), np.array(_t["Bars"])
SONG.update(beats=BEATS, bars=BARS, words=[])
D.BEATS = BEATS
LEFT, RIGHT_, MIDDLE = 31.5, 236.5, 182.5
GROUND = Ground(A.ART, {"bedroom": (.70, .22, 0, 1.25), "shelf": (.79, .28, 0, 1.05), "hills": (.77, .33, 0, 1.25), "city": (.73, .26, 0, 1.3), "fort": (.80, .28, 0, 1.6),
                        "party": (.765, .10, 0, 1.15)})
CAST = Cast(A.ART, dict(bear=1.0, penguin=.95, monkey=1.0, fox=.95, horse=.9, jack=1.0, duck=.8, dino=1.05, elephant=.95, top=.9, train=.9, wagon=.75, drum=.75, blocks=1.0, ball=.8))
GOLD, BLUE, RED, CREAM, TEAL, VIOLET = (255, 200, 70), (70, 130, 255), (235, 60, 50), (255, 240, 205), (40, 200, 190), (170, 90, 255)
PLAN = [(0.0, "bedroom"), (19.1, "shelf"), (31.6, "hills"), (44.02, "city"), (62.62, "shelf"), (72.97, "fort"), (89.5, "party"), (114.45, "bedroom")]
STARTS = [p for p, _ in PLAN] + [D.SECS]
FRIENDS = [11.78, 15.90, 32.65, 36.80, 45.02, 49.25, 65.72, 69.83, 93.65, 103.58, 107.70, 111.90]      # when the word is sung
SHOW_WORD = [(s, s + 1.5) for s in FRIENDS if not 31 < s < 44]        # the train has the roof to itself
FREEZE = [(101.5, 103.05)]                                            # musical statues: nobody moves
SHOTS = [(float(b), (LEFT, RIGHT_)[i % 2] + 8 * math.sin(i * 2.1), 190 + 5 * math.sin(i * 1.3), (GOLD, TEAL, RED, VIOLET)[i % 4], 25, i) for i, b in enumerate(BEATS[(BEATS > 103.5) & (BEATS < 112.6)][::2])]


def hop_(t):
    d, k = since(t, BEATS)
    return math.sin(math.pi * min(1, d / .46)), k


def pop(q):
    return ease(q / .2) * (1.12 - .12 * ease((q - .18) / .2))


def toy(im, t, n, x, s, tall, side=0, y=157.0):
    """One toy on its spot: the horse rocks, the top spins, the ball bounces, the others hop and lean."""
    b, k = hop_(t)
    f, up_ = pop(t - s), (k + side) % 2
    swing = math.sin(math.pi * (k + min(1, since(t, BEATS)[0] / .5)))
    if n == "horse":
        CAST(im, n, x, y, tall, 0, f, 9 * swing, 0)
    elif n == "top":
        CAST(im, n, x + 5 * math.sin(t * 2), y, tall, 0, f, 8 * math.sin(t * 5), 0)
    elif n == "ball":
        CAST(im, n, x, y + 9 * b, tall, 0, f, -40 * t % 360, 0)
    elif n == "jack":
        CAST(im, n, x, y, tall, t * 1.3, f * (1 + .07 * b), 0, 1.6)
    else:
        CAST(im, n, x, y + (3.5 * b if up_ else 0), tall, t * .7 + side, f, (4 if side else -4) * b)


def pair(im, t, who, s, tall=50.0):
    for i, (x, n) in enumerate(zip((LEFT, RIGHT_), who)):
        if n:
            toy(im, t, n, x, s, tall, i)


def friends(im, t, s, x=LEFT, tall=45.0):
    """The two of them side by side."""
    toy(im, t, "bear", x - 15, s, tall, 0)
    toy(im, t, "penguin", x + 15, s, tall, 1)


def row(im, t, clock, names, s, speed=18.0, tall=33.0, kick=5.0, wake=None):
    """Dancers along the roof; they make room for the word. wake: they pop up one after the other, a beat apart."""
    f = min([1.0] + [max(1 - ease((t - a + .2) / .2), ease((t - b) / .3)) for a, b in SHOW_WORD])
    if f <= .03:
        return
    b, k = hop_(clock)
    gap, n = 47.0, 11
    for i in range(n):
        up_ = (i + k) % 2
        c = names[i % len(names)]
        g = f * (pop(t - wake - i * .52) if wake else ease((t - s + .2) / .3))
        x = (gap * i + (clock - s) * speed) % (gap * n) - 80
        CAST(im, c, x, 118 + (kick * b if up_ else 0), tall, clock * .7 + i * .5, g, 8 * math.sin(clock * 5 + i) if c == "top" else (7 if i % 2 else -7) * b * up_)


def sparkle(im, t, n, col):
    lay = np.zeros((H // 2, W // 2, 3), np.float32)
    for i, (x, y, v) in enumerate(DROPS[600:600 + n]):
        p = (int(SX(-60 + (x * 500 + 5 * math.sin(t * v + i)) % 500) / 2), int(SY(116 + (y * 100 + 5 * v * t) % 100) / 2))
        cv2.circle(lay, p, max(1, round(1.6 * v)), tuple(float(c) * (.55 + .45 * math.sin(t * 2.4 * v + i)) for c in rgb(col)), -1, cv2.LINE_AA)
    im += up(lay + 1.2 * cv2.GaussianBlur(lay, (0, 0), 3))


def lamps(im, t, cols, f):
    im += up(beams(t, [(x, 216, math.pi + .45 * math.sin(t * 1.3 + j * 1.3), cols[(j + int(t / 2.06)) % len(cols)], f) for j, x in enumerate((-25, 31, 95, 150, 236, 300))], .13, 95).astype(np.float32))


def box(im, x0, y0, x1, y1, col):
    cv2.rectangle(im, (int(SX(x0)), int(SY(y1))), (int(SX(x1)), int(SY(y0))), tuple(float(c) for c in rgb(col)), -1, cv2.LINE_AA)


def railway(im, t, s, speed=52.0):
    """The train pulls its friends over the whole roof."""
    for x in range(-60, 430, 15):
        box(im, x, 117, x + 7, 121, (120, 70, 35))
    box(im, -70, 120, 440, 122.5, (255, 205, 110))
    q = t - s
    x = -20 + q * speed
    shake = lambda i: abs(1.3 * math.sin(t * 12.2 + i))                                                            # noqa: E731
    for i, c in enumerate(("bear", "penguin", "dino", "monkey", "fox")):
        u = x - 50 - 47 * i
        b, k = hop_(t)
        CAST(im, c, u, 131 + shake(i) + (2.5 * b if (i + k) % 2 else 0), 27, t * .7 + i, 1.0, 4 * math.sin(t * 6 + i))
        CAST(im, "wagon", u, 120.5 + shake(i), 25, 0, 1.0, 0, 0)
    CAST(im, "train", x, 120.5 + shake(9), 36, 0, 1.0, 0, 0)
    for j in range(7):                                               # puffs of steam stay behind
        d = (q + j * .26) % 1.82
        e_ = x + 10 - d * speed * .75
        r = 2.5 + 4.5 * d
        lay = im.copy()
        cv2.circle(lay, (int(SX(e_)), int(SY(153 + 10 * d))), int(r * S), (1., .97, .9), -1, cv2.LINE_AA)
        f = .75 * (1 - d / 1.82)
        im += (lay - im) * f


COLS = [RED, GOLD, BLUE, (60, 190, 90), (255, 130, 40), VIOLET]


def block(im, x, y, size, col, kind, turn=0.0):
    """A wooden block with a heart, star or dot, centred at x, y."""
    c = lambda u, v: (x + size * (u * math.cos(turn) - v * math.sin(turn)), y + size * (u * math.sin(turn) + v * math.cos(turn)))      # noqa: E731
    poly = lambda pts, k: cv2.fillPoly(im, [np.array([(int(SX(a)), int(SY(b))) for a, b in (c(*p) for p in pts)], np.int32)], tuple(float(q) for q in k), cv2.LINE_AA)      # noqa: E731
    sq = lambda r: [(-r, -r), (r, -r), (r, r), (-r, r)]                                                            # noqa: E731
    poly(sq(.5), rgb(col) * .55)
    poly(sq(.43), rgb(col))
    a = np.linspace(0, math.tau, 41)
    if kind == 0:
        pts = [(.017 * 16 * math.sin(v) ** 3, .017 * (13 * math.cos(v) - 5 * math.cos(2 * v) - 2 * math.cos(3 * v) - math.cos(4 * v))) for v in a]
    elif kind == 1:
        pts = [((.31 if i % 2 == 0 else .14) * math.sin(i * math.pi / 5), (.31 if i % 2 == 0 else .14) * math.cos(i * math.pi / 5)) for i in range(10)]
    else:
        pts = [(.25 * math.cos(v), .25 * math.sin(v)) for v in a]
    poly(pts, rgb(CREAM))


def towers(im, t, s):
    """Two blocks land on every beat until twelve towers stand; then they hop, tumble off the roof and it starts again."""
    k0 = int(np.searchsorted(BEATS, s + .02)) - 1
    now = int(np.searchsorted(BEATS, t + 1e-6, "right")) - 1
    n, size = (now - k0) % 22, 12.4
    first = now - n
    at_ = lambda k: float(BEATS[min(k, len(BEATS) - 1)])                                                           # noqa: E731
    b, _ = hop_(t)
    fall_ = max(0.0, t - at_(first + 21))
    for i in range(36):
        born = at_(first + i // 2)
        if t < born or first + i // 2 > now:
            continue
        col, lvl = (i * 5) % 12, i // 12
        d = t - born
        y = 123 + size * lvl + 70 * max(0, 1 - d / .24) ** 1.5 + (2.2 * b * (lvl + 1) * .6 if n in (18, 19, 20) else 0)
        x = -32 + 34 * col
        block(im, x + fall_ * 40 * math.sin(i * 2.4), y - 260 * fall_ ** 2, size, COLS[(col + 2 * lvl) % 6], i % 3, fall_ * 7 * math.sin(i * 1.7))


def scene(t, n):
    s, name = PLAN[n]
    still = next((a for a, b in FREEZE if a <= t < b), None)
    c = still if still else t                                        # the toys' own clock stands still when the light is out
    beat = 0 if still else env(t, BEATS, .32)
    k = max(0, int(np.searchsorted(BARS, c + 1e-6, "right")) - 1)
    two = max(s, float(BARS[k - k % 2]))                             # somebody new every other bar
    im = GROUND(name, t) * (.93 + .1 * beat)
    if n == 0:                                                       # one at either end of a big dark room
        im += up(shine(MIDDLE, 196, 40, (120, 170, 255), .22 + .05 * math.sin(t)).astype(np.float32))
        sparkle(im, t, 45, (170, 205, 255))
        for x, q, c_ in ((LEFT, 2.5, "bear"), (RIGHT_, 6.58, "penguin")):
            im += up(shine(x, 180, 30, GOLD, .38 * ease((t - q) / .8)).astype(np.float32))
            toy(im, t, c_, x, q, 50, c_ != "bear")
        if t > 10.75:
            row(im, t, t, ("blocks", "ball", "drum", "top"), 10.75, 9, 29, 3, 12.85 + .5)
    elif n == 1:                                                     # the others wake up, one on every beat
        row(im, t, t, ("duck", "elephant", "jack", "dino", "monkey", "horse", "fox"), s, 14, 33, 5, s)
        pair(im, t, (("bear", "penguin"), ("jack", "horse"), ("elephant", "dino"))[int((t - s) / 4.16) % 3], s + 4.16 * int((t - s) / 4.16))
    elif n == 2:
        im += up(shine(MIDDLE, 176, 60, (255, 190, 90), .2).astype(np.float32))
        railway(im, t, s)
        pair(im, t, (("elephant", "duck"), ("horse", "jack"), ("duck", "elephant"))[(k // 2) % 3], two)
    elif n == 3:
        towers(im, t, s) if not any(a - .15 <= t < b for a, b in SHOW_WORD) else None
        pair(im, t, (("bear", "penguin"), ("fox", "monkey"), ("jack", "ball"), ("dino", "duck"), ("top", "horse"))[(k // 2) % 5], two)
    elif n == 4:
        row(im, t, t, ("horse", "drum", "fox", "ball", "monkey", "jack", "duck"), s, 24, 33, 6)
        pair(im, t, (("penguin", "bear"), ("drum", "elephant"), ("bear", "penguin"))[(k // 2) % 3], two)
    elif n == 5:                                                     # the fort: together at last
        im *= .96 + .05 * math.sin(t * 1.9)
        im += up(shine(LEFT, 178, 42, (255, 170, 70), .42 + .05 * math.sin(t * 3)).astype(np.float32))
        sparkle(im, t, 60, GOLD)
        slow = t * .55
        q = ease((t - s) / 3.2)
        CAST(im, "bear", LEFT - 15, 157 + math.sin(slow * 3), 45, slow, 1.0, 3 * math.sin(slow * 3))
        x = RIGHT_ + (LEFT + 15 - RIGHT_) * q                        # the penguin walks over
        CAST(im, "penguin", x, 157 + (abs(3 * math.sin(t * 6.1)) if q < 1 else math.sin(slow * 3 + 1)), 45, slow + 1, 1.0, 6 * math.sin(t * 6.1) * (q < 1) - 3 * math.sin(slow * 3) * (q >= 1))
        if t > 77.1:
            toy(im, slow, "elephant", RIGHT_, 0, 48) if t > 77.5 else CAST(im, "elephant", RIGHT_, 157, 48, slow, pop(t - 77.1))
        for i, c_ in enumerate(("duck", "fox", "dino", "monkey", "horse", "jack", "fox", "duck")):
            CAST(im, c_, -40 + 52 * i, 119 + 1.2 * math.sin(slow * 3 + i), 31, slow + i * .7, pop(t - 79.2 - i * .52), 4 * math.sin(slow * 3 + i * .9))
    elif n == 6:
        if not still:
            lamps(im, t, [GOLD, TEAL, RED, VIOLET], .45)
            rockets(im, t, SHOTS)
            confetti(im, t, 120, [GOLD, TEAL, RED, CREAM, VIOLET])
        row(im, t, c, ("elephant", "fox", "duck", "jack", "monkey", "dino", "horse", "drum"), s, 27, 34, 7)
        if (k // 2) % 2 and t < 103:
            pair(im, c, (("jack", "dino"), ("monkey", "fox"), ("horse", "elephant"))[(k // 4) % 3], two)
        else:
            friends(im, c, two if t < 103 else 103.05)
            toy(im, c, ("jack", "horse", "monkey", "elephant", "fox")[(k // 2) % 5], RIGHT_, two, 50, 1)
    else:                                                            # bedtime: everybody nods off, the two friends side by side
        q = ease((t - s) / 1.2)
        im *= 1 - .25 * q
        sparkle(im, t, 45, (170, 205, 255))
        im += up(shine(LEFT, 180, 34, GOLD, .38).astype(np.float32))
        z = .8 * math.sin(t * 1.5)
        for i, c_ in enumerate(("duck", "elephant", "jack", "dino", "horse", "fox", "monkey", "drum")):
            CAST(im, c_, -40 + 52 * i, 119, 31, 0, 1.0, (7 if i % 2 else -7) * ease((t - s - .4 * i) / 1.5) + .8 * math.sin(t * 1.5 + i), 0)
        CAST(im, "bear", LEFT - 14, 157, 45, 0, 1.0, -5 * q + z, 0)
        CAST(im, "penguin", LEFT + 14, 157, 45, 0, 1.0, 5 * q + z, 0)
        CAST(im, "ball", RIGHT_, 157, 44, 0, 1.0, 0, 0)
    if still:
        im *= np.array([.28, .34, .55], np.float32)
    for a, b in SHOW_WORD:
        roof_line(im, t, [("FRIENDS", a)], b, (GOLD,) if name != "shelf" else (CREAM,), (20, 10, 60))
    return np.clip(im, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, d = scene(t, n), t - STARTS[n]
    fade = .9 if n in (5, 7) else .4
    if n and d < fade:
        im = scene(t, n - 1) * (1 - ease(d / fade)) + im * ease(d / fade)
    calm = n in (0, 5, 7) or any(a <= t < b for a, b in FREEZE)
    shutters(im, t, .35 if calm else .7, [BLUE, GOLD] if calm else [BLUE, GOLD, RED, TEAL])
    return im * ease((t + .1) / 1.2) * (1 - ease((t - 120.8) / 2.6))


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
