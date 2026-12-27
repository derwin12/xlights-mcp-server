"""Gene Autry 'Frosty The Snowman' (2026) - projection backdrop (user 2026-12-23): the whole story on the siding and the roof.

A snowball rolls along the roof and grows; Frosty is put together with the words (pipe, button nose, eyes, the hat), comes
alive and dances; he and his friends skate in the middle part; the sun gets hot, he runs through the village, the cop
hollers STOP, he waves goodbye; THUMP THUMP over the hills of snow. Eyes have catch lights, the hat is grey, the mouth red.
"""
from projection_kit import *  # noqa: F403

setup("Gene Autry - Frosty The Snowman (2026)", 174.0, "Gene-Autry-Frosty-The-Snowman")
BEATS, BARS = SONG["beats"], SONG["bars"]
T0 = {k: float(next(iter(said(k)), 0.0)) for k in ("frosty", "corncob", "button", "eyes", "magic", "hat", "sun", "broomstick", "stop", "goodbye", "cry")}
ALIVE, MELTY, TOWN, STOP, BYE = 38.0, 95.0, 105.6, float(([0.0, *said("stop")])[-1]), 128.4
THUMP = said("thump")
FROSTYS = said("frosty")
RED, GREEN, GOLD, ICE, BLUE = (232, 28, 40), (24, 170, 70), (255, 200, 60), (170, 220, 255), (40, 90, 220)
XMAS = [RED, GOLD, GREEN, ICE]
SKY = [(0, (18, 40, 130), (90, 150, 235)), (28, (30, 20, 110), (150, 110, 230)), (38, (20, 90, 190), (130, 210, 255)), (50, (14, 16, 90), (70, 80, 200)),
       (94, (40, 110, 220), (170, 215, 255)), (97.8, (90, 130, 230), (255, 214, 130)), (106, (18, 30, 110), (240, 140, 110)), (118, (10, 14, 74), (90, 70, 170)),
       (134, (30, 14, 90), (220, 110, 130)), (145, (16, 40, 130), (110, 170, 245)), (999, (16, 40, 130), (110, 170, 245))]
R = np.random.default_rng(6)


def c3(c, k=1.0):
    return tuple(float(v) for v in np.clip(rgb(c) * k, 0, 1))


def pt(x, y):
    return int(SX(x)), int(SY(y))


def frosty(im, x, y, h, t, parts="pnemhsab", lean=0.0, hop=0.0, wave=0.0, look=0.0, broom=False, sweat=0.0):
    """Frosty, h inches to the top of his head, standing at x, y. parts: p pipe, n nose, e eyes, m mouth, h hat, s scarf, a arms, b buttons."""
    y += hop
    rb, rm, rh = h * 0.255, h * 0.19, h * 0.155
    q = [(x, y + rb * 0.92), (x + lean * h * 0.35, y + rb * 1.75 + rm * 0.72), (x + lean * h * 0.62, y + rb * 1.75 + rm * 1.5 + rh * 0.78)]
    (bx, by), (mx, my), (hx, hy) = q
    w = max(3, int(h * 0.045 * S))
    if "a" in parts:                                                 # stick arms behind the body
        for sgn in (-1, 1):
            up_ = 0.55 + 0.35 * math.sin(t * 9 * (1 if wave else 0.5) + sgn) if (wave and sgn > 0) else 0.12 + 0.18 * math.sin(t * 5 + sgn * 1.6)
            ex, ey = mx + sgn * rm * 2.05, my + rm * (0.3 + 1.5 * up_)
            cv2.line(im, pt(mx + sgn * rm * 0.8, my), pt(ex, ey), c3((150, 90, 44)), w, cv2.LINE_AA)
            cv2.line(im, pt(mx + sgn * rm * 1.65, my + rm * (0.24 + 1.2 * up_)), pt(ex + sgn * rm * 0.1, ey - rm * 0.4), c3((150, 90, 44)), max(2, w - 2), cv2.LINE_AA)
            if broom and sgn > 0:
                cv2.line(im, pt(ex, ey - h * 0.34), pt(ex, ey + h * 0.30), c3((200, 140, 60)), w, cv2.LINE_AA)
                cv2.fillPoly(im, [np.array([pt(ex - h * 0.04, ey + h * 0.28), pt(ex + h * 0.04, ey + h * 0.28), pt(ex + h * 0.11, ey + h * 0.48), pt(ex - h * 0.11, ey + h * 0.48)], np.int32)],
                             c3((250, 200, 80)), cv2.LINE_AA)
    for (cx, cy), r in zip(q, (rb, rm, rh)):
        cv2.circle(im, pt(cx, cy), int(r * S), c3((150, 185, 235)), -1, cv2.LINE_AA)
        cv2.circle(im, pt(cx - r * 0.07, cy + r * 0.08), int(r * S * 0.90), c3((244, 250, 255)), -1, cv2.LINE_AA)
    if "b" in parts:
        for k in (-0.35, 0.25):
            cv2.circle(im, pt(mx, my + rm * k), max(2, int(h * 0.024 * S)), c3(GREEN), -1, cv2.LINE_AA)
    if "s" in parts:
        cv2.ellipse(im, pt((mx + hx) / 2, hy - rh * 0.88), (int(rh * 0.95 * S), int(rh * 0.27 * S)), 0, 0, 360, c3(RED), -1, cv2.LINE_AA)
        cv2.line(im, pt(hx + rh * 0.5, hy - rh * 0.9), pt(hx + rh * (0.9 + 0.15 * math.sin(t * 6)), hy - rh * 1.9), c3(RED), max(4, int(rh * 0.34 * S)), cv2.LINE_AA)
    ex = look * rh * 0.12
    if "e" in parts:
        blink = (t % 3.7) < 0.13
        for sgn in (-1, 1):
            c = pt(hx + sgn * rh * 0.36 + ex, hy + rh * 0.22)
            r = max(2, int(rh * 0.17 * S))
            if blink:
                cv2.line(im, (c[0] - r, c[1]), (c[0] + r, c[1]), c3((40, 50, 120)), 3, cv2.LINE_AA)
            else:
                cv2.ellipse(im, c, (r, int(r * 1.3)), 0, 0, 360, c3((36, 46, 120)), -1, cv2.LINE_AA)
                cv2.circle(im, (c[0] + r // 3, c[1] - r // 2), max(1, int(r * 0.42)), (1.0, 1.0, 1.0), -1, cv2.LINE_AA)
    if "m" in parts:
        cv2.ellipse(im, pt(hx + ex, hy - rh * 0.22), (int(rh * 0.46 * S), int(rh * 0.36 * S)), 0, 15, 165, c3(RED), max(3, int(rh * 0.11 * S)), cv2.LINE_AA)
    if "n" in parts:
        cv2.circle(im, pt(hx + ex, hy - rh * 0.02), max(3, int(rh * 0.17 * S)), c3((255, 120, 20)), -1, cv2.LINE_AA)
    if "p" in parts:
        cv2.line(im, pt(hx + rh * 0.38, hy - rh * 0.45), pt(hx + rh * 1.0, hy - rh * 0.62), c3((170, 100, 40)), max(3, int(rh * 0.11 * S)), cv2.LINE_AA)
        cv2.rectangle(im, pt(hx + rh * 0.88, hy - rh * 0.22), pt(hx + rh * 1.22, hy - rh * 0.68), c3((240, 190, 80)), -1)
    if "h" in parts:
        hat(im, hx, hy + rh * 0.62, rh)
    for k in range(int(5 * sweat)):                                  # drops while the sun is hot
        d = (t * 0.9 + k * 0.23) % 1
        cv2.circle(im, pt(hx + rh * (1.0 if k % 2 else -1.0) * (0.9 + 0.3 * d), hy + rh * 0.3 - d * h * 0.55), max(2, int(h * 0.018 * S)), c3((90, 180, 255)), -1, cv2.LINE_AA)
    return hx, hy + rh


def hat(im, x, y, r):
    """A grey silk hat with a red band."""
    cv2.ellipse(im, pt(x, y), (int(r * 1.18 * S), int(r * 0.20 * S)), 0, 0, 360, c3((104, 110, 150)), -1, cv2.LINE_AA)
    cv2.rectangle(im, pt(x - r * 0.72, y + r * 1.05), pt(x + r * 0.72, y), c3((120, 128, 170)), -1)
    cv2.rectangle(im, pt(x - r * 0.72, y + r * 0.34), pt(x + r * 0.72, y + r * 0.06), c3(RED), -1)


def sparkle(im, x, y, t, age, n=34, size=38):
    if not 0 <= age < 2.4:
        return
    r = np.random.default_rng(12)
    for k in range(n):
        a, v = r.uniform(0, math.tau), r.uniform(0.35, 1)
        d = size * v * (1 - math.exp(-age * 2.4))
        f = max(0.0, 1 - age / 2.4) * (0.6 + 0.4 * math.sin(t * 15 + k))
        c, m = pt(x + math.cos(a) * d, y + math.sin(a) * d * 0.8), int(S * 2.6 * v * max(0, f)) + 1
        for u, w in ((m, 0), (0, m)):
            cv2.line(im, (c[0] - u, c[1] - w), (c[0] + u, c[1] + w), c3((GOLD, (255, 255, 255), ICE)[k % 3]), 3, cv2.LINE_AA)


# the village: two screens of houses, scrolled while he runs
STREET = np.zeros((SPLIT, 2 * W, 4), np.float32)
_x = 10
while _x < 2 * W - 170:
    _w, _h = int(R.uniform(120, 170)), int(R.uniform(80, 120))
    _c = [(200, 60, 60), (70, 110, 210), (220, 150, 60), (60, 150, 110), (150, 80, 190)][int(R.integers(5))]
    _b = SPLIT
    cv2.rectangle(STREET, (_x, _b - _h), (_x + _w, _b), (*c3(_c, 0.75), 1.0), -1)
    cv2.fillPoly(STREET, [np.array([(_x - 12, _b - _h), (_x + _w // 2, _b - _h - 58), (_x + _w + 12, _b - _h)], np.int32)], (0.93, 0.97, 1.0, 1.0), cv2.LINE_AA)
    for _i in range(2):
        cv2.rectangle(STREET, (_x + 16 + _i * (_w - 66), _b - _h + 18), (_x + 50 + _i * (_w - 66), _b - _h + 54), (1.0, 0.85, 0.35, 1.0), -1)
    cv2.rectangle(STREET, (_x + _w // 2 - 13, _b - 44), (_x + _w // 2 + 13, _b), (*c3(RED if _c[0] < 200 else GREEN), 1.0), -1)
    _x += _w + int(R.uniform(26, 70))
HILL = [np.array([y0 + a * math.sin(x * f + p) + a * 0.5 * math.sin(x * f * 2.3 + p * 2) for x in XX[0]], np.float32) for y0, a, f, p in ((174, 7, 0.024, 1), (164, 5, 0.035, 4))]


def ground(h, t, low, ice=0.0):
    for y, c in zip(HILL, ((150, 180, 235), (205, 225, 250))):
        m = (YY < y[None]) & (YY > WALL[2] - 2)
        h[m] = rgb(c) * 0.72 + low * 0.18
    n = 0.88 + 0.12 * CURL[HS:, :, None]
    h[HS:] = (np.array((0.62, 0.76, 0.98), np.float32) * 0.85 + low * 0.12) * n
    if ice > 0:                                                      # the pond in the middle of the roof
        q = np.clip((1 - np.hypot((RX - CX) / 178, (RY - 134) / 15.5)) / 0.05, 0, 1)[..., None] * ice
        g = blend([(20, 60, 170), (70, 150, 235), (190, 235, 255)], drift(TONGUE, t * 6)[HS:] * 0.8)
        h[HS:] = h[HS:] * (1 - q) + g * q


def sky_at(t):
    k = max(0, sum(t >= s[0] for s in SKY) - 1)
    f = ease((t - SKY[k][0]) / min(5.0, SKY[k + 1][0] - SKY[k][0])) if k else 1.0
    a = SKY[max(0, k - 1)]
    return [lerp(rgb(a[i]), rgb(SKY[k][i]), f) for i in (1, 2)]


def step(t):
    """(how far through this beat, beat number)"""
    d, k = since(t, BEATS)
    return min(1.0, d / 0.35), max(0, k)


def frame(t):
    top, low = sky_at(t)
    y = UP[..., None]
    h = (low * (1 - y) + top * y).astype(np.float32)
    ground(h, t, low, on(t, 49.8, 94.8, 1.2, 1.0))
    f, k = step(t)
    hop = 4.5 * math.sin(math.pi * f)
    side = 1 if k % 2 else -1
    if T0["sun"] - 0.3 < t < 112:                                    # the sun is hot that day
        s = on(t, T0["sun"] - 0.3, 112, 1.0, 5)
        h += shine(236, 188, 50, (255, 200, 80), 0.6 * s)
    im = up(np.clip(h, 0, 1).astype(np.float32))
    if t < 28 or t > 49.5 and t < 94 or t > 118:
        snow(im, t, 170 if t < 149 else 320, 1.15)
    if TOWN - 0.6 < t < 128.2:                                       # running through the village
        f_ = on(t, TOWN - 0.6, 128.2, 0.8, 0.6)
        o = int(max(0, min(t, STOP) - TOWN) * 210) % (2 * W)
        c = np.roll(STREET, -o, 1)[:, :W]
        im[:SPLIT] = im[:SPLIT] * (1 - c[..., 3:] * f_) + c[..., :3] * f_
    if T0["sun"] - 0.3 < t < 112:
        for g in (236,):
            r = 15 * on(t, T0["sun"] - 0.3, 105.4, 1.0, 1.0)
            if r > 0.5:
                for a in range(12):
                    q = a * math.tau / 12 + t * 0.4
                    cv2.line(im, pt(g + math.cos(q) * r * 1.25, 188 + math.sin(q) * r * 1.25), pt(g + math.cos(q) * r * 1.6, 188 + math.sin(q) * r * 1.6), c3(GOLD), 10, cv2.LINE_AA)
                cv2.circle(im, pt(g, 188), int(r * S), c3((255, 214, 60)), -1, cv2.LINE_AA)
    # ---- the story
    if t < T0["frosty"] + 0.5:                                       # snowballs roll along the roof and grow
        for j, (s, e, r) in enumerate(((0.2, 4.2, 15), (1.4, 5.2, 12), (2.6, 6.2, 9.5))):
            if s < t:
                q = min(1.0, (t - s) / (e - s))
                x, rr = lerp(-60, 250 - 95 * j, q), r * (0.35 + 0.65 * q)
                c = pt(x, 119 + rr)
                cv2.circle(im, c, int(rr * S), c3((130, 165, 225)), -1, cv2.LINE_AA)
                cv2.circle(im, (c[0] - 3, c[1] - 3), int(rr * S * 0.88), (0.97, 0.99, 1.0), -1, cv2.LINE_AA)
                a = -x / max(rr, 1)
                cv2.ellipse(im, c, (int(rr * S * 0.55), int(rr * S * 0.55)), math.degrees(-a), 0, 80, c3((150, 185, 235)), 6, cv2.LINE_AA)
    if T0["frosty"] <= t < ALIVE:                                    # built with the words, on both pieces of siding
        parts = "ab" + "".join(p for p, s in (("p", T0["corncob"]), ("n", T0["button"]), ("e", T0["eyes"]), ("m", T0["eyes"] + 1.2), ("s", 18.0), ("h", T0["hat"] + 0.3)) if t >= s)
        for x, ln in ((31.5, 1), (236.5, -1)):
            pop = ease((t - T0["frosty"]) / 0.5)
            z = frosty(im, x, 157, 43 * (0.6 + 0.4 * pop), t, parts, lean=0.05 * ln * side * (0.4 + 0.6 * f) if t > 17 else 0.0)
            if T0["magic"] - 0.4 < t < T0["hat"] + 0.3:               # the old silk hat floats down
                hat(im, x + 5 * math.sin(t * 3), lerp(222, z[1] - 2, (t - T0["magic"] + 0.4) / (T0["hat"] + 0.7 - T0["magic"])), 6.7)
            for s in (T0["corncob"], T0["button"], T0["eyes"]):
                sparkle(im, x, 190, t, t - s, 12, 20)
            sparkle(im, x, 192, t, t - T0["hat"] - 0.3, 46, 44)
        if t > T0["magic"]:                                          # magic runs down the roof
            for j in range(9):
                sparkle(im, -20 + 45 * j, 134, t, (t - T0["magic"] + j * 0.27) % 2.4, 9, 17)
        else:
            for j in range(6):                                       # a row of carolling pine trees nods along
                x, w = 0 + 64 * j, 1.5 * side * (-1) ** j * (1 - f)
                for q in range(3):
                    cv2.fillPoly(im, [np.array([pt(x - 13 + 3 * q, 121 + 8 * q), pt(x + 13 - 3 * q, 121 + 8 * q), pt(x + w * (q + 1), 136 + 6 * q)], np.int32)], c3(GREEN, 0.8 + 0.12 * q), cv2.LINE_AA)
                cv2.circle(im, pt(x + w * 3, 148), 9, c3(GOLD), -1, cv2.LINE_AA)
    if ALIVE <= t < 49.8:                                            # alive: he dances, his friends join in on the roof
        for x, ln in ((31.5, 1), (236.5, -1)):
            frosty(im, x + 6 * side * ln * f, 157, 40, t, lean=0.16 * side * ln * f, hop=hop, look=side)
        for j in range(6):
            frosty(im, -8 + 66 * j, 119, 25, t, lean=0.16 * side * (-1) ** j * f, hop=0.6 * hop if (j + k) % 2 else 0, look=side)
    if 49.8 <= t < MELTY:                                            # skating round the pond
        for x, ln in ((31.5, 1), (236.5, -1)):
            frosty(im, x + 5 * side * ln * f, 157, 40, t, lean=0.14 * side * ln * f, hop=0.7 * hop, look=side)
        sk = []
        for j in range(5):
            a = t * 0.62 + j * math.tau / 5
            sk.append((math.sin(a), CX + 150 * math.cos(a), 122 + 8 * (1 + math.sin(a)) / 2 * 1.6, -math.sin(a)))
        for _, x, y_, v in sorted(sk, reverse=True):
            frosty(im, x, y_, 23 - (y_ - 122) * 0.35, t, lean=0.22 * v, look=v)
    if MELTY <= t < TOWN:
        hot = ease((t - T0["sun"]) / 2)
        frosty(im, 31.5, 157, 42 - 5 * hot, t, lean=0.05 * side * f, sweat=hot, look=1)
        for j in range(8):                                           # puddles and drips on the roof
            q = (t * 0.6 + j * 0.37) % 1
            cv2.ellipse(im, pt(-20 + 52 * j, 134 - 6 * (j % 2)), (int(S * 20 * hot * (0.6 + 0.4 * q)) + 1, int(S * 4.6 * hot * (0.6 + 0.4 * q)) + 1), 0, 0, 360, c3((70, 160, 250)), -1, cv2.LINE_AA)
    if TOWN <= t < BYE:                                              # down to the village with a broomstick in his hand
        run_ = t < STOP
        for j in range(3):
            x = 60 + 105 * j if not run_ else -40 + (60 * j + (t - TOWN) * 46 + 45 * j) % 420
            frosty(im, x, 119, 25, t, lean=0.20 * (1 if run_ else 0), hop=0.8 * hop if (j + k) % 2 and run_ else 0, broom=t > T0["broomstick"] - 0.2, look=1)
        if t >= STOP - 0.6:                                          # the traffic light, then STOP!
            for g in (31.5, 236.5):
                cv2.rectangle(im, pt(g - 11, 210), pt(g + 11, 160), c3((70, 76, 110)), -1)
                for q, c in enumerate((RED, GOLD, GREEN)):
                    lit = (q == 0) == (t >= STOP) if q != 1 else False
                    cv2.circle(im, pt(g, 201 - 16 * q), int(7 * S), c3(c, 1.0 if lit else 0.22), -1, cv2.LINE_AA)
        roof_line(im, t, [("STOP!", STOP)], BYE, (RED,), (255, 255, 255), a=70, b=250)
    if BYE <= t < 161.8:                                             # goodbye: he waves, then the last dance
        party = t > 149.5
        for x, ln in ((31.5, 1), (236.5, -1)):
            frosty(im, x, 157, 42, t, lean=(0.16 if party else 0.05) * side * ln * f, hop=hop if party else 0, wave=1.0)
        if t < T0["goodbye"]:
            for j in range(6):
                frosty(im, -8 + 66 * j, 119, 25, t + j * 0.3, lean=0.05 * side, wave=1.0)
        elif t < 144.8:
            roof_line(im, t, [("BYE", T0["goodbye"]), ("BYE!", T0["goodbye"] + 0.5)], T0["goodbye"] + 3.4, ((255, 255, 255), GOLD), (150, 10, 24), a=40, b=280)
            if t > T0["goodbye"] + 3.6:
                roof_line(im, t, [("BACK", 137.0), ("SOON!", 137.6)], 143.5, (GOLD, (255, 255, 255)), (10, 80, 40), a=20, b=300)
        else:
            for j in range(6):
                frosty(im, -8 + 66 * j, 119, 25, t, lean=0.16 * side * (-1) ** j * f, hop=0.6 * hop if (j + k) % 2 else 0, look=side, wave=1.0)
    if t >= 161.8:                                                   # thumpety thump thump: every thump lands on the roof
        for x, ln in ((31.5, 1), (236.5, -1)):
            frosty(im, x, 157, 42, t, hop=5 * env(t, THUMP, 0.18), lean=0.1 * side * ln * f, wave=1.0)
        n = int(np.searchsorted(THUMP, t))
        for j in range(n):
            d = t - THUMP[j]
            x, y_ = 5 + j * 33, 129 + 9 * (j % 2)
            cv2.ellipse(im, pt(x, y_), (int(9 * S), int(5 * S)), 0, 0, 360, c3((40, 80, 190)), -1, cv2.LINE_AA)
            if d < 0.7:
                cv2.ellipse(im, pt(x, y_), (int((9 + 50 * d) * S), int((5 + 22 * d) * S)), 0, 0, 360, c3(XMAS[j % 4]), 1 + int(15 * (1 - d / 0.7)), cv2.LINE_AA)
    for s in FROSTYS:                                                # a burst of light whenever his name is sung
        if 0 <= t - s < 1.2:
            im = np.clip(im + D.echo(t, np.array([s]), 80, 6, 1.2, cols=[GOLD]) * 0.6, 0, 1)
    shutters(im, t, 0.8, XMAS)
    return im * ease(t / 1.0) * (1 - ease((t - 171.0) / 2.9))


use(frame)
if __name__ == "__main__":
    run([2, 5.5, 8, 12.6, 15, 20, 30.5, 33, 40, 46, 55, 75, 96, 99.5, 103, 108, 116, 123, 127.3, 132, 135.5, 139, 147, 152, 158, 163.2, 168.8, 170.5])
