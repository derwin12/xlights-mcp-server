"""'Evening Lights' - ten quiet minutes for before the show (user 2026-12-23): no song, so nothing hits a beat.

Ten one-minute scenes fade into each other and the last one fades back into the first, so the file loops without a seam.
Pictures only: no messages on the roof (user 2026-12-23).
"""
from projection_kit import *  # noqa: F403
import local_paths
from frosty_projection import GREEN, GOLD, ICE, RED, STREET, c3, frosty, pt

EACH, FADE = 60.0, 3.0
D.WORK, D.SECS = local_paths.WORK / "Evening-Lights-Projection", 600.0
D.audio = lambda: None                                               # no sound to follow
BLUE, PINK, PURPLE, WHITE = (40, 90, 240), (255, 70, 170), (140, 50, 220), (255, 255, 255)
FIVE = [RED, GOLD, GREEN, BLUE, PINK]
NAVY, NIGHT = (8, 10, 60), (30, 40, 130)
R = np.random.default_rng(21)
STAR = [(R.uniform(-50, 335), R.uniform(166, 211), R.uniform(0.5, 1.2), R.uniform(0, 6)) for _ in range(70)]
FLAKE = [(-45 + (k * 7 % 24) * 19 + R.uniform(-4, 4), (k + 0.5) / 24, R.uniform(8, 15), R.uniform(-14, 14), R.uniform(0.8, 1.2)) for k in range(24)]


def snowy_roof(h, tint, k=0.75):
    h[HS:] = (np.array((0.55, 0.70, 0.98), np.float32) * k + rgb(tint) * 0.2) * (0.86 + 0.14 * CURL[HS:, :, None])


def stars(im, t):
    for x, y, r, p in STAR:
        cv2.circle(im, pt(x, y), max(2, int(r * S * 0.55)), c3((225, 235, 255), 0.78 + 0.22 * math.sin(t * 0.8 + p)), -1, cv2.LINE_AA)


def bulb(im, x, y, h, col, k, turn=0.0):
    """A big C9 bulb, its cap at x, y; k = how brightly it is lit."""
    a = math.radians(turn)
    q = lambda u, v: pt(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))             # noqa: E731
    w = h * 0.30
    side = [(w * math.sin(math.pi * min(1, 0.22 + 0.78 * f)) ** 0.75, -h * (0.16 + 0.84 * f)) for f in np.linspace(0, 1, 16)]
    p = np.array([q(u, v) for u, v in side] + [q(-u, v) for u, v in side[::-1]], np.int32)
    cv2.fillPoly(im, [p], c3(col, 0.30 + 0.70 * k), cv2.LINE_AA)
    cv2.fillPoly(im, [np.array([q(-w * 0.5, 0), q(w * 0.5, 0), q(w * 0.6, -h * 0.2), q(-w * 0.6, -h * 0.2)], np.int32)], c3((90, 130, 110)), cv2.LINE_AA)
    cv2.ellipse(im, q(-w * 0.34, -h * 0.46), (max(2, int(w * 0.16 * S)), max(3, int(h * 0.13 * S))), 0, 0, 360, tuple(0.5 + 0.5 * k * v for v in c3(WHITE)), -1, cv2.LINE_AA)


def pine(im, x, y, h, t, lights=True):
    for q in range(3):
        w, b, e = h * (0.36 - 0.08 * q), y + h * (0.10 + 0.26 * q), y + h * (0.52 + 0.24 * q)
        cv2.fillPoly(im, [np.array([pt(x - w, b), pt(x + w, b), pt(x, e)], np.int32)], c3(GREEN, 0.62 + 0.14 * q), cv2.LINE_AA)
    cv2.rectangle(im, pt(x - h * 0.05, y + h * 0.10), pt(x + h * 0.05, y), c3((140, 84, 40)), -1)
    if lights:
        for j, (u, v) in enumerate(((-0.2, 0.16), (0.04, 0.2), (0.22, 0.15), (-0.1, 0.33), (0.12, 0.40), (-0.12, 0.47), (0.02, 0.60), (0.06, 0.76), (-0.04, 0.82))):
            cv2.circle(im, pt(x + u * h, y + v * h), max(3, int(h * 0.030 * S)), c3(FIVE[j % 5], 0.8 + 0.2 * math.sin(t * 1.5 + j * 2)), -1, cv2.LINE_AA)
    cv2.circle(im, pt(x, y + h * 1.01), max(4, int(h * 0.06 * S)), c3(GOLD), -1, cv2.LINE_AA)


def present(im, x, y, w, h, col, rib, lift):
    cv2.rectangle(im, pt(x - w / 2, y + h * 0.74), pt(x + w / 2, y), c3(col), -1)
    cv2.rectangle(im, pt(x - w * 0.09, y + h * 0.74), pt(x + w * 0.09, y), c3(rib), -1)
    b = y + h * 0.74 + lift
    if lift > 0.3:                                                   # light out of the box
        cv2.rectangle(im, pt(x - w * 0.46, b), pt(x + w * 0.46, y + h * 0.74), c3((255, 244, 180)), -1)
    cv2.rectangle(im, pt(x - w * 0.55, b + h * 0.2), pt(x + w * 0.55, b), c3(col, 0.85), -1)
    cv2.rectangle(im, pt(x - w * 0.09, b + h * 0.2), pt(x + w * 0.09, b), c3(rib), -1)
    for s in (-1, 1):
        cv2.ellipse(im, pt(x + s * w * 0.16, b + h * 0.29), (int(w * 0.16 * S), int(h * 0.09 * S)), s * 18, 0, 360, c3(rib), -1, cv2.LINE_AA)


def flake(im, x, y, r, turn, k=1.0):
    for a in range(6):
        q = math.radians(turn + a * 60)
        e = lambda d, o=0.0: pt(x + math.cos(q + o) * d, y + math.sin(q + o) * d)                                 # noqa: E731,B023
        cv2.line(im, pt(x, y), e(r), c3((235, 246, 255), k), max(3, int(r * 0.13 * S)), cv2.LINE_AA)
        for d in (0.45, 0.72):
            for o in (-1, 1):
                m = math.radians(turn + a * 60 + o * 55)
                b = (x + math.cos(q) * r * d, y + math.sin(q) * r * d)
                cv2.line(im, pt(*b), pt(b[0] + math.cos(m) * r * 0.27, b[1] + math.sin(m) * r * 0.27), c3(ICE, k), max(3, int(r * 0.10 * S)), cv2.LINE_AA)


def ornament(im, x, y, r, col, kind, turn):
    c = pt(x, y)
    a = math.radians(turn)
    cv2.circle(im, pt(x - math.sin(a) * r * 1.12, y + math.cos(a) * r * 1.12), int(r * 0.24 * S), c3((255, 220, 130)), -1, cv2.LINE_AA)
    cv2.circle(im, c, int(r * S), c3(col), -1, cv2.LINE_AA)
    if kind == 0:
        cv2.ellipse(im, c, (int(r * S), int(r * 0.30 * S)), -turn, 0, 360, c3(WHITE), max(4, int(r * 0.14 * S)), cv2.LINE_AA)
    elif kind == 1:
        flake(im, x, y, r * 0.62, turn)
    else:
        for j in range(5):
            q = a + j * math.tau / 5
            cv2.circle(im, pt(x + math.cos(q) * r * 0.55, y + math.sin(q) * r * 0.55), int(r * 0.17 * S), c3(GOLD), -1, cv2.LINE_AA)
    cv2.circle(im, pt(x - r * 0.42, y + r * 0.45), max(2, int(r * 0.13 * S)), c3(WHITE), -1, cv2.LINE_AA)


def ginger(im, x, y, h, t, col, girl=False):
    """A gingerbread cookie with white icing, standing at x, y and swaying."""
    s, br = math.sin(t), (205, 120, 50)
    hx, hy, r = x + s * h * 0.06, y + h * 0.78, h * 0.21
    lw = max(6, int(h * 0.17 * S))
    for o in (-1, 1):
        hand = pt(x + o * h * 0.36, y + h * (0.50 + 0.12 * o * s))
        foot = pt(x + o * h * 0.17, y + h * 0.09)
        cv2.line(im, pt(x, y + h * 0.48), hand, c3(br), lw, cv2.LINE_AA)
        cv2.line(im, pt(x, y + h * 0.32), foot, c3(br), int(lw * 1.1), cv2.LINE_AA)
        for p in (hand, foot):
            cv2.circle(im, p, lw // 3, c3(WHITE), max(2, lw // 9), cv2.LINE_AA)
    cv2.ellipse(im, pt(x, y + h * 0.42), (int(h * 0.15 * S), int(h * 0.19 * S)), 0, 0, 360, c3(br), -1, cv2.LINE_AA)
    cv2.circle(im, pt(hx, hy), int(r * S), c3(br), -1, cv2.LINE_AA)
    for o in (-1, 1):
        e = pt(hx + o * r * 0.36, hy + r * 0.18)
        cv2.circle(im, e, max(3, int(r * 0.17 * S)), c3(WHITE), -1, cv2.LINE_AA)
        cv2.circle(im, e, max(1, int(r * 0.09 * S)), c3((40, 60, 160)), -1, cv2.LINE_AA)
    cv2.ellipse(im, pt(hx, hy - r * 0.12), (int(r * 0.46 * S), int(r * 0.38 * S)), 0, 20, 160, c3(RED), max(3, int(r * 0.13 * S)), cv2.LINE_AA)
    for v in (0.36, 0.48):
        cv2.circle(im, pt(x, y + h * v), max(3, int(h * 0.028 * S)), c3(col), -1, cv2.LINE_AA)
    bx, by = (hx + r * 0.55, hy + r * 0.85) if girl else (x, y + h * 0.58)
    for o in (-1, 1):
        cv2.fillPoly(im, [np.array([pt(bx, by), pt(bx + o * r * 0.5, by + r * 0.3), pt(bx + o * r * 0.5, by - r * 0.3)], np.int32)], c3(col), cv2.LINE_AA)


def sleigh(im, x, y, t):
    """Santa's sleigh and two reindeer in lights, flying to the right."""
    f = lambda u, v: pt(x + u, y + v + 1.6 * math.sin(t * 1.3 + u * 0.05))                                       # noqa: E731
    cv2.polylines(im, [np.array([f(-17, -7), f(10, -7), f(15, -3)], np.int32)], False, c3(GOLD), 8, cv2.LINE_AA)
    cv2.fillPoly(im, [np.array([f(-17, 8), f(-14, -4), f(9, -4), f(14, 4), f(8, 2), f(-6, 2), f(-9, 9)], np.int32)], c3(RED), cv2.LINE_AA)
    cv2.circle(im, f(-9, 9), int(6 * S), c3(GREEN), -1, cv2.LINE_AA)
    cv2.ellipse(im, f(1, 7), (int(5 * S), int(6 * S)), 0, 0, 360, c3((255, 50, 50)), -1, cv2.LINE_AA)
    cv2.circle(im, f(2, 14), int(3.2 * S), c3((255, 205, 170)), -1, cv2.LINE_AA)
    cv2.circle(im, f(2.5, 11.6), int(2.7 * S), c3(WHITE), -1, cv2.LINE_AA)
    cv2.fillPoly(im, [np.array([f(-1.5, 15.6), f(5, 15.6), f(-3, 21)], np.int32)], c3(RED), cv2.LINE_AA)
    cv2.circle(im, f(-3.2, 21), int(1.4 * S), c3(WHITE), -1, cv2.LINE_AA)
    cv2.line(im, f(12, 4), f(62, 5), c3(GOLD), 4, cv2.LINE_AA)
    for j, u in enumerate((32, 58)):
        br, g = c3((190, 120, 60)), math.sin(t * 4 + j * 2) * 3
        for o in (-5, 5):
            cv2.line(im, f(u + o, 1), f(u + o * 1.3 + g, -8), br, 9, cv2.LINE_AA)
        cv2.ellipse(im, f(u, 3), (int(8 * S), int(4 * S)), 0, 0, 360, br, -1, cv2.LINE_AA)
        cv2.line(im, f(u + 6, 4), f(u + 10, 12), br, 14, cv2.LINE_AA)
        cv2.ellipse(im, f(u + 12, 12), (int(4 * S), int(2.6 * S)), 0, 0, 360, br, -1, cv2.LINE_AA)
        for o in (-2, 2):
            cv2.line(im, f(u + 9, 14), f(u + 8 + o, 20), c3((255, 215, 130)), 5, cv2.LINE_AA)
        cv2.circle(im, f(u + 16, 12), int(1.5 * S), c3(RED if j else (255, 170, 90)), -1, cv2.LINE_AA)


TOWN = np.zeros((H - SPLIT, W, 4), np.float32)
TOWN[14:-6] = cv2.resize(STREET[SPLIT - 184:, 300:300 + W], (W, H - SPLIT - 20), interpolation=cv2.INTER_AREA)


# ---- the scenes; t runs from -FADE (fading in) to EACH
def village(t):
    h = sky(NAVY, (90, 80, 190))
    snowy_roof(h, (60, 40, 120), 0.5)
    im = up(h + sum(shine(4 + 78 * k, 139, 17, (255, 150, 40), 0.5 + 0.08 * math.sin(t * 0.9 + k)) for k in range(5)))
    stars(im, t)
    o = (t + FADE) * 14
    m = cv2.warpAffine(np.concatenate([STREET, STREET[:, :W]], 1), np.float32([[1, 0, -o], [0, 1, 0]]), (W, SPLIT), flags=cv2.INTER_LINEAR)
    im[:SPLIT] = im[:SPLIT] * (1 - m[..., 3:]) + m[..., :3]
    snow(im, t, 210, 1.2)
    return im


def bulbs(t):
    lit = lambda k: 0.5 + 0.5 * math.sin(t * 1.1 + k * 2.4)                                                       # noqa: E731
    h = sky(NAVY, (26, 14, 80))
    h[HS:] = rgb((20, 14, 70)) * 0.8
    for k in range(9):
        h += shine(-34 + 44 * k, 191, 20, FIVE[k % 5], 0.45 * lit(k))
    for k in range(8):
        h += shine(-22 + 52 * k, 133, 20, FIVE[(k + 2) % 5], 0.45 * lit(k + 4))
    im = up(np.clip(h, 0, 1).astype(np.float32))
    for y0, x0, step, n, size, o in ((211, -34, 44, 9, 36, 0), (152, -22, 52, 8, 33, 4)):
        q = np.array([pt(x, y0 - 2 - 2.5 * math.cos((x - x0) / step * math.tau)) for x in np.arange(-60, 425, 4)], np.int32)
        cv2.polylines(im, [q], False, c3((50, 140, 90)), 8, cv2.LINE_AA)
        for k in range(n):
            bulb(im, x0 + step * k, y0 - 3, size, FIVE[(k + o // 2) % 5], lit(k + o), 5 * math.sin(t * 0.8 + k))
    return im


def friends(t):
    h = sky((16, 40, 140), (120, 160, 240))
    snowy_roof(h, (60, 90, 200), 0.62)
    im = up(h)
    snow(im, t, 170, 1.2)
    for x, d in ((31.5, 0), (236.5, 1.5)):
        frosty(im, x, 157, 42, t * 0.6 + d, lean=0.09 * math.sin(t * 0.9 + d), look=math.sin(t * 0.4 + d), wave=1.0)
    for k in range(7):
        pine(im, -14 + 56 * k, 119, 30, t + k)
    return im


def gifts(t):
    f = np.mod((XX + YY * 0.9 + t * 7) / 34, 1)
    k = np.clip(np.minimum(np.abs(f - 0.0), np.abs(1 - f)) * 34 - 8, 0, 1)[..., None]
    h = (rgb((214, 26, 40)) * k + rgb((240, 238, 235)) * 0.72 * (1 - k)).astype(np.float32)
    h[HS:] = rgb((18, 40, 120)) * (0.7 + 0.3 * CURL[HS:, :, None])
    im = up(h)
    for j in range(8):
        a = (t + j * 1.5) % 12                                       # one lid after another opens and closes
        present(im, -20 + 50 * j, 119, 33 if j % 2 else 27, 26 if j % 2 else 29, FIVE[j % 5], (WHITE, RED, GOLD, GOLD, WHITE)[j % 5], 5 * math.sin(math.pi * a / 3) if a < 3 else 0)
    return im


def flakes(t):
    n = drift(CLOUD, t * 5)[..., None]
    h = (sky((10, 30, 130), (50, 130, 225)) * (0.65 + 0.35 * n)).astype(np.float32)
    h[HS:] = rgb((14, 40, 130)) * (0.55 + 0.45 * n[HS:])
    im = up(h)
    snow(im, t, 90, 0.9)
    for x, p, r, v, s in FLAKE:
        q = (p * 145 + 5.5 * s * t) % 145
        flake(im, x + 6 * math.sin(t * 0.4 + p * 9), 232 - q, r, v * t)
    return im


def aurora(t):
    x = XX / 46 + 1.6 * drift(CURL, t * 4) + t * 0.05
    c = blend([(20, 230, 130), (40, 190, 230), (150, 70, 230), (20, 230, 130)], np.mod(x * 0.25, 1))
    k = np.clip(drift(TONGUE, -t * 6) * 1.25, 0.12, 1) * np.clip(UP * 1.8 + 0.1, 0, 1)
    h = sky((6, 10, 60), (14, 30, 90)) + c * k[..., None] * 0.95
    snowy_roof(h, (30, 160, 140), 0.45)
    h[HS:] += c[HS:] * (0.28 * (1 - DOWN))[..., None]
    im = up(np.clip(h, 0, 1).astype(np.float32))
    stars(im, t)
    for x_, s in ((14, 30), (46, 38), (131, 26), (222, 38), (252, 30)):
        pine(im, x_, 156, s, t + x_, False)
    for k in range(7):
        pine(im, -14 + 56 * k, 119, (31, 25)[k % 2], t + k)
    return im


def _boughs():
    """Pine boughs over the whole wall and roof, drawn once."""
    im = np.zeros((H, W, 3), np.float32)
    im[:] = rgb((6, 44, 26))
    r = np.random.default_rng(8)
    for k in range(9000):
        x, y, a, n = r.uniform(-20, W + 20), r.uniform(-20, H + 20), r.uniform(0.15, math.pi - 0.15), r.uniform(26, 52)
        c = rgb([(12, 92, 48), (20, 128, 62), (34, 156, 78), (10, 74, 48)][k % 4]) * (0.55 + 0.5 * k / 9000)
        cv2.line(im, (int(x), int(y)), (int(x + math.cos(a) * n), int(y + math.sin(a) * n)), tuple(map(float, c)), 4, cv2.LINE_AA)
    for k in range(34):                                              # red berries in threes
        x, y = -48 + 14.2 * k + r.uniform(-4, 4), r.uniform(120, 208)
        for u, v in ((-2, 0), (2, 0.4), (0, 3)):
            cv2.circle(im, pt(x + u, y + v), int(2.1 * S), c3((226, 24, 36)), -1, cv2.LINE_AA)
            cv2.circle(im, pt(x + u - 0.6, y + v + 0.7), 2, c3(WHITE), -1, cv2.LINE_AA)
    return im


BOUGHS = _boughs()
LAMP = [(-50 + 9.6 * k, 133 + 9 * math.sin(k * 0.62), k) for k in range(49)] + [(-50 + 9.6 * k, 186 + 13 * math.sin(k * 0.55 + 1), k + 2) for k in range(41)]


def bow(im, x, y, w, t):
    s = 1 + 0.03 * math.sin(t * 0.9 + x)
    for o in (-1, 1):
        cv2.fillPoly(im, [np.array([pt(x, y), pt(x + o * w * 0.17, y - w * 0.62), pt(x + o * w * 0.30, y - w * 0.50), pt(x + o * w * 0.42, y - w * 0.56)], np.int32)], c3((190, 14, 30)), cv2.LINE_AA)
        q = [(0, 0), (0.22, 0.26), (0.46, 0.30), (0.52, 0.02), (0.44, -0.24), (0.20, -0.18)]
        cv2.fillPoly(im, [np.array([pt(x + o * u * w * s, y + v * w * s) for u, v in q], np.int32)], c3((236, 28, 44)), cv2.LINE_AA)
        cv2.ellipse(im, pt(x + o * w * 0.33, y + w * 0.03), (int(w * 0.10 * S), int(w * 0.13 * S)), 0, 0, 360, c3((150, 8, 24)), -1, cv2.LINE_AA)
    cv2.circle(im, pt(x, y), int(w * 0.11 * S), c3((255, 90, 90)), -1, cv2.LINE_AA)


def greenery(t):
    im = BOUGHS.copy()
    glow = np.zeros((HH // 2, HW // 2, 3), np.float32)
    lit = [0.62 + 0.38 * math.sin(t * 1.2 + k * 1.9) for _, _, k in LAMP]
    for (x, y, k), f in zip(LAMP, lit):
        cv2.circle(glow, (int(SX(x) / 4), int(SY(y) / 4)), 7, c3(FIVE[k % 5] if k % 2 else GOLD, 0.7 * f), -1)
    im += cv2.resize(cv2.GaussianBlur(glow, (0, 0), 4), (W, H), interpolation=cv2.INTER_LINEAR)
    for (x, y, k), f in zip(LAMP, lit):
        cv2.circle(im, pt(x, y), int(1.9 * S), tuple(min(1.0, 0.25 + v) for v in c3(FIVE[k % 5] if k % 2 else GOLD, 0.6 + 0.4 * f)), -1, cv2.LINE_AA)
    for x in (31.5, 236.5):
        bow(im, x, 189, 42, t)
    for k in range(5):
        bow(im, 4 + 78 * k, 140, 34, t)
    snow(im, t, 90, 1.1)
    return im


def baubles(t):
    n = drift(CLOUD, t * 4)[..., None]
    h = (rgb((10, 80, 50)) * (0.55 + 0.45 * n) * np.ones((HH, HW, 1))).astype(np.float32)
    h[HS:] = rgb((80, 8, 36)) * (0.7 + 0.3 * n[HS:])
    im = up(h)
    for k in range(60):
        cv2.circle(im, pt(-52 + 6.6 * k, 208 - 3 * math.cos(k * 0.55)), int(3.4 * S), c3(GREEN, 0.6 + 0.12 * (k % 4)), -1, cv2.LINE_AA)
        if k % 3 == 0:
            cv2.circle(im, pt(-52 + 6.6 * k, 207 - 3 * math.cos(k * 0.55)), int(1.5 * S), c3(FIVE[k // 3 % 5], 0.65 + 0.35 * math.sin(t * 1.3 + k)), -1, cv2.LINE_AA)
    for j, x in enumerate((12, 50, 131, 222, 253)):
        a, ln, r = 9 * math.sin(t * 0.9 + j * 1.3), (22, 30, 30, 30, 21)[j], (11, 12, 7.5, 12, 11)[j]
        e = (x + math.sin(math.radians(a)) * ln, 206 - math.cos(math.radians(a)) * ln)
        cv2.line(im, pt(x, 206), pt(*e), c3(GOLD), 5, cv2.LINE_AA)
        ornament(im, *e, r, (RED, BLUE, GOLD, PURPLE, RED)[j], (0, 1, 2, 2, 1)[j], a)
    for j in range(9):                                               # and a row of them rolls slowly down the roof line
        x = -75 + (55 * j + (t + FADE) * 5) % 495
        ornament(im, x, 134, 14.5, FIVE[j % 5], j % 3, -(x / 14.5) * 57.3)
    return im


def cookies(t):
    h = sky((150, 20, 50), (235, 80, 90))
    h[HS:] = rgb((120, 12, 40))
    im = up(h)
    for j in range(16):
        for i in range(4):
            cv2.circle(im, pt(-50 + 26 * j + 13 * (i % 2), 164 + 14 * i), int(2.2 * S), c3((255, 180, 185)), -1, cv2.LINE_AA)
    for x in range(-60, 430, 22):                                    # icing along the top of the roof
        cv2.circle(im, pt(x, 153), int(12.5 * S), c3((250, 248, 250), 0.92), -1, cv2.LINE_AA)
    im[:SPLIT - 2] = np.where((YY.repeat(2, 0).repeat(2, 1)[:SPLIT - 2, :W, None] > WALL[2]) & (im[:SPLIT - 2] > 0.9).all(-1, keepdims=True), rgb((235, 80, 90)), im[:SPLIT - 2])
    for j, x in enumerate((15, 48, 220, 253)):
        ginger(im, x, 157, 42, t * 1.4 + j * 1.6, (GREEN, PINK, BLUE, GOLD)[j], j % 2 == 1)
    for j in range(8):
        ginger(im, -12 + 47 * j, 118, 28, t * 1.4 + j * 1.6, FIVE[j % 5], j % 2 == 1)
    return im


def santa(t):
    h = sky(NAVY, NIGHT) + shine(236.5, 192, 34, (255, 240, 190), 0.55)
    snowy_roof(h, (40, 40, 120), 0.5)
    im = up(np.clip(h, 0, 1).astype(np.float32))
    stars(im, t)
    cv2.circle(im, pt(236.5, 192), int(17 * S), c3((255, 246, 205)), -1, cv2.LINE_AA)
    for u, v, r in ((-5, 5, 3.4), (6, -3, 4.2), (-3, -8, 2.4)):
        cv2.circle(im, pt(236.5 + u, 192 + v), int(r * S), c3((236, 214, 150)), -1, cv2.LINE_AA)
    for a in (2.0, 31.0):                                            # he crosses the sky twice
        x = -150 + (t - a) * 21
        if -150 <= x < 420:
            for j in range(26):
                d = j * 3.4
                cv2.circle(im, pt(x - 20 - d, 184 + 5 * math.sin(j * 2.1 + t * 2)), max(2, int(S * 1.2 * (1 - j / 26))), c3(GOLD if j % 2 else WHITE), -1, cv2.LINE_AA)
            sleigh(im, x, 182, t)
    im[SPLIT:] = im[SPLIT:] * (1 - TOWN[..., 3:]) + TOWN[..., :3]      # the sleeping village under him
    snow(im, t, 110, 1.1)
    return im


SCENES = [village, bulbs, friends, gifts, flakes, aurora, greenery, baubles, cookies, santa]


def frame(t):
    n = int(t // EACH) % len(SCENES)
    u = t % EACH
    im = SCENES[n](u)
    if u > EACH - FADE:
        f = ease((u - EACH + FADE) / FADE)
        im = im * (1 - f) + SCENES[(n + 1) % len(SCENES)](u - EACH) * f
    for k, (box, m) in enumerate(D.SHUT):                            # the shutters change colour slowly, one after another
        q = (t / 6 + k * 0.3)
        c = lerp(rgb(FIVE[int(q) % 5]), rgb(FIVE[(int(q) + 1) % 5]), ease((q % 1 - 0.6) / 0.4))
        im[box] = im[box] * (1 - m) + m * (im[box] * 0.2 + c * 0.6)
    return im


use(frame)
if __name__ == "__main__":
    run([10, 32, 75, 90, 135, 160, 190, 215, 250, 270, 310, 332, 375, 400, 430, 455, 490, 515, 547, 565, 178.5, 0, 599.97])
