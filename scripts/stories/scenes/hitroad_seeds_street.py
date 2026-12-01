"""Hit The Road Jack - Matrix Seeds (28x27 QA, 28x41 production): the street corner under the lamppost.

    python matrix_scenes.py stories/scenes/hitroad_seeds_street.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Matrix Seeds" --size 28x27 --out ...

He keeps coming back. Verses: night street, rooftops, the lamppost's warm pool of light, rain falling; Jack waits under
the lamp with his suitcase (hops on 'back'). Each hook run a different ride takes him away: the bus (1st), a taxi
(2nd), the train across the back (3rd); he is back under the lamp in the next verse. The end: the bus comes one more
time, he gets on, it drives off and the lamp goes out. Taller windows: the scene sits at the bottom, the sky grows.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, EMBER, GOLD, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402

PREFIX = "hr_seeds_street"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    G = H - 2                       # street level (row of the feet)
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.twinkle(0, end, (WHITE, CREAM), count=3, z=1)
    street = s.drawn(f"street{W}", W, 2, lambda d, im: (d.rectangle([0, 0, W - 1, 1], fill=(40, 36, 48, 255)),
                                                       [d.point((x, 1), fill=(255, 200, 40, 255)) for x in range(1, W, 6)]))
    s.pic(street, 0.5, end - 0.5, W / 2, H - 1, fade_in=1.5, fade_out=1.0, z=6)
    roofs = art(s, "rooftops")
    s.pic(roofs, 0.5, end - 0.5, W / 2 + 2, G - 7, fade_in=1.5, fade_out=1.0, z=4)
    lamp = art(s, "lamppost")
    lx = W - 6
    s.pic(lamp, 0.5, end - 1.5, lx, G - 9, fade_in=1.5, z=10)

    def pool(a, b):
        s.pic(s.drawn("pool", 13, 3, lambda d, im: d.ellipse([0, 0, 12, 2], fill=(90, 60, 10, 255))),
              a, b, lx, G - 1, fade_in=0.4, fade_out=0.4, z=5)

    jack = art(s, "jack")
    jx = lx - 5
    for k, (a, b) in enumerate(vs):
        if b - a < 0.6:
            continue
        pool(a, b)
        s.snow(a, b, count=4, speed=18, z=3)                     # the rain
        last = k == len(vs) - 1
        if last:
            continue
        hops = times(s, "back", a, b) + times(s, "what", a, b)
        s.show(jack, a + 0.3, b, jx, G - 9, enter="left" if k else "fade", enter_s=0.8, hits=hops, amp=2, z=20)
    rides = ["bus", "taxi", "train", "taxi"]
    for k, h in enumerate(ch):
        a, b = h["a"], h["z"]
        pool(a, b)
        ride = art(s, rides[k])
        rw, rh = s.size(ride)
        if rides[k] == "train":                                  # the train runs along the back, he waves from it
            s.pic(jack, a, a + 1.0, jx, G - 9, fade_out=0.6, z=20)
            for p in [a] + c.bars_in(a + 0.5, b - 2)[1::2]:
                s.glide(ride, [(p, W + rw / 2, G - 8), (p + 3.0, -rw / 2, G - 8)], z=8)
        else:                                                    # the bus / taxi stops for him and leaves
            stop = a + 2.5
            s.glide(ride, [(a, -rw / 2, G - rh / 2), (stop, jx, G - rh / 2), (stop + 1.0, jx, G - rh / 2),
                           (stop + 3.0, W + rw / 2, G - rh / 2)], z=22)
            s.pic(jack, a, stop + 0.2, jx, G - 9, z=20)
            for t in c.beats_in(stop + 3.0, b)[::4]:            # traffic keeps going by
                car = art(s, "taxi" if rides[k] == "bus" else "bus")
                cw, chh = s.size(car)
                s.glide(car, [(t, -cw / 2, G - chh / 2), (t + 2.2, W + cw / 2, G - chh / 2)], z=12)
        for t in h["jacks"]:
            s.ring(t, W / 2, G - 10, RED, r=14, width=1, dur=0.5)
        s.twinkle(a, b, (GOLD, EMBER, WHITE), count=8, z=2)
    # the end: the bus one more time - he gets on, it leaves, the lamp goes out
    a, b = vs[-1]
    bus = art(s, "bus")
    bw, bh = s.size(bus)
    s.pic(jack, a, a + 2.4, jx, G - 9, fade_in=0.4, z=20)
    s.glide(bus, [(a + 0.2, -bw / 2, G - bh / 2), (a + 2.2, jx, G - bh / 2), (a + 3.0, jx, G - bh / 2),
                  (end - 0.5, W + bw / 2, G - bh / 2)], z=22)
    s.pic(lamp, end - 1.5, end, lx, G - 9, fade_out=1.2, z=10)
