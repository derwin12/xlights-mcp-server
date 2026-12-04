"""'You Spin Me Round x Big and Chunky' - Matrix - 2R (48x32): a tour of the savanna, one place per song part.

    python matrix_scenes.py stories/scenes/spin_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

'I want your love'   sunset on the savanna: the sun low, acacia-ish palms, the hippo sings to his girl; hearts rise
'you spin me round'  the dance floor: a big record spins in the middle, the zebra and the lion dance on either side
the verse            the savanna walk: the giraffe, zebra and lion walk across in a line (one per bar), the hippo
                     follows on 'walk'; a shark fin on 'shark'; WALK / TALK words
chunky chant         the watering hole party: both hippos bounce, splashes on every 'chunky', CHUNKY / PLUMPY
'say my name'        the plane flies over trailing SAY MY NAME; penguins slide along the bottom
end                  Christmas on the savanna: a lit pine, the star, Santa hat on the hippo
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import (CYAN, DEEP, GOLD, GREEN, NIGHT, ORANGE, PINK, PURPLE, RED, WHITE, art, record,  # noqa: E402
                         times)

PREFIX = "spin_2r"
W, H, CX = 48, 32, 24
G = 29


def sky(s, a, b, top, bot, key):
    def draw(d, im):
        for y in range(H):
            f = y / (H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    s.pic(s.drawn(key, W, H, draw), a, b, CX, H / 2, fade_in=0.4, fade_out=0.4, z=1)


def ground(s, a, b, col=(40, 30, 10)):
    s.pic(s.drawn(f"ground48_{col[0]}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=col + (255,))),
          a, b, CX, G + 1.5, fade_in=0.3, fade_out=0.3, z=6)


def flipper(s, keys, a, b, x, y, z=20):
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(keys[i % len(keys)], p, q, x, y, z=z)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0)
    # 1 sunset serenade
    a, b = 0.4, 30.0
    sky(s, a, b, (90, 10, 40), (255, 120, 20), "dusk48")
    s.show(art(s, "sun", 2), a, b, 24, G - 6, enter="bottom", enter_s=2.0, exit="fade", z=3)
    for x in (4, 44):
        s.pic(art(s, "palm"), a, b, x, G - 5, fade_in=1, z=8)
    ground(s, a, b)
    s.show(art(s, "hippo"), a, b, 14, G - 9, enter="left", enter_s=1.0, exit="fade", hits=times(s, "want", a, b),
           amp=1, z=20)
    s.show(art(s, "hippo_girl", flip=True), a, b, 34, G - 9, enter="right", enter_s=1.0, exit="fade",
           hits=c.bars_in(a, b), amp=1, z=20)
    for t in times(s, "love", a, b):
        s.glide(art(s, "heart"), [(t, 24, G - 12), (t + 1.6, 24 + (2 if int(t) % 2 else -2), -4)], z=24)
    # 2 the dance floor
    a, b = 30.0, 37.0
    flipper(s, [record(s, k, 2) for k in range(4)], a, b, CX, 14, z=14)
    flipper(s, [art(s, "zebra"), art(s, "zebra", flip=True)], a, b, 7, G - 5)
    flipper(s, [art(s, "lion", flip=True), art(s, "lion")], a, b, 41, G - 6)
    ground(s, a, b, (60, 20, 70))
    for n, t in enumerate(c.beats_in(a, b)):
        s.morph(t, t + 0.4, ((CX, 0), (CX, 0)), (((4, 44)[n % 2], G), ((4, 44)[n % 2], G)),
                (PINK, CYAN, GOLD, PURPLE)[n % 4], head=2)
    for t in times(s, "spin", a, b):
        s.show(s.word("SPIN", CYAN, font=6, shade=(0, 60, 90)), t, t + 1.2, CX, 28, enter="bottom", z=30)
    # 3 the savanna walk
    a, b = 37.0, 71.9
    sky(s, a, b, (255, 170, 60), (255, 220, 140), "day48")
    s.pic(art(s, "sun"), a, b, 40, 5, fade_in=0.5, z=3)
    ground(s, a, b, (120, 90, 30))
    parade = ["giraffe", "zebra", "lion"]
    for k, t in enumerate(c.bars_in(a, b - 4.0)[::2]):
        s.glide(art(s, parade[k % 3]), [(t, -8, G - 7), (t + 4.0, W + 8, G - 7)], z=18)
    for t in times(s, "walk", a, b):
        s.glide(art(s, "hippo"), [(t, -9, G - 9), (t + 3.5, W + 9, G - 9)], z=20)
        s.show(s.word("WALK", GOLD, font=6, shade=DEEP), t, t + 1.0, CX, 6, enter="left", z=30)
    for t in times(s, "talk", a, b):
        s.show(s.word("TALK", PINK, font=6, shade=DEEP), t, t + 1.0, CX, 6, enter="right", z=30)
    for t in times(s, "shark", a, b):
        s.glide(art(s, "fin", 2), [(t, W + 6, G - 4), (t + 1.6, -6, G - 4)], z=24)
    for t in times(s, "love", a, b):
        s.show(art(s, "heart", 2), t, t + 1.4, CX, 14, enter="pop", exit="fade", z=26)
    # 4 the watering hole party
    a, b = 71.9, 99.3
    sky(s, a, b, (20, 10, 60), (120, 40, 140), "party48")
    s.pic(s.drawn("pool48", W, 6, lambda d, im: d.rectangle([0, 0, W - 1, 5], fill=(10, 40, 120, 255))),
          a, b, CX, H - 3, fade_in=0.3, fade_out=0.3, z=16)
    bt = c.beats_in(a, b)
    s.show(art(s, "hippo"), a, b, 13, G - 8, enter="bottom", exit="fade", hits=bt[::2], amp=2, z=14)
    s.show(art(s, "hippo_girl", flip=True), a, b, 35, G - 8, enter="bottom", exit="fade", hits=bt[1::2], amp=2, z=14)
    for n, t in enumerate(times(s, "chunky", a, b)):
        s.show(art(s, "splash"), t, t + 0.35, (13, 35)[n % 2], H - 6, enter="bottom", enter_s=0.08, exit="fade",
               exit_s=0.1, z=18)
    for n, t in enumerate(times(s, "chunky", a, b)[::3]):
        s.show(s.word("CHUNKY", (PURPLE, GOLD)[n % 2], font=6, shade=DEEP), t, t + 0.9, CX, 5, enter="pop", z=30)
    for n, t in enumerate(times(s, "plumpy", a, b)[::3]):
        s.show(s.word("PLUMPY", (PINK, CYAN)[n % 2], font=6, shade=DEEP), t, t + 0.9, CX, 5, enter="pop", z=30)
    # 5 the plane with SAY MY NAME
    a, b = 99.3, end - 6
    sky(s, a, b, (30, 60, 160), (120, 170, 255), "blue48")
    ground(s, a, b, (60, 120, 40))
    says = times(s, "say", a, b - 7.0)
    for k, t in enumerate(says[::4]):
        pts = [(t, W + 10, 7), (t + 6.5, -40, 7)]
        s.glide(art(s, "plane"), pts, z=20)
        s.glide(s.word("SAY MY NAME", (GOLD, RED, WHITE)[k % 3], font=6, shade=DEEP),
                [(tt + 0.0, x + 31, y + 1) for tt, x, y in pts], z=20)
    for k, t in enumerate(c.bars_in(a, b)[::2]):
        s.glide(art(s, "penguin"), [(t, -3, G - 3), (t + 3, W + 3, G - 3)], z=22)
    # 6 Christmas on the savanna
    a = end - 6
    sky(s, a, end, (10, 10, 40), (40, 20, 80), "xmas48")
    ground(s, a, end, (230, 230, 240))
    s.show(art(s, "pine", 3), a, end, 36, G - 10, enter="bottom", exit="fade", exit_s=1.2, z=10)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=14, z=12)
    s.show(art(s, "star"), a, end, 36, 4, enter="top", exit="fade", exit_s=1.2, z=14)
    s.show(art(s, "hippo"), a, end, 13, G - 9, enter="left", exit="fade", exit_s=1.2, hits=c.bars_in(a, end), amp=1,
           z=20)
    s.show(art(s, "santa"), a + 0.5, end, 14, G - 19, enter="top", exit="fade", exit_s=1.2, z=21)
    s.windows = [(0.0, end)]
