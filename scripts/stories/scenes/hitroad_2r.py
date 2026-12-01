"""Hit The Road Jack - Matrix - 2R (48x32): the noir city, one place per part of the song.

    python matrix_scenes.py stories/scenes/hitroad_2r.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Matrix - 2R" --size 48x32 --out ...

intro      her apartment at night: a lit window high in a dark building, the door below SLAMS on 'back'
hook 1     the street: Jack walks left to right past the lampposts (the lamps scroll by), rain, HIT THE ROAD on 'hit'
verse 2    the jazz club stage: a mic in the spotlight, the rose; notes float up; 'what'd you say' = '?' bubble;
           'hit it' a flash, 'hey' gold rings
hook 2     the train station: the train rushes through on 'hit', JACK flashes on 'jack'
break      the neon HOTEL sign buzzing over wet street, the moon
hook 3     the highway out of town: road to the horizon, the taxi goes from us, NO MORE on each 'more'
verse 4    the bus stop in the rain, the bus pulls up
ending     the bus drives into an ember sunset; THE END
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402

PREFIX = "hr_2r"
W, H, CX = 48, 32, 24
G = 29          # street row


def street(s, a, b):
    s.pic(s.drawn("st48", 48, 3, lambda d, im: (d.rectangle([0, 0, 47, 2], fill=(36, 32, 44, 255)),
                                                 [d.point((x, 2), fill=(255, 200, 40, 255)) for x in range(2, 48, 8)])),
          a, b, CX, G + 1, fade_in=0.3, fade_out=0.3, z=6)


def apartment(s, a, b):
    s.wash(a, b, NIGHT, z=0, fade_in=0.4)
    bld = s.drawn("bld", 26, 28, lambda d, im: (d.rectangle([0, 0, 25, 27], fill=(30, 26, 38, 255)),
                                               [d.rectangle([x, y, x + 2, y + 2], fill=(50, 44, 60, 255))
                                                for x in range(3, 23, 6) for y in range(3, 18, 6)]))
    s.pic(bld, a, b, CX, 15, fade_in=0.5, fade_out=0.4, z=4)
    win = s.drawn("litwin", 3, 3, lambda d, im: d.rectangle([0, 0, 2, 2], fill=(255, 190, 60, 255)))
    s.pic(win, a + 0.5, b, 28, 10, fade_in=0.8, z=6)
    street(s, a, b)
    door_c, door_o = art(s, "door_closed"), art(s, "door_open")
    backs = times(s, "back", a, b)
    t = a
    for bk in backs:
        s.pic(door_c, t, bk - 0.7, CX, 19, z=8)
        s.pic(door_o, bk - 0.7, bk, CX, 19, z=8)
        s.pic(door_c, bk, bk + 0.12, CX, 18, z=8)
        s.wash(bk, bk + 0.2, WHITE, z=40, fade_out=0.15)
        t = bk + 0.12
    s.pic(door_c, t, b, CX, 19, fade_out=0.4, z=8)
    s.twinkle(a, b, (WHITE, CREAM), count=6, z=1)


def walk(s, h):
    c = s.cues
    a, b = h["a"], h["z"]
    s.wash(a, b, NIGHT, z=0)
    street(s, a, b)
    lamp = art(s, "lamppost")
    for t in [a] + c.bars_in(a + 0.3, b)[::2]:
        s.glide(lamp, [(t, W + 4, G - 9), (t + 3.5, -4, G - 9)], z=8)
    s.snow(a, b, count=6, speed=18, z=3)
    jack = art(s, "jack")
    s.glide(jack, [(a, -6, G - 9), (b - 0.5, W + 6, G - 9)], z=20)
    words = [s.word("HIT THE", WHITE, font=6, shade=RED), s.word("ROAD", GOLD, font=6, shade=DEEP)]
    for t in h["hits"]:
        for k, (key, y) in enumerate(zip(words, (5, 13))):
            s.show(key, t + k * 0.3, t + 1.8, CX, y, enter="top", enter_s=0.2, exit="fade", exit_s=0.2, z=30)


def club(s, a, b):
    c = s.cues
    s.wash(a, b, (14, 4, 10), z=0, fade_in=0.4)
    spot = s.drawn("spot48", 30, 32, lambda d, im: d.polygon([(13, 0), (16, 0), (29, 31), (0, 31)], fill=(45, 22, 8, 255)))
    s.pic(spot, a, b, CX, 16, fade_in=0.6, fade_out=0.4, z=2)
    curtain = s.drawn("curtain", 48, 32, lambda d, im: (d.rectangle([0, 0, 6, 31], fill=(120, 0, 12, 255)),
                                                       d.rectangle([41, 0, 47, 31], fill=(120, 0, 12, 255)),
                                                       d.rectangle([0, 0, 47, 2], fill=(150, 0, 16, 255))))
    s.pic(curtain, a, b, CX, 16, fade_in=0.4, fade_out=0.4, z=4)
    s.show(art(s, "mic"), a, b, CX, 24, enter="fade", z=20)
    s.show(art(s, "rose"), a + 1, b, CX + 3, 28, enter="pop", exit="fade", z=21)
    keys = [art(s, "note"), art(s, "note2")]
    for k, t in enumerate(c.beats_in(a + 1, b - 2)[::3]):
        x = (12, 34, 16, 30)[k % 4]
        s.glide(keys[k % 2], [(t, x, 22), (t + 2.0, x + 2, 2)], z=24)
    for t in times(s, "what", a, b):
        s.show(art(s, "bubble"), t - 0.2, t + 2.4, 36, 8, enter="pop", exit="fade", z=28)
        s.show(s.word("?", RED, font=6), t, t + 2.4, 36, 7, enter="pop", exit="fade", z=30)
    for t in times(s, "hit", a, b):
        s.wash(t, t + 0.25, WHITE, z=40, fade_out=0.2)
    for t in times(s, "hey", a, b):
        for k in range(3):
            s.ring(t + k * 0.15, CX, 16, (GOLD, EMBER, RED)[k], r=30, width=2, dur=0.6)


def station(s, h):
    c = s.cues
    a, b = h["a"], h["z"]
    s.wash(a, b, NIGHT, z=0)
    plat = s.drawn("plat", 48, 4, lambda d, im: (d.rectangle([0, 0, 47, 3], fill=(60, 56, 70, 255)),
                                                d.line([(0, 0), (47, 0)], fill=(255, 200, 40, 255))))
    s.pic(plat, a, b, CX, 29, fade_in=0.3, fade_out=0.3, z=6)
    rails = s.drawn("rails", 48, 1, lambda d, im: d.line([(0, 0), (47, 0)], fill=(120, 120, 130, 255)))
    s.pic(rails, a, b, CX, 22, z=5)
    train = art(s, "train")
    tw = s.size(train)[0]
    for t in h["hits"]:
        s.glide(train, [(t, W + tw / 2, 19), (t + 1.6, -tw / 2, 19)], z=10)
    jack = art(s, "jack_s", 2)
    s.show(jack, a, b, 10, 21, enter="fade", hits=h["jacks"], amp=2, exit="fade", z=12)
    clock = art(s, "clock")
    s.pic(clock, a, b, 38, 6, fade_in=0.4, fade_out=0.4, z=8)
    for t in h["jacks"]:
        s.show(s.word("JACK", EMBER, font=6, shade=DEEP), t, t + 1.0, CX, 6, enter="pop", exit="fade", z=30)


def hotel(s, a, b):
    c = s.cues
    s.wash(a, b, (10, 4, 18), z=0, fade_in=0.4)
    street(s, a, b)
    s.show(art(s, "rooftops"), a, b, 14, G - 4, enter="fade", z=4)
    s.show(art(s, "rooftops"), a, b, 36, G - 4, enter="fade", z=4)
    s.show(art(s, "moon"), a, b, 40, 5, enter="top", exit="fade", z=3)
    sign = s.word("HOTEL", (255, 60, 160), font=6, shade=(120, 0, 70))
    for k, bar in enumerate([a] + c.bars_in(a + 0.3, b)):
        s.pic(sign, bar, bar + (0.15 if k % 3 == 2 else 1.7), 20, 9, z=20)
    s.snow(a, b, count=5, speed=16, z=2)


def highway(s, h):
    c = s.cues
    a, b = h["a"], h["z"]
    s.wash(a, b, NIGHT, z=0, fade_in=0.3)

    def road_draw(d, im):
        d.polygon([(CX - 2, 0), (CX + 2, 0), (47, 17), (0, 17)], fill=(30, 30, 40, 255))
        d.line([(CX - 2, 0), (0, 17)], fill=(150, 150, 170, 255))
        d.line([(CX + 2, 0), (47, 17)], fill=(150, 150, 170, 255))
    s.pic(s.drawn("hwy", 48, 18, road_draw), a, b, CX, 23, fade_in=0.3, z=8)
    dash = s.drawn("hdash", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(255, 210, 40, 255)))
    for t in c.beats_in(a, b - 0.8):
        s.glide(dash, [(t, CX, 33), (t + 0.8, CX, 15)], z=9)
    taxi = art(s, "taxi", 2)
    s.pic(taxi, a, b - 0.5, CX, 26, to=(CX, 16), scale=(100, 25), fade_out=0.5, z=20)
    s.twinkle(a, b, (WHITE, GOLD), count=10, z=2)
    no, more = s.word("NO", WHITE, font=6, shade=RED), s.word("MORE", GOLD, font=6, shade=DEEP)
    for k, t in enumerate(h["mores"]):
        x = (12, 36)[k % 2]
        s.show(no, t - 0.3, t + 0.8, x, 4, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        s.show(more, t, t + 0.9, x, 11, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)


def bus_stop(s, a, b):
    s.wash(a, b, NIGHT, z=0, fade_in=0.4)
    street(s, a, b)
    sign = s.drawn("busstop", 5, 14, lambda d, im: (d.line([(2, 4), (2, 13)], fill=(160, 160, 170, 255)),
                                                   d.rectangle([0, 0, 4, 4], fill=(20, 150, 50, 255))))
    s.pic(sign, a, b, 30, G - 7, fade_in=0.4, z=8)
    s.show(art(s, "jack"), a, b, 40, G - 9, enter="right", exit="fade", z=20)
    s.snow(a, b, count=6, speed=18, z=3)
    bus = art(s, "bus", 2)
    bw, bh = s.size(bus)
    s.glide(bus, [(b - 4, -bw / 2, G - bh / 2), (b - 0.5, 20, G - bh / 2), (b, 20, G - bh / 2)], z=22)


def ending(s, h, end):
    a = h["a"]
    s.wash(a, end, NIGHT, z=0)
    sky = s.drawn("dusk", 48, 16, lambda d, im: [d.line([(0, y), (47, y)], fill=(min(255, 40 + y * 12), 20 + y * 3, 10, 255))
                                                 for y in range(16)])
    s.pic(sky, a, end, CX, 8, fade_in=1.0, fade_out=1.5, z=2)
    s.show(art(s, "sun", 2), a, end, CX, 15, enter="bottom", enter_s=1.5, exit="fade", exit_s=1.5, z=4)
    street(s, a, end)
    bus = art(s, "bus", 2)
    bw, bh = s.size(bus)
    s.glide(bus, [(a, 20, G - bh / 2), (h["z"] - 2, 26, G - bh / 2), (end - 1.5, W + bw / 2, G - bh / 2)], z=22)
    s.show(s.word("THE END", CREAM, font=6, shade=DEEP), h["z"], end, CX, 6, enter="fade", enter_s=0.8,
           exit="fade", exit_s=1.0, z=30)
    for t in s.cues.bars_in(a, h["z"]):
        s.ring(t, CX, 15, (GOLD, EMBER, RED)[int(t) % 3], r=26, width=2, dur=0.7, z=10)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    apartment(s, *vs[0])
    walk(s, ch[0])
    club(s, *vs[1])
    station(s, ch[1])
    hotel(s, *vs[2])
    highway(s, ch[2])
    bus_stop(s, *vs[3])
    ending(s, ch[3], end)
