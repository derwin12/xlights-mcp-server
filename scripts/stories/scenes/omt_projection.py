"""Daft Punk 'One More Time' (2026) - projection backdrop (user 2026-12-23): the roof is the dance floor.

Lit floor tiles in perspective on the roof, the equaliser and light panels on the siding; ONE MORE TIME lands on the roof
word by word; the quiet middle is a mirror ball over the dark house, then the lights come back bar by bar for the last hook.
"""
from projection_kit import *  # noqa: F403
import omt_common as M

setup("Daft Punk - One More Time (2026)", 236.0, "Daft-Punk-One-More-Time")
BEATS, BARS = SONG["beats"], SONG["bars"]
ONE, MORE, TIME = said("one"), said("more"), said("time")
CELEB = said("celebrate")
TITLE = []
for s in ONE:
    m = MORE[MORE >= s]
    n = TIME[TIME >= s]
    if len(m) and len(n) and n[0] - s < 2.2:
        TITLE.append((float(s), float(m[0]), float(n[0])))
HUES = [M.PINK, M.BLUE, M.GOLD, M.PURPLE, M.CYAN, M.ORANGE]
D.LUTS["omt"] = D.lut([M.PURPLE, M.PINK, M.ORANGE, M.GOLD, M.CYAN, M.BLUE])
D.LUTS["omt2"] = D.lut([(10, 6, 50), M.BLUE, M.CYAN, (10, 6, 50), M.PURPLE, M.PINK])
R = np.random.default_rng(4)
# floor tiles in perspective: 12 across, 4 rows, wider towards the gutter
_u = (RX - CX) / (0.62 + 0.38 * DOWN)
_v = DOWN ** 0.8 * 4
TX, TY = np.floor(_u / 34).astype(int), np.minimum(np.floor(_v).astype(int), 3)
EDGE = (np.minimum(np.mod(_u / 34, 1), 1 - np.mod(_u / 34, 1)) > 0.05) & (np.minimum(np.mod(_v, 1), 1 - np.mod(_v, 1)) > 0.07)
TID = (TX * 7 + TY * 13) % 97
RAND = R.random((400, 97)).astype(np.float32)
PAL6 = np.array([rgb(c) for c in HUES])
# light panels on the siding
PX, PY = np.floor((XX - WALL[0]) / 9.42).astype(int), np.floor((YY - WALL[2]) / 9.42).astype(int)
_fx, _fy = np.mod((XX - WALL[0]) / 9.42, 1) - 0.5, np.mod((YY - WALL[2]) / 9.42, 1) - 0.5
BULB = np.clip((0.40 - np.hypot(_fx, _fy)) / 0.08, 0, 1).astype(np.float32)
# mirror ball dots: angle, height, size
BALL = [(R.uniform(0, math.tau), R.uniform(-1, 1), R.uniform(2.2, 4.6), k % 6) for k in range(150)]


def floor(t, mode):
    """The dance floor: a new pattern every two bars, a step on every beat."""
    d, k = since(t, BEATS)
    k = max(0, k)
    if mode == 0:
        c = (TX + TY + k) % 6
        v = np.where((TX + TY + k) % 2 == 0, 1.0, 0.22)
    elif mode == 1:                                                  # rings out of the middle
        r = np.maximum(np.abs(TX), TY)
        c = (r - k) % 6
        v = np.where((r - k) % 3 == 0, 1.0, 0.25)
    elif mode == 2:                                                  # random tiles
        c = (TID + k) % 6
        v = np.where(RAND[k % 400][TID] > 0.5, 1.0, 0.18)
    else:                                                            # stripes run across
        c = (TX - k) % 6
        v = np.where((TX - k) % 3 == 0, 1.0, 0.3)
    return PAL6[c] * (v * (0.72 + 0.28 * math.exp(-d / 0.2)) * EDGE)[..., None]


def panel(t, mode, f=1.0):
    """Round lamps on the siding."""
    d, k = since(t, BEATS)
    if mode == 0:
        v = 0.5 + 0.5 * np.sin(PX * 0.55 - t * 6 + PY * 0.5)
    elif mode == 1:
        v = np.exp(-((np.abs(PX - 15.5) - (t * 14) % 24) / 2.2) ** 2) + 0.15
    else:
        v = np.exp(-((np.hypot(PX - 15.5, (PY - 2.5) * 1.6) - d * 32) / 3) ** 2) + 0.18
    col = D.paint(PX * 0.02 + PY * 0.05 - t * 0.12, "omt")
    return (np.maximum(col, 0.1) * (v * BULB * f)[..., None]).astype(np.float32)


def mirrorball(im, t, f):
    """Spots of light that wander round the house."""
    for a, y, r, c in BALL:
        q = a + t * 0.42
        x = math.sin(q)
        if math.cos(q) < 0:
            continue
        px, py = CX + x * 235, 166 + y * 48 * (0.75 + 0.25 * abs(x))
        k = f * (0.55 + 0.45 * math.cos(q))
        w = (0.75 + 0.7 * abs(x)) * r
        col = np.clip(PAL6[c] * 0.65 + 0.35, 0, 1) * k
        cv2.ellipse(im, (int(SX(px)), int(SY(py))), (int(w * S * 1.15), int(r * S * 0.8)), 0, 0, 360, tuple(float(v) for v in col), -1, cv2.LINE_AA)


def frame(t):
    beat = env(t, BEATS, 0.22)
    bar = max(0, since(t, BARS)[1])
    mode = (bar // 2) % 4
    full = max([on(t, a, b, 0.15, 0.5) for a, b in [M.GROOVE, *M.HOOKS, M.RIDE]])
    build = on(t, *M.BUILD, 0.5, 0.1) * lerp(0.55, 1.0, (t - M.BUILD[0]) / 26)
    quiet = max(on(t, *M.BREAKDOWN, 0.8, 1.0), on(t, *M.FILTERED, 1.0, 1.0))
    h = np.zeros((HH, HW, 3), np.float32) + rgb((5, 3, 22))
    im = None
    if t < M.INTRO[1]:                                               # the horns: tiles and lamps wake up bar by bar
        f = lerp(0.6, 1.0, t / 12)
        h[:] = panel(t, 1, f)
        h[HS:] = floor(t, 1) * f * (RAND[7][TID] < 0.35 + 0.65 * t / 14)[..., None]
    elif full > 0:
        look = (bar // 4) % 4
        if look == 0:
            im = D.eq_look(t, "omt")
        elif look == 1:
            h[:] = panel(t, (bar // 2) % 3)
        elif look == 2:
            im = D.blocks_look(t, "omt")
        else:
            im = D.tunnel_look(t, "omt2", 0.35) * (0.7 + 0.3 * beat)
        if im is None:
            im = up(h)
        im = im * full
        im[SPLIT:] = D.rup(floor(t, mode).astype(np.float32) * full)
    elif build > 0:
        h[:] = panel(t, 2 if bar % 2 else 0, build)
        h[HS:] = floor(t, 3 if bar % 2 else 2) * build
    elif quiet > 0:
        g = 0.5 * drift(CLOUD, t * 10, t * 4) + 0.5 * drift(CURL, -t * 8, t * 6)
        h = blend([(3, 2, 20), (30, 10, 84), (18, 40, 130)], g) * quiet
        if t > M.FILTERED[0]:                                        # the voice comes back as a wave over the roof
            loud = float(min(1.0, D.at("rms", t)))
            for i in range(3):
                y = 147 - i * 11 + (2 + 6 * loud) * np.sin(RX * (0.028 + 0.007 * i) - t * (2.6 + i) + i * 2)
                h[HS:] += (np.exp(-((RY - y) / (2.4 + 1.8 * loud)) ** 2) * quiet)[..., None] * PAL6[(bar + i * 2) % 6]
    if im is None:
        im = up(np.clip(h, 0, 1).astype(np.float32))
    if quiet > 0:
        mirrorball(im, t, quiet * (1.0 if t < M.FILTERED[0] else 0.75))
    if full > 0 or build > 0.6:
        im = np.clip(im + D.echo(t, BARS, 85, 6, 1.4, cols=[(255, 255, 255), M.GOLD, M.CYAN]) * 0.6, 0, 1)
    for s in CELEB:
        if s <= t < s + 2.4 and quiet < 0.5:
            confetti(im, t - s, 330, [M.GOLD, M.PINK, M.CYAN, (255, 255, 255)], on(t, s, s + 2.4, 0.1, 1.0))
    for s, m, n in TITLE:
        if s <= t < n + 1.1:
            roof_line(im, t, [("ONE", s), ("MORE", m), ("TIME", n)], n + 1.1, ((255, 255, 255), M.GOLD, (255, 255, 255)), (14, 2, 50))
    for s in (M.GROOVE[0], M.HOOKS[0][0], M.HOOKS[1][0], M.HOOKS[2][0]):
        im = flash(im, t - s, 0.5, 0.5)
    shutters(im, t, 0.75 * max(full, build, 0.3), HUES)
    return im * ease(t / 0.4) * (1 - ease((t - 233.4) / 2.3))


use(frame)
if __name__ == "__main__":
    run([1.4, 6, 13, 18, 25, 30, 34.5, 36, 40, 50.3, 60, 68, 76, 86, 98, 108, 118, 130.5, 140, 150, 165, 178, 190, 200, 205, 216.5, 224, 234.3])
