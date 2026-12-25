"""More characters for projection_show.py, for the show's own 2026 songs. Same form as projection_cast2.py: name(im, x, y, h, t, k)."""
from projection_cast import BLUE, FIVE, GOLD, GREEN, ICE, ORANGE, PINK, PURPLE, RED, SKIN, WHITE, c3, pt, sings
from projection_cast2 import Pen, number
from projection_kit import *  # noqa: F403


def _heart(p, u, v, r, c):
    for o in (-1, 1):
        p.b(u + o * r * 0.48, v + r * 0.35, r * 0.56, c)
    p.p([(u - r * 0.98, v + r * 0.16), (u + r * 0.98, v + r * 0.16), (u, v - r)], c)


def phone(im, x, y, h, t, k):
    """A phone that shakes when a message comes in; the picture on it takes turns."""
    n = int(t * 0.8 + k)
    p = Pen(im, x, y, h, 3 * math.sin(t * 2 + k) + (5 * math.sin(t * 45) if (t * 0.8 + k) % 1 < 0.22 else 0))
    c = (RED, GREEN, BLUE)[k % 3]
    p.r(-0.27, 0.04, 0.27, 0.98, c)
    p.r(-0.22, 0.14, 0.22, 0.90, (225, 240, 255))
    p.b(0, 0.09, 0.03, WHITE)
    p.r(-0.18, 0.66, 0.08, 0.82, (90, 200, 120))
    if n % 3 == 0:
        _heart(p, 0, 0.40, 0.16, RED)
    elif n % 3 == 1:
        for j in range(3):
            p.p([(-0.17 + 0.03 * j, 0.24 + 0.11 * j), (0.17 - 0.03 * j, 0.24 + 0.11 * j), (0, 0.42 + 0.09 * j)], GREEN)
        p.star(0, 0.61, 0.05, GOLD)
    else:
        p.r(-0.14, 0.24, 0.14, 0.48, RED)
        p.r(-0.03, 0.24, 0.03, 0.48, GOLD)
        p.r(-0.17, 0.46, 0.17, 0.53, GOLD)


def bubble(im, x, y, h, t, k):
    """A speech bubble with typing dots, or a heart."""
    p, c = Pen(im, x, y, h, 4 * math.sin(t * 3 + k)), ((70, 190, 255), (90, 220, 120), PINK)[k % 3]
    p.o(0, 0.58, 0.44, 0.31, c)
    p.p([(-0.28, 0.36), (-0.06, 0.32), (-0.32, 0.10)], c)
    if k % 2:
        _heart(p, 0, 0.58, 0.17, WHITE)
    else:
        for j in range(3):
            p.b(-0.19 + 0.19 * j, 0.57 + 0.07 * sings(t - j * 0.12, 6), 0.06, WHITE)


def nutcracker(im, x, y, h, t, k):
    p, c = Pen(im, x, y, h, 3 * math.sin(t * 4 + k)), (RED, BLUE, GREEN)[k % 3]
    for o in (-1, 1):
        p.r(o * 0.09 - 0.06, 0.06, o * 0.09 + 0.06, 0.32, WHITE)
        p.r(o * 0.10 - 0.075, 0.0, o * 0.10 + 0.075, 0.08, (110, 120, 200))
        p.l((o * 0.20, 0.52), (o * 0.27, 0.34 + 0.06 * o * math.sin(t * 5)), c, 0.08)
        p.b(o * 0.27, 0.32 + 0.06 * o * math.sin(t * 5), 0.045, WHITE)
        p.o(o * 0.20, 0.54, 0.08, 0.04, GOLD)
    p.r(-0.17, 0.30, 0.17, 0.56, c)
    p.r(-0.17, 0.33, 0.17, 0.37, GOLD)
    for j in range(3):
        p.b(0, 0.41 + 0.05 * j, 0.02, GOLD)
    p.r(-0.13, 0.55, 0.13, 0.78, SKIN)
    m = 0.05 * sings(t + k * 0.3, 7)
    p.r(-0.08, 0.60 - m, 0.08, 0.645, WHITE)
    p.r(-0.13, 0.535 - m, 0.13, 0.60 - m, WHITE)
    for o in (-1, 1):
        p.e(o * 0.06, 0.72, 0.032, 0)
        p.l((0, 0.665), (o * 0.12, 0.68), (235, 235, 245), 0.03)
    p.r(-0.15, 0.78, 0.15, 0.98, c)
    p.r(-0.16, 0.78, 0.16, 0.82, GOLD)
    p.b(0, 0.90, 0.04, GOLD)


def campfire(im, x, y, h, t, k):
    p = Pen(im, x, y, h)
    for c, s, z in ((RED, 1.0, 0), (ORANGE, 0.72, 1), (GOLD, 0.44, 2)):
        for j, u in enumerate((-0.18, 0.0, 0.18)):
            a = (0.62 if j == 1 else 0.42) * s * (1 + 0.16 * math.sin(t * 9 + j * 2 + k + z))
            p.p([(u - 0.15 * s, 0.14), (u + 0.15 * s, 0.14), (u + 0.09 * s, 0.14 + a * 0.45), (u + 0.05 * math.sin(t * 7 + j + z), 0.14 + a), (u - 0.11 * s, 0.14 + a * 0.4)], c)
    p.l((-0.34, 0.05), (0.30, 0.16), (180, 105, 50), 0.10)
    p.l((0.34, 0.05), (-0.30, 0.16), (205, 125, 62), 0.10)
    for j in range(4):
        d = (t * 0.7 + j * 0.27 + k * 0.1) % 1
        p.b(0.2 * math.sin(j * 2.4 + t), 0.55 + 0.45 * d, 0.022 * (1.2 - d), GOLD)


def bike(im, x, y, h, t, k):
    p, c = Pen(im, x, y, h), (PINK, (60, 200, 230), GOLD)[k % 3]
    for u in (-0.30, 0.30):
        p.ring(u, 0.24, 0.20, WHITE, 0.045)
        for j in range(3):
            a = -t * 5 + j * math.pi / 3
            p.l((u - 0.18 * math.cos(a), 0.24 - 0.18 * math.sin(a)), (u + 0.18 * math.cos(a), 0.24 + 0.18 * math.sin(a)), (150, 170, 230), 0.02)
    for a, b in (((-0.30, 0.24), (-0.10, 0.54)), ((-0.10, 0.54), (0.20, 0.54)), ((0.20, 0.54), (0.0, 0.24)), ((0.0, 0.24), (-0.10, 0.54)), ((-0.30, 0.24), (0.0, 0.24)), ((0.30, 0.24), (0.18, 0.70))):
        p.l(a, b, c, 0.055)
    p.l((0.18, 0.70), (0.06, 0.74), WHITE, 0.05)
    p.o(-0.12, 0.60, 0.10, 0.035, RED)


def mistletoe(im, x, y, h, t, k):
    p = Pen(im, x, y, h, 9 * math.sin(t * 2.2 + k))
    p.l((0, 0.98), (0, 0.66), RED, 0.05)
    for a in (-62, -30, 30, 62):
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        p.o(s * 0.27, 0.62 - c * 0.27, 0.10, 0.26, (60, 190, 90) if abs(a) > 40 else (110, 225, 120), a)
    for u, v in ((-0.08, 0.60), (0.08, 0.60), (0, 0.48)):
        p.b(u, v, 0.075, WHITE)
    for o in (-1, 1):
        p.p([(0, 0.72), (o * 0.24, 0.84), (o * 0.24, 0.62)], RED)


def plug(im, x, y, h, t, k):
    """A power plug throwing sparks."""
    p, c = Pen(im, x, y, h, 8 * math.sin(t * 5 + k)), (GOLD, GREEN, RED)[k % 3]
    p.l((0, 0.02), (0, 0.32), (150, 170, 230), 0.08)
    p.r(-0.20, 0.30, 0.20, 0.58, c)
    p.r(-0.13, 0.24, 0.13, 0.32, c)
    for o in (-1, 1):
        p.r(o * 0.10 - 0.035, 0.58, o * 0.10 + 0.035, 0.76, WHITE)
        if int(t * 9 + k + o) % 3:
            p.l((o * 0.14, 0.80), (o * 0.24, 0.88), (255, 240, 120), 0.04)
            p.l((o * 0.24, 0.88), (o * 0.18, 0.99), (255, 240, 120), 0.04)


def angel(im, x, y, h, t, k):
    w = 0.07 * math.sin(t * 4 + k)
    p = Pen(im, x, y + h * 0.03 * math.sin(t * 2 + k), h)
    for o in (-1, 1):
        p.o(o * 0.27, 0.54 + w, 0.10, 0.26, (190, 215, 255), -o * 38)
        p.o(o * 0.21, 0.46 + w, 0.07, 0.18, WHITE, -o * 50)
    p.p([(-0.27, 0.02), (0.27, 0.02), (0.09, 0.58), (-0.09, 0.58)], ((250, 240, 215), (255, 225, 240), (215, 235, 255))[k % 3])
    p.r(-0.12, 0.40, 0.12, 0.44, GOLD)
    p.b(0, 0.70, 0.17, (255, 200, 80))
    p.b(0, 0.67, 0.135, SKIN)
    for o in (-1, 1):
        p.e(o * 0.055, 0.69, 0.03, 0)
    p.s(0, 0.62, 0.09, RED, 0.8 * sings(t + k * 0.5, 4))
    cv2.ellipse(im, pt(*p.q(0, 0.93)), (max(2, int(0.15 * h * S)), max(2, int(0.05 * h * S))), 0, 0, 360, c3((255, 225, 90)), max(2, int(0.035 * h * S)), cv2.LINE_AA)


def stocking(im, x, y, h, t, k):
    p, c = Pen(im, x, y, h, 6 * math.sin(t * 2.5 + k)), (RED, GREEN, BLUE)[k % 3]
    p.r(-0.18, 0.28, 0.14, 0.82, c)
    p.o(0.10, 0.22, 0.28, 0.15, c)
    p.o(-0.04, 0.24, 0.15, 0.16, c)
    p.o(0.29, 0.21, 0.11, 0.12, WHITE)
    p.r(-0.22, 0.76, 0.18, 0.92, WHITE)
    p.star(-0.02, 0.53, 0.10, GOLD)


def wheel(im, x, y, h, t, k):
    """A big wheel, turning, lamps all round."""
    p, a0 = Pen(im, x, y, h), t * 0.9 + k
    p.l((0, 0.54), (-0.24, 0.0), (170, 185, 240), 0.05)
    p.l((0, 0.54), (0.24, 0.0), (170, 185, 240), 0.05)
    p.ring(0, 0.54, 0.38, (255, 225, 130), 0.04)
    for j in range(8):
        a = a0 + j * math.tau / 8
        u, v = 0.38 * math.cos(a), 0.54 + 0.38 * math.sin(a)
        p.l((0, 0.54), (u, v), (140, 160, 235), 0.022)
        p.b(u, v, 0.075, FIVE[j % 5])
    p.b(0, 0.54, 0.07, WHITE)


def gem(im, x, y, h, t, k):
    """An opal: soft colours that slide through the stone."""
    p = Pen(im, x, y, h, 5 * math.sin(t * 1.6 + k))
    c = [(120, 235, 225), (255, 170, 215), (175, 160, 255), (255, 225, 165), (150, 210, 255)]
    q = [(0.40 * math.cos(a), 0.50 + 0.44 * math.sin(a)) for a in np.linspace(0, math.tau, 9)[:8] + math.pi / 8]
    for j in range(8):
        p.p([(0, 0.50), q[j], q[(j + 1) % 8]], c[(j + int(t * 2 + k)) % 5])
    p.p([(u * 0.52, 0.50 + (v - 0.50) * 0.52) for u, v in q], c[(int(t * 2 + k) + 2) % 5])
    p.p([(-0.12, 0.62), (0.02, 0.68), (-0.06, 0.52)], WHITE)
    a = 0.5 + 0.5 * math.sin(t * 5 + k)
    p.star(0.24, 0.80, 0.05 + 0.08 * a, WHITE)


def fireball(im, x, y, h, t, k):
    p = Pen(im, x, y, h)
    for j in range(5):
        a = 0.09 * math.sin(t * 11 + j * 1.7 + k)
        p.p([(-0.30 + 0.12 * j, 0.44), (-0.14 + 0.12 * j, 0.44), (-0.20 + 0.10 * j + a, 0.98 - 0.09 * abs(j - 2) + a)], (RED, ORANGE)[j % 2])
    p.b(0, 0.38, 0.33, RED)
    p.b(0, 0.35, 0.26, ORANGE)
    p.b(0, 0.32, 0.17 + 0.02 * math.sin(t * 10 + k), GOLD)
    p.b(0, 0.30, 0.08, WHITE)


def chicken(im, x, y, h, t, k):
    """A dancing chicken; it bawks and flaps."""
    s, c = math.sin(t * 8 + k * math.pi), (WHITE, (255, 215, 90), (255, 160, 110))[k % 3]
    p = Pen(im, x, y, h, 9 * s, -1 if k % 2 else 1)
    for o in (-1, 1):
        p.l((o * 0.09, 0.22), (o * 0.11, 0.04 + 0.05 * max(0, o * s)), ORANGE, 0.045)
        p.l((o * 0.11 - 0.05, 0.03 + 0.05 * max(0, o * s)), (o * 0.11 + 0.08, 0.03 + 0.05 * max(0, o * s)), ORANGE, 0.04)
    for j, d in enumerate((RED, ORANGE, GOLD)):
        p.o(-0.32, 0.46 + 0.10 * j, 0.15, 0.06, d, 150 - 22 * j)
    p.o(0, 0.36, 0.29, 0.22, c)
    p.o(0.13, 0.60, 0.13, 0.22, c, -14)
    p.b(0.17, 0.78, 0.13, c)
    for j in range(3):
        p.b(0.09 + 0.07 * j, 0.92, 0.05, RED)
    m = 0.05 * sings(t + k * 0.4, 12)
    p.p([(0.28, 0.82 + m), (0.44, 0.78 + m), (0.28, 0.76)], ORANGE)
    p.p([(0.28, 0.77), (0.41, 0.74 - m), (0.28, 0.72 - m)], (255, 170, 60))
    p.b(0.29, 0.67, 0.045, RED)
    p.e(0.20, 0.81, 0.042, 1)
    p.o(-0.06, 0.38 + 0.05 * s, 0.17, 0.10, (150, 205, 255) if k % 3 == 0 else WHITE, 18 * s)


def discoball(im, x, y, h, t, k):
    p = Pen(im, x, y, h)
    p.l((0, 0.84), (0, 1.0), WHITE, 0.03)
    p.b(0, 0.48, 0.37, (110, 130, 220))
    n = int(t * 5)
    for i in range(-3, 4):
        v = 0.48 + 0.10 * i
        a = math.sqrt(max(0, 0.36 ** 2 - (v - 0.48) ** 2))
        m = max(2, int(a / 0.055))
        for j in range(m):
            u = -a + 2 * a * (j + 0.5) / m
            c = (WHITE, (170, 200, 255), PINK, (120, 235, 240), (200, 180, 255), GOLD)[(j * 5 + i * 3 + n + k) % 6]
            p.r(u - 0.8 * a / m, v - 0.036, u + 0.8 * a / m, v + 0.036, c)


def boombox(im, x, y, h, t, k):
    p, c, b = Pen(im, x, y, h, 3 * math.sin(t * 6 + k)), (RED, BLUE, PURPLE)[k % 3], 0.03 * sings(t + k * 0.2, 12)
    p.l((-0.30, 0.72), (-0.30, 0.86), WHITE, 0.04)
    p.l((0.30, 0.72), (0.30, 0.86), WHITE, 0.04)
    p.l((-0.30, 0.86), (0.30, 0.86), WHITE, 0.04)
    p.r(-0.50, 0.12, 0.50, 0.72, c)
    for o in (-1, 1):
        p.b(o * 0.27, 0.38, 0.19, WHITE)
        p.b(o * 0.27, 0.38, 0.14 + b, (70, 90, 200))
        p.b(o * 0.27, 0.38, 0.06 + b, GOLD)
    for j in range(5):
        a = 0.05 + 0.10 * abs(math.sin(t * 7 + j * 1.3 + k))
        p.r(-0.13 + 0.055 * j, 0.55, -0.09 + 0.055 * j, 0.55 + a, (GREEN, GOLD, RED)[j // 2])


def harp(im, x, y, h, t, k):
    p = Pen(im, x, y, h, 4 * math.sin(t * 2 + k))
    for j in range(6):
        u = -0.20 + 0.075 * j
        p.l((u + 0.012 * math.sin(t * 22 + j), 0.80 - 0.02 * j), (u + 0.02, 0.18 + 0.045 * j), (WHITE, ICE)[j % 2], 0.018)
    for a, b in (((-0.28, 0.10), (-0.28, 0.90)), ((-0.28, 0.90), (-0.06, 0.80)), ((-0.06, 0.80), (0.14, 0.72)), ((0.14, 0.72), (0.32, 0.84)), ((0.32, 0.84), (0.10, 0.36)), ((0.10, 0.36), (-0.28, 0.10))):
        p.l(a, b, GOLD, 0.07)
    p.b(-0.28, 0.92, 0.06, (255, 235, 150))


def balloonsign(im, x, y, h, t, k):
    """A bunch of three balloons."""
    p = Pen(im, x, y, h, 5 * math.sin(t * 2 + k))
    for j, (u, v) in enumerate(((-0.22, 0.68), (0.22, 0.70), (0, 0.80))):
        p.l((0, 0.05), (u, v - 0.16), WHITE, 0.018)
        c = FIVE[(j + k) % 5]
        p.o(u, v, 0.155, 0.19, c)
        p.o(u - 0.05, v + 0.07, 0.03, 0.05, WHITE)


def cheers(im, x, y, h, t, k):
    """Two glasses that touch, with bubbles."""
    a = 0.05 * max(0, math.sin(t * 5 + k))
    for o in (-1, 1):
        p = Pen(im, x + o * h * (0.17 + a), y, h, o * 13)
        p.p([(-0.10, 0.90), (0.10, 0.90), (0.06, 0.42), (-0.06, 0.42)], (190, 215, 255))
        p.p([(-0.09, 0.80), (0.09, 0.80), (0.05, 0.45), (-0.05, 0.45)], GOLD)
        p.l((0, 0.42), (0, 0.10), WHITE, 0.035)
        p.o(0, 0.09, 0.11, 0.03, WHITE)
        for j in range(3):
            p.b(0.03 * math.sin(j * 3 + k), 0.50 + 0.30 * ((t * 0.8 + j * 0.33) % 1), 0.016, WHITE)


def number2(im, x, y, h, t, k):
    number(im, x, y, h, t, k, "2")


def number_dollar(im, x, y, h, t, k):
    """A gold coin that turns."""
    p, a = Pen(im, x, y, h), 0.12 + 0.28 * abs(math.cos(t * 2.4 + k))
    p.o(0, 0.5, a, 0.40, GOLD)
    p.o(0, 0.5, a * 0.78, 0.32, (255, 235, 140))
    p.star(0, 0.5, 0.20 * a / 0.4, (240, 150, 20))


def globe(im, x, y, h, t, k):
    p = Pen(im, x, y, h, 10)
    p.b(0, 0.5, 0.42, (40, 120, 240))
    for j in range(4):
        u = ((t * 0.18 + j * 0.27 + k * 0.1) % 1) * 2 - 1
        a = math.sqrt(max(0.0, 1 - u * u))
        p.o(u * 0.36, 0.5 + (0.16, -0.12, 0.06, -0.2)[j], 0.13 * a, 0.10, (70, 205, 100))
    p.o(-0.15, 0.68, 0.06, 0.04, WHITE)


def lovephone(im, x, y, h, t, k):
    """A phone for songs that are not about Christmas: hearts and messages."""
    p, n = Pen(im, x, y, h, 3 * math.sin(t * 2 + k)), int(t * 0.8 + k)
    p.r(-0.27, 0.04, 0.27, 0.98, (PINK, PURPLE, (60, 190, 200))[k % 3])
    p.r(-0.22, 0.14, 0.22, 0.90, (225, 240, 255))
    p.b(0, 0.09, 0.03, WHITE)
    for j in range(3):
        if (n + 3) % 4 >= j:
            u = -0.05 if j % 2 else 0.05
            p.r(u - 0.13, 0.70 - 0.17 * j, u + 0.13, 0.82 - 0.17 * j, ((90, 170, 255), (190, 150, 255))[j % 2])
    _heart(p, 0, 0.25, 0.08, RED)


def number3(im, x, y, h, t, k):
    number(im, x, y, h, t, k, "3")


def train(im, x, y, h, t, k):
    """A steam engine; every other one is a wagon with presents."""
    p, c = Pen(im, x, y, h), (RED, GREEN, BLUE)[k % 3]
    if k % 2:
        p.r(-0.44, 0.20, 0.44, 0.50, c)
        for j, g in enumerate((GOLD, PINK, WHITE)):
            p.r(-0.36 + 0.26 * j, 0.50, -0.14 + 0.26 * j, 0.72, g)
            p.r(-0.27 + 0.26 * j, 0.50, -0.23 + 0.26 * j, 0.72, RED)
    else:
        p.r(-0.44, 0.20, -0.10, 0.78, c)
        p.r(-0.36, 0.52, -0.18, 0.70, (255, 230, 130))
        p.r(-0.48, 0.76, -0.06, 0.84, GOLD)
        p.r(-0.10, 0.20, 0.36, 0.54, c)
        p.b(0.36, 0.37, 0.17, GOLD)
        p.r(0.16, 0.52, 0.27, 0.74, (120, 135, 220))
        for j in range(3):
            d = (t * 0.8 + j / 3) % 1
            p.b(0.21 - 0.30 * d, 0.80 + 0.26 * d, 0.05 + 0.06 * d, WHITE, 0.9 - 0.4 * d)
    for u in (-0.30, 0.0, 0.28):
        p.b(u, 0.13, 0.12, (150, 165, 230))
        p.l((u, 0.13), (u + 0.09 * math.cos(-t * 6), 0.13 + 0.09 * math.sin(-t * 6)), WHITE, 0.03)


def cat(im, x, y, h, t, k):
    """A cat in a Christmas shirt."""
    c = ((255, 160, 60), (170, 185, 230), (245, 240, 235))[k % 3]
    p = Pen(im, x, y, h, 4 * math.sin(t * 4 + k))
    p.l((0.22, 0.14), (0.42, 0.34 + 0.08 * math.sin(t * 5 + k)), c, 0.07)
    p.o(0, 0.25, 0.25, 0.24, c)
    p.r(-0.21, 0.16, 0.21, 0.38, (RED, GREEN, BLUE)[k % 3])
    p.star(0, 0.27, 0.08, WHITE)
    for o in (-1, 1):
        p.p([(o * 0.06, 0.78), (o * 0.25, 0.70), (o * 0.23, 0.98)], c)
        p.p([(o * 0.12, 0.80), (o * 0.21, 0.76), (o * 0.205, 0.90)], PINK)
    p.o(0, 0.62, 0.27, 0.21, c)
    for o in (-1, 1):
        p.e(o * 0.11, 0.66, 0.06, math.sin(t), (40, 160, 90))
        for v in (0.55, 0.60):
            p.l((o * 0.16, v), (o * 0.36, v + 0.02), WHITE, 0.018)
    p.b(0, 0.58, 0.03, PINK)
    p.s(0, 0.55, 0.11, RED, sings(t + k * 0.4, 7))


def bolt(im, x, y, h, t, k):
    """Lightning: a soft flicker, no strobe."""
    p, c = Pen(im, x, y, h, 5 * math.sin(t * 7 + k)), (GOLD, (120, 200, 255), RED)[k % 3]
    p.p([(0.12, 1.0), (-0.26, 0.46), (-0.04, 0.46), (-0.16, 0.0), (0.28, 0.60), (0.05, 0.60), (0.26, 1.0)], c, 0.85 + 0.15 * math.sin(t * 9 + k * 2))


def cocoa(im, x, y, h, t, k):
    """A steaming mug with marshmallows."""
    p, c = Pen(im, x, y, h, 3 * math.sin(t * 2 + k)), (RED, GREEN, BLUE)[k % 3]
    p.ring(0.30, 0.34, 0.14, c, 0.07)
    p.r(-0.28, 0.08, 0.28, 0.58, c)
    p.o(0, 0.58, 0.28, 0.07, (170, 95, 50))
    for u, v in ((-0.12, 0.60), (0.03, 0.62), (0.15, 0.59)):
        p.r(u - 0.055, v - 0.02, u + 0.055, v + 0.07, WHITE)
    p.star(0, 0.32, 0.12, WHITE)
    for j in range(2):
        for q in range(4):
            p.b(-0.10 + 0.20 * j + 0.04 * math.sin(t * 3 + q * 1.3 + j), 0.72 + 0.07 * q, 0.022, (200, 215, 255))


def manger(im, x, y, h, t, k):
    p = Pen(im, x, y, h)
    a = 0.75 + 0.25 * math.sin(t * 2 + k)
    p.star(0, 0.88, 0.13, (255, 235, 140), 6 * math.sin(t + k))
    for j in range(5):
        p.l((0.09 * (j - 2), 0.66), (0.15 * (j - 2), 0.56), (255, 235, 140), 0.022, a)
    p.l((-0.30, 0.02), (0.22, 0.30), (190, 120, 60), 0.07)
    p.l((0.30, 0.02), (-0.22, 0.30), (190, 120, 60), 0.07)
    p.p([(-0.40, 0.42), (0.40, 0.42), (0.28, 0.20), (-0.28, 0.20)], (215, 145, 75))
    p.o(0, 0.42, 0.38, 0.08, (255, 215, 110))
    p.o(0.06, 0.47, 0.24, 0.08, WHITE)
    p.b(-0.20, 0.49, 0.095, SKIN)
    p.e(-0.17, 0.50, 0.022, 0)


def lamb(im, x, y, h, t, k):
    p, s = Pen(im, x, y, h, 3 * math.sin(t * 3 + k)), math.sin(t * 5 + k)
    for u in (-0.20, -0.08, 0.10, 0.20):
        p.l((u, 0.28), (u + 0.02 * s, 0.03), (150, 160, 215), 0.06)
    for u, v in ((-0.24, 0.42), (-0.12, 0.52), (0.04, 0.53), (0.16, 0.44), (0.05, 0.34), (-0.12, 0.33)):
        p.b(u, v, 0.15, WHITE)
    p.o(0.30, 0.56, 0.12, 0.15, (175, 185, 235))
    p.b(0.27, 0.70, 0.08, WHITE)
    p.o(0.17, 0.62, 0.08, 0.035, (150, 160, 215), 20)
    p.e(0.33, 0.60, 0.035, 1)


def tent(im, x, y, h, t, k):
    """A striped circus tent with a waving flag."""
    p = Pen(im, x, y, h)
    q = [(-0.42, 0.44), (-0.25, 0.44), (-0.08, 0.44), (0.08, 0.44), (0.25, 0.44), (0.42, 0.44)]
    c = ((RED, WHITE), (BLUE, GOLD), (PURPLE, WHITE))[k % 3]
    for j in range(5):
        p.p([(0, 0.84), q[j], q[j + 1]], c[j % 2])
        p.r(-0.36 + 0.144 * j, 0.0, -0.216 + 0.144 * j, 0.42, c[j % 2])
    p.p([(-0.10, 0.0), (0.10, 0.0), (0, 0.32)], (255, 225, 120))
    for j in range(6):
        p.b(-0.42 + 0.168 * j, 0.43, 0.035, GOLD if (int(t * 4) + j) % 2 else WHITE)
    p.l((0, 0.84), (0, 1.0), WHITE, 0.025)
    p.p([(0, 1.0), (0.17, 0.95 + 0.03 * math.sin(t * 6 + k)), (0, 0.90)], GOLD)


def violin(im, x, y, h, t, k):
    p = Pen(im, x, y, h, -24 + 4 * math.sin(t * 3 + k))
    c = ((205, 105, 45), (225, 130, 50))[k % 2]
    p.l((0, 0.52), (0, 0.94), (150, 85, 45), 0.055)
    p.b(0, 0.96, 0.045, GOLD)
    p.o(0, 0.20, 0.20, 0.17, c)
    p.o(0, 0.46, 0.155, 0.13, c)
    p.r(-0.10, 0.24, 0.10, 0.44, c)
    for u in (-0.02, 0.02):
        p.l((u, 0.14), (u, 0.90), WHITE, 0.014)
    b = 0.12 * math.sin(t * 6 + k)
    p.l((-0.40 + b, 0.24), (0.44 + b, 0.40), WHITE, 0.03)


def snowglobe(im, x, y, h, t, k):
    p = Pen(im, x, y, h, 5 * math.sin(t * 5 + k))
    p.b(0, 0.58, 0.38, (120, 180, 245))
    p.b(0, 0.58, 0.345, (30, 60, 170))
    p.o(0, 0.34, 0.27, 0.09, WHITE)
    p.p([(-0.14, 0.38), (0.14, 0.38), (0, 0.62)], GREEN)
    p.p([(-0.10, 0.52), (0.10, 0.52), (0, 0.74)], GREEN)
    p.star(0, 0.75, 0.05, GOLD)
    for j in range(12):
        a, q = j * 2.4, (t * 0.5 + j * 0.37) % 1
        p.b(0.27 * math.sin(a + t * 0.8), 0.86 - 0.5 * q, 0.016, WHITE)
    p.p([(-0.30, 0.02), (0.30, 0.02), (0.24, 0.24), (-0.24, 0.24)], (RED, GREEN, PURPLE)[k % 3])
    p.r(-0.26, 0.17, 0.26, 0.21, GOLD)


def toque(im, x, y, h, t, k):
    """A winter hat with a bobble."""
    p, c = Pen(im, x, y, h, 7 * math.sin(t * 4 + k)), ((RED, WHITE), (BLUE, GOLD), (GREEN, WHITE))[k % 3]
    p.p([(-0.32, 0.20), (0.32, 0.20), (0.28, 0.56), (0.16, 0.76), (-0.16, 0.76), (-0.28, 0.56)], c[0])
    p.r(-0.30, 0.42, 0.30, 0.52, c[1])
    p.r(-0.36, 0.12, 0.36, 0.32, c[1])
    p.b(0, 0.86, 0.12, c[1])


def donut(im, x, y, h, t, k):
    p = Pen(im, x, y, h, 20 * math.sin(t * 1.5 + k))
    p.ring(0, 0.5, 0.29, (215, 145, 70), 0.24)
    p.ring(0, 0.51, 0.29, (PINK, (150, 85, 45), WHITE)[k % 3], 0.17)
    for j in range(10):
        a = j * 0.63
        p.b(0.29 * math.cos(a) + 0.03 * math.sin(j * 5), 0.51 + 0.29 * math.sin(a), 0.022, FIVE[j % 5])


def witchhat(im, x, y, h, t, k):
    """A pointed hat in lit greens and purples, with a buckle."""
    p, s, c = Pen(im, x, y, h, 4 * math.sin(t * 2.4 + k)), 0.05 * math.sin(t * 3 + k), ((60, 190, 90), (150, 80, 235))[k % 2]
    p.p([(-0.24, 0.20), (0.24, 0.20), (0.14, 0.60), (0.20 + s, 0.96), (-0.02, 0.76), (-0.14, 0.56)], c)
    p.o(0, 0.18, 0.46, 0.09, c)
    p.r(-0.235, 0.21, 0.235, 0.32, GOLD)
    p.r(-0.07, 0.20, 0.07, 0.33, WHITE)


def jukebox(im, x, y, h, t, k):
    p, n = Pen(im, x, y, h), int(t * 4 + k)
    for j, c in enumerate((RED, GOLD, (60, 210, 230))):
        r = 0.34 - 0.06 * j
        p.b(0, 0.62, r, (RED, GOLD, (60, 210, 230), PINK)[(j + n) % 4])
        p.r(-r, 0.06, r, 0.62, (RED, GOLD, (60, 210, 230), PINK)[(j + n) % 4])
    p.b(0, 0.62, 0.16, (70, 60, 190))
    p.b(0, 0.62, 0.12, WHITE)
    p.b(0, 0.62, 0.05, RED)
    p.l((0, 0.62), (0.11 * math.cos(-t * 4), 0.62 + 0.11 * math.sin(-t * 4)), (90, 110, 220), 0.02)
    for j in range(5):
        p.r(-0.16 + 0.07 * j, 0.12, -0.12 + 0.07 * j, 0.20 + 0.20 * abs(math.sin(t * 6 + j * 1.2)), (110, 60, 220))


def shoe(im, x, y, h, t, k):
    """A dancing shoe that taps."""
    c = (RED, (60, 160, 255), GOLD)[k % 3]
    p = Pen(im, x, y, h, 12 * max(0.0, math.sin(t * 7 + k)), -1 if k % 2 else 1)
    p.p([(-0.36, 0.20), (0.44, 0.20), (0.42, 0.36), (0.12, 0.46), (-0.02, 0.74), (-0.36, 0.74)], c)
    p.r(-0.38, 0.12, 0.46, 0.21, WHITE)
    for j in range(3):
        p.l((-0.04 + 0.07 * j, 0.62 - 0.08 * j), (0.08 + 0.07 * j, 0.68 - 0.08 * j), WHITE, 0.03)
    p.star(-0.20, 0.48, 0.09, WHITE)


def sunglasses(im, x, y, h, t, k):
    p, c = Pen(im, x, y, h, 6 * math.sin(t * 3 + k)), (PINK, GOLD, (60, 210, 230))[k % 3]
    for o in (-1, 1):
        p.o(o * 0.24, 0.48, 0.22, 0.18, c)
        p.o(o * 0.24, 0.48, 0.165, 0.13, (60, 90, 220))
        p.l((o * 0.24 - 0.08, 0.46), (o * 0.24 + 0.02, 0.56), WHITE, 0.03)
        p.l((o * 0.44, 0.54), (o * 0.50, 0.60), c, 0.05)
    p.l((-0.06, 0.52), (0.06, 0.52), c, 0.05)


def seawave(im, x, y, h, t, k):
    """A curling sea wave with a foam edge."""
    p, c = Pen(im, x, y, h, 5 * math.sin(t * 2.2 + k)), ((40, 130, 235), (30, 180, 220))[k % 2]
    top = [(-0.48, 0.12), (-0.34, 0.34), (-0.20, 0.62), (0.00, 0.82), (0.22, 0.84), (0.38, 0.70), (0.40, 0.54)]
    p.p(top + [(0.28, 0.62), (0.14, 0.62), (0.06, 0.48), (0.10, 0.32), (0.24, 0.20), (0.50, 0.12)], c)
    for a, b in zip(top, top[1:]):
        p.l(a, b, WHITE, 0.06)
    for j, (u, v) in enumerate(((0.40, 0.50), (0.32, 0.56), (0.46, 0.60))):
        p.b(u, v + 0.02 * math.sin(t * 5 + j), 0.055, WHITE)
    p.l((-0.24, 0.26), (-0.06, 0.58), (150, 220, 255), 0.04)
    p.l((-0.06, 0.22), (0.02, 0.36), (150, 220, 255), 0.04)


def firefly(im, x, y, h, t, k):
    """A firefly whose tail glows and dims."""
    g = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 2.6 + k * 1.7))
    p = Pen(im, x, y + h * 0.05 * math.sin(t * 2 + k), h, 10 * math.sin(t * 1.4 + k), -1 if k % 2 else 1)
    p.b(-0.20, 0.36, 0.14 + 0.14 * g, (170, 200, 40), 0.75)
    for o, w in ((-1, 0.10), (1, 0.16)):
        p.o(-0.04 + o * 0.07, 0.72, 0.09, 0.22 + 0.03 * math.sin(t * 22 + o), (170, 225, 255), o * 24 + 10)
    p.o(-0.20, 0.38, 0.19, 0.15, (255, 240, 70), 18, 0.6 + 0.4 * g)
    p.o(0.03, 0.48, 0.16, 0.12, (225, 110, 60), 18)
    p.b(0.24, 0.58, 0.14, (255, 160, 80))
    p.e(0.29, 0.61, 0.065, 0.4)
    p.l((0.24, 0.70), (0.20, 0.88), (255, 200, 110), 0.03)
    p.l((0.30, 0.70), (0.38, 0.86), (255, 200, 110), 0.03)


def lollipop(im, x, y, h, t, k):
    p, c = Pen(im, x, y, h, 7 * math.sin(t * 2.4 + k)), (PINK, (90, 220, 255), GOLD)[k % 3]
    p.l((0, 0.02), (0, 0.46), WHITE, 0.07)
    p.b(0, 0.66, 0.31, c)
    q = [(r * math.cos(a), 0.66 + r * math.sin(a)) for r, a in zip(np.linspace(0.02, 0.27, 26), np.linspace(0, 12, 26) - t * 1.5)]
    for a, b in zip(q, q[1:]):
        p.l(a, b, WHITE, 0.06)


def boot(im, x, y, h, t, k):
    """A cowboy boot that taps its toe."""
    a, b = (((215, 105, 45), GOLD), ((225, 50, 60), WHITE), ((60, 140, 235), GOLD))[k % 3]
    p = Pen(im, x, y, h, 8 * max(0.0, math.sin(t * 6 + k)), -1 if k % 2 else 1)
    p.p([(-0.26, 0.98), (-0.13, 0.90), (0.00, 0.98), (0.10, 0.96), (0.10, 0.46), (0.26, 0.34), (0.46, 0.24), (0.48, 0.12), (-0.24, 0.12), (-0.26, 0.40)], a)
    p.r(-0.28, 0.02, -0.10, 0.14, b)
    p.p([(-0.12, 0.14), (0.50, 0.14), (0.48, 0.07), (0.06, 0.07)], b)
    p.l((-0.26, 0.95), (-0.13, 0.87), b, 0.05)
    p.l((-0.13, 0.87), (0.09, 0.94), b, 0.05)
    p.star(-0.08, 0.62, 0.12, b)


def lonestar(im, x, y, h, t, k):
    """The flag with one star, waving on its pole."""
    p, n = Pen(im, x, y, h), 12
    p.l((-0.46, 0.02), (-0.46, 0.96), GOLD, 0.05)
    p.b(-0.46, 0.98, 0.045, GOLD)
    w = lambda u: 0.035 * (u + 0.44) * 1.6 * math.sin(u * 7 - t * 5 + k)                                           # noqa: E731
    for j in range(n):
        u, v = -0.44 + 0.94 * j / n, -0.44 + 0.94 * (j + 1) / n + 0.004
        for lo, hi, col in (((0.36, 0.92, (40, 80, 220)),) if j < n // 3 else ((0.64, 0.92, WHITE), (0.36, 0.64, (225, 35, 50)))):
            p.p([(u, lo + w(u)), (v, lo + w(v)), (v, hi + w(v)), (u, hi + w(u))], col)
    p.star(-0.285, 0.64 + w(-0.285), 0.12, WHITE)


def fastcar(im, x, y, h, t, k):
    """A long coupe with its headlight on."""
    p, c = Pen(im, x, y, h * 1.15), (RED, (60, 150, 255), GOLD, (60, 210, 170))[k % 4]
    p.p([(0.46, 0.27), (0.80, 0.36), (0.80, 0.12), (0.46, 0.21)], (255, 240, 150), 0.7)
    p.p([(-0.50, 0.13), (0.50, 0.13), (0.50, 0.28), (0.20, 0.35), (0.04, 0.52), (-0.24, 0.52), (-0.38, 0.35), (-0.50, 0.33)], c)
    p.p([(0.01, 0.48), (0.13, 0.35), (-0.07, 0.35), (-0.07, 0.48)], (190, 235, 255))
    p.p([(-0.11, 0.48), (-0.11, 0.35), (-0.32, 0.35), (-0.22, 0.48)], (190, 235, 255))
    p.r(-0.44, 0.21, 0.44, 0.245, WHITE)
    p.b(0.47, 0.24, 0.04, WHITE)
    p.r(-0.51, 0.23, -0.46, 0.31, (255, 70, 60))
    for u in (-0.28, 0.29):
        p.b(u, 0.12, 0.11, (90, 100, 160))
        p.b(u, 0.12, 0.06, WHITE)
        p.l((u - 0.07 * math.cos(-t * 12), 0.12 - 0.07 * math.sin(-t * 12)), (u + 0.07 * math.cos(-t * 12), 0.12 + 0.07 * math.sin(-t * 12)), (90, 100, 160), 0.03)


def cart(im, x, y, h, t, k):
    """A full shopping cart."""
    p = Pen(im, x, y, h, 3 * math.sin(t * 3 + k))
    for j, g in enumerate(((255, 150, 40), (90, 210, 90), RED, (255, 230, 120))):
        p.r(-0.22 + 0.15 * j, 0.58, -0.09 + 0.15 * j, (0.82, 0.74, 0.88, 0.70)[(j + k) % 4], g)
    p.p([(-0.32, 0.64), (0.44, 0.64), (0.34, 0.30), (-0.22, 0.30)], (80, 170, 250))
    for j in range(4):
        p.l((-0.17 + 0.15 * j, 0.62), (-0.13 + 0.13 * j, 0.32), WHITE, 0.025)
    p.l((-0.28, 0.47), (0.39, 0.47), WHITE, 0.025)
    p.l((-0.46, 0.76), (-0.31, 0.72), RED, 0.06)
    p.l((-0.32, 0.72), (-0.18, 0.18), (190, 215, 255), 0.05)
    p.l((-0.18, 0.18), (0.32, 0.18), (190, 215, 255), 0.05)
    for u in (-0.14, 0.28):
        p.b(u, 0.09, 0.075, GOLD)


def home(im, x, y, h, t, k):
    """A house with a red roof, no snow."""
    p, c = Pen(im, x, y, h), ((255, 215, 140), (140, 200, 255), (170, 225, 150))[k % 3]
    p.r(0.18, 0.60, 0.29, 0.90, (200, 90, 60))
    p.r(-0.34, 0, 0.34, 0.52, c)
    p.p([(-0.44, 0.50), (0.44, 0.50), (0, 0.92)], (225, 60, 50))
    for o in (-1, 1):
        p.r(o * 0.21 - 0.08, 0.20, o * 0.21 + 0.08, 0.38, WHITE)
        p.r(o * 0.21 - 0.06, 0.22, o * 0.21 + 0.06, 0.36, (255, 190, 50))
    p.r(-0.075, 0, 0.075, 0.30, (120, 80, 200))


def w_city(t, c):
    """A city at night sliding past, windows lit."""
    out = np.zeros((HH, HW, 3), np.float32) + rgb((16, 20, 74))
    out += np.clip(1 - UP, 0, 1)[..., None] * rgb((110, 40, 110)) * 0.6
    for n, (wide, sp, dim) in enumerate(((27, 3, 0.55), (36, 9, 1.0))):
        u = (XX + t * sp) / wide + 40 * n
        i = np.floor(u).astype(int)
        top = 0.42 + 0.46 * np.mod(i * 0.618 + 0.3 * n, 1) - 0.16 * n
        body = (UP < top) & (np.mod(u, 1) > 0.05)
        pal = np.array([rgb(q) for q in ((44, 54, 130), (70, 50, 130), (34, 74, 130))])
        out = np.where(body[..., None], pal[i % 3] * dim, out)
        a, b = np.mod(u, 1) * 4, YY / 7.5
        lit = np.mod(np.sin((i * 4 + np.floor(a)) * 12.9 + np.floor(b) * 78.2) * 43758.5, 1) > 0.45
        pane = body & lit & (np.abs(np.mod(a, 1) - 0.5) < 0.3) & (np.abs(np.mod(b, 1) - 0.5) < 0.3) & (UP < top - 0.05)
        out = np.where(pane[..., None], rgb((255, 206, 96)) * (0.5 + 0.5 * n), out)
    return out


def r_road(t, c):
    """A road rushing by under the cars."""
    out = rgb((56, 66, 118)) * (0.8 + 0.3 * FINE[HS:, :, None])
    out = np.where((np.abs(RY - 146) < 1.8)[..., None], rgb((235, 240, 255)), out)
    dash = (np.abs(RY - 131) < 2.4) & (np.mod((RX + t * 70) / 48, 1) < 0.55)
    return np.where(dash[..., None], rgb((255, 206, 60)), out)


def candle(im, x, y, h, t, k):
    """A plain church candle with a holder; the flame flickers."""
    p, w = Pen(im, x, y, h), 0.02 * math.sin(t * 9 + k * 2)
    p.o(0, 0.08, 0.27, 0.07, GOLD)
    p.r(-0.12, 0.08, 0.12, 0.60, (255, 244, 220))
    p.r(0.04, 0.08, 0.12, 0.60, (235, 205, 160))
    p.l((0, 0.60), (0, 0.67), (150, 90, 50), 0.03)
    p.p([(-0.10, 0.75), (0.10, 0.75), (w, 1.02)], ORANGE)
    p.b(0, 0.74, 0.10, ORANGE)
    p.b(0, 0.73, 0.055, (255, 245, 150))


def church(im, x, y, h, t, k):
    """A small church with lit windows; the bell in the tower swings."""
    p, a = Pen(im, x, y, h), 0.5 * math.sin(t * 4 + k)
    p.r(-0.12, 0.04, 0.44, 0.42, (225, 205, 180))
    p.p([(-0.16, 0.42), (0.48, 0.42), (0.36, 0.60), (-0.10, 0.60)], (215, 70, 60))
    p.r(-0.40, 0.04, -0.10, 0.70, (245, 230, 205))
    p.p([(-0.44, 0.70), (-0.06, 0.70), (-0.25, 0.93)], (215, 70, 60))
    p.l((-0.25, 0.91), (-0.25, 1.04), GOLD, 0.035)
    p.l((-0.30, 0.99), (-0.20, 0.99), GOLD, 0.035)
    p.r(-0.35, 0.46, -0.15, 0.68, (70, 90, 190))
    u, v = -0.25 + 0.08 * math.sin(a), 0.66 - 0.10 * math.cos(a)
    p.l((-0.25, 0.67), (u, v), GOLD, 0.03)
    p.b(u, v, 0.065, GOLD)
    p.r(-0.31, 0.04, -0.19, 0.26, (150, 85, 45))
    for j in range(3):
        p.o(0.02 + 0.15 * j, 0.23, 0.045, 0.10, (255, 215, 90))


def wizardhat(im, x, y, h, t, k):
    """A tall pointed blue hat with stars."""
    p, s = Pen(im, x, y, h, 4 * math.sin(t * 2 + k)), 0.04 * math.sin(t * 3 + k)
    p.p([(-0.30, 0.12), (0.30, 0.12), (0.12, 0.66), (0.10 + s, 0.98), (-0.13, 0.62)], (60, 90, 240))
    p.o(0, 0.12, 0.34, 0.07, (100, 140, 255))
    p.star(-0.10, 0.30, 0.10, GOLD, t * 40)
    p.star(0.12, 0.42, 0.075, WHITE, -t * 40)
    p.star(-0.02, 0.62, 0.06, GOLD, t * 40)


# ---- "That Time Of Year": the Advent calendar of the garage door, same doors at the same moments (adv_common.DOORS)
import adv_common as A  # noqa: E402
from projection_cast import GOLD, GREEN, ORANGE, WHITE, ball, box, poly  # noqa: E402


@lru_cache(None)
def _adv(kind, name, v):
    """The song's own pixel art, 48 high, as a float picture."""
    im = A.item_im(name, 48, v) if kind == "item" else A.pip_im(48, v, name)
    return np.asarray(im, np.float32) / 255


def _advbeat(t):
    return max(0, int(np.searchsorted(SONG["beats"], t)) - 1)


def _advleaf(im, x, y, h, n, f, room, glow=1.0):
    """One door: gold frame, lit room, two leaves that fold back; f 0 shut .. 1 open, n its number."""
    w = h * 0.52
    box(im, x - w, y, x + w, y + h, GOLD)
    a, lo, hi = w * 0.90, y + h * 0.05, y + h * 0.95
    box(im, x - a, lo, x + a, hi, tuple(int(c * 0.8 + 30) for c in room))
    for o in (-1, 1):
        u = a * (1 - f)                                              # the leaf's free edge moves to the frame and past it
        if f < 0.97:
            box(im, min(x + o * a, x + o * (a - u)), lo, max(x + o * a, x + o * (a - u)), hi, tuple(int(c * glow) for c in (222, 48, 34)))
            for v in (0.12, 0.54):
                m, q = x + o * (a - u / 2), u * 0.30
                box(im, m - q, y + h * v, m + q, y + h * (v + 0.32), tuple(int(c * glow) for c in (255, 110, 60)))
            ball(im, x + o * (a - u * 0.88), y + h * 0.48, h * 0.03, GOLD)
        s = h * 0.13 * f                                             # folded back beside the frame
        if s > 0.3:
            poly(im, [(x + o * w, y), (x + o * (w + s), y - h * 0.03), (x + o * (w + s), y + h * 1.03), (x + o * w, y + h)], (222, 48, 34))
    if f < 0.05 and h > 30:
        ball(im, x, y + h * 0.5, h * 0.27, GOLD)
        ball(im, x, y + h * 0.5, h * 0.235, (110, 0, 120))
        q = 5.0 * len(str(n))
        word(im, str(n), x - q, x + q, round(y + h * 0.5 - 6.5), round(y + h * 0.5 + 6.5), 1.0, WHITE, (110, 0, 120))


def advdoor(im, x, y, h, t, k):
    """Odd doors open on the left piece of siding, even ones on the right."""
    t -= k * 0.5
    y = 157
    if t > 46:                                                       # the doors stay put when the scene behind them changes
        h = 44
    mine = [(s, n, i + 1) for i, (s, n) in enumerate(A.DOORS[:23]) if i % 2 == k % 2]
    now = max([j for j, v in enumerate(mine) if v[0] - 0.55 <= t], default=0)
    s, name, n = mine[now]
    f = ease((t - s) / 0.35)
    _advleaf(im, x, y, h, n, f, A.ITEM_COL[name])
    if f > 0.4:
        g = ease((t - s - 0.12) / 0.25) * (1.12 - 0.12 * ease((t - s - 0.37) / 0.2))
        a = _adv("item", name, _advbeat(t) % 2)
        paste(im, a, x, y + h * 0.5, max(0.05, h * 0.74 * g / 48))


def advpip(im, x, y, h, t, k):
    a = _adv("pip", "cheer" if _advbeat(t) // 4 % 2 else "point", _advbeat(t) % 2)
    paste(im, a, x, y + h * 0.5, h / 48)


def advlast(im, x, y, h, t, k):
    """Door 24, shut in the night: it glows a little more each bar and starts to open into the last chorus."""
    t -= k * 0.5
    g = min(1.0, max(0.0, (t - 160.4) / 21))
    im[:] = np.maximum(im, up((shine(x, 179, 24 + 18 * g + 2 * math.sin(t * 2), (255, 190, 60), 0.35 + 0.6 * g)).astype(np.float32)))
    _advleaf(im, x, 157, h, 24, ease((t - 182.0) / 0.7), (255, 220, 120), 0.6 + 0.4 * g)


def advtree(im, x, y, h, t, k):
    paste(im, _adv("item", "tree", _advbeat(t) % 2), x, y + h * 0.5, h * 1.12 / 48)


def aditem(im, x, y, h, t, k):
    """The traditions seen so far, one after another in the row."""
    n = max(1, sum(s <= t for s, _ in A.DOORS[:23]))
    paste(im, _adv("item", A.DOORS[(k * 5 + n - 1) % n if n < 8 else (k * 5) % n][1], (_advbeat(t) + k) % 2), x, y + h * 0.5, h / 48)


def adnow(im, x, y, h, t, k):
    """What is behind the newest door, big along the roof."""
    t -= k * 0.37
    s, name = [d for d in A.DOORS[:23] if d[0] <= max(t, A.DOORS[0][0])][-1]
    f = max(0.05, ease((t - s - 0.06 * k) / 0.3)) if t > s else 1.0
    paste(im, _adv("item", name, (_advbeat(t) + k) % 2), x, y + h * 0.5, h * f / 48)


def w_calendar(t, c):
    return sky((20, 10, 80), (90, 20, 110))


def o_calendar(im, t, c):
    """All 24 doors on the bare siding, twelve a side: shut with their numbers, or open and lit."""
    late, b = t > 200, _advbeat(t)
    faces = (GREEN, (222, 48, 34), (35, 125, 220), (190, 80, 220))
    for i in range(24):
        col, r = i % 12 % 4, i % 12 // 4
        wide = 15.6 if i < 12 else 13.4
        x, y = (0.5 if i < 12 else 210) + wide * (col + 0.5), 199.5 - 17.5 * r
        q = wide * 0.46
        wink = 0.95 if (b // 2 * 7 + 3) % 24 == i else 0.55
        if late:
            box(im, x - q, y - 7.8, x + q, y + 7.8, GOLD if (b + i) % 2 else ORANGE)
            box(im, x - q + 0.9, y - 6.9, x + q - 0.9, y + 6.9, A.ITEM_COL[A.DOORS[i][1]])
            paste(im, _adv("item", A.DOORS[i][1], (b + i) % 2), x, y, 2 * (q - 1.2) / 48)
        else:
            box(im, x - q, y - 7.8, x + q, y + 7.8, tuple(int(v * wink) for v in GOLD))
            box(im, x - q + 0.9, y - 6.9, x + q - 0.9, y + 6.9, tuple(int(v * wink) for v in faces[(i * 3 + i // 4) % 4]))
            m = 1.9 * len(str(i + 1))
            word(im, str(i + 1), x - m, x + m, y - 3.6, y + 3.6, min(1.0, wink + 0.2), WHITE, (60, 0, 70))
    snow(im, t, 40 if late else 90)
