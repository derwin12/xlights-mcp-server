"""Aerosmith 'Dream On' - PROJECTION MAPPING backdrop for the 2nd floor wall (user 2026-12-23, prototype).

    python dream_projection.py stills OUT.png [t1,t2,..]     contact sheet of the wall strip
    python dream_projection.py video  OUT.mp4                the projector's file: 1920x1080, 30 fps, H.264, no sound
    python dream_projection.py mockup OUT.mp4 PROJ.mp4 PREVIEW.mp4    the same light added onto the house preview, with sound
    python dream_projection.py align  OUT.png                still picture to aim the projector with

The picture fills the projector's full width with the siding between the porch roof and the eave; everything else is black.
--no-shutters leaves the shutters out; --master keeps the picture whole and at high quality, for projection_mask.py to cut.
By default the LOWER ROOF under it is lit too (user 2026-12-23: "lets try the lower roof now"); --wall-only leaves it out.
The roof is dark shingle that faces the sky, so it gets big bright shapes that carry on from the wall: notes rolling down,
a lake under the sun and the moon, the drum rings, the sand spilling over, reflections of the equaliser.
Openings (window glass + light frames, the Seeds matrix) are masked black, the shutters are lit as surfaces of their own.
Sizes are inches in the xLights layout; change WALL / OPEN / SHUTTERS when the real wall has been measured.

What it plays follows the sequence: piano keyboard (the record's notes), night sky and dawn, window-shaped echoes on the
drum hits, sand running out, sheet music, blacks before the drops, psychedelic bands / blocks / rays / equaliser, a guitar
neck for the solo, rings rushing in for the scream, a moonlit end.
"""

import json
import math
import os
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
import local_paths  # noqa: E402
import matrix_scenes as MS  # noqa: E402

cv2.setNumThreads(1)
XSQ = local_paths.SHOW / "Aerosmith - Dream On (2026).xsq"
MP3 = str(local_paths.SHOW / "Audio/Aerosmith - Dream On (2026).mp3")
WORK = local_paths.WORK / "Aerosmith-Dream-On"
FPS, OUT_W, OUT_H, SECS = 30, 1920, 1080, 262.0

# ------------------------------------------------------------------ the wall (inches; y up)
WALL = (-54.0, 337.0, 155.5, 212.0)                                  # left, right, bottom, top of the siding
OPEN = [(-45.5, -11.0, 164.0, 213.0), (66.0, 122.5, 150.0, 213.0), (153.5, 193.5, 164.0, 213.0), (278.5, 319.5, 164.0, 213.0)]
SHUTTERS = [(-53.0, -46.0, 168.5, 209.5), (-10.5, -2.5, 168.5, 209.5), (139.5, 153.0, 168.5, 209.5), (194.0, 208.0, 168.5, 209.5),
            (264.5, 278.0, 168.5, 209.5), (320.0, 332.5, 168.5, 209.5)]
ROOF = [] if "--wall-only" in sys.argv else [(-54.0, 154.6), (337.0, 154.6), (419.0, 116.0), (-37.0, 116.0), (-54.0, 149.0)]     # lower roof
RIGHT, BOTTOM = (max(x for x, _ in ROOF), min(y for _, y in ROOF)) if ROOF else WALL[1:3]      # of everything that is lit
MARGIN = 4.0                                                         # black either side, to aim with
S = OUT_W / (RIGHT - WALL[0] + 2 * MARGIN)                         # pixels per inch
W, H = OUT_W, 2 * round((WALL[3] - BOTTOM) * S / 2)
TOP = (OUT_H - H) // 2                                               # where the strip sits in the projector's picture
SX = lambda x: (x - WALL[0] + MARGIN) * S                            # noqa: E731
SY = lambda y: (WALL[3] - y) * S                                     # noqa: E731

XX, YY = np.meshgrid(np.arange(W // 2) * 2 / S + WALL[0] - MARGIN, WALL[3] - np.arange(H // 2) * 2 / S)     # half size fields
XX, YY = XX.astype(np.float32), YY.astype(np.float32)
MID = (94.0, 182.0)                                                  # the Seeds matrix: the middle of everything


def box_mask(rects, feather=1.0):
    m = np.zeros((H * 4, W * 4), np.uint8)
    for a, b, lo, hi in rects:
        cv2.rectangle(m, (round(SX(a) * 4), round(SY(hi) * 4)), (round(SX(b) * 4), round(SY(lo) * 4)), 255, -1)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), feather)


HOLES = box_mask(OPEN, 0.8)
MASK = np.clip(box_mask([WALL], 0.8) * (1 - HOLES), 0, 1)[..., None]
MASK[HOLES > 0.5] = 0
SPLIT = min(H, round((WALL[3] - WALL[2]) * S))                       # the first row of the roof
if ROOF:
    _r = np.zeros((H * 4, W * 4), np.uint8)
    cv2.fillPoly(_r, [np.array([(round(SX(x) * 4), round(SY(y) * 4)) for x, y in ROOF], np.int32)], 255)
    _r = cv2.GaussianBlur(cv2.resize(_r, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    _r[:SPLIT] = 0
    MASK = np.maximum(MASK, _r)
SHUT = []                                                            # (rows, columns, mask) of each shutter: only that patch is touched
for _r in SHUTTERS:
    _m = box_mask([_r], 0.6)[..., None]
    _y, _x = np.where(_m[..., 0] > 0)
    _s = (slice(_y.min(), _y.max() + 1), slice(_x.min(), _x.max() + 1))
    SHUT.append((_s, _m[_s]))
REAL_MASK = MASK                                                     # what projection_mask.py saves as a picture
if "--no-shutters" in sys.argv:
    SHUT = []
if "--master" in sys.argv:                                           # the whole picture, no windows cut out; projection_mask.py cuts them
    MASK = np.ones_like(MASK)
_open = cv2.resize((HOLES > 0.5).astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
DIST = cv2.distanceTransform(1 - _open, cv2.DIST_L2, 5) * 2 / S      # inches to the nearest window
RAD = np.hypot(XX - MID[0], (YY - MID[1]) * 1.6)
ANG = np.arctan2((YY - MID[1]) * 1.6, XX - MID[0])

# ------------------------------------------------------------------ the song
CUES = MS.Cues.from_xsq(XSQ) if XSQ.exists() else MS.Cues([], [], 0.0)      # other songs only use the wall, looks and encoder
BEATS = np.array(CUES.beats)
P, PARTS = C.P, C.PARTS
_w = CUES.words
ONS = [(w[1], v[1], v[2]) for w, v in zip(_w, _w[1:]) if w[0].lower().startswith("dream") and v[0].lower().strip("',.!") == "on"]
NOTES = [tuple(n) for n in json.loads((WORK / "piano.json").read_text())] if (WORK / "piano.json").exists() else []
DUSK = next((s for w, s, _ in _w if w.lower().startswith("dusk")), 59.58)
HITS = [t for t in C.DRUMS["snare"] if 68 < t < 86.6]
AUDIO = {}


def audio():
    """Loudness, 24 bands of the mix and the solo's pitch, per video frame (computed once, kept beside the song's data)."""
    f = WORK / "projection_audio.npz"
    if not f.exists():
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", MP3, "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True,
                             check=True).stdout
        x = np.frombuffer(raw, np.float32)
        n, win = int(SECS * FPS), 2048
        x = np.pad(x, (win // 2, win + 22050))
        fr = np.stack([x[int(k * 22050 / FPS):int(k * 22050 / FPS) + win] for k in range(n)]) * np.hanning(win)
        sp = np.abs(np.fft.rfft(fr, axis=1))
        hz = np.fft.rfftfreq(win, 1 / 22050)
        edges = np.geomspace(60, 8000, 25)
        bands = np.stack([sp[:, (hz >= a) & (hz < max(b, a + 11))].max(1) for a, b in zip(edges, edges[1:])], 1)
        bands = np.clip((20 * np.log10(bands + 1e-4) - 0) / 40, 0, 1)
        bands /= np.percentile(bands, 97, axis=0) + 1e-6
        rms = np.sqrt((fr ** 2).mean(1))
        rng = np.where((hz > 300) & (hz < 1400))[0]                  # the lead guitar's range
        pitch = hz[rng[np.argmax(sp[:, rng], 1)]]
        np.savez(f, rms=rms / np.percentile(rms, 98), bands=np.clip(bands, 0, 1), pitch=pitch)
    z = np.load(f)
    AUDIO.update({k: z[k] for k in z.files})


def at(name, t):
    a = AUDIO[name]
    return a[min(len(a) - 1, max(0, int(t * FPS)))]


def since(t, times):
    """(seconds since the last of times, its number); (99, -1) before the first."""
    k = int(np.searchsorted(times, t + 1e-6)) - 1
    return (t - times[k], k) if k >= 0 else (99.0, -1)


def env(t, times, fall=0.35):
    d, _ = since(t, times)
    return math.exp(-d / fall)


def lerp(a, b, f):
    return a + (b - a) * min(1.0, max(0.0, f))


def ease(f):
    f = min(1.0, max(0.0, f))
    return f * f * (3 - 2 * f)


# ------------------------------------------------------------------ looks: every one returns a float picture 0..1
def rgb(c):
    return np.array(c, np.float32) / 255


def lut(cols, n=1024):
    c = np.array([rgb(v) for v in cols] + [rgb(cols[0])])
    k = np.linspace(0, len(cols), n, endpoint=False)
    i, f = k.astype(int), (k % 1)[:, None]
    f = np.clip((f - 0.25) * 2, 0, 1)                                # flat bands with short soft edges
    return (c[i] * (1 - f) + c[i + 1] * f).astype(np.float32)


LUTS = {k: lut(v) for k, v in C.RAMPS.items()}


def paint(field, ramp):
    return LUTS[ramp][(np.mod(field, 1) * 1023).astype(np.int32)]


def up(im):
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_LINEAR)


def bands_look(t, ramp, sp=0.25):
    f = XX * 0.006 + 0.10 * np.sin(YY * 0.09 + t * 1.3) + 0.13 * np.sin(XX * 0.028 - t * 0.9 + 0.05 * YY) + 0.06 * np.sin((XX + YY) * 0.06 + t * 2)
    return up(paint(f - t * sp, ramp))


def rays_look(t, ramp, sp=0.2):
    return up(paint(ANG / (2 * math.pi) * 3 + 0.0012 * RAD + 0.05 * np.sin(RAD * 0.05 - t * 3) + t * sp, ramp))


def tunnel_look(t, ramp, sp=0.6, sign=-1):
    return up(paint(RAD * 0.011 + 0.03 * np.sin(ANG * 6 + t) + sign * t * sp, ramp))


def blocks_look(t, ramp):
    """The wall as rows of blocks that push out of the house in waves: lit top edge, dark lower edge."""
    n = 9.42                                                         # inches: 6 rows
    gx, gy = np.floor((XX - WALL[0]) / n), np.floor((YY - WALL[2]) / n)
    fx, fy = (XX - WALL[0]) / n - gx, (YY - WALL[2]) / n - gy
    z = 0.5 + 0.5 * np.sin(gx * 0.42 - t * 4 + np.sin(gy * 0.9 + t) * 1.4)
    z = z * 0.7 + 0.3 * env(t, BEATS, 0.25)
    col = paint(gx * 0.021 + gy * 0.05 - t * 0.12, ramp)
    e = 0.05 + 0.13 * z
    shade = np.where(fy > 1 - e, 1.5, np.where(fy < e, 0.25, np.where(fx < e * 0.7, 1.15, np.where(fx > 1 - e * 0.7, 0.4, 0.25 + 0.75 * z))))
    return up(np.clip(np.maximum(col, 0.06) * shade[..., None], 0, 1).astype(np.float32))


def eq_look(t, ramp):
    """An equaliser along the whole wall, the low notes in the middle."""
    n = 6.1
    g = np.floor(np.abs(XX - MID[0]) / n).astype(int)
    b = at("bands", t)
    prev = at("bands", t - 0.07)
    lev = np.maximum(b, prev * 0.85)[np.minimum(g % 48, 47 - g % 48).clip(0, 23)]
    yy = (YY - WALL[2]) / (WALL[3] - WALL[2])
    seg = np.mod(yy * 12, 1) > 0.18
    gap = np.mod(np.abs(XX - MID[0]) / n, 1) > 0.14
    on = (yy < lev) & seg & gap
    col = paint(g * 0.02 + t * 0.1, ramp)
    hot = np.clip(yy * 1.2 - 0.3, 0, 1)[..., None]
    im = np.where(on[..., None], np.maximum(col, 0.25) * (1 - hot * 0.5) + hot * 0.5, col * 0.10)
    return up(im.astype(np.float32))


def echo(t, times, speed=60.0, width=4.0, life=1.0, inward=False, cols=None):
    """Window-shaped rings that leave every opening on each hit (inward: they run back into the windows)."""
    im = np.zeros((H // 2, W // 2, 3), np.float32)
    cols = cols or C.HUES_ALL
    k = int(np.searchsorted(times, t + 1e-6)) - 1
    while k >= 0 and t - times[k] < life:
        d = (t - times[k])
        r = (life - d) * speed if inward else d * speed
        a = (1 - d / life) if not inward else min(1.0, d / life * 1.5)
        im += np.exp(-((DIST - r) / width) ** 2)[..., None] * rgb(cols[k % len(cols)]) * a
        k -= 1
    return up(np.clip(im, 0, 1))


_rng = np.random.default_rng(7)
STARS = [(x, y, r, p) for x, y, r, p in zip(_rng.uniform(-54, 337, 190), _rng.uniform(158, 212, 190), _rng.uniform(0.7, 2.2, 190),
                                            _rng.uniform(0, 6.28, 190))]
_n = [cv2.GaussianBlur(np.tile(_rng.random((H // 2, W)).astype(np.float32), (1, 3)), (0, 0), s)[:, W:2 * W] for s in (22, 9, 4)]      # seamless
CLOUD = sum((v - v.min()) / (v.max() - v.min()) * k for v, k in zip(_n, (0.55, 0.3, 0.15)))


def stars(im, t, f):
    if f < 0.02:
        return
    p = np.zeros_like(im)
    for x, y, r, ph in STARS:
        v = f * (0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.1 + ph * 3)))
        cv2.circle(p, (int(SX(x) * 16), int(SY(y) * 16)), int(r * 16 * 1.3), (v, v, v), -1, cv2.LINE_AA, 4)
    np.maximum(im, p, out=im)


def moon(im, x, y, r, f):
    p = np.zeros_like(im)
    cv2.circle(p, (int(SX(x)), int(SY(y))), int(r * S), (1.0, 0.96, 0.78), -1, cv2.LINE_AA)
    cv2.circle(p, (int(SX(x + r * 0.45)), int(SY(y + r * 0.2))), int(r * S * 0.85), (0, 0, 0), -1, cv2.LINE_AA)
    glow = cv2.resize(cv2.GaussianBlur(cv2.resize(p, (W // 8, H // 8)), (0, 0), 5), (W, H))
    np.maximum(im, (p + glow * 0.7) * f, out=im)


SKY = [(37.7, (6, 4, 30), (50, 20, 110)), (50.0, (6, 6, 40), (30, 40, 130)), (DUSK - 4, (30, 10, 90), (190, 60, 110)),
       (DUSK - 1, (90, 20, 100), (255, 120, 30)), (DUSK + 0.6, (6, 4, 34), (40, 20, 100)), (DUSK + 3, (40, 60, 160), (255, 170, 90)),
       (66.0, (30, 110, 190), (250, 200, 130)), (73.0, (40, 20, 110), (150, 40, 130))]


def sky(t, night=1.0):
    k = max(0, min(len(SKY) - 2, sum(t >= s[0] for s in SKY) - 1))
    f = ease((t - SKY[k][0]) / (SKY[k + 1][0] - SKY[k][0]))
    top, low = (lerp(rgb(SKY[k][i]), rgb(SKY[k + 1][i]), f) for i in (1, 2))
    yy = ((YY - WALL[2]) / (WALL[3] - WALL[2])).clip(0, 1)[..., None]
    im = low * (1 - yy) ** 1.3 + top * (1 - (1 - yy) ** 1.3)
    off = int(t * 9) % W
    cl = np.roll(CLOUD, -off, 1)[:, :W // 2]
    c = np.clip((cl - 0.52) * 4, 0, 1)[..., None] * 0.45
    im = im * (1 - c) + c * np.clip(low * 1.3 + 0.18, 0, 1)
    im = up((im * 0.8).astype(np.float32))
    day = max(0.0, 1 - abs(t - (DUSK + 5.5)) / 4) if DUSK + 1.5 < t else 0
    stars(im, t, night * (1 - day) * 0.9)
    if t < DUSK - 3:
        moon(im, lerp(20, 60, (t - 37.7) / 18), lerp(150, 192, ease((t - 38) / 9)), 13, ease((t - 38) / 2) * (1 - ease((t - DUSK + 5) / 2)))
    if DUSK - 5 < t < DUSK + 0.6:                                    # the sun goes down, then comes up again
        sun(im, 235, lerp(202, 140, (t - DUSK + 5) / 5.4))
    if DUSK + 1.4 < t < 73:
        sun(im, 36, lerp(140, 192, ease((t - DUSK - 1.4) / 5)) - 60 * ease((t - 69) / 4))
    return im


def sun(im, x, y):
    p = np.zeros_like(im)
    cv2.circle(p, (int(SX(x)), int(SY(y))), int(13 * S), (1.0, 0.8, 0.25), -1, cv2.LINE_AA)
    glow = cv2.resize(cv2.GaussianBlur(cv2.resize(p, (W // 8, H // 8)), (0, 0), 9), (W, H))
    np.maximum(im, np.clip(p + glow, 0, 1), out=im)


# ---- the piano
LOW_KEY, N_WHITE = 48, 25                                            # C3 upwards
WHITES = [m for m in range(LOW_KEY, LOW_KEY + 60) if m % 12 in (0, 2, 4, 5, 7, 9, 11)][:N_WHITE]
KW = (WALL[1] - WALL[0]) / N_WHITE


def key_rect(m):
    k = max(i for i, v in enumerate(WHITES) if v <= m)
    if m in WHITES:
        return WALL[0] + k * KW + 0.5, WALL[0] + (k + 1) * KW - 0.5, WALL[2], WALL[3]
    x = WALL[0] + (k + 1) * KW
    return x - KW * 0.3, x + KW * 0.3, WALL[2] + 21, WALL[3]


def piano(t, bright=1.0):
    im = np.zeros((H, W, 3), np.float32)
    k = max(0, sum(n[0] <= t for n in NOTES) - 1)
    lit = {}
    for s, m in NOTES[max(0, k - 5):k + 1]:
        v = math.exp(-(t - s) / 0.55) if s <= t else 0
        for o in (-24, -12, 0, 12, 24, 36):                          # its octaves glow along: some key is always between the windows
            if LOW_KEY <= m + o <= WHITES[-1]:
                lit[m + o] = max(lit.get(m + o, (0, m))[0], v * (1.0 if o == 0 else 0.5)), m
    tone = lambda m: rgb(C.AQUA if m % 12 == 0 and m <= 60 else (C.FUCH, C.SUN, C.HOT, C.ACID)[m % 4])      # noqa: E731
    for black in (False, True):
        for m in range(LOW_KEY, WHITES[-1] + 1):
            if (m not in WHITES) != black:
                continue
            a, b, lo, hi = key_rect(m)
            v, src = lit.get(m, (0, m))
            base = np.array((0.03, 0.01, 0.08) if black else (0.40, 0.38, 0.46), np.float32) * bright
            c = base * (1 - v) + tone(src) * v
            cv2.rectangle(im, (int(SX(a)), int(SY(hi))), (int(SX(b)), int(SY(lo))), tuple(float(q) for q in c), -1)
            if not black:                                            # front edge of the key
                cv2.rectangle(im, (int(SX(a)), int(SY(lo + 4))), (int(SX(b)), int(SY(lo))), tuple(float(q) * 0.55 for q in c), -1)
    glow = np.zeros((H // 2, W // 2, 3), np.float32)                 # a wave of light runs out from the key
    for s, m in NOTES[max(0, k - 3):k + 1]:
        if 0 <= t - s < 1.2:
            a, b, *_ = key_rect(m)
            glow += (np.exp(-((np.abs(XX - (a + b) / 2) - (t - s) * 110) / 9) ** 2) * (1 - (t - s) / 1.2) * 0.35)[..., None] * tone(m)
    return np.clip(im + up(glow), 0, 1)


# ---- the guitar neck
STR_X = np.arange(W)
FRETS = [WALL[0] - 30 + 430 * (1 - 2 ** (-n / 12)) * 1.42 for n in range(1, 25)]
_grain = cv2.GaussianBlur(_rng.random((H, W)).astype(np.float32), (0, 0), sigmaX=60, sigmaY=1.2)
_grain = (_grain - _grain.min()) / (_grain.max() - _grain.min())
WOOD = np.stack([0.24 + 0.16 * _grain, 0.09 + 0.07 * _grain, 0.05 + 0.03 * _grain], -1).astype(np.float32)
for n_, x_ in enumerate(FRETS, 1):
    cv2.line(WOOD, (int(SX(x_)), 0), (int(SX(x_)), H), (0.62, 0.62, 0.68), 5, cv2.LINE_AA)
    cv2.line(WOOD, (int(SX(x_)) + 3, 0), (int(SX(x_)) + 3, H), (0.12, 0.06, 0.04), 3)
    if n_ % 12 in (3, 5, 7, 9, 0):
        mx = (FRETS[n_ - 2] + x_) / 2 if n_ > 1 else x_ - 8
        for y_ in ((174, 194) if n_ % 12 == 0 else (183.7,)):
            cv2.circle(WOOD, (int(SX(mx)), int(SY(y_))), int(3.4 * S), (0.75, 0.85, 0.9), -1, cv2.LINE_AA)
OPEN_HZ = (82.4, 110.0, 146.8, 196.0, 246.9, 329.6)


def neck(t):
    im = WOOD.copy()
    hz, loud = float(at("pitch", t)), float(min(1.0, at("rms", t)))
    best = min(range(6), key=lambda i: abs(12 * math.log2(hz / OPEN_HZ[i]) - 9))      # the string that plays it round the 9th fret
    fret = int(np.clip(round(12 * math.log2(hz / OPEN_HZ[best])), 1, 23))
    fx = (FRETS[fret - 2] + FRETS[fret - 1]) / 2 if fret > 1 else FRETS[0] - 6
    col = C.HUES_ALL[int(t * 80 / 60 / 4) % len(C.HUES_ALL)]
    g = np.exp(-(((XX - fx) / 16) ** 2 + ((YY - (163 + best * 8.4)) / 10) ** 2))[..., None] * rgb(col) * loud
    im = np.clip(im + up(g.astype(np.float32)) * 1.4, 0, 1)
    pick = env(t, BEATS, 0.5)
    for i in range(6):
        y = 163 + i * 8.4
        amp = (2.6 * loud if i == best else 0.5 * loud * pick) * (0.5 + 0.5 * pick)
        x_in = STR_X / S + WALL[0] - MARGIN
        yy = y + amp * np.sin((x_in - fx) * 0.05) * math.sin(t * 61 + i) * np.clip((x_in - fx) / 30, 0, 1)
        pts = np.stack([STR_X * 16, SY(yy) * 16], -1).astype(np.int32)[::6].copy()
        c = rgb(col) * 0.6 + 0.4 if i == best else np.array((0.72, 0.68, 0.55), np.float32)
        cv2.polylines(im, [pts], False, tuple(float(v) for v in c), max(2, 7 - i), cv2.LINE_AA, 4)
    return im


# ---- sand running out / sheet music
SPECK = cv2.GaussianBlur(_rng.random((H, W)).astype(np.float32), (0, 0), 1.6)
SPECK = ((SPECK - SPECK.min()) / (SPECK.max() - SPECK.min())).astype(np.float32)
GRAINS = np.stack([_rng.uniform(-54, 337, 900), _rng.uniform(0, 1, 900), _rng.uniform(0.75, 1.3, 900)], 1)
PILE = cv2.GaussianBlur(_rng.random((1, W)).astype(np.float32), (0, 0), 60)[0]
PILE = (PILE - PILE.min()) / (PILE.max() - PILE.min())


FALL = WALL[3] - BOTTOM + 5


def sand(t, a, b):
    f = (t - a) / (b - a)
    im = up(paint(XX * 0.003 + 0.1 * np.sin(YY * 0.07 + t) - t * 0.05, "calm")) * 0.35
    if ROOF:
        top = BOTTOM - 6 + 84 * f + 26 * (PILE - 0.5) * (0.4 + 0.6 * f)
    else:
        top = WALL[2] + (4 + 34 * f) * (0.6 + 0.6 * PILE) - 3
    for x, p, v in GRAINS:
        y = WALL[3] - ((t * 0.9 * v * 62 / FALL + p) % 1) * FALL
        q = (int(SX(x)), int(SY(y)))
        cv2.line(im, q, (q[0], q[1] + 9), (1.0, 0.78, 0.25), 2, cv2.LINE_AA)
    pts = np.stack([STR_X, SY(top)], -1).astype(np.int32)[::8].copy()
    body = np.zeros((H, W), np.uint8)
    cv2.fillPoly(body, [np.vstack([pts, [[W, H], [0, H]]]).astype(np.int32)], 255)
    tex = (0.6 + 0.5 * SPECK)[..., None] * np.array((1.0, 0.66, 0.18), np.float32)
    im[body > 0] = tex[body > 0]
    cv2.polylines(im, [pts], False, (1.0, 0.93, 0.6), 4, cv2.LINE_AA)
    return np.clip(im, 0, 1)


def music(t, a):
    im = up(paint(XX * 0.004 - t * 0.06 + 0.1 * np.sin(YY * 0.08 + t * 0.7), "acid")) * 0.32
    x_in = STR_X / S + WALL[0] - MARGIN
    wave = lambda x: 4.5 * np.sin(np.asarray(x) * 0.022 - t * 1.1)   # noqa: E731
    for i in range(5):
        pts = np.stack([STR_X, SY(168 + i * 8 + wave(x_in))], -1).astype(np.int32)[::6].copy()
        cv2.polylines(im, [pts], False, (0.80, 0.95, 0.95), 3, cv2.LINE_AA)
    bs = [v for v in CUES.beats if a - 14 < v < P["rise1"][0] + 6]
    for k, v in enumerate(bs):
        x = 337 - (t - v + 6) * 34
        if not -70 < x < 350:
            continue
        step = (0, 3, 5, 2, 6, 4, 7, 1)[(k * 3) % 8]
        y = 168 + step * 4 + float(wave(x))
        now = max(0.0, 1 - abs(t - v) / 0.3)
        c = tuple(float(q) for q in rgb((C.FUCH, C.SUN, C.HOT, C.AQUA)[k % 4]))
        px, py, r = int(SX(x)), int(SY(y)), int((3.9 + 1.5 * now) * S)
        cv2.ellipse(im, (px, py), (r, int(r * 0.72)), -20, 0, 360, c, -1, cv2.LINE_AA)
        cv2.line(im, (px + int(r * 0.85), py - 4), (px + int(r * 0.85), py - int(21 * S)), c, 6, cv2.LINE_AA)
        if k % 2:
            cv2.line(im, (px + int(r * 0.85), py - int(21 * S)), (px + int(r * 0.85) + int(6 * S), py - int(14 * S)), c, 7, cv2.LINE_AA)
    return np.clip(im, 0, 1)


# ---- the title on the bare siding
def _word(text, a, b, lo=168, hi=203):
    """The word stretched to exactly fill the bare siding a..b, lo..hi."""
    f = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 300)
    x0, y0, x1, y1 = f.getbbox(text)
    g = Image.new("L", (x1 - x0, y1 - y0))
    ImageDraw.Draw(g).text((-x0, -y0), text, font=f, fill=255)
    im = Image.new("L", (W, H))
    im.paste(g.resize((max(1, round((b - a) * S)), max(1, round((hi - lo) * S))), Image.LANCZOS), (round(SX(a)), round(SY(hi))))
    m = np.asarray(im, np.float32) / 255
    edge = cv2.dilate(m, np.ones((17, 17), np.uint8))
    return m[..., None], edge[..., None]


DREAM, ON_ = _word("DREAM", 0, 63), _word("ON", 218, 254)


def title(im, t):
    for k, (d, o, e) in enumerate(ONS):
        end = min(max(e, o + 0.5) + 0.35, ONS[k + 1][0] if k + 1 < len(ONS) else 1e9)
        if not d <= t < end or not any(a <= d < b for n, (a, b) in PARTS if n in C.LOUD):
            continue
        fade = min(1.0, (end - t) / 0.25)
        for (m, edge), s, c in ((DREAM, d, C.SUN), (ON_, o, C.WHITE)):
            if t >= s:
                v = min(1.0, (t - s) / 0.08) * fade
                im = im * (1 - edge * v) + edge * v * rgb((14, 0, 40))
                im = im * (1 - m * v) + m * v * rgb(c)
    return im


# ------------------------------------------------------------------ the lower roof: big bright shapes that carry on from the wall
RY, RX = YY[SPLIT // 2:], XX[SPLIT // 2:]
DOWN = np.clip((WALL[2] - RY) / max(1.0, WALL[2] - BOTTOM), 0, 1)    # 0 at the wall, 1 at the gutter


def rup(im):
    return cv2.resize(im.astype(np.float32), (W, H - SPLIT), interpolation=cv2.INTER_LINEAR)


def piano_roll(t):
    """Every note leaves its key as a bar of light and rolls down the roof."""
    im = np.zeros((H - SPLIT, W, 3), np.float32)
    im[:] = (0.05, 0.02, 0.10)
    sp = 26.0                                                        # inches a second
    for k, (s, m) in enumerate(NOTES):
        if not s <= t < s + (WALL[2] - BOTTOM + 16) / sp:
            continue
        a, b, *_ = key_rect(m)
        for o in (0, 24):                                            # the same note two octaves up, so the whole roof plays
            if m + o > WHITES[-1]:
                continue
            a, b, *_ = key_rect(m + o)
            c = rgb(C.AQUA if m % 12 == 0 and m <= 60 else (C.FUCH, C.SUN, C.HOT, C.ACID)[m % 4]) * (1.0 if o == 0 else 0.7)
            head = (t - s) * sp
            grow = min(head, 12.0)
            wide = 1 + 0.18 * head / 40                              # the roof is wider at the gutter
            x0, x1 = (MID[0] + (v - MID[0]) * wide for v in (a - 2.5, b + 2.5))
            y0, y1 = (int((d - 0.0) * S) for d in (head - grow, head))
            cv2.rectangle(im, (int(SX(x0)), y0), (int(SX(x1)), y1), tuple(float(v) for v in c), -1)
    return im


def lake(im, t, bright=1.5):
    """The wall above mirrored in rippling water: sun and moon leave a path of light."""
    n = H - SPLIT
    src = np.linspace(SPLIT - 2, SPLIT * 0.12, n).astype(int)
    m = im[src]                                                # upside down
    y = np.arange(n)
    shift = (np.sin(y * 0.42 - t * 3.1) * (3 + y * 0.10) + np.sin(y * 0.17 + t * 1.7) * 5).astype(int)
    m = m[y[:, None], (np.arange(W)[None] + shift[:, None]) % W]
    glint = 0.72 + 0.28 * np.sin(y * 0.5 - t * 4.0 + 1.5 * np.sin(t + y * 0.05))[:, None, None]
    return np.clip(m * glint * bright + 0.02, 0, 1)


def mirror_eq(t, ramp):
    n = 13.0
    g = np.floor(np.abs(RX - MID[0]) / n).astype(int)
    lev = np.maximum(at("bands", t), at("bands", t - 0.07) * 0.85)[np.clip(g, 0, 23)]
    on = (DOWN < lev) & (np.mod(np.abs(RX - MID[0]) / n, 1) > 0.12) & (np.mod(DOWN * 5, 1) > 0.14)
    col = np.maximum(paint(g * 0.045 + t * 0.1, ramp), 0.3)
    return rup(np.where(on[..., None], col * 1.25, 0.03))


def ribbons(t):
    """The solo: three fat strings swinging across the roof with the guitar's loudness."""
    loud = float(min(1.0, at("rms", t)))
    im = np.zeros((*RY.shape, 3), np.float32)
    k = int(t * 80 / 60 / 4)
    for i in range(3):
        y = 146 - i * 11 + (2 + 5.5 * loud) * np.sin(RX * (0.030 + 0.006 * i) - t * (3.2 + i) + i * 2)
        im += np.exp(-((RY - y) / (2.2 + 1.6 * loud)) ** 2)[..., None] * rgb(C.HUES_ALL[(k + i * 2) % len(C.HUES_ALL)]) * (0.55 + 0.45 * loud)
    return rup(np.clip(im * 1.2, 0, 1))


def roof(im, t, part):
    """The rows below the wall; the fields and the window rings already run on down there."""
    a, b = P[part]
    low = im[SPLIT:]
    if part == "intro":
        out = piano_roll(t) * ease((t - 0.1) / 1.2)
        if t > 35.7:
            f = ease((t - 35.7) / 2)
            out = out * (1 - f) + lake(im, t) * f
        return out
    if part == "verse1":
        out = lake(im, t)
        if 68 < t < 71.4:                                            # the roll: the half that is hit lights up on the roof too
            _, k = since(t, HITS)
            half = (SX(MID[0]) > np.arange(W)) == (k % 2 == 0)
            out = np.clip(out + half[None, :, None] * rgb(C.HUES_ALL[k % 6]) * env(t, HITS, 0.14) * 0.6 * (k >= 0), 0, 1)
        return np.maximum(out * 0.7, echo(t, HITS, 70, 5, 0.9)[SPLIT:]) if t >= 71.4 else out
    if part == "solo":
        return ribbons(t) * ease((t - a) / 0.8)
    if part == "outro":
        return np.maximum(lake(im, t, 1.6), echo(t, [a], 45, 9, 2.2, cols=[C.WHITE])[SPLIT:])
    if "wave" in part or part == "drop3":
        look, ramp = LOOK[0]
        if look == "eq":
            return mirror_eq(t, ramp) * (0.7 + 0.3 * env(t, BEATS, 0.3))
    return np.clip(low * (1.0 if part == "break1" else 1.45), 0, 1)  # dark shingle: everything a step brighter


LOOK = [("", "")]                                                    # what the wall shows right now (set by frame)

# ------------------------------------------------------------------ the show
def shutters(im, t, part):
    loud = part in C.LOUD
    pulse = env(t, BEATS, 0.3) if loud else 0
    for k, (box, m) in enumerate(SHUT):
        c = rgb(C.hue(part, int(np.searchsorted(BEATS, t + 1e-6)) + k)) if loud else rgb(C.COLS[part][k % 2])
        q = im[box]
        im[box] = q * (1 - m) + m * (q * 0.15 + c * ((0.25 + 0.75 * pulse) if loud else 0.22))
    return im


def frame(t):
    """The wall strip at t seconds, float 0..1."""
    part = next((n for n, (a, b) in PARTS if a <= t < b), "outro")
    a, b = P[part]
    bar = int(np.searchsorted(BEATS, t + 1e-6)) // 4
    beat = env(t, BEATS, 0.3)
    if t < 0.15 or t > 260.9 or any(T - s <= t < T for T, s in C.BLACKOUTS.items()):
        return np.zeros((H, W, 3), np.float32)
    if part == "intro":
        im = piano(t) * ease((t - 0.1) / 1.2)
        if t > a + 35.5:
            im = im * (1 - ease((t - 35.7) / 2)) + sky(37.8, 1) * ease((t - 35.7) / 2)
    elif part in ("verse1", "pre1"):
        im = sky(t) if t < 73 else bands_look(t, "warm", 0.08) * 0.45
        if t > 68:
            _, k = since(t, HITS)
            hard = lerp(0.35, 0.75, (t - 68.3) / 3.1)
            if t < 71.4 and k >= 0:                                  # the roll: left half, right half
                half = (SX(MID[0]) > np.arange(W)) == (k % 2 == 0)
                im = np.clip(im + half[None, :, None] * rgb(C.HUES_ALL[k % 6]) * env(t, HITS, 0.14) * hard, 0, 1)
            elif k >= 0:
                im = np.clip(im * 0.75 + echo(t, HITS, 70, 5, 0.9), 0, 1)
    elif part == "break1":
        im = sand(t, a, b)
    elif part == "verse2":
        im = music(t, a)
    elif part == "rise1":
        f = (t - a) / (b - a)
        im = np.clip(rays_look(t, "warm", 0.1 + 0.25 * f) * (0.3 + 0.5 * f) + echo(t, BEATS, 60, 5, 0.75, inward=True), 0, 1)
    elif part == "solo":
        im = neck(t) * ease((t - a) / 0.8)
    elif part == "scream":
        f = (t - a) / (b - a)
        half = np.sort(np.concatenate([BEATS, BEATS[:-1] + np.diff(BEATS) / 2])) if t > 219.8 else BEATS
        im = np.clip(tunnel_look(t, "ice", 0.45 + 0.3 * f, 1) * (0.55 + 0.4 * f) + echo(t, half, 70, 6, 0.7, inward=True) * 0.8, 0, 1)
    elif part == "outro":
        f = (t - a) / 8.3
        im = np.zeros((H, W, 3), np.float32)
        stars(im, t, ease((t - a - 1) / 2))
        moon(im, 235, lerp(146, 192, ease(f)), 15, 1.0)
        im = np.clip(im + piano(37.0, 0.45) * max(0.0, 0.55 - f * 0.8) + echo(t, [a], 45, 9, 2.2, cols=[C.WHITE]), 0, 1)
    else:
        looks = {"drop1": ("bands", "blocks"), "drop2": ("blocks", "rays"), "wave1": ("tunnel",), "wave2": ("eq",), "wave3": ("bands", "eq"),
                 "drop3": ("rays", "blocks", "eq", "bands", "tunnel")}[part]
        k = (bar - int(np.searchsorted(BEATS, a + 0.05)) // 4) // (2 if part == "drop3" else 3)
        ramp = {"drop1": "warm", "drop2": "ice", "wave1": "calm", "wave2": "hot", "wave3": "acid", "drop3": "full"}[part]
        LOOK[0] = (looks[k % len(looks)], ramp)
        im = {"bands": bands_look, "rays": rays_look, "tunnel": tunnel_look, "blocks": blocks_look, "eq": eq_look}[looks[k % len(looks)]](t, ramp)
        im = np.clip(im * (0.62 + 0.38 * beat) + echo(t, BEATS[::2], 65, 5, 0.9) * 0.45, 0, 1)
    if ROOF:
        im[SPLIT:] = roof(im, t, part)
    if part not in ("intro", "solo"):
        im = shutters(im, t, part)
    if part == "outro":
        im = im * (1 - ease((t - 258.4) / 2.2))
    im = title(im, t)
    d, _ = since(t, sorted(C.BLACKOUTS))                             # the drop itself: one white flash, no strobe
    if d < 0.4:
        im = im + (1 - im) * (1 - d / 0.4) * 0.9
    return np.clip(im, 0, 1) * MASK


def full(t):
    out = np.zeros((OUT_H, OUT_W, 3), np.uint8)
    out[TOP:TOP + H] = (frame(t) * 255 + 0.5).astype(np.uint8)
    return out


ENC = ["-c:v", "libx264", "-preset", "fast", "-threads", "1", "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p", "-g", "30", "-bf", "2",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


RATE = ["-crf", "12", "-maxrate", "60M", "-bufsize", "80M"] if "--master" in sys.argv else ["-crf", "17", "-maxrate", "18M", "-bufsize", "24M"]


def part_video(job):
    path, n0, n1 = job
    audio()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OUT_W}x{OUT_H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", *ENC, *RATE, path],
                         stdin=subprocess.PIPE)
    for n in range(n0, n1):
        p.stdin.write(full(n / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(path)
    return path


def video(out):
    audio()
    out = Path(out)
    n, k = int(SECS * FPS), 24                                       # many short pieces, 8 at a time
    cut = [round(n * i / k / 30) * 30 for i in range(k)] + [n]
    work = WORK / "parts"                                            # the FPP folder only ever holds finished videos
    work.mkdir(parents=True, exist_ok=True)
    jobs = [(str(work / f"part{i:02d}.mp4"), cut[i], cut[i + 1]) for i in range(k)]
    with ProcessPoolExecutor(min(10, max(1, (os.cpu_count() or 2) - 1))) as ex:      # leave one core free
        parts = list(ex.map(part_video, jobs))
    lst, whole = work / "parts.txt", work / "whole.mp4"           # plain names: an apostrophe in a title breaks the list
    lst.write_text("".join(f"file '{Path(p).as_posix()}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-an", "-movflags", "+faststart", str(whole)],
                   check=True)
    shutil.copyfile(whole, out)
    for p in [*parts, lst, whole]:
        Path(p).unlink()


# the four corners of the siding in the 1920x810 house preview (TL, TR, BR, BL)
PREVIEW = np.float32([(960, 337.5), (1312.5, 337.5), (1312.7, 387.5), (957.5, 387.5)])
PREVIEW_ROOF = np.float32([(957, 388), (1313.3, 388), (1425, 431.5), (976, 431.5)])      # = layout (-57,155.5) (339,155.5) (426,114) (-36,114)
ROOF_LIGHT = {"bare": 0.30, "snow": 0.70}                            # how bright it looks next to the siding: a guess from pitch and colour
VIEW = (640, 122, 880, 495)                                          # the piece of the preview that is shown


def mockup(out, proj, preview, cover="bare"):
    """The projector video on the house preview, in 8 pieces side by side, then joined with the song."""
    n, k = int(SECS * FPS), 8
    out = Path(out)
    jobs = [(str(out.with_name(f"{out.stem}.part{i}.mp4")), proj, preview, cover, n * i // k, n * (i + 1) // k) for i in range(k)]
    with ThreadPoolExecutor(k) as ex:                                # ffmpeg and cv2 do the work outside Python's lock
        list(ex.map(lambda j: _mock(*j), jobs))
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{Path(j[0]).as_posix()}'\n" for j in jobs), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", MP3, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{SECS}", "-movflags", "+faststart", str(out)], check=True)
    for j in jobs:
        Path(j[0]).unlink()
    lst.unlink()


def _mock(out, proj, preview, cover, f0, f1):
    k = 1920 / VIEW[2]
    src = np.float32([(SX(x), TOP + SY(y)) for x, y in ((WALL[0], WALL[3]), (WALL[1], WALL[3]), (WALL[1], WALL[2]), (WALL[0], WALL[2]))])
    M = cv2.getPerspectiveTransform(src, (PREVIEW - np.float32(VIEW[:2])) * k)
    src = np.float32([(SX(x), TOP + SY(y)) for x, y in ((-57, 155.5), (339, 155.5), (426, 114), (-36, 114))])
    MR = cv2.getPerspectiveTransform(src, (PREVIEW_ROOF - np.float32(VIEW[:2])) * k)
    cv2.setNumThreads(1)
    rd = lambda f, vf, s: subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{f0 / FPS:.6f}", "-i", f, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],      # noqa: E731
                                           stdout=subprocess.PIPE, bufsize=s[0] * s[1] * 6)
    a = rd(proj, "scale=in_color_matrix=bt709", (OUT_W, OUT_H))
    # the corners were measured in a 1920x810 render; the preview camera keeps its height, so any other size only scales
    pw, ph = (int(v) for v in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                              preview], capture_output=True, text=True, check=True).stdout.strip().strip(",").split(","))
    z = ph / 810
    crop = f"crop={VIEW[2] * z:.0f}:{VIEW[3] * z:.0f}:{pw / 2 + (VIEW[0] - 960) * z:.0f}:{VIEW[1] * z:.0f}:exact=1"
    b = rd(preview, f"fps={FPS},{crop},scale=1920:1080:flags=lanczos", (1920, 1080))
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "2", out], stdin=subprocess.PIPE)
    n = OUT_W * OUT_H * 3
    for _ in range(f1 - f0):
        x, y = a.stdout.read(n), b.stdout.read(n)
        if len(x) < n or len(y) < n:
            break
        light = np.frombuffer(x, np.uint8).reshape(OUT_H, OUT_W, 3).copy()
        low = light.copy()
        light[TOP + SPLIT:] = 0
        low[:TOP + SPLIT] = 0
        light = cv2.warpPerspective(light, M, (1920, 1080), flags=cv2.INTER_AREA)
        if ROOF:
            low = cv2.warpPerspective(low, MR, (1920, 1080), flags=cv2.INTER_AREA)
            light = cv2.addWeighted(light, 1.0, low, ROOF_LIGHT[cover], 0)
        w.stdin.write(cv2.addWeighted(np.frombuffer(y, np.uint8).reshape(1080, 1920, 3), 1.0, light, 0.8, 0).tobytes())
    w.stdin.close()
    a.kill()
    b.kill()
    if w.wait():
        raise RuntimeError(out)


def align(out):
    """Aiming picture: outlines over a numbered 10-inch grid that fills the projector's picture, so a photo shows how far off a line is.
    Nothing is blacked out: the real edges have to be visible next to the drawn ones."""
    im = Image.new("RGB", (OUT_W, OUT_H), (70, 70, 70))
    d = ImageDraw.Draw(im)
    font = lambda n: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", n)                                        # noqa: E731
    X, Y = SX, lambda y: TOP + SY(y)
    B = lambda r: (X(r[0]), Y(min(r[3], WALL[3])), X(r[1]), Y(max(r[2], WALL[2])))                                # noqa: E731

    def label(x, y, text, size, fill):
        d.text((x, y), text, font=font(size), fill=fill, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))

    def poly(q, col, width):
        d.line([*q, q[0], q[1]], fill=(0, 0, 0), width=width + 6, joint="curve")
        d.line([*q, q[0], q[1]], fill=col, width=width, joint="curve")

    left, high = WALL[0] - MARGIN, WALL[3] + TOP / S
    for v in range(int(left // 10) * 10, int(left + OUT_W / S) + 10, 10):
        d.line([(X(v), 0), (X(v), OUT_H)], fill=(170, 170, 170) if v % 50 == 0 else (115, 115, 115), width=3 if v % 50 == 0 else 1)
    for v in range(int((high - OUT_H / S) // 10) * 10, int(high) + 10, 10):
        d.line([(0, Y(v)), (OUT_W, Y(v))], fill=(170, 170, 170) if v % 50 == 0 else (115, 115, 115), width=3 if v % 50 == 0 else 1)
    for r in SHUTTERS:
        d.rectangle(B(r), fill=(0, 80, 110))
    if ROOF:
        poly([(X(x), Y(y)) for x, y in ROOF], (255, 220, 0), 5)
        label(X(150), Y(134), "LOWER ROOF", 40, (255, 220, 0))
    x0, y0, x1, y1 = B(WALL)
    poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (255, 255, 255), 5)
    for col, rects in (((0, 220, 255), SHUTTERS), ((255, 70, 70), OPEN)):
        for r in rects:
            x0, y0, x1, y1 = B(r)
            poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, 4)
    for k, r in enumerate(SHUTTERS):
        x0, y0, x1, y1 = B(r)
        label((x0 + x1) / 2, (y0 + y1) / 2, f"S{k + 1}", 24, (0, 220, 255))
    for n, r in zip(("W1", "SEEDS", "W2", "W3"), OPEN):
        x0, y0, x1, y1 = B(r)
        label((x0 + x1) / 2, (y0 + y1) / 2, n, 44, (255, 110, 110))
    for x, y, n in ((WALL[0], WALL[3], "A"), (WALL[1], WALL[3], "B"), (WALL[1], WALL[2], "C"), (WALL[0], WALL[2], "D")):       # corners of the siding
        d.ellipse((X(x) - 9, Y(y) - 9, X(x) + 9, Y(y) + 9), fill=(255, 0, 255), outline=(0, 0, 0), width=2)
        label(max(26, X(x) + (26 if x > 0 else 24)), Y(y) + (-30 if y > 200 else 30), n, 40, (255, 130, 255))
    for v in range(-50, int(left + OUT_W / S), 50):
        label(max(40, X(v)), 28, f'{v + 50}"', 28, (255, 255, 255))                                               # inches from the left line
        label(max(40, X(v)), OUT_H - 28, f'{v + 50}"', 28, (255, 255, 255))
    for v in range(int((high - OUT_H / S) // 50 + 1) * 50, int(high), 50):
        label(OUT_W - 44, Y(v), f'{v}"', 28, (255, 255, 255))
    label(OUT_W / 2, 84, "ALIGNMENT   small square = 10 inches   heavy lines = 50 inches", 30, (255, 255, 255))
    label(OUT_W / 2, OUT_H - 90, "white = siding    red = windows    blue = shutters    yellow = lower roof", 30, (255, 255, 255))
    im.save(out)


def stills(out, ts):
    audio()
    rows = [Image.fromarray((frame(t) * 255).astype(np.uint8)).resize((960, H // 2), Image.BOX) for t in ts]
    sh = Image.new("RGB", (960 * 2 + 10, (H // 2 + 22) * ((len(ts) + 1) // 2)), (50, 50, 50))
    d = ImageDraw.Draw(sh)
    for k, (t, r) in enumerate(zip(ts, rows)):
        x, y = k % 2 * 970, k // 2 * (H // 2 + 22)
        sh.paste(r, (x, y))
        d.text((x + 4, y + H // 2 + 4), f"{t:.2f}", fill=(255, 255, 255))
    sh.save(out)


if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v != "--wall-only"]
    if cmd == "stills":
        stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else
               [5.3, 20, 45, DUSK - 2, 65, 70.7, 71.6, 80, 92, 97, 105, 113, 122, 126, 134, 150, 158, 167, 176, 187, 199, 209, 218, 221, 224, 232, 240, 247,
                252.6, 257])
    else:
        {"video": video, "mockup": mockup, "align": align}[cmd](*rest)
