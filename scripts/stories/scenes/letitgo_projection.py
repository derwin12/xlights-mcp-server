"""'Let It Go' - projection mapping backdrop for the 2nd floor wall and the lower roof (user 2026-12-23, second demo).

    python letitgo_projection.py stills|video|mockup|align ...        same commands as dream_projection.py (wall, masks and
                                                                      encoder come from there; --wall-only works too)

A winter told by the weather, no characters: moonlit mountains and snow, the storm, frost creeping out of the window
frames, footprints over the roof, northern lights and big snowflakes in the choruses with the title on the roof, the ice
cracks on the door slam, an ice staircase, an ice palace that grows up the wall, the sunrise through the ice.
Word times come from the sequence's own "Lead Vocals" track.
"""

import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_projection as D  # noqa: E402
from dream_projection import H, MARGIN, MID, SPLIT, SX, SY, W, WALL, XX, YY, S, ease, env, lerp, rgb, since, up  # noqa: E402

D.XSQ = Path("E:/2023/ShowFolder3D/Let It Go - Frozen.xsq")
D.MP3 = "E:/2023/ShowFolder3D/Audio/Let It Go.mp3"
D.WORK = Path("F:/ShowFolderAI/SongWork/Let-It-Go-Projection")
D.SECS = 223.5
_t = {e.get("name"): [[(int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000, (x.get("label") or "").lower().strip(",.!?'")) for x in lay]
                      for lay in e.findall("EffectLayer")]
      for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("type") == "timing"}
BEATS = np.array([b[0] for b in _t["Beats"][0]])
WORDS = _t["Lead Vocals"][1]
TITLE = [(a[0], b[0], c[0], c[1]) for a, b, c in zip(WORDS, WORDS[1:], WORDS[2:]) if (a[2], b[2], c[2]) == ("let", "it", "go")]
GO = np.array([t[2] for t in TITLE])
SLAM, FREE, FRACTALS, BLAST, DAWN, DAY = 70.9, 117.53, 163.8, 171.62, 187.6, 201.28
STORMS = [(28.9, 42.5, 0.55), (80.35, 84.4, 1.0), (141.78, 153.2, 0.9), (204.78, 210.6, 1.0)]
CHORUS = [(59.25, 80.35), (120.58, 141.78), (181.9, 204.78)]
ICE, PALE, DEEP, MINT, LILAC = (120, 215, 255), (225, 245, 255), (30, 90, 210), (70, 255, 190), (170, 120, 255)
END = 216.5
_r = np.random.default_rng(11)
HH, HW = XX.shape
YMIN, YMAX, XMIN, XMAX = float(YY.min()), WALL[3], float(XX.min()), float(XX.max())

SKY = [(0, (3, 5, 24), (14, 26, 74)), (42.8, (8, 8, 52), (34, 44, 120)), (59.2, (4, 14, 50), (14, 66, 100)), (91.6, (10, 10, 60), (44, 54, 150)),
       (120.5, (6, 22, 74), (40, 90, 160)), (153.2, (6, 12, 56), (26, 60, 140)), (181.9, (20, 20, 90), (80, 80, 180)),
       (DAWN, (60, 40, 130), (255, 130, 110)), (DAY, (60, 125, 220), (255, 214, 150)), (205.5, (40, 80, 170), (150, 190, 240)),
       (212.0, (4, 8, 36), (20, 40, 100)), (999, (4, 8, 36), (20, 40, 100))]


def sky(t):
    k = max(0, sum(t >= s[0] for s in SKY) - 1)
    f = ease((t - SKY[k][0]) / (SKY[k + 1][0] - SKY[k][0]))
    top, low = (lerp(rgb(SKY[k][i]), rgb(SKY[k + 1][i]), f) for i in (1, 2))
    y = ((YY - WALL[2]) / (WALL[3] - WALL[2])).clip(0, 1)[..., None]
    return (low * (1 - y) ** 1.2 + top * (1 - (1 - y) ** 1.2)).astype(np.float32), top, low


# ---- mountains: three ranges, snow on the peaks
def ridge(base, amp, n, seed):
    r = np.random.default_rng(seed)
    x = np.linspace(XMIN, XMAX, n)
    y = base + amp * np.where(np.arange(n) % 2 == 0, r.uniform(0.0, 0.35, n), r.uniform(0.6, 1.0, n))
    line = np.interp(XX[0], x, y)
    rough = cv2.GaussianBlur(r.normal(0, 1, (1, HW)).astype(np.float32), (0, 0), 5)[0]
    return line + rough / rough.std() * amp * 0.05


RANGES = [(ridge(172, 36, 23, 3), (0.32, 0.42, 0.72)), (ridge(162, 30, 17, 5), (0.18, 0.26, 0.55)), (ridge(155, 20, 27, 9), (0.08, 0.13, 0.34))]
_sm = [np.gradient(cv2.GaussianBlur(r[None].astype(np.float32), (0, 0), 6)[0]) for r, _ in RANGES]


def _still():
    """The ranges as im * KEEP + BASE + light * LIT + low * LOW, so a frame only has to add them up."""
    keep, base, lit_, low_ = np.ones((HH, HW, 1)), np.zeros((HH, HW, 3)), np.zeros((HH, HW, 3)), np.zeros((HH, HW, 1))
    for (r, c), slope in zip(RANGES, _sm):
        u = (YY < r[None])[..., None]
        cap = np.clip((9 + 5 * np.sin(XX * 0.31) + 4 * np.sin(XX * 0.83) - (r[None] - YY)) / 3, 0, 1)[..., None]
        lit = np.where(slope[None] > 0, 1.0, 0.55) * np.ones((HH, HW))
        lit = lit[..., None]
        c, s, k = np.array(c), np.array((0.75, 0.87, 1.0)), 0.7 + 0.3 * lit
        for a, new in ((keep, 0.0), (base, c * 0.55 * k * (1 - cap) + s * 0.45 * lit * cap), (lit_, c * 0.45 * k * (1 - cap) + s * 0.4 * lit * cap),
                       (low_, 0.18 * k * (1 - cap) + 0.15 * lit * cap)):
            a[:] = np.where(u, new, a)
    return [a.astype(np.float32) for a in (keep, base, lit_, low_)]


KEEP, BASE, LIT, LOW = _still()


def mountains(im, light, low):
    return im * KEEP + BASE + LIT * np.float32(light) + LOW * low.astype(np.float32)


# ---- northern lights
_ray = [cv2.GaussianBlur(np.tile(_r.random((1, HW)).astype(np.float32), (1, 3)), (0, 0), s)[0, HW:2 * HW] for s in (3, 14)]
_ray = [(v - v.min()) / (v.max() - v.min()) for v in _ray]


def aurora(t, f):
    im = np.zeros((SPLIT // 4 + 1, HW, 3), np.float32)               # soft light: every second row is enough, and none on the roof
    x, yy = XX[0], YY[:SPLIT // 2 + 1:2]
    im = im[:len(yy)]
    for i, (c, c2, y0, sp) in enumerate(((MINT, ICE, 172, 0.5), (ICE, LILAC, 182, -0.37), (LILAC, (255, 90, 200), 190, 0.28))):
        foot = y0 + 9 * np.sin(x * 0.019 + t * sp + i) + 5 * np.sin(x * 0.047 - t * sp * 1.7 + i * 2)
        rays = 0.35 + 0.65 * np.roll(_ray[0], int(t * 22 * sp))[None] * (0.5 + np.roll(_ray[1], int(-t * 40 * sp))[None])
        d = (yy - foot[None]).astype(np.float32)
        a = np.where(d > 0, np.exp(-d / 17), np.exp(d / 2.2)) * rays
        k = np.clip(d / 32, 0, 1)[..., None]
        im += (a[..., None] * (rgb(c) * (1 - k) + rgb(c2) * k)).astype(np.float32)
    out = np.zeros((HH, HW, 3), np.float32)
    n = min(HH, 2 * len(yy))
    out[:n] = cv2.resize(im * np.float32(f), (HW, 2 * len(yy)), interpolation=cv2.INTER_LINEAR)[:n]
    return out


# ---- snow and wind
FLAKES = np.stack([_r.random(1100), _r.random(1100), _r.uniform(0.6, 1.5, 1100), _r.uniform(0, 6.28, 1100)], 1)


def snowfall(im, t, n, size=1.0, wind=6.0, bright=0.9):
    wide, tall = XMAX - XMIN + 20, YMAX - YMIN + 10
    for x, y, v, p in FLAKES[:n]:
        px = XMIN + (x * wide + wind * t * v + 3 * math.sin(t * 1.1 * v + p)) % wide - 10
        py = YMAX + 5 - (y * tall + 15 * t * v) % tall
        b = bright * min(1.0, 0.45 + 0.4 * v)
        cv2.circle(im, (int(SX(px) * 16), int(SY(py) * 16)), int(16 * S * 0.42 * v * size), (b * 0.93, b * 0.98, b), -1, cv2.LINE_AA, 4)


_fog = [cv2.GaussianBlur(np.tile(_r.random((HH, HW)).astype(np.float32), (1, 3)), (0, 0), sigmaX=s * 3, sigmaY=s)[:, HW:2 * HW] for s in (12, 5)]
_fog = [(v - v.min()) / (v.max() - v.min()) for v in _fog]


def blizzard(im, t, f):
    fog = np.roll(_fog[0], int(t * 260) % HW, 1) * 0.6 + np.roll(_fog[1], int(t * 420) % HW, 1) * 0.4
    a = np.clip((fog - 0.42) * 3, 0, 1)[..., None] * 0.75 * f
    im = im * (1 - a) + up(np.float32(np.repeat(a, 3, 2) * 0 + 1))[:HH, :HW] * a * np.array((0.72, 0.86, 1.0), np.float32)
    return im.astype(np.float32)


def streaks(im, t, f):
    wide, tall = XMAX - XMIN + 60, YMAX - YMIN + 20
    for x, y, v, p in FLAKES[:int(520 * f)]:
        px = XMIN - 30 + (x * wide + 190 * t * v) % wide
        py = YMAX + 10 - (y * tall + 42 * t * v + 6 * math.sin(px * 0.03 + t * 2)) % tall
        n = 5 + 7 * v
        b = 0.5 + 0.35 * v
        cv2.line(im, (int(SX(px)), int(SY(py))), (int(SX(px - n)), int(SY(py + n * 0.24))), (b * 0.9, b * 0.97, b), max(2, int(v * S * 0.5)), cv2.LINE_AA)


# ---- ice: crystal cells (Voronoi) with bright edges
def cells(n, seed):
    f = D.WORK / f"cells_{n}_{seed}_{HH}x{HW}.npz"
    if not f.exists():
        D.WORK.mkdir(parents=True, exist_ok=True)
        np.savez(f, *_cells(n, seed))
    z = np.load(f)
    return [z[k] for k in z.files]


def _cells(n, seed):
    r = np.random.default_rng(seed)
    px, py = r.uniform(XMIN, XMAX, n), r.uniform(YMIN - 5, YMAX + 5, n)
    d1 = np.full((HH, HW), 1e9, np.float32)
    d2, lab = d1.copy(), np.zeros((HH, HW), np.int32)
    for i in range(n):                                               # tall crystals: distances count less upwards
        d = np.hypot(XX - px[i], (YY - py[i]) * 0.55 + (XX - px[i]) * r.uniform(-0.25, 0.25))
        near = d < d1
        d2 = np.where(near, d1, np.minimum(d2, d))
        lab = np.where(near, i, lab)
        d1 = np.where(near, d, d1)
    return px, py, lab, np.clip(1 - (d2 - d1) / 1.5, 0, 1).astype(np.float32)


CX, CY, LAB, EDGE = cells(150, 21)
CR, CP = _r.random(150).astype(np.float32), _r.uniform(0, 6.28, 150).astype(np.float32)
ORDER = np.hypot((CX - MID[0]) * 0.42, CY - YMIN)
ORDER = ((ORDER - ORDER.min()) / (ORDER.max() - ORDER.min()) * 0.85 + CR * 0.15).astype(np.float32)
_, _, _lab, FROST_EDGE = cells(420, 5)
FROST_JAG = _r.uniform(-7, 7, 420).astype(np.float32)[_lab]          # the frost grows crystal by crystal


def palace(t, grown, warm=0.0, beat=0.0):
    """Ice facets; grown 0..1 = how much of the palace stands. Returns (picture, coverage)."""
    age = np.clip((grown * 1.12 - ORDER) / 0.10, 0, 1)
    shine = 0.38 + 0.30 * CR + 0.22 * np.sin(t * 1.6 + CP) + 0.18 * beat
    cold = rgb(DEEP) * (1 - CR[:, None]) + rgb(ICE) * CR[:, None]
    hot = np.where((CR > 0.5)[:, None], rgb((255, 170, 120)), rgb((255, 110, 160)))
    hot = np.where((CR > 0.8)[:, None], rgb((255, 235, 190)), hot)
    w = np.clip((warm * 1.25 - ORDER) / 0.12, 0, 1)[:, None]         # the sunrise climbs up crystal by crystal
    col = cold * (1 - w) * shine[:, None] + hot * w * (0.45 + 0.6 * shine[:, None])      # the sun is bright: no brown
    new = ((age > 0) & (age < 1)).astype(np.float32)[:, None]        # a crystal flashes while it forms
    col = np.clip(col + new * 0.6, 0, 1).astype(np.float32)
    a = age.astype(np.float32)[LAB]
    im = col[LAB] * (1 - EDGE[..., None] * 0.9) + rgb(PALE) * EDGE[..., None] * 0.9
    return im.astype(np.float32), a[..., None]


def frost(im, reach):
    """Frost that creeps out of every window frame."""
    d = D.DIST + FROST_JAG
    a = np.clip((reach - d) / 3, 0, 1)[..., None]
    ice = rgb((150, 215, 255)) * 0.42 + FROST_EDGE[..., None] * 0.58 * rgb(PALE)
    rim = np.exp(-np.abs(reach - d) / 2.5)[..., None] * (d < reach)[..., None] * 0.35
    return np.clip(im * (1 - a * 0.85) + ice * a * 0.85 + rim, 0, 1).astype(np.float32)


# ---- big snowflakes
def flake_sprite(seed, n=360):
    r = np.random.default_rng(seed)
    im = np.zeros((n, n), np.float32)
    c = n / 2
    tw = [(p, r.uniform(0.16, 0.34)) for p in (0.30, 0.48, 0.66, 0.82)]
    for k in range(6):
        a = k * math.pi / 3
        at = lambda d, b=0.0, q=0.0: (int(c + (d * math.cos(a) + q * math.cos(a + b)) * c * 0.94), int(c + (d * math.sin(a) + q * math.sin(a + b)) * c * 0.94))      # noqa: E731,B023
        cv2.line(im, at(0.0), at(1.0), 1.0, 9, cv2.LINE_AA)
        for p, q in tw:
            for b in (1.05, -1.05):
                cv2.line(im, at(p), at(p, b, q * (1.1 - p * 0.5)), 1.0, 7, cv2.LINE_AA)
    return im


SPRITES = [flake_sprite(s) for s in (1, 2, 4)]


def flake(im, k, x, y, size, turn, col, f):
    """A big snowflake, size = inches across."""
    sp = SPRITES[k % 3]
    n = sp.shape[0]
    m = cv2.getRotationMatrix2D((n / 2, n / 2), math.degrees(turn), size * S / n)
    r = int(size * S / 2) + 3
    cx, cy = int(SX(x)), int(SY(y))
    m[:, 2] += (r - n / 2, r - n / 2)
    p = cv2.warpAffine(sp, m, (2 * r, 2 * r), flags=cv2.INTER_AREA)
    x0, y0, x1, y1 = max(0, cx - r), max(0, cy - r), min(W, cx + r), min(H, cy + r)
    if x1 > x0 and y1 > y0:
        q = p[y0 - cy + r:y1 - cy + r, x0 - cx + r:x1 - cx + r, None] * f
        im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - q) + rgb(col) * q


SPOTS = [(29, 185, 44), (237, 186, 42), (131, 183, 18), (60, 134, 34), (180, 135, 34), (300, 134, 34)]      # three on the bare siding, three on the roof


def cracks(im, t):
    """The door slams: the ice splits from the middle outwards."""
    d = t - SLAM
    if not 0 <= d < 3:
        return
    r = np.random.default_rng(77)
    f = 1 - ease((d - 1.2) / 1.8)
    for k in range(16):
        a, x, y = k * math.tau / 16 + r.uniform(-0.15, 0.15), MID[0], 175.0
        pts = [(x, y)]
        for _ in range(16):
            a += r.uniform(-0.45, 0.45)
            n = r.uniform(9, 24)
            x, y = x + math.cos(a) * n, y + math.sin(a) * n * 0.45
            pts.append((x, y))
        pts = pts[:2 + int(16 * min(1.0, d / 0.25))]
        q = np.array([(int(SX(u)), int(SY(v))) for u, v in pts], np.int32)
        cv2.polylines(im, [q], False, (0.1 * f, 0.3 * f, 0.6 * f), 11, cv2.LINE_AA)
        cv2.polylines(im, [q], False, (f, f, f), 5, cv2.LINE_AA)


# ---- the staircase of ice
NSTEP = 24
STAIR_BEATS = [b for b in BEATS if 92.0 < b < 117.3]
STEP_T = [STAIR_BEATS[round(k * (len(STAIR_BEATS) - 1) / (NSTEP - 1))] for k in range(NSTEP)]


def stairs(im, t):
    x0, dx = WALL[0] + 4, (WALL[1] - WALL[0] - 4) / NSTEP
    y0 = D.BOTTOM + 4 if D.ROOF else WALL[2] + 3
    dy = (WALL[3] - 6 - y0) / (NSTEP - 1)
    over = im.copy()
    for k, s in enumerate(STEP_T):
        if t < s:
            break
        g = ease((t - s) / 0.3)
        new = math.exp(-(t - s) / 0.5)
        top = y0 + k * dy
        a, b = int(SX(x0 + k * dx)), int(SX(x0 + (k + 1) * dx)) - 2
        ty = int(lerp(H, SY(top), g))
        c = rgb(DEEP) * 0.55 + rgb(ICE) * (0.28 + 0.12 * (k % 2)) + new * 0.5
        cv2.rectangle(over, (a, ty), (b, H), tuple(float(v) for v in c), -1)
        cv2.rectangle(over, (a, ty), (b, ty + int(3.2 * S)), (0.85 + 0.15 * new, 0.97, 1.0), -1)
        cv2.line(over, (a, ty), (a, H), (0.55, 0.85, 1.0), 2)
    return over


# ---- the title across the roof (or on the siding without a roof)
def word(text, a, b, lo, hi):
    m, e = D._word(text, a, b, lo, hi)
    ys, xs = np.nonzero(e[..., 0] > 0.002)
    box = slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)
    return m[box].copy(), e[box].copy(), box


_ly = (120.5, 150.0) if D.ROOF else (168, 203)
TW = [word("LET", 20, 117, *_ly), word("IT", 145, 190, *_ly), word("GO", 218, 312, *_ly)] if D.ROOF else \
     [word("LET", 0, 63, *_ly), None, word("GO", 215, 257, *_ly)]


def title(im, t):
    for a, b, c, e in TITLE:
        end = max(e, c + 0.75)
        if a <= t < end:
            fade = min(1.0, (end - t) / 0.25)
            for w, s in zip(TW, (a, b, c)):
                if w and t >= s:
                    v = min(1.0, (t - s) / 0.07) * fade
                    m, edge, box = w
                    q = im[box] * (1 - edge * v) + edge * v * rgb((0, 16, 70))
                    im[box] = q * (1 - m * v) + m * v
    return im


# ---- the snowfield on the lower roof
if D.ROOF:
    RX, RY = XX[SPLIT // 2:], YY[SPLIT // 2:]
    DRIFT = 0.80 + 0.12 * np.sin(RX * 0.030 + RY * 0.10) + 0.08 * np.sin(RX * 0.071 - RY * 0.16 + 2)
    DRIFT = DRIFT.astype(np.float32)[..., None]
    SPARK = [(x, y, p) for x, y, p in zip(_r.uniform(-50, 415, 130), _r.uniform(117, 153, 130), _r.uniform(0, 6.28, 130))]
STEPS_T = [b for b in BEATS if 43.0 < b < 59.0]


def snowfield(im, t, low, glow, light):
    """im's roof rows become snow; glow = the light that falls on it from the wall."""
    n = H - SPLIT
    tint = np.array((0.50, 0.66, 0.95), np.float32) * (0.35 + 0.45 * light) + low * 0.30
    down = np.clip(1 - (WALL[2] - RY) / 40, 0, 1)[..., None]
    f = DRIFT * tint + glow * (0.35 + 0.65 * down)
    out = cv2.resize(np.clip(f, 0, 1).astype(np.float32), (W, n), interpolation=cv2.INTER_LINEAR)
    for x, y, p in SPARK:
        v = max(0.0, math.sin(t * 2.3 + p * 5)) ** 6
        if v > 0.05:
            cv2.circle(out, (int(SX(x)), int(SY(y)) - SPLIT), int(1 + 4 * v), (1.0, 1.0, 1.0), -1, cv2.LINE_AA)
    if 43.0 < t < 63:                                                # footprints, one a beat, along the roof
        fade = 1 - ease((t - 59.3) / 2)
        for k, s in enumerate(STEPS_T):
            if s <= t:
                x = -25 + k * 400 / len(STEPS_T)
                y = 134 + (5 if k % 2 else -5) + 4 * math.sin(k * 0.5)
                c = tuple(float(v) for v in np.array((0.02, 0.05, 0.22)))
                y0, y1 = max(0, int(SY(y + 6)) - SPLIT), min(n, int(SY(y - 6)) - SPLIT)
                x0, x1 = max(0, int(SX(x - 12))), min(W, int(SX(x + 8)))
                q = out[y0:y1, x0:x1].copy()
                cv2.ellipse(q, (int(SX(x)) - x0, int(SY(y)) - SPLIT - y0), (int(5.2 * S), int(2.6 * S)), -8, 0, 360, c, -1, cv2.LINE_AA)
                cv2.ellipse(q, (int(SX(x - 7)) - x0, int(SY(y - 0.8)) - SPLIT - y0), (int(2.4 * S), int(2.0 * S)), 0, 0, 360, c, -1, cv2.LINE_AA)
                out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - fade) + q * fade
    im[SPLIT:] = out
    return im


def shutters(im, t, f, cols):
    pulse = env(t, BEATS, 0.35)
    for k, (box, m) in enumerate(D.SHUT):
        q = im[box]
        im[box] = q * (1 - m) + m * (q * 0.2 + rgb(cols[(k + int(np.searchsorted(BEATS, t)) // 4) % len(cols)]) * (f * (0.55 + 0.45 * pulse)))
    return im


def level(t, spans, fade=0.8):
    return max([ease((t - a) / fade) * (1 - ease((t - b + fade) / fade)) * (s[2] if len(s) > 2 else 1.0) for s in spans for a, b in [s[:2]]] + [0.0])


def frame(t):
    """Wall + roof at t seconds, float 0..1."""
    if t > END:
        return np.zeros((H, W, 3), np.float32)
    storm, chorus = level(t, STORMS), level(t, CHORUS, 0.25)
    beat, loud = env(t, BEATS, 0.35), float(min(1.0, D.at("rms", t)))
    grown = 0.0
    if t > 153.2:
        grown = lerp(0, 0.45, (t - 153.4) / 10) if t < FRACTALS else lerp(0.45, 0.72, (t - FRACTALS) / 7.5) if t < BLAST else lerp(0.72, 1.0, (t - BLAST) / 1.2)
    warm = ease((t - DAWN + 1.2) / 4) * (1 - ease((t - 204.8) / 1.5))
    melt = 1 - ease((t - 209.8) / 2.5)                               # the palace dims away for the last line
    light = lerp(0.35, 0.6, t / 60) + 0.25 * chorus + 0.3 * warm
    im, top, low = sky(t)
    glow = np.zeros((HH, HW, 3), np.float32)
    lights = max(0.35 * ease((t - 46) / 10) * (t < 60), chorus * (1 - 0.65 * warm), 0.45 * level(t, [(84.4, 120.6)], 2.0), 0.3 * level(t, [(153.2, 182.0)], 2.0))
    if lights > 0.01:
        glow = aurora(t, lights * (0.75 + 0.35 * loud))
        im = np.clip(im + glow, 0, 1)
    if grown < 0.999 or melt < 1:
        im = mountains(im, light, low)
    if t < 60 and t > 46.3:
        im = frost(im, lerp(0, 34, (t - 46.3) / 12.5))
    elif 60 <= t < 91:                                               # it stays round the frames, breathing with the beat
        im = frost(im, lerp(34, 9, (t - 60) / 1.5) + 2 * beat)
    if grown > 0:
        ice, a = palace(t, grown, warm, beat * (chorus > 0))
        a = a * melt * 0.96
        im = im * (1 - a) + ice * a
    if storm > 0.02:
        im = blizzard(im, t, storm)
    im = up(np.clip(im, 0, 1).astype(np.float32))
    if t < 46 or t > 210:                                            # the moon over the mountains
        f = ease((t - 0.5) / 2) * (1 - ease((t - 43) / 3)) if t < 60 else ease((t - 211) / 1.5)
        D.moon(im, 236, 196, 10, f * (1 - 0.7 * storm))
        D.stars(im, t, 0.6 * f * (1 - storm))
    if D.ROOF and not (grown > 0.999 and melt > 0.98):
        roof_glow = glow[max(0, SPLIT // 2 - 40):SPLIT // 2].mean(0, keepdims=True) * 1.3 + 0.10 * beat * (chorus > 0)
        keep = im[SPLIT:].copy()
        im = snowfield(im, t, low, roof_glow, light)
        if grown > 0:                                                # the first crystals stand in the snow
            m = cv2.resize(np.clip(((grown * 1.12 - ORDER) / 0.10), 0, 1).astype(np.float32)[LAB][SPLIT // 2:], (W, H - SPLIT))[..., None] * melt
            im[SPLIT:] = im[SPLIT:] * (1 - m) + keep * m
    if 91.6 < t < 121.5:
        f = 1 - ease((t - 119.8) / 1.4)
        im = im * (1 - f) + stairs(im, t) * f if f < 1 else stairs(im, t)
    # what the words do
    if chorus > 0:
        d, k = since(t, GO)
        if d < 5:
            f = min(1.0, d / 0.12) * (1 - ease((d - 1.5) / 1.8))
            for i, (x, y, size) in enumerate(SPOTS):
                if i > 2 and any(a <= t < max(e, c + 0.75) for a, b, c, e in TITLE):
                    continue                                         # the roof belongs to the title
                flake(im, i + k, x, y, size * (0.35 + 0.65 * ease(d / 0.45)) * (1 + 0.05 * beat), (0.35 if i % 2 else -0.35) * t, PALE if i % 2 else (190, 240, 255), f * 0.92)
        im = np.clip(im + D.echo(t, GO, 95, 6, 1.3, cols=[PALE, ICE, MINT]) * 0.8, 0, 1)
    cracks(im, t)
    if FRACTALS - 0.2 < t < BLAST:                                   # frozen fractals: snowflakes turn up one after another
        for i, (x, y, size) in enumerate(SPOTS):
            s = FRACTALS + i * 1.1
            if t > s:
                flake(im, i, x, y, size * ease((t - s) / 0.8), 0.5 * (t - s) * (-1) ** i, PALE, 0.9 * (1 - ease((t - BLAST + 0.8) / 0.8)))
    for hit, fall in ((SLAM, 0.5), (FREE, 0.7), (BLAST, 0.9)):       # single white flashes, no strobe
        if 0 <= t - hit < fall:
            im = im + (1 - im) * 0.85 * (1 - (t - hit) / fall)
    if 0 <= t - BLAST < 1.6 or 0 <= t - FREE < 1.6:
        im = np.clip(im + D.echo(t, np.array([FREE, BLAST]), 80, 8, 1.6, cols=[PALE]), 0, 1)
    # weather in front of everything
    if storm > 0.05:
        streaks(im, t, storm)
    calm = 1 - storm
    n = int(lerp(120, 420, t / 40)) if t < 59 else 260
    if t > 210:
        n = 160
    im = im.copy()
    snowfall(im, t, int(n * (0.5 + 0.5 * calm) * (1 - 0.6 * warm)), 1.15, 6 + 30 * storm, 0.95)
    im = shutters(im, t, lerp(0.22, 0.75, chorus), [(255, 150, 120), (255, 200, 120), LILAC] if warm > 0.5 else [ICE, LILAC, MINT] if chorus else [DEEP, (70, 60, 190)])
    im = title(im, t)
    im = im * ease(t / 2.0) * (1 - ease((t - 213.0) / 3.2))
    return np.clip(im, 0, 1).astype(np.float32) * D.MASK


D.frame = frame

if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--wall-only"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else
                 [5, 18, 31, 36, 50, 57, 59.9, 62, 66.9, 71.1, 72, 78, 82, 88, 97, 110, 117.7, 121.3, 125, 134, 146, 157, 162, 169, 171.9, 176, 182.6, 188, 193,
                  201.5, 207, 212.5])
    else:
        {"video": D.video, "mockup": D.mockup, "align": D.align}[cmd](*rest)
