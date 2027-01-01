"""Bob Rivers 'Decorations' - Matrix - 2R (48x32): the street outside, a tour of the video's places all song.

    python matrix_scenes.py stories/scenes/decor_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  intro     the house in the dark, the first bulbs flicker on
  lights    the roofline fills in bulb by bulb; a car drives up on 'cars' and stops, its driver's eyes go wide on 'stare'
  roof      Santa drops onto the roof, candy canes pop up in the yard, the plastic reindeer slides in
  hook 1    the power station beside the house: smoke puffs on the beats, the house stutters on 'stations', icicle
            lights drip from the eaves, a cargo of lights - the Earth glows over the roof on 'nations'
  hook 2    the fire truck drives in with its light flashing on 'fire', the radiation sign glows over the roof, the
            neighbour's window snaps on
  3 a.m.    the moon; the neighbour shouts from his window - a red '!' bubble
  winter    the house stays lit through the months - a calendar page flips JAN FEB MAR APR, snow turns to rain to a
            green spring lawn, the Easter bunny hops past on 'easter'
  amen      the white church, three nuns dancing on the beats
  manger    the stable under a star: the manger, the wise men walk in, nutcrackers march, the drummer drums
  fa la     a summer beach: Santas run along the surf on the 'fa's, the sun, a palm
  last hook the house blazing, colours cycling per beat, the power bolt again
  the end   the white garage door: MERRY / CHRISTMAS, a wreath
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import (AMEN, BULB, C9, CHORUS1, CHORUS2, FALA, FINAL, FIRE, HOLLY, INTRO, LIGHTS, MANGER,  # noqa: E402
                          NEIGHBOUR, NIGHTB, OUTRO, ROOF, SURF, TINSEL, WHITE, WINTER, art, beach, blink_pics,
                          earth, garage_door, house, palm, radiation, sky, snowfall, sun, times, walker)

PREFIX = "decor_2r"
HX, HW, HH = 18, 30, 22          # our house: centre x, size


def street(s, a, b, key="dc_2rnight", fi=0.5, fo=0.5):
    W, H = s.W, s.H
    s.pic(sky(s, key, (2, 2, 14), (16, 14, 50)), a, b, W / 2, H / 2, fade_in=fi, fade_out=fo, z=1)
    road = s.drawn(f"dc_road{W}", W, 3, lambda d, im: (d.rectangle([0, 0, W - 1, 2], fill=(30, 30, 36, 255)),
                                                       [d.point((x, 1), fill=(200, 180, 60, 255))
                                                        for x in range(1, W, 6)]))
    s.pic(road, a, b, W / 2, H - 1.5, fade_in=fi, fade_out=fo, z=2)


def hy(s):
    return s.H - 3 - HH / 2


def lit_house(s, a, b, lit=1.0, seed=0, fi=0.0, fo=0.0, z=5):
    s.pic(house(s, HW, HH, lit, seed=seed), a, b, HX, hy(s), fade_in=fi, fade_out=fo, z=z)


def power_station(s, key="dc_plant"):
    w, h = 14, 16

    def draw(d, im):
        d.rectangle([0, 6, w - 1, h - 1], fill=(70, 70, 80, 255))
        d.rectangle([2, 0, 4, 6], fill=(110, 110, 120, 255))          # chimney
        d.rectangle([8, 3, 10, 6], fill=(110, 110, 120, 255))
        for x in range(2, w - 2, 3):
            d.point((x, 10), fill=(250, 200, 110, 255))
        d.line([(0, 6), (w - 1, 6)], fill=(140, 140, 150, 255))
    return s.drawn(key, w, h, draw)


def smoke(s):
    return s.drawn("dc_smoke", 4, 3, lambda d, im: d.ellipse([0, 0, 3, 2], fill=(120, 120, 130, 200)))


def calendar(s, month, key="dc_cal"):
    w, h = 15, 13

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(245, 245, 245, 255))
        d.rectangle([0, 0, w - 1, 3], fill=(224, 40, 48, 255))
        for x in (3, 11):
            d.point((x, 0), fill=(60, 60, 70, 255))
        for y in range(10, h - 1, 2):
            for x in range(2, w - 2, 3):
                d.point((x, y), fill=(160, 160, 170, 255))
    base = s.drawn(key, w, h, draw)
    return base, s.word(month, (40, 40, 60), font=5)


def church(s, key="dc_church"):
    w, h = 20, 22

    def draw(d, im):
        d.rectangle([2, 10, w - 3, h - 1], fill=(235, 235, 230, 255))
        d.polygon([(1, 10), (w // 2, 4), (w - 2, 10)], fill=(150, 60, 50, 255))
        d.rectangle([w // 2 - 2, 0, w // 2 + 1, 6], fill=(235, 235, 230, 255))   # steeple
        d.line([(w // 2 - 1, 0), (w // 2 - 1, 2)], fill=(224, 208, 88, 255))
        d.rectangle([w // 2 - 2, h - 6, w // 2 + 1, h - 1], fill=(110, 60, 30, 255))
        for x in (5, w - 7):
            d.rectangle([x, 13, x + 1, 16], fill=(120, 170, 230, 255))
    return s.drawn(key, w, h, draw)


def stable(s, key="dc_stable"):
    w, h = 30, 18

    def draw(d, im):
        d.polygon([(0, 6), (w // 2, 0), (w - 1, 6)], fill=(110, 70, 35, 255))
        d.rectangle([2, 6, 3, h - 1], fill=(90, 55, 25, 255))
        d.rectangle([w - 4, 6, w - 3, h - 1], fill=(90, 55, 25, 255))
        d.rectangle([4, 7, w - 5, h - 1], fill=(40, 25, 15, 255))
        d.rectangle([0, h - 2, w - 1, h - 1], fill=(200, 170, 80, 255))         # straw
    return s.drawn(key, w, h, draw)


def bubble(s, key="dc_bubble"):
    w, h = 9, 8

    def draw(d, im):
        d.ellipse([0, 0, w - 1, h - 3], fill=(255, 255, 255, 255))
        d.polygon([(1, h - 4), (0, h - 1), (4, h - 3)], fill=(255, 255, 255, 255))
        d.rectangle([4, 1, 4, 3], fill=(224, 40, 48, 255))
        d.point((4, 5), fill=(224, 40, 48, 255))
    return s.drawn(key, w, h, draw)


def nb_window(s, lit, key="dc_nbwin"):
    """The neighbour's house at the right edge: a dark wall with one window, lit or not."""
    w, h = 10, 18

    def draw(d, im):
        d.rectangle([0, 3, w - 1, h - 1], fill=(40, 36, 50, 255))
        d.polygon([(0, 3), (w - 1, 0), (w - 1, 3)], fill=(30, 26, 36, 255))
        d.rectangle([3, 6, 7, 10], fill=(250, 200, 110, 255) if lit else (20, 20, 30, 255))
        d.line([(5, 6), (5, 10)], fill=(60, 40, 30, 255))
    return s.drawn(f"{key}{'on' if lit else 'off'}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    rnd = random.Random(5)

    # intro + lights: the roofline fills in, the car stops, wide eyes
    a, b = INTRO[0] + 0.3, ROOF[0]
    street(s, a, b + 0.4, fo=0.0)
    beats = c.beats_in(LIGHTS[0], b)
    lit_house(s, a, LIGHTS[0], 0.0, fi=1.0)
    marks = [LIGHTS[0]] + beats + [b]
    for k, (t0, t1) in enumerate(zip(marks, marks[1:])):
        lit_house(s, t0, t1, min(1.0, (k + 1) / max(1, len(marks) - 2)))
    cars = (times(s, "cars", a, b) or [15.6])[0]
    stare = (times(s, "stare", a, b) or [16.2])[0]
    car = art(s, "car")
    s.glide(car, [(cars - 1.5, -8, H - 5), (cars, W - 9, H - 5), (b, W - 9, H - 5)], z=10)
    eyes = s.drawn("dc_careyes", 6, 2, lambda d, im: [d.rectangle([x, 0, x + 1, 1], fill=(255, 255, 255, 255))
                                                      for x in (0, 4)])
    s.show(eyes, stare, b, W - 10, H - 9, enter="pop", exit=None, z=11)
    s.ring(stare, W - 10, H - 9, WHITE, r=8, width=1, dur=0.5)

    # roof: Santa on the roof, candy canes, the reindeer
    a, b = ROOF
    lit_house(s, a, b, 1.0, seed=1)
    street(s, a + 0.4, b, fi=0.0, fo=0.0)
    santa = times(s, "santa", a, b) or [a + 0.6]
    roof_y = hy(s) - HH / 2
    s.glide(art(s, "santa"), [(santa[0], HX + 6, -7), (santa[0] + 0.6, HX + 6, roof_y + 2), (b, HX + 6, roof_y + 2)],
            z=12)
    canes = times(s, "canes", a, b) or [a + 4]
    for k, x in enumerate((3, 6, 37, 40, 43)):
        s.show(art(s, "cane"), canes[0] + k * 0.15, b, x, H - 8, enter="bottom", enter_s=0.25, exit=None, z=9)
    deer = times(s, "reindeer", a, b) or [a + 6]
    s.glide(art(s, "reindeer"), [(deer[0], W + 7, H - 8), (deer[0] + 0.8, 40, H - 9), (b, 40, H - 9)], z=8)
    for t in times(s, "everywhere", a, b):
        s.twinkle(t, b, C9, count=10, z=3)

    # hook 1: the power station strains
    a, b = CHORUS1
    street(s, a, b, key="dc_2rnight", fi=0.0, fo=0.0)
    on, off = house(s, HW, HH, 1.0, seed=2), house(s, HW, HH, 0.0, seed=2)
    stations = times(s, "station", a, b)
    st = stations[0] if stations else a + 5
    s.pic(on, a, st, HX, hy(s), z=5)
    blink_pics(s, on, off, st, st + 2.4, HX, hy(s), z=5, seed=1)
    s.pic(on, st + 2.4, b, HX, hy(s), z=5)
    s.show(power_station(s), a, b, W - 7, H - 3 - 8, enter="right", enter_s=0.6, exit=None, z=6)
    wire = s.drawn("dc_wire", 12, 3, lambda d, im: [d.point((x, round(2 * (1 - ((x - 6) / 6) ** 2))),
                                                            fill=(90, 90, 100, 255)) for x in range(12)])
    s.pic(wire, a + 0.6, b, HX + HW / 2 + 5, hy(s) - 6, z=4)
    for t in c.beats_in(a + 0.6, b)[::2]:
        s.glide(smoke(s), [(t, W - 10, H - 20), (t + 1.6, W - 12, H - 30)], z=7)
    for t in times(s, "power", a, b):
        s.show(art(s, "bolt"), t, t + 0.5, W - 9, H - 24, enter="top", enter_s=0.12, exit="fade", exit_s=0.2, z=14)
        s.wash(t, t + 0.08, WHITE, z=30)
    for t in times(s, "icicle", a, b):
        drip = s.drawn("dc_drip2", 1, 2, lambda d, im: [d.point((0, y), fill=(220, 240, 255, 255)) for y in range(2)])
        eave = hy(s) - HH / 2 + HH * 2 // 5
        for k, x in enumerate(range(HX - HW // 2 + 2, HX + HW // 2 - 1, 3)):
            t0 = t + 0.05 * k
            s.glide(drip, [(t0, x, eave + 1), (t0 + 0.8, x, eave + 4), (min(b, t0 + 4), x, eave + 4)], z=8)
    nat = times(s, "nation", a, b)
    if nat:
        s.show(earth(s, 5, 1.0), nat[0], b, 7, 7, enter="pop", exit="fade", exit_s=0.4, z=12)
        s.ring(nat[0], 7, 7, TINSEL, r=10, width=1, dur=0.7)

    # hook 2: fire truck, radiation, the neighbour's window
    a, b = CHORUS2
    street(s, a, b, fi=0.0, fo=0.0)
    lit_house(s, a, b, 1.0, seed=3)
    fire = (times(s, "fire", a, b) or [a + 4])[0]
    truck = art(s, "firetruck")
    s.glide(truck, [(fire - 1.2, -9, H - 6), (fire, 12, H - 6), (b, 12, H - 6)], z=12)
    siren_on = s.drawn("dc_siron", 3, 1, lambda d, im: d.line([(0, 0), (2, 0)], fill=(255, 40, 40, 255)))
    siren_off = s.drawn("dc_siroff", 3, 1, lambda d, im: d.line([(0, 0), (2, 0)], fill=(60, 120, 255, 255)))
    t, k = fire, 0
    while t < b - 0.1:
        s.pic((siren_on, siren_off)[k % 2], t, min(b, t + 0.2), 13, H - 10, z=13)
        t += 0.2
        k += 1
    rad = (times(s, "radiat", a, b) or [a + 8])[0]
    s.show(radiation(s, 5), rad, b - 2.5, HX, hy(s) - HH / 2 - 1, enter="pop", exit="fade", exit_s=0.4,
           hits=c.beats_in(rad + 0.3, b - 3), amp=1, z=14)
    s.ring(rad, HX, hy(s) - HH / 2 - 1, (120, 255, 80), r=16, width=2, dur=0.8)
    pat = (times(s, "patience", a, b) or [b - 1.5])[0]
    nbr = (times(s, "neighbor", a + 5, b) or [pat - 1.5])[0]
    s.pic(nb_window(s, False), a, nbr, W - 5, H - 3 - 9, z=6)
    s.pic(nb_window(s, True), nbr, b, W - 5, H - 3 - 9, z=6)

    # 3 a.m.: the moon, the neighbour shouts from his window
    a, b = NEIGHBOUR
    street(s, a, b, fi=0.0, fo=0.0)
    lit_house(s, a, b, 1.0, seed=4)
    s.show(art(s, "moon"), a, b, 6, 6, enter="fade", enter_s=0.5, exit=None, z=3)
    s.pic(nb_window(s, True), a, b, W - 5, H - 3 - 9, z=6)
    hey = (times(s, "hey", a, b) or [a + 3])[0]
    s.show(art(s, "neighbour"), hey, b, W - 5, H - 3 - 15, enter="bottom", enter_s=0.3, exit=None, z=8)
    s.show(bubble(s), hey + 0.2, b, W - 13, H - 3 - 21, enter="pop", exit=None,
           hits=c.beats_in(hey + 0.5, b - 0.3), amp=1, z=9)

    # winter -> spring: the calendar flips, the house stays lit
    a, b = WINTER
    egg = (times(s, "easter", a, b) or [b - 2.5])[0]
    spring = egg - 6.0
    s.pic(sky(s, "dc_2rwint", (6, 8, 30), (40, 60, 110)), a, spring, W / 2, H / 2, fade_in=0.3, fade_out=0.8, z=1)
    s.pic(sky(s, "dc_2rspring", (90, 160, 225), (180, 225, 245)), spring - 0.8, b, W / 2, H / 2, fade_in=0.8,
          fade_out=0.3, z=1)
    lawn = s.drawn(f"dc_lawn{W}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(40, 160, 60, 255)))
    snowy = s.drawn(f"dc_snowlawn{W}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(220, 230, 245, 255)))
    s.pic(snowy, a, spring, W / 2, H - 1.5, z=2)
    s.pic(lawn, spring, b, W / 2, H - 1.5, z=2)
    lit_house(s, a, b, 1.0, seed=5, fi=0.3, fo=0.3)
    snowfall(s, a, spring - 3.0, 0, W, n=14, seed=21, z=20, key="flake_s")
    snowfall(s, spring - 3.0, spring, 0, W, n=14, seed=22, key="raindrop", z=20)
    months = ["JAN", "FEB", "MAR", "APR"]
    bars = c.bars_in(a + 0.5, b - 0.5)
    flips = [bars[i * len(bars) // 4] for i in range(4)] + [b]
    for i, m in enumerate(months):
        page, word = calendar(s, m)
        s.pic(page, flips[i], flips[i + 1], 40, 8, z=10)
        s.pic(word, flips[i], flips[i + 1], 40, 9.5, z=11)
        if i:
            s.pic(page, flips[i], flips[i] + 0.25, 40, 8, to=(40, -8), z=12)
    s.glide(art(s, "bunny"), [(egg - 1.2, -6, H - 8), (egg + 2.5, W + 6, H - 8)], z=14)
    for k, (x, e) in enumerate(((10, "egg_p"), (26, "egg_t"), (34, "egg_y"))):
        s.show(art(s, e), egg + k * 0.3, b, x, H - 4, enter="pop", exit="fade", exit_s=0.3, z=13)

    # amen: the church, three nuns dancing
    a, b = AMEN
    s.pic(sky(s, "dc_2rday", (110, 170, 230), (230, 220, 190)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    sand = s.drawn(f"dc_dirt{W}", W, 4, lambda d, im: d.rectangle([0, 0, W - 1, 3], fill=(220, 200, 160, 255)))
    s.pic(sand, a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=2)
    s.pic(church(s), a, b, 38, H - 4 - 11, fade_in=0.4, fade_out=0.4, z=3)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for k, x in enumerate((8, 17, 26)):
        for i, (t0, t1) in enumerate(zip(beats, beats[1:])):
            s.pic(art(s, ("nun", "nun_up")[(i + k) % 2]), t0, t1, x, H - 4 - 5.5 - (1 if (i + k) % 2 else 0), z=8)
    s.twinkle(a, b, (WHITE, TINSEL), count=6, z=2)

    # the manger: star, stable, wise men, nutcrackers, drummer
    a, b = MANGER
    s.pic(sky(s, "dc_2rbeth", (2, 2, 20), (20, 16, 60)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    s.pic(stable(s), a, b, W / 2, H - 9, fade_in=0.6, fade_out=0.5, z=3)
    s.show(art(s, "manger"), a + 0.8, b, W / 2, H - 5, enter="fade", enter_s=0.6, exit="fade", exit_s=0.5, z=6)
    s.show(art(s, "star"), a + 0.3, b, W / 2, 4, enter="top", enter_s=0.8, exit="fade", exit_s=0.5,
           hits=c.bars_in(a + 1.5, b - 1), amp=1, z=6)
    wise = (times(s, "wise", a, b) or [a + 3.5])[0]
    for k, (key, x) in enumerate((("wiseman", 6), ("wiseman2", 14))):
        s.glide(art(s, key), [(wise - 1.5 + k * 0.4, -6, H - 7), (wise + 1.5 + k * 0.4, x, H - 7), (b, x, H - 7)],
                z=8)
    nut = (times(s, "nutcracker", a, b) or [a + 7])[0]
    for k, x in enumerate((36, 42)):
        walker(s, [art(s, "nutcracker"), art(s, "nutcracker", flip=True)], nut + k * 0.3, nut + 2.0 + k * 0.3,
               (W + 4, H - 8), (x, H - 8), z=8)
        s.pic(art(s, "nutcracker"), nut + 2.0 + k * 0.3, b, x, H - 8, z=8)
    drum = (times(s, "drummer", a, b) or [b - 3])[0]
    s.show(art(s, "drummer"), drum - 0.3, b, W / 2 - 5, 12, enter="pop", exit="fade", exit_s=0.4, z=10)
    s.show(art(s, "drum"), drum - 0.3, b, W / 2 + 3, 13, enter="pop", exit="fade", exit_s=0.4,
           hits=c.beats_in(drum, b - 0.5), amp=1, z=10)

    # fa la la: Santas run the surf
    a, b = FALA
    s.pic(beach(s, "dc_2rbeach"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    s.show(sun(s, 4), a, b, 40, 6, enter="top", enter_s=0.8, exit="fade", exit_s=0.6, z=3)
    s.pic(palm(s, 18), a, b, 5, H * 72 // 100 - 8, fade_in=0.6, fade_out=0.6, z=4)
    fa = times(s, "fa", a, b)
    runs = fa[::2] or c.bars_in(a, b)[::2]
    k1, k2 = art(s, "santa_beach"), art(s, "santa_beach2")
    for k, t in enumerate(runs):
        go = (k % 2 == 0)
        x0, x1 = (-6, W + 6) if go else (W + 6, -6)
        y = H * 72 // 100 + 2 + (k % 3)
        walker(s, [k1, k2], t, min(b, t + 3.2), (x0, y), (x1, y), z=10)
        if k % 2 == 0:
            walker(s, [k2, k1], t + 0.4, min(b, t + 3.6), (x0, y + 3), (x1, y + 3), z=11)
        s.ring(t, W / 2, H * 60 // 100, SURF, r=10, width=1, dur=0.5)

    # last hook: the house blazing, colours cycle per beat, the bolt
    a, b = FINAL
    street(s, a, b, key="dc_2rnight")
    beats = [a] + c.beats_in(a + 0.2, b) + [b]
    for k, (t0, t1) in enumerate(zip(beats, beats[1:])):
        lit_house(s, t0, t1, 1.0, seed=10 + k % 5)
    s.twinkle(a, b, C9, count=14, z=3)
    for t in times(s, "power", a, b):
        s.show(art(s, "bolt"), t, t + 0.5, 6, 6, enter="top", enter_s=0.12, exit="fade", exit_s=0.2, z=14)
        s.wash(t, t + 0.08, WHITE, z=30)
    for t in times(s, "decorat", a, b):
        s.ring(t, HX, hy(s), TINSEL, r=24, width=2, dur=0.7)
    car = art(s, "car", flip=True)
    s.glide(car, [(a + 2, W + 8, H - 5), (a + 4, W - 9, H - 5), (b, W - 9, H - 5)], z=10)

    # the end: the garage door
    a, b = OUTRO[0], end
    gw, gh = 40, 26
    s.show(garage_door(s, gw, gh), a, b, W / 2, H - gh / 2, enter="fade", enter_s=0.6, exit="fade", exit_s=2.0,
           z=5)
    s.show(s.word("MERRY", FIRE, font=5, scale=1), a + 0.8, b, W / 2, H - gh + 12, enter="fade", enter_s=0.5,
           exit="fade", exit_s=2.0, z=8)
    s.show(s.word("CHRISTMAS", HOLLY, font=5, scale=1), a + 1.3, b, W / 2, H - gh + 19, enter="fade", enter_s=0.5,
           exit="fade", exit_s=2.0, z=8)
    s.show(art(s, "wreath"), a + 2.0, b, W / 2, H - gh + 4.5, enter="pop", exit="fade", exit_s=2.0, z=9)
    s.windows = [(0.0, c.duration)]
