"""Characters and backgrounds for projection_show.py.

Character: name(im, x, y, h, t, k): standing at x, y (inches), h inches tall, k = its number in the row (colour, pose).
Backgrounds are half-size pictures: w_NAME(t, cols) for the whole picture, r_NAME(t, cols) for the roof rows only (or the whole picture),
o_NAME(im, t, cols) draws over a wall background at full size. Black is unlit: eyes are blue or white, mouths red.
"""
from projection_kit import *  # noqa: F403

REAL_AUDIO = D.audio
from evening_projection import (BLUE, BOUGHS, FIVE, GOLD, GREEN, ICE, LAMP, PINK, PURPLE, RED, STREET, WHITE, bow as _bow, bulb as _bulb, c3,  # noqa: E402
                                flake as _flake, frosty, ginger as _ginger, ornament as _ornament, pine as _pine, present as _present, pt, sleigh as _sleigh, stars)

D.audio = REAL_AUDIO
BROWN, SKIN, ORANGE, GREY, LEAF = (170, 100, 48), (255, 205, 165), (255, 130, 30), (150, 165, 200), (60, 200, 90)


# ---- small tools
def ball(im, x, y, r, c, k=1.0):
    cv2.circle(im, pt(x, y), max(1, int(r * S)), c3(c, k), -1, cv2.LINE_AA)


def oval(im, x, y, a, b, c, turn=0.0, k=1.0):
    cv2.ellipse(im, pt(x, y), (max(1, int(a * S)), max(1, int(b * S))), -turn, 0, 360, c3(c, k), -1, cv2.LINE_AA)


def poly(im, pts, c, k=1.0):
    cv2.fillPoly(im, [np.array([pt(*p) for p in pts], np.int32)], c3(c, k), cv2.LINE_AA)


def line(im, a, b, c, w, k=1.0):
    cv2.line(im, pt(*a), pt(*b), c3(c, k), max(2, int(w * S)), cv2.LINE_AA)


def box(im, x0, y0, x1, y1, c, k=1.0):
    cv2.rectangle(im, pt(x0, y1), pt(x1, y0), c3(c, k), -1)


def eye(im, x, y, r, look=0.0, c=(40, 70, 190)):
    ball(im, x, y, r, WHITE)
    ball(im, x + look * r * 0.3, y - r * 0.05, r * 0.62, c)
    ball(im, x + look * r * 0.3 + r * 0.2, y + r * 0.25, r * 0.22, WHITE)


def smile(im, x, y, w, c=RED, open_=0.0):
    if open_ > 0.05:
        oval(im, x, y - w * 0.15, w * 0.5, w * (0.12 + 0.4 * open_), c)
    else:
        cv2.ellipse(im, pt(x, y), (max(2, int(w * 0.5 * S)), max(2, int(w * 0.35 * S))), 0, 15, 165, c3(c), max(2, int(w * 0.14 * S)), cv2.LINE_AA)


def sings(t, rate=5.0):
    return max(0.0, math.sin(t * rate))


def star5(im, x, y, r, c, turn=0.0, k=1.0):
    p = []
    for j in range(10):
        a, q = math.radians(90 + turn + 36 * j), r * (0.45 if j % 2 else 1)
        p.append((x + math.cos(a) * q, y + math.sin(a) * q))
    poly(im, p, c, k)


# ---- Christmas things
def snowman(im, x, y, h, t, k):
    frosty(im, x, y, h, t, lean=0.08 * math.sin(t * 3 + k), look=math.sin(t + k), wave=k % 2)


def pine(im, x, y, h, t, k):
    _pine(im, x, y, h * 0.97, t + k)


def gift(im, x, y, h, t, k):
    _present(im, x, y, h * 0.92, h * 0.76, FIVE[k % 5], (WHITE, RED, GOLD, GOLD, WHITE)[k % 5], max(0.0, h * 0.12 * math.sin(t * 2 + k * 1.7)))


def cookie(im, x, y, h, t, k):
    _ginger(im, x, y, h, t * 3 + k * 1.5, FIVE[k % 5], k % 2 == 1)


def bauble(im, x, y, h, t, k):
    _ornament(im, x, y + h * 0.42, h * 0.38, FIVE[k % 5], k % 3, 12 * math.sin(t * 1.4 + k))


def light(im, x, y, h, t, k):
    _bulb(im, x, y + h, h, FIVE[k % 5], 0.55 + 0.45 * math.sin(t * 3 + k * 2), 6 * math.sin(t + k))


def flake(im, x, y, h, t, k):
    _flake(im, x, y + h / 2, h * 0.48, t * 20 * (1 if k % 2 else -1))


def ribbon(im, x, y, h, t, k):
    _bow(im, x, y + h * 0.6, h * 0.95, t)


def star(im, x, y, h, t, k):
    star5(im, x, y + h * 0.48, h * (0.5 + 0.03 * math.sin(t * 5 + k)), GOLD, 8 * math.sin(t * 1.2 + k))
    star5(im, x, y + h * 0.48, h * 0.26, (255, 240, 170), 8 * math.sin(t * 1.2 + k))


def heart(im, x, y, h, t, k, c=None):
    r = h * 0.27 * (1 + 0.06 * math.sin(t * 5 + k))
    c = c or (RED, PINK)[k % 2]
    for o in (-1, 1):
        ball(im, x + o * r * 0.86, y + h * 0.64, r, c)
    poly(im, [(x - r * 1.70, y + h * 0.52), (x + r * 1.70, y + h * 0.52), (x, y + h * 0.06)], c)
    ball(im, x - r * 0.95, y + h * 0.72, r * 0.25, WHITE)


def bell(im, x, y, h, t, k):
    a = 14 * math.sin(t * 5 + k)
    q = lambda u, v: (x + (u * math.cos(math.radians(a)) + v * math.sin(math.radians(a))) * h, y + h * 0.95 + (u * math.sin(math.radians(a)) - v * math.cos(math.radians(a))) * h)  # noqa: E731,E501
    ball(im, *q(0.06 * math.sin(t * 5 + k - 1), 0.88), h * 0.09, ORANGE)
    poly(im, [q(-0.10, 0.08), q(0.10, 0.08), q(0.22, 0.24), q(0.26, 0.58), q(0.40, 0.80), q(-0.40, 0.80), q(-0.26, 0.58), q(-0.22, 0.24)], GOLD)
    poly(im, [q(-0.14, 0.24), q(-0.07, 0.24), q(-0.11, 0.62), q(-0.18, 0.62)], (255, 245, 190))
    ball(im, *q(0, 0.05), h * 0.07, RED)


def santa(im, x, y, h, t, k):
    b = sings(t, 6)
    for o in (-1, 1):
        box(im, x + o * h * 0.12 - h * 0.08, y, x + o * h * 0.12 + h * 0.08, y + h * 0.13, (110, 120, 160))
        line(im, (x + o * h * 0.2, y + h * 0.42), (x + o * h * 0.42, y + h * (0.42 + 0.16 * math.sin(t * 4 + o))), RED, h * 0.12)
        ball(im, x + o * h * 0.43, y + h * (0.43 + 0.16 * math.sin(t * 4 + o)), h * 0.07, WHITE)
    oval(im, x, y + h * 0.33, h * 0.30, h * 0.25, RED)
    box(im, x - h * 0.29, y + h * 0.26, x + h * 0.29, y + h * 0.33, (120, 130, 170))
    box(im, x - h * 0.06, y + h * 0.25, x + h * 0.06, y + h * 0.34, GOLD)
    ball(im, x, y + h * 0.67, h * 0.17, SKIN)
    oval(im, x, y + h * 0.57, h * 0.20, h * 0.15, WHITE)
    smile(im, x, y + h * 0.60, h * 0.12, RED, b)
    for o in (-1, 1):
        ball(im, x + o * h * 0.065, y + h * 0.72, h * 0.028, (40, 70, 190))
        oval(im, x + o * h * 0.05, y + h * 0.645, h * 0.06, h * 0.028, (240, 245, 255), o * 12)
    ball(im, x, y + h * 0.68, h * 0.035, (255, 120, 110))
    poly(im, [(x - h * 0.18, y + h * 0.77), (x + h * 0.18, y + h * 0.77), (x + h * 0.24, y + h * 0.93)], RED)
    oval(im, x, y + h * 0.78, h * 0.20, h * 0.045, WHITE)
    ball(im, x + h * 0.24, y + h * 0.92, h * 0.055, WHITE)


def sleigh(im, x, y, h, t, k):
    _sleigh(im, x - 8, y + h * 0.35, t)


# ---- toys and singers
def chipmunk(im, x, y, h, t, k):
    """Three singing chipmunks: tall in red, one with glasses in blue, a round one in green."""
    j = k % 3
    top, wide = (RED, BLUE, GREEN)[j], (0.24, 0.23, 0.30)[j]
    h = h * (1.0, 0.97, 0.88)[j]
    a = 10 * math.sin(t * 5 + k)
    oval(im, x + h * 0.32, y + h * 0.30, h * 0.10, h * 0.27, (196, 116, 52), -14 + a)
    oval(im, x + h * 0.32, y + h * 0.30, h * 0.035, h * 0.22, (250, 214, 160), -14 + a)
    for o in (-1, 1):
        oval(im, x + o * h * 0.12, y + h * 0.04, h * 0.10, h * 0.05, WHITE)
        line(im, (x + o * wide * h * 0.9, y + h * 0.40), (x + o * h * 0.36, y + h * (0.42 + 0.14 * math.sin(t * 5 + o + k))), top, h * 0.10)
        ball(im, x + o * h * 0.37, y + h * (0.43 + 0.14 * math.sin(t * 5 + o + k)), h * 0.05, BROWN)
    poly(im, [(x - wide * h, y + h * 0.05), (x + wide * h, y + h * 0.05), (x + wide * h * 0.72, y + h * 0.52), (x - wide * h * 0.72, y + h * 0.52)], top)
    star5(im, x, y + h * 0.28, h * 0.10, GOLD)
    for o in (-1, 1):
        ball(im, x + o * h * 0.17, y + h * 0.90, h * 0.085, BROWN)
        ball(im, x + o * h * 0.17, y + h * 0.90, h * 0.045, (255, 170, 150))
    ball(im, x, y + h * 0.70, h * 0.24, (196, 116, 52))
    for o in (-1, 1):
        oval(im, x + o * h * 0.10, y + h * 0.61, h * 0.13, h * 0.10, (250, 214, 160))
        eye(im, x + o * h * 0.095, y + h * 0.745, h * 0.066, math.sin(t + k))
        if j == 1:
            cv2.circle(im, pt(x + o * h * 0.095, y + h * 0.745), int(h * 0.092 * S), c3((120, 210, 255)), max(2, int(h * 0.024 * S)), cv2.LINE_AA)
    ball(im, x, y + h * 0.665, h * 0.036, (255, 110, 120))
    smile(im, x, y + h * 0.61, h * 0.15, RED, sings(t + k * 0.1, 7))
    if j == 0:
        poly(im, [(x - h * 0.24, y + h * 0.85), (x + h * 0.24, y + h * 0.85), (x + h * 0.16, y + h * 0.99), (x - h * 0.16, y + h * 0.99)], RED)
        oval(im, x, y + h * 0.855, h * 0.28, h * 0.035, (200, 20, 34))


def plane(im, x, y, h, t, k):
    a = 9 * math.sin(t * 2 + k)
    q = lambda u, v: (x + (u * math.cos(math.radians(a)) - v * math.sin(math.radians(a))) * h, y + h * 0.5 + (u * math.sin(math.radians(a)) + v * math.cos(math.radians(a))) * h)  # noqa: E731,E501
    oval(im, *q(0, 0), h * 0.46, h * 0.15, RED, a)
    poly(im, [q(-0.44, 0.02), q(-0.52, 0.28), q(-0.36, 0.26), q(-0.26, 0.08)], GOLD)
    poly(im, [q(-0.14, -0.02), q(0.16, -0.02), q(0.02, -0.34), q(-0.16, -0.34)], GOLD)
    poly(im, [q(-0.10, 0.24), q(0.20, 0.24), q(0.24, 0.34), q(-0.14, 0.34)], GOLD)
    line(im, q(0, 0.08), q(0, 0.28), WHITE, h * 0.03)
    ball(im, *q(0.08, 0.13), h * 0.08, ICE)
    p = 0.26 * abs(math.sin(t * 17))
    line(im, q(0.50, -p), q(0.50, p), WHITE, h * 0.045)


def hoop(im, x, y, h, t, k):
    """A teddy bear with a hula hoop."""
    s = math.sin(t * 6 + k)
    x += s * h * 0.05
    for o in (-1, 1):
        oval(im, x + o * h * 0.11, y + h * 0.10, h * 0.08, h * 0.11, (200, 130, 70))
        ball(im, x + o * h * 0.15, y + h * 0.88, h * 0.075, (200, 130, 70))
        line(im, (x + o * h * 0.15, y + h * 0.48), (x + o * h * 0.32, y + h * 0.66), (200, 130, 70), h * 0.10)
    oval(im, x, y + h * 0.35, h * 0.19, h * 0.21, (200, 130, 70))
    oval(im, x, y + h * 0.34, h * 0.11, h * 0.13, (250, 210, 150))
    ball(im, x, y + h * 0.72, h * 0.19, (200, 130, 70))
    oval(im, x, y + h * 0.67, h * 0.09, h * 0.07, (250, 210, 150))
    for o in (-1, 1):
        eye(im, x + o * h * 0.075, y + h * 0.77, h * 0.038)
    ball(im, x, y + h * 0.70, h * 0.028, RED)
    cv2.ellipse(im, pt(x + s * h * 0.06, y + h * 0.33), (int(h * 0.42 * S), int(h * 0.09 * S)), -8 * s, 0, 180, c3(PINK), max(4, int(h * 0.055 * S)), cv2.LINE_AA)


def clock(im, x, y, h, t, k):
    c, r = (x, y + h * 0.5), h * 0.46
    ball(im, *c, r, GOLD)
    ball(im, *c, r * 0.86, (30, 40, 130))
    for j in range(12):
        a = j * math.tau / 12
        ball(im, c[0] + math.cos(a) * r * 0.70, c[1] + math.sin(a) * r * 0.70, r * 0.06, WHITE)
    for a, n, w in ((-t * 2, 0.62, 0.07), (-t / 6 + 1, 0.42, 0.10)):
        line(im, c, (c[0] + math.cos(a) * r * n, c[1] + math.sin(a) * r * n), WHITE, r * w)


# ---- under the sea
def fish(im, x, y, h, t, k):
    c, d = ((255, 130, 20), (255, 220, 50), (255, 80, 170), (80, 230, 200), (150, 110, 255))[k % 5], h * 0.36
    w = math.sin(t * 7 + k) * 0.10
    y += h * 0.45
    poly(im, [(x - d * 0.95, y), (x - d * 1.65, y + d * (0.55 + w)), (x - d * 1.65, y - d * (0.55 - w))], c, 0.85)
    poly(im, [(x - d * 0.3, y + d * 0.5), (x + d * 0.45, y + d * 0.5), (x - d * 0.35, y + d * 1.05)], c, 0.85)
    oval(im, x, y, d * 1.1, d * 0.72, c)
    for u in (-0.35, 0.12):
        poly(im, [(x + d * u, y + d * 0.62), (x + d * (u + 0.2), y + d * 0.62), (x + d * (u + 0.2), y - d * 0.62), (x + d * u, y - d * 0.62)], WHITE)
    eye(im, x + d * 0.62, y + d * 0.18, d * 0.20, 1)
    smile(im, x + d * 0.80, y - d * 0.18, d * 0.34, RED)


def crab(im, x, y, h, t, k):
    s, y = math.sin(t * 6 + k), y + h * 0.10
    for o in (-1, 1):
        for j in range(3):
            line(im, (x + o * h * 0.20, y + h * 0.14), (x + o * h * (0.36 + 0.05 * j), y - h * 0.06 + h * 0.07 * j), (220, 30, 30), h * 0.05)
        a = (x + o * h * 0.44, y + h * (0.52 + 0.12 * s * o))
        line(im, (x + o * h * 0.26, y + h * 0.24), a, (220, 30, 30), h * 0.08)
        ball(im, *a, h * 0.13, (255, 60, 40))
        poly(im, [a, (a[0] - h * 0.07, a[1] + h * 0.20), (a[0] + h * 0.07, a[1] + h * 0.20)], (60, 90, 200))
        line(im, (x + o * h * 0.10, y + h * 0.34), (x + o * h * 0.12, y + h * 0.54), (255, 60, 40), h * 0.05)
        eye(im, x + o * h * 0.12, y + h * 0.58, h * 0.085, s)
    oval(im, x, y + h * 0.20, h * 0.32, h * 0.21, (255, 60, 40))
    smile(im, x, y + h * 0.18, h * 0.22, WHITE, sings(t + k, 6) * 0.6)


def jelly(im, x, y, h, t, k):
    c, y = ((255, 110, 220), (120, 160, 255), (120, 255, 220))[k % 3], y + h * 0.12 * math.sin(t * 2.4 + k)
    for j in range(5):
        p = [pt(x + (j - 2) * h * 0.12 + math.sin(t * 4 + v * 5 + j + k) * h * 0.04, y + h * (0.55 - 0.55 * v)) for v in np.linspace(0, 1, 9)]
        cv2.polylines(im, [np.array(p, np.int32)], False, c3(c, 0.8), max(3, int(h * 0.045 * S)), cv2.LINE_AA)
    cv2.ellipse(im, pt(x, y + h * 0.55), (int(h * 0.34 * S), int(h * 0.40 * S)), 0, 180, 360, c3(c), -1, cv2.LINE_AA)
    for o in (-1, 1):
        eye(im, x + o * h * 0.11, y + h * 0.68, h * 0.055)


def turtle(im, x, y, h, t, k):
    s, y = math.sin(t * 3 + k), y + h * 0.3
    for u, v in ((0.22, -0.22), (-0.24, -0.20)):
        oval(im, x + h * u, y + h * (v + 0.05 * s), h * 0.16, h * 0.07, LEAF, 30 * s)
    ball(im, x + h * 0.44, y + h * 0.10, h * 0.13, LEAF)
    eye(im, x + h * 0.48, y + h * 0.14, h * 0.045, 1)
    smile(im, x + h * 0.50, y + h * 0.06, h * 0.10)
    cv2.ellipse(im, pt(x, y - h * 0.08), (int(h * 0.38 * S), int(h * 0.34 * S)), 0, 180, 360, c3((190, 130, 40)), -1, cv2.LINE_AA)
    for u in (-0.2, 0.0, 0.2):
        ball(im, x + h * u, y + h * (0.10 - abs(u) * 0.4), h * 0.065, (255, 210, 100))


def seahorse(im, x, y, h, t, k):
    c = ((255, 200, 50), (255, 110, 190))[k % 2]
    p = [(0.02, 0.62), (-0.08, 0.46), (-0.04, 0.30), (0.06, 0.18), (0.02, 0.07), (-0.08, 0.10)]
    for (a, b), (d, e), w in zip(p, p[1:], (0.20, 0.23, 0.17, 0.11, 0.07)):
        line(im, (x + a * h, y + b * h), (x + d * h, y + e * h), c, w * h)
    ball(im, x + h * 0.04, y + h * 0.80, h * 0.14, c)
    line(im, (x + h * 0.10, y + h * 0.77), (x + h * 0.30, y + h * 0.72), c, h * 0.08)
    for j in range(3):
        ball(im, x - h * (0.06 + 0.02 * j), y + h * (0.97 - 0.09 * j), h * 0.04, WHITE)
    poly(im, [(x - h * 0.16, y + h * 0.50), (x - h * 0.34, y + h * (0.56 + 0.05 * math.sin(t * 9))), (x - h * 0.30, y + h * 0.36)], WHITE)
    eye(im, x + h * 0.08, y + h * 0.83, h * 0.05, 1)


def shark(im, x, y, h, t, k, hat=False):
    """A family of sharks: small yellow, pink, big blue, orange, green."""
    c = ((255, 214, 40), (255, 90, 170), (40, 130, 255), (255, 140, 40), (60, 200, 110))[k % 5]
    d, w = h * (0.40, 0.45, 0.50, 0.45, 0.47)[k % 5], math.sin(t * 6 + k) * 0.16
    y += h * 0.46
    poly(im, [(x - d * 1.0, y), (x - d * 1.55, y + d * (0.60 + w)), (x - d * 1.35, y), (x - d * 1.50, y - d * (0.42 - w))], c)
    poly(im, [(x - d * 0.30, y + d * 0.42), (x + d * 0.25, y + d * 0.45), (x - d * 0.32, y + d * 0.98)], c)
    oval(im, x, y, d * 1.12, d * 0.56, c)
    oval(im, x + d * 0.12, y - d * 0.22, d * 0.88, d * 0.33, WHITE)
    m = 0.25 + 0.75 * sings(t + k * 0.05, 6)
    poly(im, [(x + d * 0.42, y - d * 0.05), (x + d * 1.02, y + d * 0.05), (x + d * 0.74, y - d * (0.10 + 0.40 * m))], RED)
    for j in range(3):
        u = 0.54 + 0.15 * j
        poly(im, [(x + d * u, y - d * 0.03 + d * 0.05 * j / 2), (x + d * (u + 0.13), y - d * 0.02 + d * 0.05 * j / 2), (x + d * (u + 0.065), y - d * 0.15)], WHITE)
    eye(im, x + d * 0.52, y + d * 0.23, d * 0.15, 1)
    poly(im, [(x - d * 0.15, y - d * 0.30), (x + d * 0.25, y - d * 0.30), (x - d * 0.18, y - d * 0.78)], c, 0.85)
    if hat:
        poly(im, [(x + d * 0.10, y + d * 0.50), (x + d * 0.72, y + d * 0.40), (x + d * 0.12, y + d * 1.12)], RED)
        line(im, (x + d * 0.10, y + d * 0.50), (x + d * 0.74, y + d * 0.40), WHITE, d * 0.15)
        ball(im, x + d * 0.10, y + d * 1.10, d * 0.13, WHITE)


def santashark(im, x, y, h, t, k):
    shark(im, x, y, h, t, k, True)


# ---- the ice queen's songs (no people: her things)
def crown(im, x, y, h, t, k):
    c = ((120, 220, 255), GOLD)[k % 2]
    poly(im, [(x - h * 0.42, y + h * 0.20), (x + h * 0.42, y + h * 0.20), (x + h * 0.48, y + h * 0.66), (x + h * 0.22, y + h * 0.44), (x, y + h * 0.86), (x - h * 0.22, y + h * 0.44),
              (x - h * 0.48, y + h * 0.66)], c)
    box(im, x - h * 0.42, y + h * 0.12, x + h * 0.42, y + h * 0.24, WHITE)
    for u, v in ((-0.48, 0.68), (0, 0.88), (0.48, 0.68)):
        ball(im, x + u * h, y + v * h, h * 0.06, (PINK, WHITE)[int(t * 2 + u) % 2])


def castle(im, x, y, h, t, k):
    c, d = ((120, 170, 255), (90, 130, 240))
    for u, w, v in ((-0.36, 0.16, 0.52), (0.36, 0.16, 0.52), (-0.17, 0.16, 0.66), (0.17, 0.16, 0.66), (0, 0.22, 0.80)):
        box(im, x + h * (u - w / 2), y, x + h * (u + w / 2), y + h * v * 0.78, c if abs(u) > 0.2 else d)
        poly(im, [(x + h * (u - w * 0.65), y + h * v * 0.77), (x + h * (u + w * 0.65), y + h * v * 0.77), (x + h * u, y + h * (v * 0.78 + 0.22))], (255, 120, 190))
        box(im, x + h * (u - 0.025), y + h * v * 0.48, x + h * (u + 0.025), y + h * v * 0.62, GOLD, 0.8 + 0.2 * math.sin(t * 3 + u * 9))
    box(im, x - h * 0.08, y, x + h * 0.08, y + h * 0.17, (255, 210, 110))


def icepalace(im, x, y, h, t, k):
    for u, w, v in ((-0.34, 0.15, 0.50), (0.34, 0.15, 0.50), (-0.18, 0.16, 0.74), (0.18, 0.16, 0.74), (0, 0.20, 1.0)):
        poly(im, [(x + h * (u - w / 2), y), (x + h * u, y), (x + h * u, y + h * v), (x + h * (u - w / 2), y + h * v * 0.72)], (190, 235, 255))
        poly(im, [(x + h * (u + w / 2), y), (x + h * u, y), (x + h * u, y + h * v), (x + h * (u + w / 2), y + h * v * 0.72)], (80, 160, 245))
    ball(im, x, y + h * 0.42, h * 0.05, (255, 170, 255), 0.75 + 0.25 * math.sin(t * 3))


def door(im, x, y, h, t, k):
    """Palace doors opening on a bright day."""
    f = 0.5 + 0.5 * math.sin(t * 1.3)
    box(im, x - h * 0.36, y, x + h * 0.36, y + h * 0.92, GOLD)
    box(im, x - h * 0.31, y, x + h * 0.31, y + h * 0.87, (255, 244, 190))
    w = h * 0.31 * (1 - 0.72 * f)
    for o in (-1, 1):
        a, b = x + o * h * 0.31, x + o * (h * 0.31 - w)
        box(im, min(a, b), y, max(a, b), y + h * 0.87, (60, 90, 210))
        for v in (0.12, 0.50):
            m, q = (a + b) / 2, w * 0.30
            box(im, m - q, y + h * v, m + q, y + h * (v + 0.28), (110, 150, 250))
        ball(im, b + o * w * 0.18, y + h * 0.45, h * 0.025, GOLD)


def sunflower(im, x, y, h, t, k):
    line(im, (x, y), (x + math.sin(t * 2 + k) * h * 0.04, y + h * 0.55), GREEN, h * 0.06)
    for o in (-1, 1):
        oval(im, x + o * h * 0.13, y + h * 0.24, h * 0.13, h * 0.06, LEAF, o * 28)
    c = (x + math.sin(t * 2 + k) * h * 0.05, y + h * 0.68)
    for j in range(12):
        a = j * math.tau / 12 + t * 0.3
        oval(im, c[0] + math.cos(a) * h * 0.20, c[1] + math.sin(a) * h * 0.20, h * 0.12, h * 0.055, (255, 205, 30), math.degrees(a))
    ball(im, *c, h * 0.13, (190, 100, 30))


def sun(im, x, y, h, t, k):
    c = (x, y + h * 0.5)
    for j in range(12):
        a = j * math.tau / 12 + t * 0.4
        line(im, (c[0] + math.cos(a) * h * 0.33, c[1] + math.sin(a) * h * 0.33), (c[0] + math.cos(a) * h * 0.47, c[1] + math.sin(a) * h * 0.47), ORANGE, h * 0.055)
    ball(im, *c, h * 0.28, (255, 214, 50))


def moon(im, x, y, h, t, k):
    ball(im, x, y + h * 0.5, h * 0.44, (255, 246, 205))
    for u, v, r in ((-0.13, 0.63, 0.09), (0.16, 0.42, 0.11), (-0.08, 0.30, 0.06)):
        ball(im, x + u * h, y + v * h, h * r, (236, 214, 150))


# ---- backgrounds for the siding (half size, whole picture)
def _grad(a, b, p=1.0):
    return sky(a, b, p)


def w_night(t, c):
    return _grad((8, 10, 60), (34, 40, 140))


def o_night(im, t, c):
    stars(im, t)


def w_snow(t, c):
    return _grad((16, 40, 140), (110, 150, 240))


def o_snow(im, t, c):
    snow(im, t, 200, 1.2)


def w_village(t, c):
    return _grad((8, 10, 60), (90, 80, 190))


def o_village(im, t, c):
    m = cv2.warpAffine(np.concatenate([STREET, STREET[:, :W]], 1), np.float32([[1, 0, -(t * 22) % (2 * W) * -1 - 2 * W if False else -((t * 22) % (2 * W))], [0, 1, 0]]), (W, SPLIT))
    im[:SPLIT] = im[:SPLIT] * (1 - m[..., 3:]) + m[..., :3]
    snow(im, t, 170, 1.2)


def w_green(t, c):
    return BOUGHS[::2, ::2][:HH, :HW] * 0.9


def o_green(im, t, c):
    for x, y, k in LAMP:
        cv2.circle(im, pt(x, y), int(2.2 * S), c3(FIVE[k % 5], 0.55 + 0.45 * math.sin(t * 3 + k * 1.9)), -1, cv2.LINE_AA)


def w_stripes(t, c):
    f = np.mod((XX + YY * 0.9 + t * 14) / 34, 1)
    k = np.clip(np.minimum(f, 1 - f) * 34 - 8, 0, 1)[..., None]
    return (rgb(c[0]) * k + np.minimum(rgb(c[1]) * 0.8 + 0.1, 1) * (1 - k)) * 0.55


def w_swirl(t, c):
    return D.tunnel_look(t, "song", 0.35)[:HH, :HW] * 0.5


def w_rays(t, c):
    return D.rays_look(t, "song", 0.12)[:HH, :HW] * 0.5


def w_bands(t, c):
    return D.bands_look(t, "song", 0.18)[:HH, :HW] * 0.85


def w_eq(t, c):
    return D.eq_look(t, "song")[:HH, :HW]


def w_bokeh(t, c):
    im = (blend([tuple(v // 5 for v in c[0]), tuple(v // 3 for v in c[1])], drift(CLOUD, t * 5))).astype(np.float32)
    for k in range(16):
        x, y = -50 + (k * 83 + t * (3 + k % 4)) % 460, 120 + (k * 37 + t * (2 + k % 3)) % 95
        im += np.clip((9 + k % 5 - np.hypot(XX - x, YY - y)) / 1.5, 0, 1)[..., None] * rgb(c[k % len(c)]) * (0.35 + 0.15 * math.sin(t + k))
    return im


def w_aurora(t, c):
    x = XX / 46 + 1.6 * drift(CURL, t * 6) + t * 0.08
    q = blend([*c[:3], c[0]], np.mod(x * 0.25, 1))
    k = np.clip(drift(TONGUE, -t * 9) * 1.3, 0.12, 1) * np.clip(UP * 1.8 + 0.15, 0, 1)
    return _grad((6, 10, 60), (14, 30, 90)) + q * k[..., None]


o_aurora = o_night


def w_sea(t, c):
    n = np.abs(drift(CURL, t * 9) - drift(CURL, -t * 7, 20))
    return _grad((40, 150, 235), (8, 60, 160), 0.8) + (np.clip(1 - n * 9, 0, 1) * (0.25 + 0.5 * ALL))[..., None] * rgb((150, 255, 250)) * 0.7


def o_sea(im, t, c):
    for k in range(46):
        x, y = -50 + (k * 97) % 460 + 4 * math.sin(t * 1.4 + k), 118 + (k * 41 + t * (13 + k % 9)) % 98
        r = 1.2 + (k % 5) * 0.7
        cv2.circle(im, pt(x, y), int(r * S), c3((200, 245, 255)), max(2, int(r * 1.1)), cv2.LINE_AA)


def w_day(t, c):
    n = np.clip((drift(CLOUD, t * 7) - 0.55) * 4, 0, 1)[..., None]
    return _grad((40, 120, 240), (150, 210, 255)) * (1 - n) + n * 0.96


def w_curtain(t, c):
    f = 0.5 + 0.5 * np.sin((XX + 5 * np.sin(t * 0.7 + YY * 0.02)) * 0.42)
    return rgb(c[0]) * (0.35 + 0.6 * f[..., None])


# ---- backgrounds for the roof
def r_snow(t, c):
    return (np.array((0.50, 0.64, 0.96), np.float32) * 0.62) * (0.84 + 0.16 * CURL[HS:, :, None])


def r_sand(t, c):
    w = 0.5 + 0.5 * np.sin(RY * 0.55 + 4 * CURL[HS:] + 0.02 * RX)
    n = np.abs(drift(CURL, t * 9) - drift(CURL, -t * 7, 20))[HS:]
    return rgb((214, 168, 90)) * (0.55 + 0.14 * w[..., None]) + np.clip(1 - n * 9, 0, 1)[..., None] * rgb((150, 240, 255)) * 0.35


def r_deep(t, c):
    n = np.abs(drift(CURL, t * 9) - drift(CURL, -t * 7, 20))[HS:]
    return rgb((6, 44, 140)) * (0.7 + 0.3 * CURL[HS:, :, None]) + np.clip(1 - n * 9, 0, 1)[..., None] * rgb((100, 220, 255)) * 0.45


def r_ice(t, c):
    return blend([(12, 50, 160), (50, 130, 235), (170, 230, 255)], drift(TONGUE, t * 7)[HS:] * 0.85)


def r_dark(t, c):
    return rgb(tuple(v // 5 for v in c[0])) * (0.7 + 0.5 * drift(CLOUD, t * 6)[HS:, :, None])


def r_floor(t, c):
    """Dance floor tiles, a step on every beat."""
    d, k = since(t, SONG["beats"])
    k = max(0, k)
    u, v = (RX - CX) / (0.62 + 0.38 * DOWN), DOWN ** 0.8 * 4
    a, b = np.floor(u / 34).astype(int), np.minimum(np.floor(v).astype(int), 3)
    edge = (np.abs(np.mod(u / 34, 1) - 0.5) < 0.45) & (np.abs(np.mod(v, 1) - 0.5) < 0.43)
    pal = np.array([rgb(q) for q in c])
    on_ = (a + b + k) % 2 == 0
    return pal[(a + 2 * b + k // 2) % len(c)] * (np.where(on_, 0.70 + 0.25 * math.exp(-d / 0.2), 0.16) * edge)[..., None]


def r_keys(t, c):
    """Piano keys down the roof; one lights up on every beat."""
    k = max(0, since(t, SONG["beats"])[1])
    u = (RX - CX) / (0.62 + 0.38 * DOWN) / 17
    i = np.floor(u).astype(int)
    white = np.where(np.abs(np.mod(u, 1) - 0.5) < 0.46, 0.82, 0.05)[..., None] * np.ones(3)
    lit = np.isin(i, [(k * 5) % 20 - 10, (k * 5 + 4) % 20 - 10])[..., None]
    out = np.where(lit, rgb(c[k % len(c)]) * white * 1.2, white)
    j = np.floor(u + 0.5).astype(int)
    dark = (np.abs(np.mod(u + 0.5, 1) - 0.5) < 0.27) & (DOWN < 0.56) & ~np.isin(j % 7, (0, 3))
    return np.where(dark[..., None], rgb((16, 16, 70)), out)


def r_waves(t, c):
    out = np.zeros((HH - HS, HW, 3), np.float32) + rgb(tuple(v // 4 for v in c[0]))
    for j in range(4):
        y = 146 - 8.5 * j + 3.2 * np.sin(RX * 0.045 + t * (1.3 + 0.2 * j) + j * 1.7)
        out = np.where((RY < y)[..., None], rgb(c[j % len(c)]) * (0.9 - 0.13 * j), out)
    return out


def r_grass(t, c):
    return rgb((40, 150, 60)) * (0.55 + 0.5 * FINE[HS:, :, None])


def w_warp(t, c):
    """Stars rush past."""
    a, r = np.arctan2(YY - 178, XX - 131), np.hypot(XX - 131, (YY - 178) * 1.3)
    n = np.floor(a * 22).astype(int)
    p = np.mod(n * 0.618, 1)
    f = np.mod(np.log(r + 6) * 1.3 - t * (0.5 + 0.4 * p) + p * 7, 1)
    k = np.clip(1 - np.abs(np.mod(a * 22, 1) - 0.5) * 3.2, 0, 1) * np.clip((f - 0.62) * 3, 0, 1) * np.clip(r / 60, 0.1, 1)
    return rgb((8, 8, 46)) + k[..., None] * np.where((n % 4 == 0)[..., None], rgb(c[0]), rgb((210, 225, 255)))


def w_dawn(t, c):
    im = blend([(255, 214, 90), (255, 120, 30), (200, 40, 70), (90, 30, 120)], UP)
    return np.clip(im * 0.9 + shine(131, 160, 46, (255, 230, 120), 0.7), 0, 1)


def w_leaffall(t, c):
    return _grad((60, 24, 90), (220, 110, 50))


def o_leaffall(im, t, c):
    for k in range(34):
        x, y = -50 + (k * 79 + t * 9) % 460 + 6 * math.sin(t * 1.5 + k), 216 - (k * 31 + t * (13 + k % 6)) % 100
        oval(im, x, y, 3.4, 1.7, (ORANGE, GOLD, (220, 50, 40))[k % 3], math.degrees(t * 1.6 + k))


def r_leaves(t, c):
    return blend([(90, 34, 20), (190, 80, 26), (240, 160, 50)], FINE[HS:]) * 0.75


def r_clouds(t, c):
    n = np.clip(drift(CLOUD, t * 10)[HS:] * 1.5 - 0.2, 0, 1)
    return blend([(20, 30, 110), (90, 110, 210), (225, 230, 255)], n) * 0.85


def balloon(im, x, y, h, t, k):
    s = math.sin(t * 1.5 + k) * h * 0.04
    line(im, (x, y), (x + s, y + h * 0.42), WHITE, h * 0.02)
    oval(im, x + s, y + h * 0.68, h * 0.24, h * 0.29, FIVE[k % 5])
    oval(im, x + s - h * 0.09, y + h * 0.80, h * 0.04, h * 0.07, WHITE, -20)


def ball_(im, x, y, h, t, k):
    """A toy ball with a star."""
    ball(im, x, y + h * 0.4, h * 0.38, GOLD)
    oval(im, x, y + h * 0.4, h * 0.38, h * 0.12, BLUE, 20)
    star5(im, x, y + h * 0.4, h * 0.20, RED, t * 40)


from projection_cast2 import (acacia, alien, apple, banana, baseball, beagle, bird, blossom, bluefish, boat, bow_arrow, butterfly, cactus, candles, cane, carpet, cheese, chimney,  # noqa: E402,F401
                              cowhat, croc, cupcake, dancer, dog, dragon, drum, egg, elephant, elf, fighter, firework, flower, frog, ghosteyes, giraffe, guitar, gummy, hand, hen, hero, hippo,
                              horse, house, icespirit, lamp, lantern, leaf, lion, lordhat, meanie, mic, milk, monster, note, ogre, palm, peartree, piano, pipe, plate, racer, reindeer, rings,
                              rocket, rose, saber, sax, shell, slipper, swan, taco, teapot, troll, trooper, trumpet, wave)
