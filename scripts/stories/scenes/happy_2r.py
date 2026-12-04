"""The Beat Farmers 'Happy Boy' - Matrix - 2R (48x32): the happy boy's day, a side-scroller, one place per song part.

    python matrix_scenes.py stories/scenes/happy_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

the stroll   the sunny street scrolls past (houses glide right to left) while the cowboy walks on the spot; HUBBA
chorus 1     high noon in the desert: a big sun bouncing on the beats, saguaros, HAPPY / BOY
verse 2      the street again with Spot trotting beside him; the car zips across on 'car', angel Spot flies up, the
             present drops in on 'box'
chorus 2     the hoedown: the cowboy hops on the beats, hats fly on 'happy', notes
the break    riding the rails: the Southern Pacific diesel holds the middle, cactus and mountains scroll behind
verse 3      the calendar flips a day per beat, then the dresser drawer opens and the present pops; HA HA
chorus 3     Christmas on the street at night: houses twinkling red / green, snow, the cowboy in a Santa hat, a star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from happy_common import (BREAK, DEEP, GOLD, GREEN, NIGHT, RED, SKY, SP_ORANGE, WHITE, art, calendar,  # noqa: E402
                          choruses, dresser, hubbas, sky, times, walker)

PREFIX = "happy_2r"
W, H, CX = 48, 32, 24
G = 29          # ground row


def street(s, a, b, z=5):
    """Houses scrolling right to left past a walker standing still."""
    road = s.drawn("hb_2rroad", W, 3, lambda d, im: (d.rectangle([0, 0, W - 1, 2], fill=(70, 70, 80, 255)),
                                                      [d.point((x, 1), fill=(255, 220, 40, 255))
                                                       for x in range(0, W, 5)]))
    s.pic(road, a, b, CX, G + 1.5, fade_in=0.4, fade_out=0.3, z=z)
    period = 4.0
    t = a - period
    k = 0
    while t < b:
        key = art(s, ("house", "house2")[k % 2])
        t0, t1 = max(a, t), min(b, t + 2 * period)
        f0, f1 = (t0 - t) / (2 * period), (t1 - t) / (2 * period)
        x0, x1 = W + 8 - f0 * (W + 16), W + 8 - f1 * (W + 16)
        s.pic(key, t0, t1, x0, G - 5, to=(x1, G - 5), z=z)
        t += period
        k += 1


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.wash(0, end, NIGHT, z=0)
    walk = [art(s, "cowboy"), art(s, "cowboy2")]

    # the stroll
    a, b = 0.4, ch[0]["a"]
    s.pic(sky(s, "hb_2rsky"), a, b, CX, H / 2, fade_in=1.5, z=1)
    s.pic(art(s, "sun"), a, b, W - 7, 6, fade_in=2, z=2)
    s.glide(art(s, "cloud"), [(a, W + 6, 5), (b, -6, 8)], z=3)
    street(s, a, b)
    walker(s, walk, max(a, 11.8), b, (CX - 6, G - 7), (CX - 6, G - 7), z=20)
    for n, t in enumerate(hubbas(s, a, b)):
        s.show(s.word("HUBBA", (GOLD, RED)[n % 2], font=6, shade=DEEP), t, t + 1.1, 16, 5, enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)

    # chorus 1: high noon
    h = ch[0]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "hb_2rnoon", (255, 150, 40), (255, 230, 140)), a, b, CX, H / 2, fade_in=0.2, z=1)
    s.pic(s.drawn("hb_sand", W, 4, lambda d, im: d.rectangle([0, 0, W - 1, 3], fill=(220, 170, 90, 255))),
          a, b, CX, H - 2, z=3)
    for x in (5, 42):
        s.pic(art(s, "cactus", 2), a, b, x, H - 10, z=4)
    s.show(art(s, "sun", 2), a, b, CX, 15, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.2,
           hits=c.beats_in(a + 0.3, b), amp=2, z=6)
    for n, t in enumerate(h["happy"]):
        s.show(s.word("HAPPY", (RED, GREEN)[n % 2], font=6, shade=DEEP), t, t + 0.9, CX, H - 9, enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for t in h["boys"]:
        s.show(s.word("BOY", WHITE, font=6, shade=(0, 40, 120)), t, t + 0.6, CX, 4, enter="pop", enter_s=0.1,
               exit="fade", exit_s=0.15, z=30)

    # verse 2: Spot, the car, the present
    a, b = h["z"], ch[1]["a"]
    t_car = (times(s, "car", a, b) or [a + 1.6])[0]
    t_box = (times(s, "box", a, b) or [b - 2.5])[0]
    s.pic(sky(s, "hb_2rsky"), a, b, CX, H / 2, fade_in=0.2, z=1)
    street(s, a, b)
    walker(s, walk, a, b, (CX - 8, G - 7), (CX - 8, G - 7), z=20)
    walker(s, [art(s, "spot"), art(s, "spot2")], a, t_car - 0.2, (CX + 5, G - 3), (CX + 5, G - 3), z=21)
    s.glide(art(s, "car", flip=True), [(t_car - 0.5, W + 9, G - 2), (t_car + 0.5, -9, G - 2)], z=24)
    s.glide(art(s, "angel_spot"), [(t_car + 0.4, CX + 5, G - 4), (t_box - 0.2, CX + 14, 6)], z=22)
    s.pic(art(s, "angel_spot"), t_box - 0.2, b, CX + 14, 6, fade_out=0.3, z=22)
    s.glide(art(s, "box"), [(t_box, CX + 4, -4), (t_box + 0.5, CX + 4, G - 4)], z=21)
    s.pic(art(s, "box"), t_box + 0.5, b, CX + 4, G - 4, fade_out=0.3, z=21)

    # chorus 2: the hoedown
    h = ch[1]
    a, b = h["a"], h["z"]
    s.pic(s.drawn("hb_barn", W, 12, lambda d, im: (d.rectangle([0, 0, W - 1, 11], fill=(120, 20, 15, 255)),
                                                    [d.line([(x, 0), (x, 11)], fill=(90, 10, 10, 255))
                                                     for x in range(0, W, 4)])),
          a, b, CX, G - 4, fade_in=0.2, z=1)
    s.pic(s.drawn("hb_floor48", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(150, 100, 50, 255))),
          a, b, CX, G + 1.5, z=2)
    s.show(art(s, "cowboy"), a, b, CX, G - 7, enter="fade", exit="fade", exit_s=0.2,
           hits=c.beats_in(a + 0.2, b), amp=3, z=20)
    for n, t in enumerate(h["happy"]):
        x = (8, 40)[n % 2]
        s.glide(art(s, "hat"), [(t, x, G), (t + 0.5, x, 4), (t + 1.0, x, G + 3)], z=24)
        s.show(s.word("HAPPY", (GOLD, RED, GREEN)[n % 3], font=6, shade=DEEP), t, t + 0.8, CX, 4, enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for n, t in enumerate(c.beats_in(a, b)[::2]):
        x = (12, 36)[n % 2]
        s.glide(art(s, "note"), [(t, x, G - 8), (t + 0.9, x + (-3, 3)[n % 2], G - 18)], z=23)

    # the break: riding the rails
    a, b = BREAK
    s.pic(sky(s, "hb_2rdusk", (60, 130, 220), (250, 200, 120)), a, b, CX, H / 2, fade_in=0.4, fade_out=0.4, z=1)

    def mountains(d, im):
        for x in range(2 * W):
            top = 10 + int(4 * abs(((x % 24) - 12) / 12) * 2)
            d.line([(x, top), (x, 17)], fill=(110, 90, 140, 255))
    mt = s.drawn("hb_mtns", 2 * W, 18, mountains)
    half = (b - a) / 2
    for i in range(2):
        s.pic(mt, a + i * half, a + (i + 1) * half, W, H - 12, to=(0, H - 12), z=2)
    s.pic(s.drawn("hb_2rrails", W, 3, lambda d, im: (d.rectangle([0, 1, W - 1, 1], fill=(180, 180, 195, 255)),
                                                     [d.point((x, 2), fill=(110, 70, 30, 255))
                                                      for x in range(0, W, 2)])),
          a, b, CX, H - 1.5, fade_in=0.4, fade_out=0.4, z=5)
    loco = art(s, "loco")
    s.show(loco, a, b, CX - 2, H - 7, enter="left", enter_s=1.5, exit="right", exit_s=1.0,
           hits=c.beats_in(a + 1.6, b - 1.0)[::2], amp=1, z=20)
    for t in c.beats_in(a + 1.5, b - 1)[::2]:
        s.glide(art(s, "cactus"), [(t, W + 3, H - 6), (t + 1.2, -3, H - 6)], z=10)
    for n, t in enumerate(c.bars_in(a + 1.6, b - 1.0)):
        s.glide(art(s, "cloud"), [(t, CX + 9, 8), (t + 1.2, CX - 6, 2)], z=8) if n % 2 == 0 else None

    # verse 3: calendar, the drawer
    a, b = BREAK[1], ch[2]["a"]
    t_look = (times(s, "drawer", a, b) or [a + 4.5])[0]
    t_laugh = (times(s, "laugh", a, b) or [t_look + 0.9])[0]
    s.wash(a, b, (55, 35, 65), z=1, fade_in=0.3, fade_out=0.3)
    pages = [a] + c.beats_in(a, t_look - 0.4) + [t_look - 0.3]
    for i, (p, q) in enumerate(zip(pages, pages[1:])):
        s.pic(calendar(s, min(12, i + 1), 2), p, q, 13, H / 2, z=20)
    s.pic(calendar(s, 12, 2), t_look - 0.3, b, 13, H / 2, fade_out=0.3, z=20)
    s.pic(dresser(s, 18, 14), a, t_look, 36, H - 8, fade_in=0.3, z=18)
    s.pic(dresser(s, 18, 14, 3), t_look, b, 36, H - 8, fade_out=0.3, z=18)
    s.glide(art(s, "box_g", 2), [(t_look + 0.1, 36, H - 14), (t_look + 0.5, 36, 6)], z=22)
    s.pic(art(s, "box_g", 2), t_look + 0.5, b, 36, 6, fade_out=0.3, z=22)
    for n in range(3):
        s.show(s.word("HA", (GOLD, RED, GREEN)[n], font=6, shade=DEEP), t_laugh + n * 0.3, b, 8 + n * 14,
               3 + (n % 2) * 3, enter="pop", enter_s=0.1, exit="fade", exit_s=0.3, z=30)

    # chorus 3 + outro: Christmas street at night
    h = ch[2]
    a = h["a"]
    for x, name in ((7, "house"), (41, "house2")):
        s.pic(art(s, name), a, end, x, G - 5, fade_in=0.4, fade_out=1.0, z=5)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=10, z=6)
    s.snow(a, end, count=6, z=25)
    s.show(art(s, "cowboy"), a, end, CX, G - 7, enter="bottom", exit="fade", exit_s=1.0,
           hits=c.beats_in(a + 0.6, end)[::2], amp=2, z=20)
    s.show(art(s, "santa"), a + 0.5, end, CX + 1, G - 14, enter="top", exit="fade", exit_s=1.0, z=21)
    s.show(art(s, "star"), a, end, CX, 5, enter="pop", exit="fade", exit_s=1.0, z=22)
    s.show(art(s, "angel_spot"), a + 1, end, CX + 13, 7, enter="right", exit="fade", exit_s=1.0, z=22)
    for n, t in enumerate(h["happy"]):
        s.show(s.word("HAPPY", (RED, GREEN)[n % 2], font=6, shade=GOLD), t, t + 0.8, 11, 5, enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    s.windows = [(0.0, end)]
