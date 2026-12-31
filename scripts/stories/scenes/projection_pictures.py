"""The Cure 'Pictures of You' (2026): the PAINTED projector video, beside the first one (poy_projection.py).

    python projection_pictures.py stills OUT.png [t1,t2,..]  |  part OUT.mp4 FROM TO  |  make

Same idea and times as the first one (poy_common.py): a camera, a photo for every month, colour in the instrumentals, 10..1, the new year.
New: every month is a painted landscape over wall and roof (poy_projection_art.py) and its photo a painting; the photo hangs on one bare piece
of siding, the landscape is seen on the other, and they change sides each month.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from projection_paint import *  # noqa: F403
import poy_common as P
import poy_projection_art as A

NAME = "The Cure - Pictures Of You (2026)"
setup(NAME, 245.5, "Projection-Playlist/pictures")
D.audio = lambda: None
BEATS, BARS = SONG["beats"], SONG["bars"]
MONTHS = list(P.MONTH_AT.items())
KEYS = [m for m, _ in MONTHS]
LEFT, RIGHT_ = 31.5, 236.5
# horizon, top, ripple, roof gain[, x in the painting, inches, zoom]
GROUND = Ground(A.ART, {
    "intro": (.635, .20, 1, 1.5), "JAN": (.635, .20, 0, .9), "FEB": (.625, .20, .5, 1.0), "MAR": (.625, .05, 0, 1.0), "APR": (.660, .06, .8, 1.15, .26, LEFT, .8),
    "MAY": (.575, .20, 0, 1.0), "JUN": (.562, .20, .7, 1.0), "JUL": (.665, .14, 1, 1.4, .82, RIGHT_, .60), "AUG": (.580, .16, .8, 1.15),
    "SEP": (.590, .06, 0, 1.0), "OCT": (.625, .06, 0, 1.15, .50, LEFT, .56), "NOV": (.595, .10, 1, 1.1), "DEC": (.70, .15, 0, 1.1),
    "sea": (.655, .15, 1, 1.7), "count": (.640, .10, 0, 1.0), "newyear": (.655, .25, 1, 1.9)})
PETALS = {"FEB": [(255, 150, 190), (255, 90, 140)], "APR": [(255, 190, 215), (255, 225, 235)], "MAY": [(255, 120, 190), (255, 240, 250), (255, 215, 90)],
          "SEP": [(255, 170, 40), (220, 70, 30)], "OCT": [(255, 130, 30), (200, 80, 20)], "NOV": [(255, 120, 20), (225, 45, 20), (255, 190, 50)]}
R = np.random.default_rng(3)
SHOTS = []
for k, b in enumerate(BEATS[(BEATS >= P.MIDNIGHT - 0.1) & (BEATS < 241)]):
    for q in range(2 if k % 4 == 0 else 1):
        roof = (k + q) % 3 == 0
        gx = [RIGHT_, LEFT, 300, RIGHT_, LEFT, 90][(k + q * 3) % 6] if not roof else [40, 290, 160][k % 3]
        SHOTS.append((float(b), gx + R.uniform(-9, 9), R.uniform(132, 142) if roof else R.uniform(182, 197),
                      (P.CHAMP, P.ROSE, P.SKY, P.FROST, (255, 80, 120))[(k + q) % 5], R.uniform(24, 31), k * 7 + q))
FALLING = [(R.uniform(-50, 390), R.uniform(0, 1), R.uniform(0.8, 1.25), R.uniform(0, 6.28), k % 12) for k in range(15)]


def load(name, px):
    return Image.open(A.ART / f"{name}.png").convert("RGB").resize((px, px), Image.LANCZOS)


@lru_cache(None)
def polaroid(m, high, blank=False):
    """An instant photo, high inches tall, at the size it is shown."""
    h = round(high * S)
    w, e = round(h * 0.84), max(3, round(h * 0.05))
    im = Image.new("RGB", (w, h), (250, 247, 236))
    im.paste((206, 214, 228) if blank else load("p_" + m, w - 2 * e), (e, e, w - e, w - e) if blank else (e, e))
    f = ImageFont.truetype("C:/Windows/Fonts/segoeprb.ttf", max(8, round((h - w) * 0.86)))
    ImageDraw.Draw(im).text((w / 2, (w + h) / 2 - 2), m, font=f, fill=(70, 30, 130), anchor="mm")
    a = np.ones((h, w, 4), np.float32)
    a[..., :3] = np.asarray(im, np.float32) / 255
    return a


def photo(im, x, y, high, m, dev=1.0, turn=0.0, flip=1.0):
    a = polaroid(m, high)
    if dev < 1:
        a = polaroid(m, high, True) * (1 - dev) + a * dev
    if abs(flip) < 0.98:                                             # turning in the air
        a = cv2.resize(a, (max(2, int(a.shape[1] * abs(flip))), a.shape[0]), interpolation=cv2.INTER_AREA)
    sh = np.zeros_like(a)
    sh[..., 3] = 0.45
    paste(im, sh, x + 1.6, y - 1.6, 1 / S, 1.0, turn)                # its shadow on the painting
    paste(im, a, x, y, 1 / S, 1.0, turn)


@lru_cache(None)
def camera():
    a = np.asarray(load("camera", round(46 * S)), np.float32) / 255
    green = a[..., 1] - np.maximum(a[..., 0], a[..., 2])
    al = np.clip(1 - (green - 0.08) / 0.2, 0, 1)
    al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (0, 0), 0.8)
    c = a.copy()
    c[..., 1] = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2]))
    return np.dstack([np.clip(c * 1.2 + 0.03, 0, 1), al])


def film(im, t, f, speed=15.0):
    """The year as a strip of paintings along the roof: it moves on with every beat."""
    k, d = int(np.searchsorted(BEATS, t)) - 1, since(t, BEATS)[0]
    pos, step = (k + ease(d / 0.35)) * speed, 31.0
    lo, hi = int(SY(152)), int(SY(118))
    keep = im[lo:hi].copy()
    im[lo:hi] = (0.10, 0.05, 0.22)
    for j in range(-1, 18):
        x, no = -62 + j * step - pos % step, int(pos // step) + j
        paste(im, frame_(KEYS[no % 12]), x + step / 2, 135, 1 / S)
        for q in range(4):
            for y in (150.2, 119.8):
                cv2.rectangle(im, (int(SX(x + 1.5 + q * step / 4)), int(SY(y + 1.1))), (int(SX(x + 5.5 + q * step / 4)), int(SY(y - 1.1))), (0.95, 0.9, 0.8), -1)
    im[lo:hi] = keep * (1 - f) + im[lo:hi] * f


@lru_cache(None)
def frame_(m):
    a = np.ones((round(27 * S), round(27 * S), 4), np.float32)
    a[..., :3] = np.asarray(load("p_" + m, a.shape[0]), np.float32) / 255
    return a


def clock(im, x, y, r, t, f):
    """The minute hand runs to twelve at midnight."""
    c, k_ = (int(SX(x)), int(SY(y))), r * S * f
    cv2.circle(im, c, int(k_), tuple(map(float, rgb(P.CHAMP))), -1, cv2.LINE_AA)
    cv2.circle(im, c, int(k_ * .88), (0.10, 0.04, 0.34), -1, cv2.LINE_AA)
    for h in range(12):
        a = h * math.tau / 12
        cv2.circle(im, (int(c[0] + math.sin(a) * k_ * .73), int(c[1] - math.cos(a) * k_ * .73)), int(k_ * (.09 if h % 3 == 0 else .05)), (1., 1., 1.), -1, cv2.LINE_AA)
    left = max(0.0, P.MIDNIGHT - t)
    for a, n, w in ((-left / 12.5 * 0.5, .42, 14), (-left / 12.5 * math.tau, .64, 9)):
        cv2.line(im, c, (int(c[0] + math.sin(a) * k_ * n), int(c[1] - math.cos(a) * k_ * n)), (1., 1., 1.), w, cv2.LINE_AA)


def month(t):
    i = max(0, sum(s <= t for _, s in MONTHS) - 1)
    return i, MONTHS[i][0], MONTHS[i][1]


def flick(t, a, every=2):
    """The year leafed through: every so many beats the next month's landscape, each melting into the next."""
    b = BEATS[BEATS >= a - .1][::every]
    k = max(0, int(np.searchsorted(b, t, "right")) - 1)
    f = ease((t - b[k]) / 0.3) if k else 1.0
    im = GROUND(KEYS[k % 12], t, 24 * (t - b[k]))
    return im if f >= 1 else GROUND(KEYS[(k - 1) % 12], t, 24 * (t - b[k - 1])) * (1 - f) + im * f


def scene(t, part):
    a, b = P.P[part]
    beat = env(t, BEATS, 0.3)
    if part == "intro":
        im = GROUND("intro", t)
        im += up(sum(shine(x, 136 + 60 * ((i * .37) % 1), 6 + 3 * (i % 3), c, 0.45 + 0.35 * math.sin(t * .9 + i))
                     for i, (x, c) in enumerate(zip(range(-40, 400, 34), [P.ROSE, P.SKY, P.CHAMP] * 5))).astype(np.float32))
        f = ease((t - 4) / 1.5)
        for x in (LEFT, RIGHT_):
            paste(im, camera(), x, 184 + 1.6 * math.sin(t * 1.4 + x), 1 / S, f)
        for h in BARS[(BARS > 8) & (BARS < b - 1)][::2]:                # its flash, in turn left and right
            d = t - h
            if 0 <= d < 0.7:
                for x in (LEFT, RIGHT_):
                    im += up(shine(x + 15, 197, 12 + 60 * d, (255, 250, 230), 0.9 * (1 - d / 0.7)).astype(np.float32))
        return im
    if part.startswith("verse") and part != "verse6" or part == "inst1":
        i, m, s = month(t)
        im, d = GROUND(m, t), t - s
        if i and d < 0.6:
            im = GROUND(KEYS[i - 1], t) * (1 - ease(d / .6)) + im * ease(d / .6)
        im = im * (0.94 + 0.10 * beat)
        if m in ("JAN", "DEC"):
            snow(im, t, 200, 1.3)
        elif m in PETALS:
            fall(im, t, 46, PETALS[m])
        if 56.5 < t < 68:
            streaks(im, t, 240 * on(t, 56.5, 66, 1, 2.5), 130, 0.15, 9, (190, 215, 255), 4)
        if 87.5 < t < 101.4:
            snow(im, t, 240 * on(t, 87.5, 101.4, 1, 2), 1.3)
        nxt = MONTHS[i + 1][1] if i < 11 else 157.0
        x, sw = (LEFT, RIGHT_)[i % 2], 3.5 * math.sin(d * 1.7)
        photo(im, x, 183.5 + 60 * (1 - ease(d / .5)) + 60 * ease((t - nxt + .5) / .5), 51, m, ease((d - .3) / 1.6), (4 + sw) * (-1 if i % 2 else 1))
        return flash(im, d, 0.45, 0.45)
    if part in ("inst2", "inst3"):
        im = flick(t, a)
        film(im, t, on(t, a, b, .4, .4))
        return np.clip(im * (0.85 + 0.15 * beat) + D.echo(t, BARS, 48, 5, 1.6, cols=[P.WHITE, P.CHAMP]) * 0.5, 0, 1)
    if part == "bridge":                                             # the photos come tumbling down over the sea
        im = GROUND("sea", t, 10 * (t - a))
        im = np.clip(im * (0.9 + 0.2 * beat) + D.echo(t, BARS, 48, 5, 1.6, cols=[P.ROSE, P.CHAMP]) * 0.5, 0, 1)
        for x, y, v, p, m in FALLING:
            u = (t - a) * 17 * v + 75 - 150 * y
            if u > 0:
                photo(im, x + 9 * math.sin(t * .9 * v + p), 232 - u % 150, 36, KEYS[m], 1.0, 22 * math.sin(t * v + p), 0.35 + 0.65 * abs(math.cos(t * 1.1 * v + p)))
        return im
    if part == "verse6":                                             # the whole year at once: a row that hops, a new pair every bar
        im = GROUND("FEB", t, 8 * (t - a)) * (0.8 + 0.15 * beat)
        fall(im, t, 40, [P.CHAMP, P.ROSE, (255, 255, 255)], (1.8, 1.0))
        d, k = since(t, BEATS)
        hop = math.sin(math.pi * min(1, d / .45))
        for j in range(7):
            photo(im, -8 + 57 * j, 135.5 + (3.5 * hop if (j + k) % 2 else 0), 33, KEYS[(j + 6 * (max(0, since(t, BARS)[1]) // 2)) % 12], 1.0, 4 * (-1) ** (j + k))
        d, k = since(t, BARS)
        for x, o in ((LEFT, 0), (RIGHT_, 6)):
            photo(im, x, 184, 49, KEYS[(k + o) % 12], 1.0, 4 * math.sin(d * 2) * (1 if o else -1), max(.05, abs(math.cos(math.pi * .5 * (1 - ease(d / .4))))))
        return im
    if part == "count":
        im = GROUND("count", t)
        snow(im, t, 170, 1.2)
        for x in (LEFT, RIGHT_):
            clock(im, x, 184, 26, t, ease((t - a) / .8))
        d, k = since(t, P.COUNT)
        if k >= 0:
            im = np.clip(im + D.echo(t, P.COUNT, 90, 6, .9, cols=[P.CHAMP, P.ROSE, P.SKY]) * .7, 0, 1)
            s = str(10 - k)
            for x in (40, 160, 280):
                word(im, s, x - 15 * len(s) - 3, x + 15 * len(s) + 3, 119.5, 151.0, min(1.0, d / .06), P.WHITE if k % 2 else P.CHAMP)
        return im
    im = GROUND("newyear", t) * 0.95
    rockets(im, t, SHOTS)
    confetti(im, t - P.MIDNIGHT, 230, [P.CHAMP, P.WHITE, P.ROSE, P.SKY], on(t, P.MIDNIGHT, 243, .2, 3))
    for (g0, g1), txt in ((GAPS[0], P.YEAR[:2]), (GAPS[1], P.YEAR[2:])):
        word(im, txt, g0 + 7, g1 - 7, 166, 204, max(on(t, P.MIDNIGHT + .2, 230.2, .15, .6), on(t, 236.6, 242, .3, 1.5)), P.CHAMP)
    roof_line(im, t, [("HAPPY", P.MIDNIGHT + .1), ("NEW", P.MIDNIGHT + .6), ("YEAR", P.MIDNIGHT + 1.1)], 242, (P.WHITE, P.CHAMP, P.ROSE))
    return flash(im, t - P.MIDNIGHT, .8, .7)


ORDER = [n for n, _ in P.PARTS]


def frame(t):
    part = P.part_of(t)
    im, d, n = scene(t, part), t - P.P[part][0], ORDER.index(part)
    was = ORDER[n - 1]
    if n and d < .5 and part != "newyear" and not (part == "verse1" or all(q.startswith("verse") and q != "verse6" or q == "inst1" for q in (part, was))):
        im = scene(t, was) * (1 - ease(d / .5)) + im * ease(d / .5)
    c1, c2 = P.COLS[part]
    shutters(im, t, 0.65, [c1, c2, P.CHAMP])
    return np.clip(im, 0, 1) * ease(t / 2.5) * (1 - ease((t - 241.5) / 3.6))


use(frame)
if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--master"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [10, *[s + 3 for _, s in MONTHS], 105, 165, 183, 200, 218, 226, 238])
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":                                              # beside the first version until the user has chosen
        make(__file__, local_paths.WORK / "Projection-Playlist/masters painted" / f"{NAME}.mp4", local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
