"""Pitbull 'Fireball' - Matrix Seeds (28x27 QA, 28x41 production; centred in taller windows): the alley outside the club.

    python matrix_scenes.py stories/scenes/fireball_seeds_alley.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Matrix Seeds" --size 28x27 --out ...

Intro (the video's opening): the FIREBALL poster on the brick wall under a slanting spotlight; 'mr worldwide' -
the car's headlights come up the dark alley and flash on the beats.
Hooks: the club door is on fire - the brick wall glows red, flames along the bottom on the beats, FIRE BALL on the
word, the poster shakes on the bars.
Variety: verse 2 + 3 the vintage car drives across the alley and parks, its headlights flash on 'came' / 'conquered';
the bridge 'taking it down / bringing it back': the poster slides DOWN off the wall and back.
The end: the car drives off into the rain with a Santa hat on the roof.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import (AMBER, CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, SILVER, WHITE, art,  # noqa: E402
                             choruses, times, verses)

PREFIX = "fb_seeds"
CX, CY = 14, 13


def wall(s, a, b, glow=False):
    W, H = s.W, s.H

    def draw(d, im):
        dk, ln = ((70, 12, 6, 255), (130, 30, 10, 255)) if glow else ((22, 20, 26, 255), (44, 40, 50, 255))
        d.rectangle([0, 0, W - 1, H - 1], fill=dk)
        for y in range(0, H, 3):
            d.line([(0, y), (W - 1, y)], fill=ln)
            off = 0 if (y // 3) % 2 else 2
            for x in range(off, W, 4):
                d.line([(x, y), (x, y + 2)], fill=ln)
    s.pic(s.drawn(f"wall{W}x{H}{'g' if glow else ''}", W, H, draw), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5,
          z=2)


def beam(s, a, b):
    def draw(d, im):
        d.polygon([(6, 0), (12, 0), (24, 26), (10, 26)], fill=(255, 255, 255, 40))
    s.pic(s.drawn("beam28", 28, 27, draw), a, b, CX, CY, fade_in=0.6, fade_out=0.6, z=4)


def rain(s, a, b):
    drop = s.drawn("rain", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(120, 140, 200, 255)))
    for k, t in enumerate([a + i * 0.07 for i in range(int((b - a) / 0.07))]):
        x = (k * 7) % s.W
        s.glide(drop, [(t, x, -2), (t + 0.7, x - 1, s.H + 2)], z=6)


def build(s):
    global CX, CY
    CX, CY = s.W / 2, s.H / 2
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0)
    py = CY - 4
    # intro: the poster on the wall, then headlights
    a, b = vs[0]
    wall(s, a, b)
    beam(s, a, 15.0)
    s.show(art(s, "poster", 2), a, b, CX, py, enter="fade", enter_s=1.0, exit="fade", exit_s=0.4, z=10)
    hl = s.drawn("headlights", 28, 6, lambda d, im: (d.ellipse([3, 0, 9, 5], fill=(255, 250, 220, 255)),
                                                     d.ellipse([18, 0, 24, 5], fill=(255, 250, 220, 255))))
    for k, t in enumerate(c.beats_in(15.0, b)[::2]):
        s.show(hl, t, t + 0.35, CX, s.H - 5, enter="fade", enter_s=0.05, exit="fade", exit_s=0.25, z=14)
    # hooks: the wall glows, flames along the bottom
    for h in ch:
        a, b = h["a"], h["z"]
        wall(s, a, b, glow=True)
        s.show(art(s, "poster", 2), a, b, CX, py, enter="pop", enter_s=0.3, exit="fade", exit_s=0.3,
               hits=c.bars_in(a + 0.4, b), amp=1, z=10)
        fl = [art(s, "flame"), art(s, "flame2")]
        beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
        for i, (p, q) in enumerate(zip(beats, beats[1:])):
            for j, x in enumerate(range(2, s.W, 5)):
                s.pic(fl[(i + j) % 2], p, q, x + 0.5, s.H - 4, z=14)
        for t in h["balls"]:
            s.show(s.word("FIRE", GOLD, font=6, shade=DEEP), t, t + 1.4, CX, 4, enter="left", enter_s=0.2,
                   exit="fade", exit_s=0.2, z=30)
            s.show(s.word("BALL", RED, font=6, shade=(80, 0, 0)), t + 0.3, t + 1.4, CX, s.H - 5, enter="right",
                   enter_s=0.2, exit="fade", exit_s=0.2, z=30)
            s.wash(t, t + 0.2, WHITE, z=40, fade_out=0.15)
    # verse 2 and 3: the car drives in and parks; headlights flash on the words
    car = art(s, "car")
    for a, b in vs[1:3]:
        wall(s, a, b)
        y = s.H - 6
        s.glide(car, [(a, -12, y), (a + 2.5, CX, y), (b - 0.6, CX, y), (b, s.W + 12, y)], z=12)
        for t in times(s, "came", a, b) + times(s, "conquer", a, b) + times(s, "map", a, b) + times(s, "usa", a, b):
            s.wash(t, t + 0.2, CREAM, z=8, fade_out=0.2)
            s.ring(t, CX + 10, y - 1, GOLD, r=8, width=1, dur=0.4)
    # the bridge: the poster slides down on 'down', back up on 'back' (the 'back' lines are in hook 4)
    a, b = vs[3]
    wall(s, a, b)
    beam(s, a, b)
    downs = times(s, "down", a, b)
    pts = [(a, CX, py)]
    for k, t in enumerate(downs):
        pts += [(t - 0.05, CX, pts[-1][2]), (t + 0.2, CX, py + (k + 1) * (s.H / 2 + 6) / max(1, len(downs)))]
    pts.append((b, CX, pts[-1][2]))
    pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
    s.glide(art(s, "poster", 2), pts, z=10)
    # the end: the car drives off in the rain, a Santa hat on the roof
    a, b = vs[4]
    wall(s, a, end)
    rain(s, a, end - 0.5)
    y = s.H - 6
    pts = [(a, -12, y), (a + 3, CX, y), (end - 3.0, CX, y), (end - 0.2, s.W + 14, y)]
    s.glide(car, pts, z=12)
    s.glide(art(s, "santa"), [(t, x - 3, y - 6) for t, x, _ in pts], z=13)
    for t in times(s, "fireball", a, end):
        s.wash(t, t + 0.3, EMBER, z=8, fade_out=0.3)
    s.windows = [(0.0, end)]
