"""Fast Car - Matrix Seeds (28x27 QA, 28x41 production): the fast car driving through the night.

    python matrix_scenes.py stories/scenes/fastcar_seeds_drive.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Matrix Seeds" --size 28x27 --out ...

The car (side view) bobs along the road on the beats while dashes rush past, streetlamps sweep by every 2 bars and the
moon hangs above. Choruses: the city skyline slides in behind on 'city lights', speed streaks on 'speed', the car leaps
on 'driving' and a heart rises on 'belonged'. Variety (user): verse 2 = the shelter -> the house in the suburbs with
a white fence (lit windows); the bridge = the bills - dollars blowing out of an envelope. At the end the car drives off.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import AMBER, GOLD, ICE, NIGHT, WHITE, art, choruses, times  # noqa: E402
from opalite_alt import carve  # noqa: E402

PREFIX = "fc_seeds_drive"
CAR_X, CAR_Y, ROAD_Y = 13, 19, 24


def build(s):
    """Laid out for 28x27; a taller window (production 28x41) centres the scene vertically."""
    shift = (s.H - 27) // 2
    if shift:
        pic, ring = s.pic, s.ring
        s.pic = lambda key, t0, t1, x, y, *, to=None, **kw: pic(key, t0, t1, x, y + shift,
                                                                 to=(to[0], to[1] + shift) if to else None, **kw)
        s.ring = lambda t, x, y, color, **kw: ring(t, x, y + shift, color, **kw)
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    roadimg = s.drawn("road_side", 28, 4, lambda d, im: (d.rectangle([0, 0, 27, 3], fill=(40, 40, 50, 255)),
                                                         d.line([(0, 0), (27, 0)], fill=(90, 90, 100, 255))))
    s.pic(roadimg, 0.3, end, 14, ROAD_Y + 1.5, fade_in=1.0, z=10)
    dash = s.drawn("dash_h", 3, 1, lambda d, im: d.line([(0, 0), (2, 0)], fill=(255, 210, 40, 255)))
    for t in c.beats_in(0.5, end - 3):
        s.glide(dash, [(t, 30, ROAD_Y + 2), (t + 0.7, -3, ROAD_Y + 2)], z=11)
    lamp = s.drawn(
        "streetlamp", 5, 10, lambda d, im: (d.line([(2, 2), (2, 9)], fill=(150, 150, 160, 255)),
                                           d.rectangle([0, 0, 4, 1], fill=(255, 220, 120, 255))))
    for t in c.bars_in(1.0, end - 3)[::2]:
        s.glide(lamp, [(t, 31, ROAD_Y - 5), (t + 1.4, -3, ROAD_Y - 5)], z=9)
    s.pic(art(s, "moon_s"), 0.5, end, 23, 4, fade_in=1.0, fade_out=1.0, z=6)
    s.twinkle(0, end, (WHITE, ICE), count=4, z=2)

    car = art(s, "car_side")
    drive_off = end - 3.0
    hits = c.beats_in(1.0, drive_off)
    s.show(car, 0.5, drive_off, CAR_X, CAR_Y, enter="left", enter_s=1.2, hits=hits, amp=1, z=20)
    s.glide(car, [(drive_off, CAR_X, CAR_Y), (end, 40, CAR_Y)], z=20)

    for h in ch:
        s.ring(h["driving"], CAR_X, CAR_Y, AMBER, r=14, width=1, dur=0.5)
        streak = s.drawn("speedline", 6, 1, lambda d, im: d.line([(0, 0), (5, 0)], fill=(255, 255, 255, 255)))
        for k, t in enumerate(c.beats_in(h["speed"], h["city"] + 4)):
            s.glide(streak, [(t, 30, (13, 17, 21)[k % 3]), (t + 0.4, -6, (13, 17, 21)[k % 3])], z=19)
        s.show(art(s, "skyline"), h["city"], h["z"], 14, 9, enter="right", enter_s=1.0, exit="fade", z=7)
        s.twinkle(h["city"], h["city"] + 3, (GOLD, WHITE, AMBER), count=10, z=8)
        s.glide(art(s, "heart_s"), [(h["belong"], CAR_X, CAR_Y - 5), (h["belong"] + 2.2, CAR_X + 2, -4)], z=24)

    # variety: verse 2 = the house in the suburbs, bridge = the bills
    wins = [(ch[0]["z"], ch[1]["a"]), (ch[1]["z"], ch[2]["a"])]
    carve(s, wins)
    a, b = wins[0]
    s.wash(a, b, (10, 14, 40), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "house"), a, b, 14, 18, enter="fade", z=16)
    fence = s.drawn("fence", 28, 3, lambda d, im: ([d.point((x, 0), fill=(255, 255, 255, 255)) for x in range(0, 28, 2)],
                                                   d.line([(0, 1), (27, 1)], fill=(255, 255, 255, 255)),
                                                   d.line([(0, 2), (27, 2)], fill=(200, 200, 200, 255))))
    s.pic(fence, a, b, 14, 24, fade_in=0.4, z=17)
    glow = s.drawn("houseglow", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 230, 120, 255)))
    for k, bar in enumerate(c.bars_in(a + 0.5, b)):
        s.pic(glow, bar, bar + 1.0, (9, 19)[k % 2], 19, z=18)
    s.pic(art(s, "moon_s"), a, b, 23, 4, fade_in=0.5, z=6)
    s.twinkle(a, b, (WHITE, ICE), count=5, z=2)
    for t in times(s, "shelter", a, b) + times(s, "house", a, b) + times(s, "suburb", a, b):
        s.ring(t, 14, 17, GOLD, r=14, width=1, dur=0.6)
    a, b = wins[1]
    s.wash(a, b, (12, 20, 14), z=0, fade_in=0.4, fade_out=0.4)
    env = s.drawn("envelope", 10, 7, lambda d, im: (d.rectangle([0, 0, 9, 6], fill=(235, 225, 200, 255)),
                                                    d.line([(0, 0), (5, 4), (9, 0)], fill=(170, 150, 120, 255))))
    s.show(env, a, b, 14, 19, enter="pop", hits=c.bars_in(a + 0.5, b), amp=1, z=16)
    for k, t in enumerate(c.beats_in(a + 0.8, b - 1.5)[::2]):
        x0 = 14
        x1 = (3, 25, 8, 20)[k % 4]
        s.glide(art(s, "dollar"), [(t, x0, 17), (t + 1.6, x1, -5)], z=20)
    for t in times(s, "bills", a, b) + times(s, "job", a, b):
        s.ring(t, 14, 19, (40, 220, 90), r=12, width=1, dur=0.5)
