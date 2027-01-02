"""Shared kit for the projection backdrops (2nd floor wall + lower roof). Wall, masks, encoder, mock-up: dream_projection.py.

A song file calls setup(), defines frame(t) -> float picture H x W x 3 (0..1), registers it with use(frame) and ends with run(still_times):
    python SONG_projection.py stills OUT.png [t1,t2,..] | video OUT.mp4 | mockup OUT.mp4 PROJ.mp4 PREVIEW.mp4 [bare|snow] | align OUT.png
Coordinates are layout inches (y up). The dark roof wants big bright shapes; faces and words go on bare siding
(GAPS) or on the roof. The projector mp4 must have the song mp3's name (FPP).
"""

import html
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_projection as D  # noqa: E402
import local_paths  # noqa: E402
from dream_projection import H, SPLIT, SX, SY, TOP, W, WALL, XX, YY, S, ease, env, lerp, rgb, since, up  # noqa: E402,F401

SHOW = local_paths.SHOW
HH, HW = XX.shape
HS = SPLIT // 2                                                      # first half-size row of the roof
RX, RY = XX[HS:], YY[HS:]
DOWN = np.clip((WALL[2] - RY) / (WALL[2] - D.BOTTOM), 0, 1)          # 0 at the wall, 1 at the gutter
UP = np.clip((YY - WALL[2]) / (WALL[3] - WALL[2]), 0, 1)             # 0 at the foot of the wall, 1 at the eave
ALL = np.clip((YY - D.BOTTOM) / (WALL[3] - D.BOTTOM), 0, 1)          # 0 at the gutter, 1 at the eave
CX = 160.0                                                           # the roof's middle
GAPS = [(-2, 65), (209, 264), (123, 139)]                            # bare siding: two wide pieces and a narrow one
SONG = {}
WORDS = tuple(float(v) for v in os.environ.get("PROJECTION_WORDS", "0,322").split(","))      # the roof between these inches is for words (projection_crop.py)


def setup(name, secs, work):
    """Point the shared engine at this song and read its timing tracks."""
    D.XSQ, D.MP3 = SHOW / f"{name}.xsq", f"{SHOW.as_posix()}/Audio/{name}.mp3"
    D.WORK, D.SECS = local_paths.WORK / work, secs
    if not D.XSQ.exists():                                           # another song borrows this one's characters: no timing needed
        SONG.update(beats=np.arange(0.0, secs, 0.5), bars=np.arange(0.0, secs, 2.0), words=[])
        D.BEATS = SONG["beats"]
        return SONG
    tr = {e.get("name"): [[(int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000, html.unescape(x.get("label") or "").lower()) for x in lay]
                          for lay in e.findall("EffectLayer")]
          for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("type") == "timing"}
    beats = []
    for b in tr["Beats"][0]:
        if not beats or b[0] - beats[-1] > 0.25:                     # the tracks start with a few crowded marks
            beats.append(b[0])
    SONG.update(beats=np.array(beats), bars=np.array(beats[::4]), words=[(a, b, re.sub("[^a-z]", "", w)) for a, b, w in tr["Lyrics"][1]])
    D.BEATS = SONG["beats"]
    return SONG


def said(word, a=0.0, b=1e9):
    return np.array([s for s, _, w in SONG["words"] if w.startswith(word) and a <= s < b])


def on(t, a, b, fi=0.6, fo=0.6):
    """0..1: fades in from a, out before b."""
    return ease((t - a) / fi) * (1 - ease((t - b + fo) / fo)) if a <= t < b else 0.0


# ---- noise that repeats in both directions
_r = np.random.default_rng(5)


def _noise(sx, sy):
    n = cv2.GaussianBlur(np.tile(_r.random((HH, HW)).astype(np.float32), (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[HH:2 * HH, HW:2 * HW]
    lo, hi = np.percentile(n, (1, 99))
    return np.clip((n - lo) / (hi - lo), 0, 1).astype(np.float32)


CLOUD, CURL, TONGUE, FINE = _noise(34, 14), _noise(14, 6), _noise(9, 14), _noise(4, 6)


def drift(n, dx, dy=0.0):
    """Noise moved right by dx and up by dy half-pixels."""
    return np.roll(n, (-int(dy) % HH, int(dx) % HW), (0, 1))


def blend(cols, f):
    """Colour ramp cols over a field 0..1."""
    f = np.clip(f, 0, 1) * (len(cols) - 1)
    i = np.minimum(f.astype(np.int32), len(cols) - 2)
    c = np.array([rgb(v) for v in cols], np.float32)
    k = (f - i)[..., None].astype(np.float32)
    return c[i] * (1 - k) + c[i + 1] * k


def sky(top, low, p=1.2):
    y = UP[..., None] ** p
    return (rgb(low) * (1 - y) + rgb(top) * y).astype(np.float32)


FIRE = [(0, 0, 0), (90, 6, 0), (224, 28, 8), (255, 110, 10), (255, 200, 50), (255, 250, 210)]


def fire(t, power):
    """Flames from the gutter up the roof and the wall; power 0..1 = how high."""
    n = 0.55 * drift(TONGUE, 12 * math.sin(t * 0.7), t * 120) + 0.45 * drift(FINE, -9 * math.sin(t), t * 190)
    return blend(FIRE, n * 0.95 + np.minimum(power * 1.25 - ALL * (1.45 - 0.35 * power) - 0.18, 0.12))


def shine(x, y, size, col, k=1.0):
    """A soft glow, half-size picture."""
    return (np.exp(-(((XX - x) / size) ** 2 + ((YY - y) / size) ** 2)) * k)[..., None] * rgb(col)


def beams(t, lamps, width=0.10, reach=120.0):
    """Spotlights: lamps = (x, y, angle from straight up, colour, strength)."""
    im = np.zeros((HH, HW, 3), np.float32)
    for x, y, a, c, k in lamps:
        dx, dy = XX - x, YY - y
        d = np.hypot(dx, dy)
        side = dx * math.cos(a) - dy * math.sin(a)
        ahead = dx * math.sin(a) + dy * math.cos(a)
        im += (np.exp(-(side / (3 + width * d)) ** 2) * (ahead > 0) * np.exp(-d / reach) * k)[..., None] * rgb(c)
    return im


def window_glow(col, size, k):
    """Warm light out of every window."""
    return (np.exp(-D.DIST / size) * k)[..., None] * rgb(col)


def pools(t, spots):
    """Light pools on the roof: (x, y, colour, strength)."""
    im = np.zeros((HH, HW, 3), np.float32)
    for x, y, c, k in spots:
        im[HS:] += (np.exp(-(((RX - x) / 34) ** 2 + ((RY - y) / 11) ** 2) ** 2) * k)[..., None] * rgb(c)
    return im


# ---- drawn at full size
def streaks(im, t, n, speed, slant, length, col, thick=2, seed=0):
    """Rain or driven snow."""
    wide, tall = 500.0, 110.0
    for x, y, v in DROPS[seed:seed + int(n)]:
        py = 216 - (y * tall + speed * v * t) % tall
        px = -70 + (x * wide + slant * speed * v * t) % wide
        a = (int(SX(px)), int(SY(py)))
        cv2.line(im, a, (int(SX(px - slant * length * v)), int(SY(py + length * v))), tuple(float(c) * (0.55 + 0.35 * v) for c in rgb(col)), thick, cv2.LINE_AA)


DROPS = np.stack([_r.random(1600), _r.random(1600), _r.uniform(0.7, 1.3, 1600)], 1)


def snow(im, t, n, size=1.0, wind=6.0):
    wide, tall = 500.0, 106.0
    for i, (x, y, v) in enumerate(DROPS[:int(n)]):
        px = -60 + (x * wide + wind * t * v + 3 * math.sin(t * v + i)) % wide
        py = 215 - (y * tall + 14 * t * v) % tall
        b = 0.6 + 0.35 * v
        cv2.circle(im, (int(SX(px) * 16), int(SY(py) * 16)), int(16 * S * 0.5 * v * size), (min(1, b * 0.95), min(1, b), 1.0), -1, cv2.LINE_AA, 4)


CONF = np.stack([_r.random(700), _r.random(700), _r.uniform(0.7, 1.3, 700), _r.uniform(0, 6.28, 700)], 1)


def confetti(im, t, n, cols, f=1.0):
    for i, (x, y, v, p) in enumerate(CONF[:int(n * f)]):
        px = -55 + (x * 480 + 8 * math.sin(t * 2 + p)) % 480
        py = 216 - (y * 104 + 30 * v * t) % 104
        w, h = 2.4 * abs(math.cos(t * 5 * v + p)) + 0.5, 1.7
        cv2.rectangle(im, (int(SX(px - w / 2)), int(SY(py + h / 2))), (int(SX(px + w / 2)), int(SY(py - h / 2))), tuple(float(c) for c in rgb(cols[i % len(cols)])), -1)


def fireworks(im, t, shots, life=1.7):
    """shots = (time, x, y, colour, size in inches, seed)."""
    if not any(0 <= t - s[0] < life for s in shots):
        return
    out, im = im, np.zeros_like(im)                                  # light only adds: fading sparks never turn dark
    for s, x, y, c, size, seed in shots:
        d = t - s
        if not 0 <= d < life:
            continue
        r = np.random.default_rng(seed)
        fade = 1 - (d / life) ** 2
        col = rgb(c)
        n = 64
        a, v = r.uniform(0, math.tau, n), r.choice([1.0, 0.62, 0.3], n) * r.uniform(0.9, 1.05, n)
        for q in range(n):
            p = []
            for back in (0.0, 0.16):
                dd = max(0.0, d - back)
                reach = size * v[q] * (1 - math.exp(-dd * 3.0))
                p.append((int(SX(x + math.cos(a[q]) * reach)), int(SY(y + math.sin(a[q]) * reach * 0.85 - 5 * dd * dd))))
            k = col * fade if q % 4 else np.ones(3) * fade
            cv2.line(im, p[0], p[1], tuple(float(m) for m in np.clip(k, 0, 1)), 7, cv2.LINE_AA)
        if d < 0.12:
            cv2.circle(im, (int(SX(x)), int(SY(y))), int(7 * S * (1 - d / 0.12)) + 2, (1.0, 1.0, 1.0), -1, cv2.LINE_AA)
    np.maximum(out, im, out=out)


def bolt(im, d, seed, x, life=0.5, roof=True):
    """A lightning bolt from the eave down over the roof, d seconds old."""
    if not 0 <= d < life:
        return
    f = (1 - d / life) ** 0.7
    out, im = im, np.zeros_like(im)
    r = np.random.default_rng(seed)
    end = D.BOTTOM + 3 if roof else WALL[2] + 2

    def path(x, y, lean, stop):
        p = [(x, y)]
        while y > stop:
            y -= r.uniform(6, 12)
            x += r.uniform(-9, 9) + lean
            p.append((x, max(stop, y)))
        return p
    main = path(x, 213, r.uniform(-3, 3), end)
    arms = [path(*main[k], r.choice((-8, 8)), main[k][1] - 32) for k in (2, 4) if k < len(main)]
    for p, w in [(main, 1.0), *[(a, 0.6) for a in arms]]:
        q = [np.array([(int(SX(u)), int(SY(v))) for u, v in p], np.int32)]
        cv2.polylines(im, q, False, (0.35 * f, 0.4 * f, 1.0 * f), int(20 * w), cv2.LINE_AA)
        cv2.polylines(im, q, False, (f, f, f), int(9 * w), cv2.LINE_AA)
    np.maximum(out, im, out=out)


@lru_cache(None)
def _letters(text, a, b, lo, hi):
    m, e = D._word(text, a, b, lo, hi)
    ys, xs = np.nonzero(e[..., 0] > 0.002)
    box = slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)
    return m[box].copy(), e[box].copy(), box


def word(im, text, a, b, lo, hi, v=1.0, fill=(255, 255, 255), edge=(4, 4, 30)):
    """The word stretched over a..b, lo..hi."""
    if v <= 0:
        return
    m, e, box = _letters(text, round(a, 1), round(b, 1), lo, hi)
    q = im[box] * (1 - e * v) + e * v * rgb(edge)
    im[box] = q * (1 - m * v) + m * v * rgb(fill)


def roof_line(im, t, words, end, fill=((255, 255, 255),), edge=(4, 4, 30), a=None, b=None, gap=20.0):
    """Words along the roof, each from its own time: [(text, time), ..], all gone at end."""
    if not words[0][1] <= t < end:
        return
    a, b = WORDS[0] if a is None else a, WORDS[1] if b is None else b
    unit = (b - a - gap * (len(words) - 1)) / sum(len(w) + 0.0 for w, _ in words)
    unit = min(unit, 34.0)
    x = (a + b - unit * sum(len(w) for w, _ in words) - gap * (len(words) - 1)) / 2
    fade = min(1.0, (end - t) / 0.25)
    for i, (w, s) in enumerate(words):
        if t >= s:
            word(im, w, x, x + unit * len(w), 120.5, 150.0, min(1.0, (t - s) / 0.07) * fade, fill[i % len(fill)], edge)
        x += unit * len(w) + gap


def art(text, pal):
    """ASCII pixel art -> RGBA float."""
    rows = text.strip("\n").split("\n")
    w = max(map(len, rows))
    a = np.zeros((len(rows), w, 4), np.float32)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in pal:
                a[y, x] = (*rgb(pal[c][:3]), 1.0)
    return a


def paste(im, a, x, y, cell, f=1.0, turn=0.0):
    """Pixel art centred at x, y; cell = inches per art pixel; turn in degrees."""
    h, w = max(1, round(a.shape[0] * cell * S)), max(1, round(a.shape[1] * cell * S))
    b = cv2.resize(a, (w, h), interpolation=cv2.INTER_NEAREST)
    if turn:
        n = int(math.hypot(w, h)) + 2
        m = cv2.getRotationMatrix2D((w / 2, h / 2), turn, 1)
        m[:, 2] += (n - w) / 2, (n - h) / 2
        b = cv2.warpAffine(b, m, (n, n), flags=cv2.INTER_LINEAR)
        h = w = n
    x0, y0 = int(SX(x) - w / 2), int(SY(y) - h / 2)
    u0, v0, u1, v1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if u1 > u0 and v1 > v0:
        p = b[v0 - y0:v1 - y0, u0 - x0:u1 - x0]
        k = p[..., 3:] * f
        im[v0:v1, u0:u1] = im[v0:v1, u0:u1] * (1 - k) + p[..., :3] * k


def shutters(im, t, f, cols):
    """The shutters light up on the beat, in turning colours."""
    pulse, k0 = env(t, SONG["beats"], 0.35), int(np.searchsorted(SONG["beats"], t)) // 4
    for k, (box, m) in enumerate(D.SHUT):
        q = im[box]
        im[box] = q * (1 - m) + m * (q * 0.2 + rgb(cols[(k + k0) % len(cols)]) * (f * (0.5 + 0.5 * pulse)))


def flash(im, d, fall=0.6, k=0.6):
    """One soft white flash, no strobe."""
    return im + (1 - im) * k * (1 - d / fall) if 0 <= d < fall else im


def use(frame):
    """At module level: the render workers import the song file, they do not run its last lines."""
    D.frame = lambda t: np.clip(frame(t), 0, 1).astype(np.float32) * D.MASK


def run(times):
    cmd, *rest = [v for v in sys.argv[1:] if v != "--wall-only"]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else times)
    else:
        {"video": D.video, "mockup": D.mockup, "align": D.align}[cmd](*rest)
