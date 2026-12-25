"""Shared timing, colours and pixel art for Carly Rae Jepsen 'Run Away With Me (Avello Remix)' (2026; audio-only
upload: the video is a visualizer - palm trees under an aqua-to-coral sky with a pulsing white sound ring).

Idea: A BOUNCY CALIFORNIA GETAWAY (user 2026-12-22: "make a colorful and bouncy sequence"). She slips out of the city
at night, a convertible runs the palm-lined coast, the video's sound ring bounces on every beat, the pier's ferris
wheel, a plane takes them away, fireworks over the ocean at the end. Everything hops on the beat. Words: single hook
words only. Colours: the song's own California-sunset palette (story.json), never Christmas red / green.
"""

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

AQUA, PALM, LEMON, VIO = (103, 206, 228), (109, 227, 99), (238, 255, 153), (138, 81, 246)
FLAM, MANGO, SEA, BERRY = (221, 64, 130), (212, 116, 37), (35, 101, 139), (147, 37, 73)
PEACH, DUSK, WHITE, INK = (245, 185, 163), (12, 6, 35), (255, 255, 255), (16, 8, 40)
TRUNK, TRUNK_D = (176, 120, 70), (120, 78, 44)
STORY = "F:/ShowFolderAI/Carly-Rae-Jepsen-Run-Away-With-Me.story.json"

# ----------------------------------------------------------------------------- timing (set from the song, see TIMING)
BEAT = 0.5
END = 218.9
PARTS = [("intro", (0.0, 10.0))]
P = dict(PARTS)
LOUD = ()
HOOKS = []
CH = ""
COLS = {}


def _load_timing():
    """rawm_timing.json (written once from the song's analysis): parts, loud parts, hook spans, BPM, end."""
    global BEAT, END, PARTS, P, LOUD, HOOKS, CH, COLS
    import json
    p = Path(__file__).with_name("rawm_timing.json")
    if not p.exists():
        return
    d = json.loads(p.read_text())
    BEAT, END = 60 / d["bpm"], d["end"]
    PARTS = [(n, tuple(ab)) for n, ab in d["parts"]]
    P = dict(PARTS)
    LOUD = tuple(d["loud"])
    HOOKS = [tuple(h) for h in d["hooks"]]
    CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
    cyc = [(AQUA, PALM), (FLAM, LEMON), (VIO, AQUA), (MANGO, FLAM), (PALM, VIO), (LEMON, SEA), (FLAM, AQUA), (PEACH, VIO)]
    COLS = {n: cyc[k % len(cyc)] for k, (n, _) in enumerate(PARTS)}
    COLS.update({n: c for n, c in d.get("cols", {}).items()})


_load_timing()


def part_of(t):
    return next((n for n, (a, b) in PARTS if a <= t < b), PARTS[-1][0])


def times(s, prefix, t0=0.0, t1=1e9):
    pre = (prefix,) if isinstance(prefix, str) else tuple(prefix)
    return [t for w, t, _ in s.cues.words if w.lower().strip("'\".,!?").startswith(pre) and t0 <= t < t1]


def runaways(s, t0=0.0, t1=1e9):
    """Start times of every sung 'run away'."""
    ws = s.cues.words
    return [w[1] for w, v in zip(ws, ws[1:]) if w[0].lower().strip("',.!?") == "run"
            and v[0].lower().strip("',.!?").startswith("away") and t0 <= w[1] < t1]


def steps(c, a, b, div=1):
    """Beat steps from a to b, each beat cut into div parts."""
    ts = [a] + c.beats_in(a + 0.12, b - 0.08) + [b]
    out = [p + (q - p) * k / div for p, q in zip(ts, ts[1:]) for k in range(div)] + [b]
    return list(zip(out, out[1:]))


def bounce(s, key, a, b, x, y, amp=2, z=20, every=1, fade=0.0):
    """Hold at (x, y), hopping `amp` px on every beat (or every n-th) - the song's bounce."""
    hits = s.cues.beats_in(a + 0.15, b - 0.35)[::every]
    s.hold(key, a, b, x, y, hits=hits, amp=amp, fade_in=fade, fade_out=fade, z=z)


# ----------------------------------------------------------------------------- drawn art
def _rgba(c):
    return tuple(c) + (255,)


def outline(im, col=INK):
    a = np.array(im)
    on = np.pad(a[..., 3] > 0, 1)
    grow = on.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        grow |= np.roll(np.roll(on, dy, 0), dx, 1)
    a[(grow & ~on)[1:-1, 1:-1]] = _rgba(col)
    return Image.fromarray(a)


def palm_im(h, lean=0, sway=0, frond=PALM, frond_d=(60, 150, 70), trunk=TRUNK):
    """A palm tree h px tall: curved trunk with rings, a crown of 6 drooping fronds. sway shifts the crown a pixel."""
    w = max(9, round(h * 0.75))
    if trunk != TRUNK:
        frond_d = frond                                   # a silhouette
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = w / 2
    top = round(h * 0.22)
    tw = max(1, round(h / 18))
    pts = []
    for k in range(h - top + 1):
        u = k / max(1, h - top)
        pts.append((cx + lean * (1 - u) ** 2 * h * 0.12 - lean * h * 0.06, h - 1 - k))
    for k, (x, y) in enumerate(pts):
        d.line([(x - tw, y), (x + tw - 1, y)], fill=_rgba(trunk if (k // 2) % 2 or trunk != TRUNK else TRUNK_D))
    hx, hy = pts[-1][0] + sway, top
    r = h * 0.36
    for ang, droop in ((-160, 0.55), (-120, 0.35), (-80, 0.15), (-40, 0.35), (0, 0.55), (-100, 0.1)):
        a = math.radians(ang + sway * 6)
        ex, ey = hx + r * math.cos(a), hy + r * math.sin(a) * 0.55 + r * droop
        mx, my = (hx + ex) / 2, (hy + ey) / 2 - r * 0.18
        d.line([(hx, hy), (mx, my), (ex, ey)], fill=_rgba(frond), width=max(1, round(h / 16)))
        d.line([(mx, my), (ex, ey + 1)], fill=_rgba(frond_d), width=1)
    if trunk == TRUNK:
        d.ellipse([hx - tw - 1, hy - 1, hx + tw, hy + tw + 1], fill=_rgba(MANGO))   # coconuts
    return im


def palm(s, h, lean=0, sway=0, flip=False, frond=PALM, trunk=TRUNK):
    im = palm_im(h, lean, sway, frond, trunk=trunk)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return s.drawn(f"rawm_palm{h}_{lean}{sway}{'f' if flip else ''}_{frond[0]}_{trunk[0]}", im.width, im.height,
                   lambda d, cv: cv.paste(im, (0, 0)))


def car_im(w, body=FLAM, frame=0, hair=(120, 78, 48), lights=False):
    """A convertible from the side (facing right): two riders, her hair flying, wheels with spokes turning (frame)."""
    h = round(w * 0.5)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    by = round(h * 0.45)
    d.rounded_rectangle([0, by, w - 1, h - round(h * 0.2)], radius=max(1, w // 12), fill=_rgba(body))
    d.polygon([(w * 0.62, by), (w * 0.72, by - h * 0.22), (w * 0.75, by - h * 0.22), (w * 0.68, by)], fill=_rgba(AQUA))
    d.line([(1, by + 2), (w - 2, by + 2)], fill=_rgba(WHITE))                   # chrome stripe
    # riders: him driving (front), her behind with hair streaming back
    for k, (x, skin, hc) in enumerate(((w * 0.50, (245, 200, 170), (70, 50, 40)), (w * 0.30, (252, 216, 198), hair))):
        hr = max(2, round(h * 0.13))
        d.ellipse([x - hr, by - 2 * hr - 1, x + hr, by - 1], fill=_rgba(skin))
        d.pieslice([x - hr, by - 2 * hr - 2, x + hr, by - hr], 180, 360, fill=_rgba(hc))
        if k == 1:
            wave = (0, 1, 0, -1)[frame % 4]
            d.line([(x - hr, by - 2 * hr), (x - hr * 3, by - 2 * hr + 1 + wave), (x - hr * 4.5, by - hr + wave)],
                   fill=_rgba(hc), width=max(1, hr))
    r = max(2, round(h * 0.2))
    for wx in (w * 0.2, w * 0.8):
        wy = h - r - 1
        d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=_rgba((70, 66, 90)))
        d.ellipse([wx - r + 1, wy - r + 1, wx + r - 1, wy + r - 1], fill=_rgba((200, 200, 215)))
        a = math.radians(frame * 45)
        d.line([(wx - (r - 1) * math.cos(a), wy - (r - 1) * math.sin(a)), (wx + (r - 1) * math.cos(a), wy + (r - 1) * math.sin(a))],
               fill=_rgba((70, 66, 90)))
    d.rectangle([w - 2, by + 1, w - 1, by + 3], fill=_rgba(LEMON if lights else PEACH))
    return im


def car(s, w, body=FLAM, frame=0, flip=False, lights=False):
    im = car_im(w, body, frame % 4, lights=lights)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return s.drawn(f"rawm_car{w}_{body[0]}{body[2]}_{frame % 4}{'f' if flip else ''}{int(lights)}", im.width, im.height,
                   lambda d, cv: cv.paste(im, (0, 0)))


def ring_im(sz, phase=0, col=WHITE, tint=PEACH, spikes=True):
    """The video's sound ring: a white ring with a jagged spectrum halo; phase changes the spikes."""
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (sz - 1) / 2
    r0 = sz * 0.30
    if spikes:
        n = 36
        for k in range(n):
            a = 2 * math.pi * k / n
            amp = 0.5 + 0.5 * abs(math.sin(k * 1.7 + phase * 1.3) * math.cos(k * 0.6 - phase))
            r1 = r0 + 1 + amp * sz * 0.18
            d.line([(c + r0 * math.cos(a), c + r0 * math.sin(a)), (c + r1 * math.cos(a), c + r1 * math.sin(a))],
                   fill=_rgba(tint if k % 3 else col), width=1)
    w = max(1, round(sz * 0.07))
    d.ellipse([c - r0, c - r0, c + r0, c + r0], outline=_rgba(col), width=w)
    return im


def sound_ring(s, sz, phase=0, col=WHITE, tint=PEACH, spikes=True):
    im = ring_im(sz, phase % 8, col, tint, spikes)
    return s.drawn(f"rawm_ring{sz}_{phase % 8}_{col[0]}{col[2]}_{tint[0]}{tint[2]}{int(spikes)}", sz, sz,
                   lambda d, cv: cv.paste(im, (0, 0)))


def sky_im(w, h, top, bot, sun=None):
    """A vertical gradient sky (aqua to coral, as in the video); optional low sun (x, y, r, colour)."""
    y = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top, float)[None, None] * (1 - y) + np.array(bot, float)[None, None] * y
    a = np.repeat(a, w, 1)
    im = Image.fromarray(np.dstack([a.astype("uint8"), np.full((h, w), 255, "uint8")]), "RGBA")
    if sun:
        d = ImageDraw.Draw(im)
        x, yy, r, col = sun
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=_rgba(col))
    return im


def sky(s, top, bot, dim=1.0, w=None, h=None, sun=None):
    w, h = w or s.W, h or s.H
    t = tuple(int(v * dim) for v in top)
    b = tuple(int(v * dim) for v in bot)
    sk = f"_{sun[0]}{sun[1]}{sun[2]}" if sun else ""
    return s.drawn(f"rawm_sky{w}x{h}_{t[0]}{t[1]}{t[2]}_{b[0]}{b[1]}{b[2]}{sk}", w, h,
                   lambda d, cv: cv.paste(sky_im(w, h, t, b, sun), (0, 0)))


def sea_im(w, h, phase=0, col=SEA, crest=AQUA, foam=WHITE):
    """Ocean: rolling wave rows, crests moving with phase."""
    im = Image.new("RGBA", (w, h), _rgba(col))
    d = ImageDraw.Draw(im)
    for row, y in enumerate(range(0, h, 3)):
        for x in range(w):
            if (x + phase * (1 if row % 2 else -1) + row * 3) % 8 < 3:
                d.point((x, y), fill=_rgba(crest))
        if row == 0:
            for x in range(w):
                if (x + phase) % 6 == 0:
                    d.point((x, 0), fill=_rgba(foam))
    return im


def sea(s, w, h, phase=0, col=SEA, crest=AQUA):
    return s.drawn(f"rawm_sea{w}x{h}_{phase % 8}_{col[0]}{crest[0]}", w, h,
                   lambda d, cv: cv.paste(sea_im(w, h, phase % 8, col, crest), (0, 0)))


def wheel_im(sz, rot=0, rim=FLAM, spoke=LEMON, cars=(AQUA, MANGO, PALM, VIO, LEMON, FLAM), lit=-1):
    """The pier's ferris wheel: rim, spokes, gondolas; rot = 1/16 turns; a stand below."""
    h = round(sz * 1.18)
    im = Image.new("RGBA", (sz, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (sz - 1) / 2
    r = sz / 2 - 2
    d.line([(c, c), (2, h - 1)], fill=_rgba(PEACH), width=1)
    d.line([(c, c), (sz - 3, h - 1)], fill=_rgba(PEACH), width=1)
    n = len(cars) * 2
    for k in range(n):
        a = 2 * math.pi * (k / n + rot / 16 / n * 2)
        d.line([(c, c), (c + r * math.cos(a), c + r * math.sin(a))], fill=_rgba(spoke if k % 2 else PEACH))
    d.ellipse([c - r, c - r, c + r, c + r], outline=_rgba(rim), width=1)
    for k, col in enumerate(cars):
        a = 2 * math.pi * (k / len(cars) + rot / 16 / len(cars) * 2)
        gx, gy = c + r * math.cos(a), c + r * math.sin(a)
        g = max(1, round(sz / 16))
        d.rectangle([gx - g, gy, gx + g, gy + 2 * g], fill=_rgba(WHITE if k == lit else col))
    d.ellipse([c - 1, c - 1, c + 1, c + 1], fill=_rgba(WHITE))
    return im


def ferris(s, sz, rot=0, lit=-1):
    im = wheel_im(sz, rot % 8, lit=lit)
    return s.drawn(f"rawm_wheel{sz}_{rot % 8}_{lit}", im.width, im.height, lambda d, cv: cv.paste(im, (0, 0)))


def plane_im(w, col=WHITE, trim=FLAM):
    """A small passenger plane flying right, a trim stripe and windows."""
    h = max(5, round(w * 0.42))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = h * 0.55
    d.rounded_rectangle([0, m - h * 0.16, w - 1, m + h * 0.16], radius=max(1, h // 6), fill=_rgba(col))
    d.polygon([(w * 0.35, m), (w * 0.55, m), (w * 0.4, h - 1), (w * 0.28, h - 1)], fill=_rgba(col))      # wing
    d.polygon([(0, m), (w * 0.14, m), (w * 0.06, 0), (0, 0)], fill=_rgba(trim))                           # tail
    for x in range(round(w * 0.3), round(w * 0.9), 2):
        d.point((x, round(m - 1)), fill=_rgba(AQUA))
    d.line([(1, round(m + h * 0.12)), (w - 3, round(m + h * 0.12))], fill=_rgba(trim))
    return im


def plane(s, w, flip=False):
    im = plane_im(w)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return s.drawn(f"rawm_plane{w}{'f' if flip else ''}", im.width, im.height, lambda d, cv: cv.paste(im, (0, 0)))


def sax_im(h, col=LEMON, shine=WHITE, puff=0):
    """An alto saxophone (the song's famous hook): bell up and to the right, keys, mouthpiece top left."""
    w = round(h * 0.7)
    im = Image.new("RGBA", (w + 6, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = max(2, round(h / 7))
    d.line([(w * 0.25, 1), (w * 0.35, h * 0.12)], fill=_rgba((70, 66, 90)), width=max(1, t // 2))        # neck
    d.line([(w * 0.35, h * 0.12), (w * 0.38, h * 0.72)], fill=_rgba(col), width=t)                     # body
    d.arc([w * 0.32, h * 0.52, w * 0.82, h - 1], 0, 180, fill=_rgba(col), width=t)                     # the U bend
    d.line([(w * 0.8, h * 0.78), (w * 0.86, h * 0.42)], fill=_rgba(col), width=t)                      # up to the bell
    d.polygon([(w * 0.72, h * 0.44), (w * 1.05, h * 0.30), (w * 1.0, h * 0.48)], fill=_rgba(col))      # bell
    d.line([(w * 0.76, h * 0.43), (w * 1.02, h * 0.33)], fill=_rgba(shine))
    for k in range(4):
        d.point((round(w * 0.38) + 1, round(h * (0.25 + k * 0.11))), fill=_rgba(shine))               # keys
    if puff:
        for k in range(puff):
            x, y = w * 1.02 + k * 1.6, h * (0.3 - 0.07 * k)
            d.point((min(w + 5, round(x)), max(0, round(y))), fill=_rgba((FLAM, AQUA, PALM)[k % 3]))
    return outline(im)


def sax(s, h, col=LEMON, puff=0, flip=False):
    im = sax_im(h, col, puff=puff)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return s.drawn(f"rawm_sax{h}_{col[0]}_{puff}{'f' if flip else ''}", im.width, im.height, lambda d, cv: cv.paste(im, (0, 0)))


def skyline_im(w, h, lit=0, col=(60, 52, 110), win=LEMON):
    """Night city: blocks of buildings with lit windows (lit = seed for which are on)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 0
    k = 0
    while x < w:
        bw = 5 + (k * 7) % 6
        bh = round(h * (0.45 + ((k * 37) % 50) / 100))
        d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=_rgba(col))
        for yy in range(h - bh + 2, h - 1, 3):
            for xx in range(x + 1, x + bw - 1, 2):
                if (xx * 13 + yy * 7 + lit * 5) % 5 < 2:
                    d.point((xx, yy), fill=_rgba(win))
        x += bw + 1
        k += 1
    return im


def skyline(s, w, h, lit=0, col=(60, 52, 110)):
    return s.drawn(f"rawm_city{w}x{h}_{lit % 4}_{col[0]}", w, h, lambda d, cv: cv.paste(skyline_im(w, h, lit % 4, col), (0, 0)))


def heart(s, sz, col=FLAM, shine=WHITE):
    def draw(d, im):
        r = sz / 4
        d.ellipse([0, 0, 2 * r, 2 * r], fill=_rgba(col))
        d.ellipse([2 * r - 1, 0, 4 * r - 1, 2 * r], fill=_rgba(col))
        d.polygon([(0, r + 0.5), (sz - 1, r + 0.5), (sz / 2 - 0.5, sz - 1)], fill=_rgba(col))
        d.point((round(r * 0.7), round(r * 0.6)), fill=_rgba(shine))
    return s.drawn(f"rawm_heart{sz}_{col[0]}{col[2]}", sz, sz, draw)


def ball(s, sz, k=0):
    """A beach ball in the song's colours; k turns the stripes."""
    cols = (FLAM, LEMON, AQUA, MANGO, WHITE, PALM)

    def draw(d, im):
        for j in range(6):
            d.pieslice([0, 0, sz - 1, sz - 1], j * 60 + k * 30, j * 60 + 60 + k * 30, fill=_rgba(cols[j]))
        d.ellipse([sz / 2 - 1.2, sz / 2 - 1.2, sz / 2 + 0.2, sz / 2 + 0.2], fill=_rgba(WHITE))
    return s.drawn(f"rawm_ball{sz}_{k % 2}", sz, sz, draw)


def note(s, sz, col):
    def draw(d, im):
        d.ellipse([0, sz * 0.6, sz * 0.5, sz - 1], fill=_rgba(col))
        d.line([(sz * 0.5 - 1, sz * 0.75), (sz * 0.5 - 1, 0)], fill=_rgba(col), width=max(1, sz // 6))
        d.line([(sz * 0.5 - 1, 0), (sz - 1, sz * 0.25)], fill=_rgba(col), width=max(1, sz // 6))
    return s.drawn(f"rawm_note{sz}_{col[0]}{col[2]}", sz, sz, draw)


def firework(s, sz, col, k=0):
    """A firework burst; k 0-2 = growing, 3 = sparkles falling."""
    def draw(d, im):
        c = (sz - 1) / 2
        r = (0.35, 0.7, 1.0, 1.0)[k] * (sz / 2 - 1)
        for j in range(12):
            a = 2 * math.pi * j / 12
            x, y = c + r * math.cos(a), c + r * math.sin(a) + (2 if k == 3 else 0)
            if k < 3:
                d.line([(c + r * 0.5 * math.cos(a), c + r * 0.5 * math.sin(a)), (x, y)], fill=_rgba(col))
            d.point((round(x), round(y)), fill=_rgba(WHITE if j % 3 == 0 else col))
    return s.drawn(f"rawm_fw{sz}_{col[0]}{col[2]}_{k}", sz, sz, draw)


def suitcase(s, w, col=MANGO):
    h = round(w * 0.8)

    def draw(d, im):
        d.rectangle([w * 0.3, 0, w * 0.7, h * 0.25], outline=_rgba((90, 80, 110)))
        d.rounded_rectangle([0, h * 0.2, w - 1, h - 1], radius=1, fill=_rgba(col))
        d.line([(0, h * 0.55), (w - 1, h * 0.55)], fill=_rgba(PEACH))
        d.rectangle([w * 0.15, h * 0.35, w * 0.35, h * 0.45], fill=_rgba(AQUA))      # a sticker
        d.rectangle([w * 0.6, h * 0.65, w * 0.85, h * 0.8], fill=_rgba(FLAM))
    return s.drawn(f"rawm_case{w}_{col[0]}", w, h, draw)


def moon(s, sz, col=(250, 240, 210)):
    def draw(d, im):
        d.ellipse([0, 0, sz - 1, sz - 1], fill=_rgba(col))
        d.ellipse([sz * 0.35, -sz * 0.1, sz * 1.2, sz * 0.8], fill=(0, 0, 0, 0))
    return s.drawn(f"rawm_moon{sz}", sz, sz, draw)


def title(s, text, c1, c2, scale=1):
    """A word in two bright colours, upper half / lower half, with a dark rim: reads over the busy scenes."""
    m = np.array(s.images[s.word(text, WHITE, scale, font=6)])[..., 3] > 0
    ys = np.where(m.any(1))[0]
    m = np.pad(m[ys[0]: ys[-1] + 1], 1)
    grow = m.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        grow |= np.roll(np.roll(m, dy, 0), dx, 1)
    h, w = m.shape
    a = np.zeros((h, w, 4), "uint8")
    a[grow] = _rgba(INK)
    half = np.arange(h)[:, None] < h / 2
    a[m & half] = _rgba(c1)
    a[m & ~half] = _rgba(c2)
    tag = "".join(ch if ch.isalnum() else f"u{ord(ch)}" for ch in text)
    return s.drawn(f"rawm_ti{tag}{scale}_{c1[0]}-{c1[2]}_{c2[0]}-{c2[2]}", w, h, lambda d, cv: cv.paste(Image.fromarray(a), (0, 0)))


def vtext(s, text, cols, shade, gap=-1, scale=1):
    """Letters stacked top to bottom (trees, columns); cols = one colour per letter in turn."""
    ims = [s.images[title(s, ch, cols[i % len(cols)], shade, scale)] for i, ch in enumerate(text)]
    w, h = max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)

    def draw(d, cv):
        y = 0
        for im in ims:
            cv.paste(im, ((w - im.width) // 2, y), im)
            y += im.height + gap
    tag = "-".join(f"{c[0]}{c[2]}" for c in cols)
    return s.drawn(f"rawm_vt{text}{scale}_{tag}_{shade[0]}", w, h, draw)


from song_palette import load as _load  # noqa: E402
PALETTE = _load(STORY)


def kite(s, sz, k=0):
    """A diamond kite with a bow tail; k wiggles the tail."""
    h = round(sz * 1.9)

    def draw(d, im):
        c = (sz - 1) / 2
        d.polygon([(c, 0), (sz - 1, sz * 0.45), (c, sz - 1), (0, sz * 0.45)], fill=_rgba(FLAM))
        d.polygon([(c, 0), (sz - 1, sz * 0.45), (c, sz * 0.45)], fill=_rgba(LEMON))
        d.polygon([(c, sz * 0.45), (0, sz * 0.45), (c, sz - 1)], fill=_rgba(AQUA))
        for j in range(4):
            x = c + (1 if (j + k) % 2 else -1)
            y = sz + j * (h - sz) / 4
            d.line([(c, sz - 1), (x, y + 2)], fill=_rgba(PEACH))
            d.point((round(x), round(y + 2)), fill=_rgba((MANGO, VIO, PALM, FLAM)[j]))
    return s.drawn(f"rawm_kite{sz}_{k % 2}", sz, h, draw)


def cloud(s, w, col=(235, 240, 255)):
    h = max(3, round(w * 0.42))

    def draw(d, im):
        d.ellipse([0, h * 0.35, w * 0.45, h - 1], fill=_rgba(col))
        d.ellipse([w * 0.2, 0, w * 0.7, h - 1], fill=_rgba(col))
        d.ellipse([w * 0.5, h * 0.25, w - 1, h - 1], fill=_rgba(col))
        d.line([(1, h - 1), (w - 2, h - 1)], fill=_rgba(PEACH))
    return s.drawn(f"rawm_cloud{w}_{col[0]}", w, h, draw)


def lamp(s, h, on=True):
    """A street light: post and a lamp arm over the road, its glow on."""
    w = max(5, round(h * 0.4))

    def draw(d, im):
        d.line([(1, h - 1), (1, 2)], fill=_rgba((120, 116, 150)))
        d.line([(1, 2), (w - 2, 2)], fill=_rgba((120, 116, 150)))
        d.rectangle([w - 3, 2, w - 1, 3], fill=_rgba(LEMON if on else (90, 90, 110)))
        if on:
            for j in range(1, 4):
                d.point((w - 2 - j % 2, 3 + j * 2), fill=_rgba((200, 200, 120)))
    return s.drawn(f"rawm_lamp{h}_{int(on)}", w, h, draw)


def zz(s, sz, col=(200, 200, 255)):
    def draw(d, im):
        d.line([(0, 0), (sz - 1, 0), (0, sz - 1), (sz - 1, sz - 1)], fill=_rgba(col))
    return s.drawn(f"rawm_z{sz}", sz, sz, draw)


def balloon(s, sz, col):
    h = round(sz * 1.8)

    def draw(d, im):
        d.ellipse([0, 0, sz - 1, round(sz * 1.15)], fill=_rgba(col))
        d.point((round(sz * 0.3), round(sz * 0.3)), fill=_rgba(WHITE))
        d.line([(sz / 2, sz * 1.15), (sz / 2 + 1, h - 1)], fill=_rgba(PEACH))
    return s.drawn(f"rawm_bal{sz}_{col[0]}{col[2]}", sz, h, draw)


# ----------------------------------------------------------------------------- the getaway (user 2026-12-22: the song is
# used with GTA 6 - generic open-world crime-game touches only: no game logos, names, lettering or characters)
POLICE_R, POLICE_B = (255, 40, 40), (40, 90, 255)


def cop_im(w, frame=0):
    """A police cruiser facing right: dark body, white doors, the light bar flashing red / blue by frame."""
    h = round(w * 0.45)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    by = round(h * 0.35)
    d.polygon([(w * 0.22, by), (w * 0.32, by - h * 0.25), (w * 0.68, by - h * 0.25), (w * 0.8, by)], fill=_rgba((70, 70, 96)))
    d.polygon([(w * 0.36, by - 1), (w * 0.4, by - h * 0.2), (w * 0.64, by - h * 0.2), (w * 0.7, by - 1)], fill=_rgba(AQUA))
    d.rounded_rectangle([0, by, w - 1, h - round(h * 0.2)], radius=max(1, w // 12), fill=_rgba((60, 60, 84)))
    d.rectangle([w * 0.3, by + 1, w * 0.7, h - round(h * 0.25)], fill=_rgba(WHITE))
    lb = (POLICE_R, POLICE_B) if frame % 2 == 0 else (POLICE_B, POLICE_R)
    d.rectangle([w * 0.42, by - h * 0.25 - 2, w * 0.5, by - h * 0.25 - 1], fill=_rgba(lb[0]))
    d.rectangle([w * 0.5, by - h * 0.25 - 2, w * 0.58, by - h * 0.25 - 1], fill=_rgba(lb[1]))
    r = max(2, round(h * 0.2))
    for wx in (w * 0.2, w * 0.8):
        wy = h - r - 1
        d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=_rgba((40, 40, 50)))
        d.ellipse([wx - r + 1, wy - r + 1, wx + r - 1, wy + r - 1], fill=_rgba((170, 170, 185)))
    d.rectangle([w - 2, by + 1, w - 1, by + 2], fill=_rgba(LEMON))
    return im


def cop(s, w, frame=0, flip=False):
    im = cop_im(w, frame % 2)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return s.drawn(f"rawm_cop{w}_{frame % 2}{'f' if flip else ''}", im.width, im.height, lambda d, cv: cv.paste(im, (0, 0)))


def star_im(sz, on=True):
    """A five-point wanted star: filled white with a dark rim when on, a dim outline when off."""
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, r1, r2 = (sz - 1) / 2, sz / 2 - 0.5, sz / 5
    pts = [(c + (r1 if k % 2 == 0 else r2) * math.cos(math.radians(-90 + 36 * k)),
            c + 0.5 + (r1 if k % 2 == 0 else r2) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]
    d.polygon(pts, fill=_rgba(WHITE if on else (60, 58, 90)))
    if on and sz >= 9:
        d.polygon(pts, outline=_rgba((200, 200, 230)))
    return im


def wanted(s, n, sz=5, total=5, vertical=False):
    """The wanted HUD: `total` stars in a row (or a column), the first n lit."""
    g = 1
    w, h = (sz, total * (sz + g) - g) if vertical else (total * (sz + g) - g, sz)

    def draw(d, cv):
        for k in range(total):
            st = star_im(sz, k < n)
            cv.paste(st, ((0, k * (sz + g)) if vertical else (k * (sz + g), 0)), st)
    return s.drawn(f"rawm_wanted{n}_{sz}_{total}{'v' if vertical else ''}", w, h, draw)


def cash(s, sz):
    """A bag of cash: a green sack tied at the top, a dollar mark."""
    def draw(d, im):
        d.ellipse([0, sz * 0.3, sz - 1, sz - 1], fill=_rgba((90, 170, 80)))
        d.polygon([(sz * 0.3, sz * 0.35), (sz * 0.5, 0), (sz * 0.7, sz * 0.35)], fill=_rgba((90, 170, 80)))
        d.line([(sz * 0.28, sz * 0.33), (sz * 0.72, sz * 0.33)], fill=_rgba(LEMON))
        m = sz / 2
        d.line([(m, sz * 0.48), (m, sz * 0.92)], fill=_rgba(LEMON))
        d.arc([m - sz * 0.15, sz * 0.52, m + sz * 0.15, sz * 0.72], 90, 330, fill=_rgba(LEMON))
        d.arc([m - sz * 0.15, sz * 0.68, m + sz * 0.15, sz * 0.88], 270, 150, fill=_rgba(LEMON))
    return s.drawn(f"rawm_cash{sz}", sz, sz, draw)


def deco_im(w, h, k=0):
    """Beachfront art-deco hotels at night: pastel blocks with stepped tops and neon edges / signs (teal and pink)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, j = 0, 0
    bodies = ((90, 70, 130), (70, 90, 140), (110, 70, 120))
    while x < w:
        bw = 10 + (j * 5) % 6
        bh = round(h * (0.55 + ((j * 29) % 40) / 100))
        top = h - bh
        d.rectangle([x, top + 2, x + bw - 1, h - 1], fill=_rgba(bodies[j % 3]))
        d.rectangle([x + 2, top, x + bw - 3, top + 1], fill=_rgba(bodies[j % 3]))        # stepped crown
        d.rectangle([x + bw // 2 - 1, top - 2, x + bw // 2, top - 1], fill=_rgba(bodies[j % 3]))
        neon = (FLAM, AQUA)[(j + k) % 2]
        d.line([(x, top + 2), (x + bw - 1, top + 2)], fill=_rgba(neon))                  # neon roof edge
        d.line([(x + 1, top + 5), (x + 1, h - 2)], fill=_rgba(neon))                     # vertical sign
        for yy in range(top + 5, h - 2, 3):
            for xx in range(x + 3, x + bw - 1, 2):
                if (xx * 7 + yy * 3 + j + k) % 4 < 2:
                    d.point((xx, yy), fill=_rgba(PEACH if (xx + yy) % 3 else LEMON))
        x += bw + 1
        j += 1
    return im


def deco(s, w, h, k=0):
    return s.drawn(f"rawm_deco{w}x{h}_{k % 2}", w, h, lambda d, cv: cv.paste(deco_im(w, h, k % 2), (0, 0)))


def boat(s, w, frame=0):
    """A speedboat racing right, a white wake behind it."""
    h = round(w * 0.4)

    def draw(d, im):
        d.polygon([(w * 0.15, h * 0.45), (w - 1, h * 0.45), (w * 0.8, h - 2), (w * 0.2, h - 2)], fill=_rgba(WHITE))
        d.line([(w * 0.2, h * 0.65), (w * 0.9, h * 0.65)], fill=_rgba(FLAM))
        d.polygon([(w * 0.45, h * 0.45), (w * 0.55, h * 0.1), (w * 0.7, h * 0.45)], fill=_rgba(AQUA))
        for j in range(3):
            d.point((round(w * 0.12 - j * 2), h - 2 - (j + frame) % 2), fill=_rgba(WHITE))
    return s.drawn(f"rawm_boat{w}_{frame % 2}", w, h, draw)


def gator(s, w, up=True):
    """An alligator head peeking out of the water: eyes, snout, a toothy smile when up."""
    h = max(4, round(w * 0.35))

    def draw(d, im):
        g, gd = (90, 160, 70), (60, 120, 50)
        d.rounded_rectangle([0, h * 0.35, w - 1, h - 1], radius=1, fill=_rgba(g))
        for x in (w * 0.15, w * 0.35):
            d.ellipse([x - 1, 0, x + 2, h * 0.5], fill=_rgba(g))
            d.point((round(x + 0.5), round(h * 0.2)), fill=_rgba(LEMON))
        d.line([(w * 0.3, h * 0.75), (w - 2, h * 0.75)], fill=_rgba(gd))
        if up:
            for x in range(round(w * 0.45), w - 2, 2):
                d.point((x, round(h * 0.75) - 1), fill=_rgba(WHITE))
    return s.drawn(f"rawm_gator{w}_{int(up)}", w, h, draw)
