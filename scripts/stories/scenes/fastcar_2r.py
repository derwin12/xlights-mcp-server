"""Fast Car - Matrix - 2R (48x32): the road trip, one place per part of the song.

    python matrix_scenes.py stories/scenes/fastcar_2r.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Matrix - 2R" --size 48x32 --out ...

verse 1 a   the highway at night: the car from behind, lane dashes rushing at us, the moon
verse 1 b   'plan': the map with a red route; then the convenience store with its OPEN sign and a gas pump
verse 1 c   'fly': a plane crosses the stars over the city
choruses    the highway again - on 'speed' streaks fly past, on 'city lights' the skyline rises on the horizon with
            sparkle, a heart on 'belonged'; the last chorus ends in fireworks over the city
verse 2     the checkout counter (register, CHECKOUT on 'checkout', dollars on 'work'), then the house in the suburbs
bridge      the bar: neon BAR sign, beers sliding along the counter, the bills blowing away
end         the plane climbs away over the city lights
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import AMBER, BLUE, GOLD, GREEN, ICE, NIGHT, PURPLE, RED, WHITE, art, choruses, times  # noqa: E402

PREFIX = "fc_2r"
W, H, CX = 48, 32, 24
HY = 14            # horizon row


def flash(s, a):
    s.wash(a, a + 0.25, WHITE, z=40, fade_out=0.2)


def highway(s, a, b, h=None, finale=False):
    c = s.cues
    s.wash(a, b, NIGHT, z=0, fade_in=0.3)

    def road_draw(d, im):
        d.polygon([(CX - 2, 0), (CX + 2, 0), (47, 17), (0, 17)], fill=(30, 30, 40, 255))
        d.line([(CX - 2, 0), (0, 17)], fill=(150, 150, 170, 255))
        d.line([(CX + 2, 0), (47, 17)], fill=(150, 150, 170, 255))
    s.pic(s.drawn("hwy", 48, 18, road_draw), a, b, CX, HY + 9, fade_in=0.3, z=8)
    dash = s.drawn("hdash", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(255, 210, 40, 255)))
    for t in c.beats_in(a, b - 0.6):
        s.glide(dash, [(t, CX, HY + 1), (t + 0.7, CX, 33)], z=9)
    car = art(s, "car_back", 2)
    s.show(car, a, b, CX, 25, enter="bottom", enter_s=0.8, hits=c.beats_in(a + 1, b)[::2], amp=1, z=20)
    if h is None:
        s.pic(art(s, "moon_s"), a, b, 40, 5, fade_in=0.5, z=6)
        s.twinkle(a, b, (WHITE, ICE), count=6, z=2)
        return
    streak = s.drawn("hstreak2", 1, 4, lambda d, im: d.line([(0, 0), (0, 3)], fill=(255, 255, 255, 255)))
    for k, t in enumerate(c.beats_in(h["speed"], h["city"])):
        x = (4, 44, 10, 38)[k % 4]
        s.glide(streak, [(t, CX + (x - CX) // 4, HY + 2), (t + 0.4, x, 34)], z=12)
    s.show(art(s, "skyline"), h["city"], b, CX, 9, enter="bottom", enter_s=1.0, z=6)
    s.twinkle(h["city"], b, (GOLD, WHITE, AMBER), count=14, z=7)
    s.show(art(s, "heart", 2), h["belong"], h["belong"] + 2.5, CX, 9, enter="pop", exit="fade", z=26)
    s.ring(h["belong"], CX, 9, RED, r=20, width=2, dur=0.6)
    if finale:
        for k, t in enumerate(c.bars_in(h["last"], b)):
            s.ring(t, (10, 38, CX)[k % 3], 6, (GOLD, BLUE, RED, GREEN)[k % 4], r=12, width=2, dur=0.8)


def store(s, a, b):
    c = s.cues
    s.wash(a, b, (10, 12, 35), z=0, fade_in=0.3)
    s.show(art(s, "store", 2), a, b, 20, 19, enter="fade", z=16)
    sign = s.word("OPEN", (255, 60, 60))
    for k, bar in enumerate([a] + c.bars_in(a + 0.3, b)):
        s.pic(sign, bar, bar + (0.15 if k % 4 == 3 else 1.9), 20, 6, z=18)
    s.show(art(s, "pump", 2), a + 0.5, b, 41, 21, enter="right", z=16)
    lot = s.drawn("lot", 48, 3, lambda d, im: d.rectangle([0, 0, 47, 2], fill=(40, 40, 50, 255)))
    s.pic(lot, a, b, CX, 30.5, fade_in=0.3, z=10)


def plan(s, t, b):
    s.show(art(s, "map", 3), t, b, CX, 15, enter="pop", exit="fade", z=20)
    route = s.drawn("route", 20, 12, lambda d, im: d.line([(1, 10), (6, 6), (12, 7), (18, 1)], fill=(255, 30, 30, 255),
                                                         width=1))
    s.pic(route, t + 0.8, b, CX, 15, fade_in=0.8, z=21)


def plane_over(s, a, b):
    s.wash(a, b, NIGHT, z=0, fade_in=0.3)
    s.show(art(s, "skyline"), a, b, CX, 27, enter="bottom", z=10)
    s.twinkle(a, b, (WHITE, ICE, GOLD), count=12, z=2)
    s.glide(art(s, "plane", 2), [(a + 0.5, -12, 14), (b - 0.3, 60, 6)], z=20)


def checkout(s, a, b):
    c = s.cues
    s.wash(a, b, (20, 22, 35), z=0, fade_in=0.3)
    counter = s.drawn("counter48", 48, 8, lambda d, im: (d.rectangle([0, 0, 47, 7], fill=(110, 70, 40, 255)),
                                                         d.line([(0, 0), (47, 0)], fill=(170, 120, 70, 255))))
    s.pic(counter, a, b, CX, 28, fade_in=0.3, z=14)
    s.show(art(s, "register", 2), a, b, 30, 17, enter="fade", hits=c.bars_in(a + 0.5, b), amp=1, z=16)
    s.show(art(s, "her"), a + 0.4, b, 12, 16, enter="left", hits=c.bars_in(a + 1, b), amp=1, z=15)
    for t in times(s, "checkout", a, b):
        s.show(s.word("CHECKOUT", WHITE, shade=RED), t, t + 2.5, CX, 4, enter="pop", exit="fade", z=30)
    for t in times(s, "work", a, b) + times(s, "job", a, b):
        s.glide(art(s, "dollar"), [(t, 30, 12), (t + 1.8, 36, -6)], z=22)


def suburbs(s, a, b):
    c = s.cues
    s.wash(a, b, (10, 14, 40), z=0, fade_in=0.3)
    s.show(art(s, "house", 2), a, b, CX, 18, enter="bottom", z=16)
    fence = s.drawn("fence48", 48, 3, lambda d, im: ([d.point((x, 0), fill=(255, 255, 255, 255)) for x in range(0, 48, 2)],
                                                     d.line([(0, 1), (47, 1)], fill=(255, 255, 255, 255))))
    s.pic(fence, a, b, CX, 29, fade_in=0.3, z=17)
    s.pic(art(s, "moon_s"), a, b, 42, 5, fade_in=0.4, z=6)
    s.twinkle(a, b, (WHITE, ICE), count=6, z=2)


def bar(s, a, b):
    c = s.cues
    s.wash(a, b, (25, 8, 20), z=0, fade_in=0.3)
    sign = s.word("BAR", (255, 60, 160), scale=2)
    for k, t in enumerate([a] + c.bars_in(a + 0.3, b)):
        s.pic(sign, t, t + (0.15 if k % 3 == 2 else 1.9), 14, 7, z=18)
    counter = s.drawn("barcounter", 48, 4, lambda d, im: (d.rectangle([0, 0, 47, 3], fill=(120, 70, 35, 255)),
                                                          d.line([(0, 0), (47, 0)], fill=(200, 140, 80, 255))))
    s.pic(counter, a, b, CX, 29, fade_in=0.3, z=14)
    s.show(art(s, "him"), a + 0.4, b, 40, 19, enter="right", hits=c.beats_in(a + 1, b)[::2], amp=1, z=13)
    beer = art(s, "beer", 2)
    for i, t in enumerate(c.bars_in(a + 1, b - 2)[::2]):
        s.glide(beer, [(t, -4, 22), (t + 1.4, 18 + (i * 7) % 14, 22), (t + 2.5, 18 + (i * 7) % 14, 22)], z=18)
    for t in times(s, "bills", a, b) + times(s, "job", a, b):
        for k in range(3):
            s.glide(art(s, "dollar"), [(t + k * 0.2, 30, 20), (t + k * 0.2 + 1.8, 20 + k * 10, -6)], z=22)
    s.twinkle(a, b, (PURPLE, AMBER), count=4, z=2)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    p = times(s, "plan")[0] if times(s, "plan") else 45.9
    fly1 = next((t for t in times(s, "fly") if t < ch[0]["a"]), ch[0]["a"] - 9)
    fly2 = times(s, "fly")[-1]
    parts = [(0.5, p - 0.3, highway, None), (p - 0.3, p + 5.0, "plan", None), (p + 5.0, fly1 - 0.5, store, None),
             (fly1 - 0.5, ch[0]["a"], plane_over, None)]
    for k, h in enumerate(ch):
        parts.append((h["a"], h["z"], highway, h))
        if k == 0:
            house_t = times(s, "shelter", h["z"], ch[1]["a"]) or [ch[1]["a"] - 7]
            parts += [(h["z"], house_t[0] - 0.5, checkout, None), (house_t[0] - 0.5, ch[1]["a"], suburbs, None)]
        elif k == 1:
            parts.append((h["z"], ch[2]["a"], bar, None))
    parts += [(ch[-1]["z"], fly2 - 0.3, highway, None), (fly2 - 0.3, end, plane_over, None)]
    for a, b, fn, h in parts:
        if b - a < 0.5:
            continue
        if a > 1:
            flash(s, a)
        if fn == "plan":
            s.wash(a, b, NIGHT, z=0)
            plan(s, a + 0.3, b)
        elif fn is highway:
            highway(s, a, b, h, finale=h is ch[-1])
        else:
            fn(s, a, b)
