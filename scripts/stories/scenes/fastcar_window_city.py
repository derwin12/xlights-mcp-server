"""Fast Car - right upper window (17x27): the city skyline at night.

    python matrix_scenes.py stories/scenes/fastcar_window_city.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...

Towers with windows that switch on and off; in the choruses every window lights on 'city lights' with a gold ring,
the windows flicker on the beats and a car's headlights cross the bottom on 'driving'; a moon over the verses.
Variety (user): verse 2 = the checkout counter (her job: the register, a dollar on 'work' / 'job'); the bridge = the
little house in the suburbs with a lit window. The city lights up for good in the last chorus and twinkles out.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import AMBER, BLUE, GOLD, ICE, NIGHT, PURPLE, RED, WHITE, art, choruses, times  # noqa: E402
from opalite_alt import carve  # noqa: E402

PREFIX = "fc_window_city"
TOWERS = [(0, 12, 4), (4, 6, 3), (7, 3, 4), (11, 9, 3), (14, 5, 3)]     # (x, top row, width) on 17x27


def towers(s):
    def draw(d, im):
        for x, top, w in TOWERS:
            d.rectangle([x, top, x + w - 1, 26], fill=(45, 45, 60, 255))
        d.line([(9, 0), (9, 2)], fill=(200, 200, 210, 255))             # antenna
        d.point((9, 0), fill=(255, 30, 30, 255))
    return s.drawn("towers", 17, 27, draw)


def windows(s, k, density):
    rnd = random.Random(k)

    def draw(d, im):
        for x, top, w in TOWERS:
            for yy in range(top + 1, 26, 2):
                for xx in range(x + 1, x + w - 1 if w > 2 else x + 1, 1):
                    if rnd.random() < density:
                        d.point((xx, yy), fill=(255, 210, 90, 255))
    return s.drawn(f"citywin{k}_{int(density * 100)}", 17, 27, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.pic(towers(s), 0.3, end, 8, 13, fade_in=1.0, z=10)
    marks = [0.6] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:            # verse: a few windows change every 2 bars, the moon
            bars = [a] + c.bars_in(a + 0.3, b)[1::2]
            s.flash([windows(s, k, 0.3) for k in range(4)], bars, 8, 13, z=12, end=b)
            s.pic(art(s, "moon_s"), a, b, 14, 3, fade_in=0.5, fade_out=0.5, z=8)
        else:                     # chorus: windows flicker on the beats, all on at 'city lights'
            h = ch[i // 2]
            s.flash([windows(s, 10 + k, 0.55) for k in range(3)], [a] + c.beats_in(a + 0.2, h["city"]), 8, 13,
                    z=12, end=h["city"])
            s.pic(windows(s, 99, 1.0), h["city"], b if i // 2 < 2 else end, 8, 13, z=12)
            s.ring(h["city"], 8, 12, GOLD, r=16, width=2, dur=0.7)
            s.twinkle(h["city"], h["city"] + 3, (GOLD, WHITE), count=8, z=14)
            for t in c.beats_in(h["driving"], h["city"])[::2]:
                for k, col in enumerate(((255, 250, 210), (255, 40, 40))):
                    s.glide(s.drawn(f"hl{k}", 2, 1, lambda d, im, col=col: d.line([(0, 0), (1, 0)], fill=col + (255,))),
                            [(t + k * 0.1, -2, 25 - k), (t + k * 0.1 + 0.7, 19, 25 - k)], z=16)
            s.glide(art(s, "heart_s"), [(h["belong"], 8, 12), (h["belong"] + 2.2, 8, -4)], z=20)
    s.twinkle(end - 6, end, (GOLD, WHITE, AMBER), count=10, z=14)

    # variety: verse 2 = the checkout counter, bridge = the house in the suburbs
    wins = [(ch[0]["z"], ch[1]["a"]), (ch[1]["z"], ch[2]["a"])]
    carve(s, wins)
    a, b = wins[0]
    s.wash(a, b, (20, 22, 35), z=0, fade_in=0.4, fade_out=0.4)
    counter = s.drawn("counter", 17, 6, lambda d, im: (d.rectangle([0, 0, 16, 5], fill=(110, 70, 40, 255)),
                                                       d.line([(0, 0), (16, 0)], fill=(170, 120, 70, 255))))
    s.pic(counter, a, b, 8, 24, fade_in=0.4, z=14)
    s.show(art(s, "register"), a, b, 8, 17, enter="fade", hits=c.bars_in(a + 0.5, b), amp=1, z=16)
    for t in times(s, "work", a, b) + times(s, "job", a, b) + times(s, "checkout", a, b):
        s.glide(art(s, "dollar"), [(t, 8, 12), (t + 1.8, 11, -4)], z=20)
        s.ring(t, 8, 15, (40, 220, 90), r=8, width=1, dur=0.5)
    s.pic(s.word("OPEN", (255, 60, 60)), a, b, 8, 4, fade_in=0.4, z=14)
    a, b = wins[1]
    s.wash(a, b, (8, 10, 35), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "house"), a, b, 8, 20, enter="fade", z=16)
    glow = s.drawn("winglow", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 230, 120, 255)))
    for k, bar in enumerate(c.bars_in(a + 0.5, b)[::2]):
        s.pic(glow, bar, bar + 1.2, (3, 12)[k % 2] + 0.5, 21.5, z=18)
    s.pic(art(s, "moon_s"), a, b, 13, 4, fade_in=0.6, z=12)
    s.twinkle(a, b, (WHITE, ICE), count=6, z=2)
    for t in times(s, "shelter", a, b) + times(s, "house", a, b):
        s.ring(t, 8, 20, GOLD, r=10, width=1, dur=0.6)
