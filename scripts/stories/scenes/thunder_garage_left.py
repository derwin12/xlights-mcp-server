"""'The Thunder Rolls' - Matrix Garage Left (48x27 QA, Custom model): the storm out on the open prairie.
(Garage Right plays the music video, so this door gets its own story - user 2026-12-06: "can we add a story book
scene to the garage left matrix".)

    python matrix_scenes.py stories/scenes/thunder_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --out SEQ

  intro     the prairie at night, fence posts along the horizon; the storm front rolls in from the right, lightning
            flickering inside it on the recorded thunder cracks
  verse 1   the lonely highway: the road runs to the horizon, its centre dashes rushing on the beats, telephone poles
            sliding past each bar, rain
  hook 1    the clouds roll across on each 'rolls', a bolt hits the plain on each 'thunder'; THUNDER up top
  verse 2   inside: a big 3:30 clock ticking on the beats beside the rain-streaked window
  chorus 1  the storm on the plains: the cloud bank rolls back and forth each bar, bolts strike the lone tree,
            the ground flashes
  verse 3   the car comes up the highway through the rain, headlights first; the porch light waits on the right
  chorus 2  the storm at its worst: a wall of cloud, heavy rain, bolts on every 'thunder' / 'lightnin', ROLLS
  outro     the storm rolls away to the left, the rain stops, dawn comes up over the prairie
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (AMBER, INDIGO, NEON, NEONY, STEEL, VIOLET, WHITE, art, art_big, bolt_path,  # noqa: E402
                            choruses, rainfall, sky, times)

PREFIX = "thunder_garage_left"
CRACKS = Path(__file__).with_name("thunder_cracks.json")
NIGHT = ((4, 4, 18), (22, 20, 50))


def prairie(s, key="tr_gl_prairie", lit=False):
    """Flat dark plain below a low horizon, fence posts along it, a lone bare tree on the left."""
    W, H = s.W, s.H

    def draw(d, im):
        hy = H - 8
        ground = (30, 36, 28, 255) if not lit else (60, 70, 46, 255)
        d.rectangle([0, hy, W - 1, H - 1], fill=ground)
        d.line([(0, hy), (W - 1, hy)], fill=(70, 80, 110, 255) if not lit else (200, 150, 110, 255))
        for x in range(2, W, 6):                                   # the fence
            d.line([(x, hy - 2), (x, hy)], fill=(90, 70, 50, 255))
        d.line([(0, hy - 1), (W - 1, hy - 1)], fill=(70, 56, 40, 255))
        tx = 8                                                     # the lone tree
        d.line([(tx, hy - 1), (tx, hy - 9)], fill=(70, 50, 34, 255), width=1)
        for dx, dy in ((-3, -12), (3, -11), (-2, -7), (2, -6)):
            d.line([(tx, hy - 6), (tx + dx, hy + dy + 2)], fill=(70, 50, 34, 255))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def cloud_bank(s, w, h, dark=(40, 40, 72), rim=(92, 142, 224), key="tr_gl_cloud"):
    import random

    def draw(d, im):
        rnd = random.Random(w * 3 + h)
        for _ in range(w // 3):
            cx, cy = rnd.randint(0, w - 1), rnd.randint(h // 3, h - 1)
            r = rnd.randint(3, 6)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=dark + (255,))
        for x in range(w):                                         # a lit rim along the bottom
            for y in range(h - 1, -1, -1):
                if im.getpixel((x, y))[3]:
                    d.point((x, y), fill=rim + (255,))
                    break
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def road(s, phase):
    """The highway running to the horizon in perspective; phase 0/1 shifts the centre dashes."""
    W, H = s.W, s.H

    def draw(d, im):
        hy = H - 8
        for y in range(hy, H):
            f = (y - hy) / 8
            half = 1 + f * 14
            d.line([(W / 2 - half, y), (W / 2 + half, y)], fill=(58, 58, 66, 255))
            if (y + phase) % 3 == 0:
                d.point((W // 2, y), fill=(226, 200, 60, 255))
    return s.drawn(f"tr_gl_road{phase}", W, H, draw)


def pole(s):
    def draw(d, im):
        d.line([(1, 0), (1, 13)], fill=(90, 66, 44, 255))
        d.line([(0, 2), (2, 2)], fill=(90, 66, 44, 255))
    return s.drawn("tr_gl_pole", 3, 14, draw)


def strike(s, t, x, k, h=None):
    """A bolt from the clouds to the plain at x, with a double flash and a ground glow."""
    h = h or s.H - 8
    b = bolt_path(s, 9, h, seed=300 + k)
    s.pic(b, t, t + 0.12, x, h / 2, z=30)
    s.pic(b, t + 0.18, t + 0.45, x, h / 2, fade_out=0.25, z=30)
    s.wash(t, t + 0.1, (150, 150, 230), z=3, fade_out=0.08)
    s.ring(t + 0.05, x, h, WHITE, r=6, width=1, dur=0.35, z=29)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    ch = choruses(s)
    plain = prairie(s)

    def low(img):                                  # pictures are cropped to what they draw: sit them on the bottom
        return H - s.size(img)[1] / 2
    clouds = cloud_bank(s, W * 2, 10)
    cw = s.size(clouds)[0]
    cracks = json.loads(CRACKS.read_text()) if CRACKS.exists() else []

    def night(a, b, fi=0.5, fo=0.4, key=("tr_gl_night",) + NIGHT):
        s.pic(sky(s, key[0], *key[1:]), a, b, W / 2, H / 2, fade_in=fi, fade_out=fo, z=1)
        s.pic(plain, a, b, W / 2, low(plain), fade_in=fi, fade_out=fo, z=4)

    # intro: the storm front rolls in from the right
    a, b = 0.4, 16.5
    night(a, b, fi=1.5)
    s.glide(clouds, [(a + 0.5, W + cw / 2, 5), (b, W / 2, 5)], z=8)
    for k, t in enumerate(t for t in cracks if a < t < b):
        s.wash(t, t + 0.15, (110, 110, 200), z=2, fade_out=0.12)
        strike(s, t, (34, 40, 28, 38)[k % 4], k)

    # verse 1: the lonely highway
    a, b = b, ch[0]["a"]
    night(a, b)
    beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(road(s, k % 3), p, q, W / 2, low(road(s, k % 3)), z=5)
    bars = c.bars_in(a + 0.3, b - 1.5)
    for t in bars:                                          # poles slide past on the right, growing
        s.pic(pole(s), t, t + 1.8, W / 2 + 6, H - 13, to=(W + 4, H - 6), z=7)
    s.pic(clouds, a, b, W / 2, 5, fade_out=0.4, z=8)
    rainfall(s, a, b, n=10, z=20)

    # hook 1: the clouds roll on 'rolls', bolts on 'thunder'
    h = ch[0]
    a, b = h["a"], h["z"]
    night(a, b, fi=0.2)
    word = s.word("THUNDER", WHITE, font=6, shade=NEON)
    s.pic(word, a + 0.3, b - 0.3, W / 2, 12, fade_in=0.3, fade_out=0.3, z=25)
    rolls = times(s, "rolls", a, b)
    marks = [a] + rolls + [b]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        x0, x1 = (W / 2 - 12, W / 2 + 12) if k % 2 == 0 else (W / 2 + 12, W / 2 - 12)
        s.pic(clouds, p, q, x0, 5, to=(x1, 5), z=8)
    for k, t in enumerate(h["thunder"]):
        strike(s, t, (36, 12)[k % 2], k + 10)
    rainfall(s, a, b, n=16, z=20)

    # verse 2: inside, the big 3:30 clock by the rain-streaked window
    a, b = b, ch[1]["a"]
    s.pic(sky(s, "tr_gl_room", (40, 30, 26), (20, 16, 14)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.4, z=1)

    def window(d, im):
        d.rectangle([0, 0, 15, 17], fill=(10, 12, 34, 255), outline=(120, 90, 50, 255))
        d.line([(8, 0), (8, 17)], fill=(120, 90, 50, 255))
        d.line([(0, 9), (15, 9)], fill=(120, 90, 50, 255))
    win = s.drawn("tr_gl_window", 16, 18, window)
    s.pic(win, a, b, 37, 12, fade_in=0.5, fade_out=0.4, z=5)
    for k, t in enumerate(c.bars_in(a + 1, b - 1)[1::3]):          # lightning beyond the window
        s.wash(t, t + 0.1, (60, 60, 120), z=2, fade_out=0.08)
    clock = art_big(s, "clock", 2.0)
    s.show(clock, a + 0.4, b - 0.2, 14, H / 2, enter="pop", exit="fade",
           hits=c.beats_in(a + 1, b - 0.6), amp=1, z=10)

    # chorus 1: the storm on the plains - clouds roll each bar, bolts strike the lone tree
    h = ch[1]
    a, b = h["a"], h["z"]
    night(a, b, fi=0.2, key=("tr_gl_storm", (10, 6, 30), (36, 28, 70)))
    bars = [a] + c.bars_in(a + 0.3, b - 0.3) + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        x0, x1 = (W / 2 - 12, W / 2 + 12) if k % 2 == 0 else (W / 2 + 12, W / 2 - 12)
        s.pic(clouds, p, q, x0, 5, to=(x1, 5), z=8)
    hits = sorted(h["thunder"] + h["strike"])
    for k, t in enumerate(hits):
        strike(s, t, 9 if k % 3 == 0 else (30, 40)[k % 2], k + 20)
        if k % 3 == 0:
            s.wash(t, t + 0.25, WHITE, z=24, fade_out=0.2)
    rainfall(s, a, b, n=20, z=20)

    # verse 3: the car comes up the highway, the porch light waits
    a, b = b, ch[2]["a"]
    night(a, b)
    s.pic(road(s, 0), a, b, W / 2, low(road(s, 0)), fade_in=0.5, fade_out=0.4, z=5)
    porch = art(s, "porch")
    s.show(porch, a + 0.5, b - 0.2, W - 6, H - 12, enter="fade", exit="fade", z=9)
    car = art(s, "car")
    drive = (times(s, "drive", a, b) or [b - 6])[0]
    s.pic(car, a + 1, drive, -10, H - 4, to=(W / 2 + 6, H - 4), z=12)
    s.pic(car, drive, b - 0.3, W / 2 + 6, H - 4, fade_out=0.4, z=12)
    lamp = s.drawn("tr_gl_beam", 6, 2, lambda d, im: d.rectangle([0, 0, 5, 1], fill=(255, 240, 190, 200)))
    s.pic(lamp, a + 1, drive, -2, H - 4, to=(W / 2 + 14, H - 4), z=13)
    for t in times(s, "lightnin", a, b) + times(s, "flashes", a, b):
        strike(s, t, 20, 40)
    rainfall(s, a, b, n=10, z=20)

    # chorus 2: the storm at its worst
    h = ch[2]
    a, b = h["a"], h["z"]
    night(a, b, fi=0.2, key=("tr_gl_storm2", (16, 4, 34), (60, 22, 80)))
    wall = cloud_bank(s, W * 2, 14, dark=(50, 30, 80), rim=(148, 112, 228), key="tr_gl_wall")
    bars = [a] + c.bars_in(a + 0.3, b - 0.3) + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        x0, x1 = (W / 2 - 14, W / 2 + 14) if k % 2 == 0 else (W / 2 + 14, W / 2 - 14)
        s.pic(wall, p, q, x0, 7, to=(x1, 7), z=8)
    rl = s.word("ROLLS", NEONY, font=6, shade=NEON)
    for t in times(s, "rolls", a, b):
        s.pic(rl, t, t + 2.0, W / 2, 16, fade_in=0.15, fade_out=0.5, z=25)
    for k, t in enumerate(sorted(h["thunder"] + h["strike"])):
        strike(s, t, (10, 24, 38)[k % 3], k + 50)
    rainfall(s, a, b, n=26, z=20, color=(220, 200, 255))

    # outro: the storm rolls off to the left, dawn
    a, b = b, end
    dawn = 18.0
    night(a, b - dawn + 2, fo=3.0)
    s.pic(sky(s, "tr_gl_dawn", (40, 40, 100), (230, 140, 110)), b - dawn, b, W / 2, H / 2, fade_in=6.0, fade_out=2.0, z=1)
    lit = prairie(s, "tr_gl_prairie_lit", lit=True)
    s.pic(lit, b - dawn, b, W / 2, low(lit), fade_in=6.0, fade_out=2.0, z=4)
    sun = s.drawn("tr_gl_sun", 9, 5, lambda d, im: d.pieslice([0, 0, 8, 9], 180, 360, fill=(255, 200, 90, 255)))
    s.pic(sun, b - dawn + 4, b, W * 0.7, H - 6, to=(W * 0.7, H - 10), fade_in=3.0, fade_out=2.0, z=3)
    s.glide(clouds, [(a, W / 2, 5), (b - dawn + 4, -cw / 2, 5)], z=8)
    rainfall(s, a, b - dawn, n=8, z=20)
    for t in [t for t in cracks if a < t < b]:
        s.wash(t, t + 0.15, (110, 110, 200), z=2, fade_out=0.12)
    s.windows = [(0.0, end)]
