"""Luke Combs 'Fast Car' - storybook scenes on the mega trees (--overlay; 32x75 AAA/AA Super, 28x50 AA Mega Tree).

    python matrix_scenes.py stories/scenes/fastcar_tree.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

1. 'fast car' (the first line): the car drives up the tree, FAST / CAR down the sides
2. chorus 1: a road up the tree, the car climbs it on 'driving', speed streaks on 'speed', the city skyline at the top on
   'city lights', a heart on 'belonged'
3. 'house in the suburbs': a little house with lit windows under the stars
4. the last chorus: the same drive with fireworks rings over the city
5. 'fly': a plane climbs the tree to the end, stars twinkling
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import AMBER, BLUE, GOLD, ICE, PURPLE, RED, WHITE, art, choruses, times  # noqa: E402

PREFIX = "fastcar_tree"
CX, L, R, SH = 16, 8, 24, 75


def Y(v):
    return round(v * SH / 75)


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, z=30):
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        s.show(key, t0 + i * stagger, t1, x, ytop + i * step + s.size(key)[1] / 2, enter="top", enter_s=0.25, z=z)


def road(s):
    """Two lines converging to the top of the tree, dashes up the middle."""
    W, H = s.W, s.H

    def draw(d, im):
        d.line([(1, H - 1), (W // 2 - 2, 0)], fill=(150, 150, 170, 255))
        d.line([(W - 2, H - 1), (W // 2 + 1, 0)], fill=(150, 150, 170, 255))
    return s.drawn(f"road{W}x{H}", W, H, draw)


def first_line(s):
    t = times(s, "fast")[0]
    t0, t1 = t - 0.5, t + 5.0
    car = art(s, "car_s", 2)
    s.glide(car, [(t0, CX, Y(80)), (t + 2.0, CX, Y(20)), (t1, CX, Y(20))], z=24)
    vword(s, "FAST", t, t1, L - 2, Y(28), WHITE, shade=BLUE)
    vword(s, "CAR", t + 0.3, t1, R + 2, Y(40), AMBER, shade=RED)
    return t0, t1


def drive(s, h, finale=False):
    c = s.cues
    t0, t1 = h["driving"] - 0.4, h["belong"] + 2.0
    s.pic(road(s), t0, t1, CX, s.H / 2, fade_in=0.4, fade_out=0.4, z=8)
    dash = s.drawn("dash_v", 1, 3, lambda d, im: d.line([(0, 0), (0, 2)], fill=(255, 210, 40, 255)))
    for b in c.beats_in(t0, t1 - 0.6):
        s.glide(dash, [(b, CX, s.H + 2), (b + 0.8, CX, Y(10))], z=9)
    car = art(s, "car_back", 2)
    s.glide(car, [(t0, CX, s.H + 8), (h["speed"], CX, Y(58)), (h["city"], CX, Y(48)), (t1, CX, Y(44))], z=22)
    for k, b in enumerate(c.beats_in(h["speed"], h["city"])):          # speed streaks
        x = (3, s.W - 4, 6, s.W - 7)[k % 4]
        s.glide(s.drawn("streak", 1, 6, lambda d, im: d.line([(0, 0), (0, 5)], fill=(255, 255, 255, 255))),
                [(b, x, Y(5)), (b + 0.4, x, s.H + 4)], z=12)
    s.show(art(s, "skyline"), h["city"], t1, CX, Y(9), enter="top", exit="fade", z=18)
    s.twinkle(h["city"], t1, (GOLD, WHITE, AMBER), count=14, z=4)
    s.show(art(s, "heart", 2), h["belong"], t1, CX, Y(28), enter="pop", exit="fade", z=26)
    s.ring(h["belong"], CX, Y(28), RED, r=20, width=2, dur=0.6)
    if finale:
        for k, b in enumerate(c.bars_in(h["city"], t1)):
            s.ring(b, (L, R, CX)[k % 3], Y(8), (GOLD, BLUE, RED)[k % 3], r=12, width=2, dur=0.7)
    return t0, t1


def house(s):
    t = times(s, "house")[0]
    t0, t1 = t - 0.3, t + 4.5
    s.show(art(s, "house", 2), t0, t1, CX, Y(55), enter="bottom", exit="fade", z=22)
    s.show(art(s, "moon_s", 2), t0 + 0.5, t1, R, Y(12), enter="top", exit="fade", z=20)
    s.twinkle(t0, t1, (WHITE, ICE), count=12, z=2)
    return t0, t1


def fly(s):
    c = s.cues
    end = c.duration - 0.1
    t = times(s, "fly")[-1]
    t0 = t - 0.3
    s.glide(art(s, "plane_up", 2), [(t0, CX, s.H + 6), (end - 1.5, CX, Y(6)), (end, CX, -8)], z=24)
    s.twinkle(t0, end, (WHITE, ICE, GOLD), count=18, z=2)
    s.show(art(s, "star_s", 2), t + 3, end, CX, Y(4), enter="pop", z=26)
    return t0, end


def build(s):
    global CX, L, R, SH
    CX, L, R, SH = s.W // 2, s.W // 4, s.W - s.W // 4, s.H
    ch = choruses(s)
    s.windows = [first_line(s), drive(s, ch[0]), house(s), drive(s, ch[-1], finale=True), fly(s)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
