"""The Cure 'Pictures of You' (2026) - projection backdrop (user 2026-12-23): a year in pictures, then New Year.

A photo for every month develops on the siding while the roof runs a film strip of the year; rain and snow come with their
words; colour waves in the instrumentals; the last minutes count 10..1 on the roof, then HAPPY NEW YEAR and fireworks.
"""
from projection_kit import *  # noqa: F403
import poy_common as P

setup("The Cure - Pictures Of You (2026)", 245.5, "The-Cure-Pictures-Of-You")
BEATS, BARS = SONG["beats"], SONG["bars"]
MONTHS = list(P.MONTH_AT.items())
PIC = dict(zip(P.MONTH_AT, ("snowman", "heart", "shamrock", "umbrella", "flower", "sun", "icecream", "sailboat", "apple", "pumpkin", "leaf", "xtree")))
ARTS = {k: art(v, P.PAL) for k, v in P.ART.items() if k in PIC.values() or k in ("bottle", "glass", "camera")}
D.LUTS["poy"] = D.lut([P.INDI, P.AMY, P.ROSE, P.CHAMP, P.SKY])
D.LUTS["poy2"] = D.lut([(20, 0, 70), P.SKY, P.FROST, P.INDI, P.RUBY])
BACK = {"JAN": (60, 110, 200), "FEB": (120, 20, 80), "MAR": (16, 80, 60), "APR": (50, 70, 130), "MAY": (90, 170, 230), "JUN": (60, 150, 240),
        "JUL": (230, 130, 170), "AUG": (40, 130, 200), "SEP": (120, 180, 110), "OCT": (60, 30, 110), "NOV": (150, 90, 60), "DEC": (30, 40, 110)}
R = np.random.default_rng(3)
BOKEH = [(R.uniform(-60, 420), R.uniform(116, 214), R.uniform(5, 13), R.uniform(0, 6.28), k % 5) for k in range(34)]
MID12 = P.MIDNIGHT
SHOTS = []
for k, b in enumerate(BEATS[(BEATS >= MID12 - 0.1) & (BEATS < 241)]):
    for q in range(2 if k % 4 == 0 else 1):
        gx = [30, 236, 131, 300, 90, 200][(k + q * 3) % 6]
        SHOTS.append((float(b), gx + R.uniform(-9, 9), R.uniform(180, 200) if (k + q) % 3 else R.uniform(132, 142),
                      (P.CHAMP, P.ROSE, P.SKY, P.FROST, (255, 80, 120))[(k + q) % 5], R.uniform(30, 42), k * 7 + q))


def bokeh(t, f, cols):
    """Out-of-focus party lights that breathe and float."""
    im = np.zeros((H, W, 3), np.float32)
    for x, y, r, p, c in BOKEH:
        k = f * (0.25 + 0.2 * math.sin(t * 0.9 + p))
        c = rgb(cols[c % len(cols)]) * k
        x = -60 + (x + 60 + t * 3) % 480
        q = (int(SX(x)), int(SY(y + 4 * math.sin(t * 0.5 + p))))
        cv2.circle(im, q, int(r * S), tuple(float(v) for v in c), -1, cv2.LINE_AA)
        cv2.circle(im, q, int(r * S), tuple(float(v) for v in c * 1.6), 4, cv2.LINE_AA)
    return im


def photo(im, x, y, h, m, age, turn):
    """A polaroid h inches high that develops from white."""
    w = h * 0.86
    n = 260
    a = np.ones((int(n / 0.86), n, 4), np.float32)
    a[..., :3] = (0.96, 0.95, 0.90)
    e = n // 14
    a[e:e + n - 2 * e, e:n - e, :3] = rgb(BACK[m])
    pic = ARTS[PIC[m]]
    c = int((n - 2 * e) * 0.9 // max(pic.shape[:2]))
    big = cv2.resize(pic, None, fx=c, fy=c, interpolation=cv2.INTER_NEAREST)
    y0, x0 = e + (n - 2 * e - big.shape[0]) // 2, (n - big.shape[1]) // 2
    q = a[y0:y0 + big.shape[0], x0:x0 + big.shape[1], :3]
    q[:] = q * (1 - big[..., 3:]) + big[..., :3] * big[..., 3:]
    dev = ease((age - 0.25) / 1.6)
    inner = a[e:e + n - 2 * e, e:n - e, :3]
    inner[:] = inner * dev + np.array((0.86, 0.88, 0.92), np.float32) * (1 - dev)
    cv2.putText(a, m, (n // 2 - 42, a.shape[0] - 12), cv2.FONT_HERSHEY_DUPLEX, 1.3, (0.25, 0.1, 0.45, 1.0), 3, cv2.LINE_AA)
    drop = 60 * (1 - ease(age / 0.5))
    paste(im, a, x, y + drop, w / n, 1.0, turn)


def film(im, t, f):
    """The year as a film strip along the roof: a frame moves in on every beat."""
    k, d = int(np.searchsorted(BEATS, t)) - 1, since(t, BEATS)[0]
    pos = (k + ease(d / 0.35)) * 13.0
    lo, hi = SY(151), SY(118)
    band = im[int(lo):int(hi)]
    band[:] = band * (1 - f) + np.array((0.05, 0.02, 0.10), np.float32) * f
    for j in range(-1, 14):
        x = -60 + j * 40 - pos % 40
        no = int(pos // 40) + j
        m = MONTHS[no % 12][0]
        cv2.rectangle(im, (int(SX(x + 2)), int(SY(146.5))), (int(SX(x + 38)), int(SY(122.5))), tuple(float(v * f) for v in rgb(BACK[m]) * 0.95), -1)
        a = ARTS[PIC[m]]
        paste(im, a, x + 20, 134.5, 22.0 / max(a.shape[0], a.shape[1] * 0.8), f)
        for q in range(4):
            for y in (150, 119.8):
                cv2.rectangle(im, (int(SX(x + 3 + q * 10)), int(SY(y + 0.9))), (int(SX(x + 8 + q * 10)), int(SY(y - 0.9))), (0.75 * f, 0.75 * f, 0.8 * f), -1)


def clock(im, x, y, r, t, f):
    """Minute hand runs to twelve at midnight."""
    c = (int(SX(x)), int(SY(y)))
    cv2.circle(im, c, int(r * S), tuple(float(v * f) for v in rgb((30, 16, 90))), -1, cv2.LINE_AA)
    cv2.circle(im, c, int(r * S), tuple(float(v * f) for v in rgb(P.CHAMP)), 9, cv2.LINE_AA)
    for h in range(12):
        a = h * math.tau / 12
        p, q = [(int(c[0] + math.sin(a) * r * k * S), int(c[1] - math.cos(a) * r * k * S)) for k in (0.78, 0.9)]
        cv2.line(im, p, q, (f, f, f), 6, cv2.LINE_AA)
    left = max(0.0, MID12 - t)
    for a, k, w, col in ((-left / 12.5 * 0.5, 0.5, 11, P.CHAMP), (-left / 12.5 * math.tau, 0.74, 8, (255, 255, 255))):
        cv2.line(im, c, (int(c[0] + math.sin(a) * r * k * S), int(c[1] - math.cos(a) * r * k * S)), tuple(float(v * f) for v in rgb(col)), w, cv2.LINE_AA)


def frame(t):
    part = P.part_of(t)
    a, b = P.P[part]
    c1, c2 = P.COLS[part]
    beat = env(t, BEATS, 0.3)
    photos = part.startswith("verse") and part != "verse6"
    if part in ("inst1", "inst2", "bridge", "inst3", "verse6"):
        im = {"inst1": lambda: D.bands_look(t, "poy2", 0.10), "inst2": lambda: D.bands_look(t, "poy", 0.16), "bridge": lambda: D.tunnel_look(t, "poy", 0.14),
              "inst3": lambda: D.bands_look(t, "poy2", 0.12), "verse6": lambda: D.rays_look(t, "poy", 0.10)}[part]() * (0.72 + 0.2 * beat)
        im = np.clip(im + D.echo(t, BARS, 48, 5, 1.8, cols=[P.WHITE, P.CHAMP]) * 0.7, 0, 1)
    else:
        w = drift(CLOUD, t * 14, t * 3)
        night = part in ("count", "newyear")
        im = up(blend([(6, 3, 34), (22, 8, 84), (58, 10, 120)] if night else [(8, 3, 34), tuple(v // 3 for v in c2), tuple(v // 2 for v in c1)], w * 0.9))
        im = np.clip(im + bokeh(t, 1.0 if part != "newyear" else 0.35, [c1, c2, P.CHAMP, P.ROSE, P.SKY]), 0, 1)
    if part == "intro":
        paste(im, ARTS["camera"], 31.5, 184, 3.0, ease((t - 6) / 1.5))
        paste(im, ARTS["camera"], 236.5, 184, 3.0, ease((t - 6) / 1.5))
    if photos or part == "inst1":
        now = [(m, s) for m, s in MONTHS if s <= t]
        if now:
            m, s = now[-1]
            nxt = next((q for _, q in MONTHS if q > t), 157.0)
            up_ = 60 * ease((t - nxt + 0.5) / 0.5)                   # pulled up when the next one comes
            swing = 3.5 * math.sin((t - s) * 1.7)
            photo(im, 31.5, 184 + up_, 52, m, t - s, 4 + swing)
            photo(im, 236.5, 184 + up_, 52, m, t - s - 0.25, -4 - swing)
            im = flash(im, t - s, 0.45, 0.5)
    strip = max(on(t, 22.8, 101.6, 1.5, 0.5), on(t, 112.3, 157.1, 0.5, 0.5), on(t, 179.2, 190.6, 0.5, 0.5))
    if strip > 0:                                                    # the big waves run over the roof instead
        film(im, t, strip)
    if 59.5 < t < 68:
        streaks(im, t, 260 * on(t, 59.5, 68, 1, 1.5), 130, 0.15, 9, (170, 200, 255), 4)
    if 87.5 < t < 101.4:
        snow(im, t, 240 * on(t, 87.5, 101.4, 1, 2), 1.3)
    if part == "count":
        clock(im, 31.5, 184, 25, t, ease((t - a) / 0.8))
        clock(im, 236.5, 184, 25, t, ease((t - a) / 0.8))
        d, k = since(t, P.COUNT)
        if k >= 0:
            im = np.clip(im + D.echo(t, P.COUNT, 90, 6, 0.9, cols=[P.CHAMP, P.ROSE, P.SKY]) * 0.8, 0, 1)
            s = str(10 - k)
            v = min(1.0, d / 0.06)
            for x in (40, 160, 280):
                word(im, s, x - 15 * len(s) - 3, x + 15 * len(s) + 3, 119.5, 151.0, v, P.WHITE if k % 2 else P.CHAMP)
    if part == "newyear":
        fireworks(im, t, SHOTS)
        confetti(im, t - MID12, 260, [P.CHAMP, P.WHITE, P.ROSE, P.SKY], on(t, MID12, 243, 0.2, 3))
        for g, txt in ((GAPS[0], P.YEAR[:2]), (GAPS[1], P.YEAR[2:])):
            word(im, txt, g[0] + 7, g[1] - 7, 166, 204, max(on(t, MID12 + 0.2, 230.2, 0.15, 0.6), on(t, 236.6, 242, 0.3, 1.5)), P.CHAMP)
        if t >= MID12 + 0.1:
            roof_line(im, t, [("HAPPY", MID12 + 0.1), ("NEW", MID12 + 0.6), ("YEAR", MID12 + 1.1)], 242, (P.WHITE, P.CHAMP, P.ROSE))
        im = flash(im, t - MID12, 0.8, 0.8)
    if not photos:
        shutters(im, t, 0.7, [c1, c2, P.CHAMP])
    else:
        shutters(im, t, 0.35, [c1, c2])
    return im * ease(t / 2.5) * (1 - ease((t - 241.5) / 3.6))


use(frame)
if __name__ == "__main__":
    run([10, 25, 36, 50, 62, 71, 80, 91, 97, 105, 116, 136, 160, 183, 195, 213.5, 216.6, 222.6, 224.7, 227, 233, 240])
