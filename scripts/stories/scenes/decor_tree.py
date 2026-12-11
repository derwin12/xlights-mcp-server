"""Bob Rivers 'Decorations' - storybook scenes on the mega trees (--overlay, over the background layers).

    python matrix_scenes.py stories/scenes/decor_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/decor_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. the lights go up: on 'lights' rows of C9 bulbs climb the dark tree one per beat until it is covered; on 'stare' a
   pair of big staring eyes opens on it
2. the first hook: a power pylon rises, lightning on 'power', the bulb rows stutter on 'stations' (the grid can't take
   it), icicle lights drip down on 'icicle', the Earth turns on 'nations'
3. three in the morning - the two trees talk (as Frozen's two-tree conversation): the AAA tree is our house blazing,
   the man in the Santa hat waving on the beats; the AA tree is the neighbour's: dark, a moon and Zs - on the shout
   his angry face pops up with a red '!' and his window light snaps on
4. past Easter: the Easter bunny hops up the tree past coloured eggs; 'amen' - a gold halo, rays and a white glow
5. the fa-la-las: a summer beach (sun, sea, sand, a palm) with two Santas in shades hopping on every 'fa'
6. the end: the whole tree becomes a decorated Christmas tree, every bulb lit, the star on top, and fades out
Width (user 2026-12-04): objects stay <= half the tree wide; only backgrounds and bulb rows go all the way round.
"""

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import (BULB, C9, CHORUS1, FALA, FINAL, FIRE, HOLLY, LIGHTS, NEIGHBOUR, NIGHT, OUTRO, SURF,  # noqa: E402
                          TINSEL, WHITE, WINTER, AMEN, art, art_big, beach, earth, palm, pylon, sky, snowfall, sun,
                          times)

PREFIX = "decor_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def bulb_row(s, k, lit=True, seed=0):
    """One ring of C9 bulbs all the way round the tree (every 3rd pixel), colours shifted per row."""
    W = s.W

    def draw(d, im):
        for x in range(1, W, 3):
            col = C9[(x // 3 + k + seed) % len(C9)] if lit else (40, 40, 45)
            d.point((x, 0), fill=col + (255,))
    return s.drawn(f"dc_trow{W}k{k % len(C9)}s{seed}{'' if lit else 'off'}", W, 1, draw)


def rows_y(s):
    step = 3 if s.H > 60 else 2
    return list(range(s.H - 2, 1, -step * 2))


def eyes(s, key="dc_eyes"):
    """A pair of wide cartoon eyes staring (the neighbours stopping their cars): arched brows, almond whites, a blue
    iris with a black pupil and a white glint - drawn so they can only read as eyes."""
    w, h = 16, 9
    brow, white, iris, pupil = (110, 75, 40, 255), (255, 255, 255, 255), (60, 120, 220, 255), (16, 16, 22, 255)

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(6, 6, 14, 255))                      # dark backing: no bulbs inside
        for x0 in (0, 9):
            d.line([(x0, 1), (x0 + 1, 0), (x0 + 5, 0), (x0 + 6, 1)], fill=brow)      # arched brow
            d.rectangle([x0 + 1, 3, x0 + 5, 7], fill=white)                          # almond white
            d.line([(x0 + 2, 2), (x0 + 4, 2)], fill=white)
            d.line([(x0 + 2, 8), (x0 + 4, 8)], fill=white)
            d.point((x0, 5), fill=white)
            d.point((x0 + 6, 5), fill=white)
            d.rectangle([x0 + 2, 4, x0 + 4, 6], fill=iris)                           # iris
            d.point((x0 + 3, 5), fill=pupil)                                          # pupil
            d.point((x0 + 2, 4), fill=white)                                          # glint
    return s.drawn(key, w, h, draw)


def lights_up(s, a, b):
    s.pic(sky(s, "dc_tnight", (2, 2, 12), (12, 10, 40)), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.5, z=1)
    start = (times(s, "lights", a, b) or [a + 1])[0]
    beats = s.cues.beats_in(start, b - 0.6)
    ys = rows_y(s)
    for k, y in enumerate(ys):
        t = beats[k] if k < len(beats) else beats[-1]
        s.pic(bulb_row(s, k), t, b, s.W / 2, y + 0.5, fade_out=0.5, z=5)
        s.pic(bulb_row(s, k, lit=False), a, t, s.W / 2, y + 0.5, z=4)
    stare = times(s, "stare", a, b)
    if stare:
        e = eyes(s)
        s.show(e, stare[0] - 0.3, b, CX, Y(30), enter="fade", enter_s=0.3, exit="fade", exit_s=0.5, z=12)
        cars = times(s, "cars", a, b)
        if cars:
            s.ring(cars[0], CX, Y(30), WHITE, r=Y(14), width=1, dur=0.5)
    return a, b


def power_hook(s, a, b):
    s.pic(sky(s, "dc_tstorm", (4, 2, 14), (30, 20, 60)), a, b, s.W / 2, s.H / 2, fade_in=0.4, fade_out=0.5, z=1)
    ys = rows_y(s)[::2]
    stations = times(s, "station", a, b)
    st = stations[0] if stations else a + 5
    for k, y in enumerate(ys):                         # the bulbs stay on, then stutter when the grid strains
        on, off = bulb_row(s, k, seed=2), bulb_row(s, k, lit=False)
        s.pic(on, a, st, s.W / 2, y + 0.5, fade_in=0.3, z=5)
        rnd = random.Random(k)
        t, lit = st, True
        while t < st + 2.2:
            d = rnd.uniform(0.12, 0.35) if lit else rnd.uniform(0.05, 0.15)
            s.pic(on if lit else off, t, min(st + 2.2, t + d), s.W / 2, y + 0.5, z=5)
            t += d
            lit = not lit
        s.pic(on, st + 2.2, b, s.W / 2, y + 0.5, fade_out=0.5, z=5)
    ph = Y(40)
    py = s.H - ph / 2
    s.show(pylon(s, 13, ph), a, b, CX, py, enter="bottom", enter_s=0.8, exit="fade", exit_s=0.5, z=10)
    for t in times(s, "power", a, b):
        bolt = art(s, "bolt", 2 if s.H > 60 else 1)
        s.show(bolt, t, t + 0.6, CX - 5, py - ph / 2 - 3, enter="top", enter_s=0.15, exit="fade", exit_s=0.2, z=14)
        s.wash(t, t + 0.08, WHITE, z=30)
        s.ring(t + 0.15, CX, py - ph / 2 + 2, TINSEL, r=Y(18), width=2, dur=0.6)
    for t in stations:
        for dx in (-5, 0, 5):
            s.show(art(s, "spark"), t + abs(dx) * 0.03, t + 0.5, CX + dx, py - ph / 2 + Y(6), enter="pop",
                   exit="fade", exit_s=0.2, z=15)
    ice = times(s, "icicle", a, b)
    if ice:                                            # icicle lights drip down all the way round
        rnd = random.Random(3)
        drop = s.drawn("dc_drip", 1, 3, lambda d, im: [d.point((0, y), fill=(255, 255, 255, 255 - 70 * y))
                                                       for y in range(3)])
        for k, x in enumerate(range(1, s.W, 3)):
            t0 = ice[0] + rnd.uniform(0, 0.6)
            s.glide(drop, [(t0, x, 1), (t0 + rnd.uniform(1.4, 2.2), x, rnd.uniform(Y(20), Y(34)))], z=13)
    nat = times(s, "nation", a, b)
    if nat:                                            # the Earth: the lights seen from space
        r = 7 if s.H > 60 else 6
        s.show(earth(s, r, 0.0), nat[0] - 0.8, nat[0], CX, Y(14), enter="pop", exit=None, z=16)
        s.show(earth(s, r, 1.0), nat[0], b, CX, Y(14), enter=None, exit="fade", exit_s=0.5, z=16)
        s.ring(nat[0], CX, Y(14), TINSEL, r=Y(16), width=1, dur=0.8)
    return a, b


def neighbour(s, a, b):
    """The two-tree conversation at three in the morning."""
    hey = (times(s, "hey", a, b) or [a + 3])[0]
    three = times(s, "three", a, b)
    if s.H > 60:                                       # AAA: our house, blazing
        s.pic(sky(s, "dc_tnight2", NIGHT, (14, 12, 44)), a, b, s.W / 2, s.H / 2, fade_in=0.5, fade_out=0.5, z=1)
        for k, y in enumerate(rows_y(s)[::2]):
            s.pic(bulb_row(s, k, seed=4), a, b, s.W / 2, y + 0.5, fade_in=0.4, fade_out=0.5, z=5)
        g = art_big(s, "guy", 1.5)
        gh = s.size(g)[1]
        s.show(g, a + 0.3, b, CX, s.H - 1 - gh / 2, enter="bottom", enter_s=0.5, exit="fade", exit_s=0.5,
               hits=s.cues.beats_in(a + 1, hey), amp=2, z=12)
        s.show(art(s, "wreath"), a + 0.8, b, CX, s.H - gh - 8, enter="pop", exit="fade", exit_s=0.5, z=12)
    else:                                              # AA: the neighbour's tree, dark until the shout
        s.pic(sky(s, "dc_tnight3", NIGHT, (8, 8, 26)), a, b, s.W / 2, s.H / 2, fade_in=0.5, fade_out=0.5, z=1)
        s.show(art(s, "moon", 2), a, hey, CX + 3, 9, enter="fade", enter_s=0.6, exit="fade", exit_s=0.3, z=6)
        for k in range(3):
            z_ = s.word("Z", WHITE, font=6, scale=1)
            s.glide(z_, [(a + 0.4 + k * 0.7, CX - 5 + k * 4, Y(42) - k * 8), (hey, CX - 4 + k * 4, Y(38) - k * 8)],
                    z=8)
        s.wash(hey, hey + 0.6, (120, 90, 40), z=2, fade_out=0.5)
        s.show(art(s, "neighbour", 2 if s.W >= 28 else 1), hey, b, CX, Y(21), enter="pop", exit="fade",
               exit_s=0.5, hits=s.cues.beats_in(hey + 0.4, b - 0.6), amp=1, z=12)
        bang = s.word("!", FIRE, font=6, scale=2)
        s.show(bang, hey + 0.2, b, CX + 10, Y(12), enter="pop", exit="fade", exit_s=0.4, z=14)
        for t in three:
            s.ring(t, CX, Y(26), FIRE, r=Y(16), width=2, dur=0.5)
    return a, b


def easter_amen(s, a, b):
    easter = (times(s, "easter", a, b) or [a + 3])[0]
    amen = (times(s, "amen", a, b + 1) or [b - 4])[0]
    s.pic(sky(s, "dc_tspring", (70, 140, 200), (150, 210, 150)), a, amen, s.W / 2, s.H / 2, fade_in=0.6,
          fade_out=0.3, z=1)
    grass = s.drawn(f"dc_grass{s.W}", s.W, 4, lambda d, im: [d.line([(0, y), (s.W - 1, y)],
                                                                       fill=(40, 168 - 20 * y, 64, 255))
                                                               for y in range(4)])
    s.pic(grass, a, amen, s.W / 2, s.H - 2, fade_in=0.6, fade_out=0.3, z=2)
    eggs = ["egg_p", "egg_t", "egg_y"]
    rnd = random.Random(9)
    path = [(a + 0.3, CX - 6, s.H - 9)]
    beats = s.cues.beats_in(a + 0.5, amen - 0.3)
    for k, t in enumerate(beats):                      # the bunny hops up the tree, a zig-zag of eggs behind
        f = (k + 1) / max(1, len(beats))
        path.append((t, CX + (4 if k % 2 else -4), s.H - 9 - f * (s.H - 24)))
        if k % 2 == 0:
            s.show(art(s, eggs[k // 2 % 3]), t, amen, path[-1][1] + rnd.choice((-3, 3)), path[-1][2] + 5,
                   enter="pop", exit="fade", exit_s=0.3, z=8)
    s.glide(art(s, "bunny"), path + [(amen, path[-1][1], path[-1][2])], z=12)
    s.ring(easter, path[-1][1], path[-1][2], EASTER_PINK, r=Y(14), width=1, dur=0.6)
    # amen: the gold halo over a white glow, rays on the beats
    s.wash(amen, b, (60, 50, 20), z=1, fade_in=0.3, fade_out=0.5)
    halo = art(s, "halo", 2)
    s.show(halo, amen, b, CX, Y(18), enter="top", enter_s=0.5, exit="fade", exit_s=0.5, z=12)
    s.show(art(s, "star", 2 if s.H > 60 else 1), amen + 0.3, b, CX, Y(34), enter="pop", exit="fade",
           exit_s=0.5, z=12)
    for t in s.cues.beats_in(amen, b - 0.3):
        s.ring(t, CX, Y(34), TINSEL, r=Y(24), width=1, dur=0.6)
    s.twinkle(amen, b, (WHITE, TINSEL), count=10, z=3)
    return a, b


EASTER_PINK = (248, 152, 192)


def fala_beach(s, a, b):
    s.pic(beach(s, "dc_tbeach"), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.6, z=1)
    s.show(sun(s, 4 if s.H > 60 else 3), a, b, CX + 6, Y(10), enter="top", enter_s=0.8, exit="fade", exit_s=0.6,
           z=4)
    ph = Y(22)
    s.show(palm(s, ph), a + 0.5, b, CX - 9, s.H * 72 // 100 - ph / 2 + 1, enter="fade", enter_s=0.6, exit="fade",
           exit_s=0.6, z=5)
    sand = s.H * 72 // 100
    k1, k2 = art(s, "santa_beach"), art(s, "santa_beach2")
    fa = times(s, "fa", a, b)
    beats = s.cues.beats_in(a + 0.5, b - 0.6)
    for who, x in ((0, CX - 2), (1, CX + 6)):
        y = sand + 2
        marks = [a + 0.5] + beats + [b - 0.6]
        for i, (t0, t1) in enumerate(zip(marks, marks[1:])):
            key = (k1, k2)[(i + who) % 2]
            hop = any(t0 - 0.05 <= f < t1 for f in fa)
            s.pic(key, t0, t1, x, y - (3 if hop else 0), z=10 + who)
    for t in fa[::2]:
        s.ring(t, CX + 2, sand, SURF, r=Y(12), width=1, dur=0.5)
    return a, b


def finale(s, a, end):
    s.wash(a, end, (10, 60, 25), z=1, fade_in=1.0, fade_out=2.0)
    ys = rows_y(s)
    marks = s.cues.beats_in(a, a + 4) or [a]
    for k, y in enumerate(ys):
        t = marks[min(len(marks) - 1, k * len(marks) // len(ys))]
        s.pic(bulb_row(s, k, seed=1), t, end, s.W / 2, y + 0.5, fade_out=2.0, z=5)
    star = art(s, "star", 2 if s.H > 60 else 1)
    s.show(star, a + 1.5, end, CX, s.size(star)[1] / 2 + 1, enter="top", enter_s=0.6, exit="fade", exit_s=2.0,
           hits=s.cues.bars_in(a + 2.5, end - 3), amp=1, z=12)
    s.twinkle(a + 1, end, (WHITE, TINSEL, BULB), count=8, z=6)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    end = s.cues.duration - 0.1
    w = [lights_up(s, 8.6, LIGHTS[1]),
         power_hook(s, CHORUS1[0], CHORUS1[1]),
         neighbour(s, NEIGHBOUR[0], NEIGHBOUR[1]),
         easter_amen(s, 83.2, AMEN[1]),
         fala_beach(s, FALA[0], FALA[1]),
         finale(s, OUTRO[0], end)]
    s.windows = sorted(w)
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
