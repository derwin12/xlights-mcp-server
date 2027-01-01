"""Chicken Techno - the two upper windows and Matrix Seeds (one file, the story picks by size).

    python matrix_scenes.py stories/scenes/chicken_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/chicken_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/chicken_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

Upper-1 (13x27) - the weathervane: a rooster on a pole on the barn roof, spinning to face the other way on every
  cluck; snow in the breaks, a star on top at the end.
Upper-3 (17x27) - the nest of eggs: three eggs in a nest; each break cracks one more and each drop hatches it
  (a chick per drop climbs onto the pile), so the chicks stack up; a Santa hat on the top chick at the end.
Seeds (28x41) - why did the chicken cross the road: a road across the bottom, a hen walks across one step per beat
  in each drop (alternating directions), a tractor rumbles past in the breaks; the outro: a snowman by the road.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import (BREAKS, CHICK, CYAN, DEEP, DROPS, GOLD, GREEN, INTRO, MAGENTA, NIGHT, OUTRO,  # noqa: E402
                            RED, WHITE, art, clucks)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "chicken_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def vane(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W // 2
    s.wash(0, end, NIGHT, z=0)
    roof = s.drawn(f"ck_roof{W}", W, 6, lambda d, im: d.polygon([(0, 5), (W // 2, 0), (W - 1, 5)],
                                                               fill=(140, 15, 15, 255)))
    s.pic(roof, 0.3, end, cx, H - 3, fade_in=1.0, fade_out=1.0, z=5)
    pole = s.drawn("ck_pole", 1, 6, lambda d, im: d.line([(0, 0), (0, 5)], fill=(180, 180, 190, 255)))
    s.pic(pole, 0.3, end, cx, H - 5, fade_in=1.0, fade_out=1.0, z=6)
    arrow = s.drawn("ck_nsew", 9, 3, lambda d, im: [d.line([(0, 1), (8, 1)], fill=(200, 200, 210, 255)),
                                                    d.point((7, 0), fill=(200, 200, 210, 255)),
                                                    d.point((7, 2), fill=(200, 200, 210, 255))])
    s.pic(arrow, 0.3, end, cx, H - 6, fade_in=1.0, fade_out=1.0, z=7)
    ry = H - 14
    marks = [0.3] + clucks(s, 0.5, end - 0.3) + [end]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        key = art(s, "rooster", flip=i % 2 == 1, recolor={"W": (230, 190, 60), "w": (180, 140, 40),
                                                            "y": (180, 140, 40)})        # a brass vane
        s.pic(key, p, q, cx, ry, fade_in=1.0 if i == 0 else 0, fade_out=1.0 if q == end else 0, z=10)
    for a, b in DROPS:
        for j, t in enumerate(c.bars_in(a, b)):
            s.ring(t, cx, ry, (MAGENTA, CYAN)[j % 2], r=14, width=1, dur=0.5)
    for a, b in BREAKS:
        s.snow(a, b, count=4, speed=8, z=12)
    s.show(art(s, "star"), OUTRO[0], end, cx, 3, enter="top", exit="fade", exit_s=1.0, z=20)
    s.windows = [(0.0, end)]


def nest(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W // 2
    s.wash(0, end, NIGHT, z=0)
    ny = H - 3
    s.pic(art(s, "nest"), 0.3, end, cx, ny, fade_in=1.0, fade_out=1.0, z=12)
    egg_x = [cx - 4, cx, cx + 4]
    # egg i is laid at the start, cracks in break i, hatches on the drop after break i
    hatch_at = [b for _, b in BREAKS][:3]
    for i, x in enumerate(egg_x):
        crack0 = BREAKS[i][0]
        s.show(art(s, "egg"), 0.4 + i * 0.4, crack0, x, ny - 3, enter="pop", exit=None,
               hits=clucks(s, INTRO[0], crack0)[i::3], amp=1, z=11)
        cracked = art(s, "egg", recolor={"c": (20, 20, 20)})
        s.hold(cracked, crack0, hatch_at[i], x, ny - 3, hits=clucks(s, crack0, hatch_at[i]), amp=1, z=11)
    # each hatched chick climbs onto the pile: chick i sits at height i
    for i, t in enumerate(hatch_at):
        s.ring(t, egg_x[i], ny - 3, CHICK, r=8, width=1, dur=0.4)
        y = ny - 5 - i * 6
        hops = [u for a, b in DROPS for u in clucks(s, a, b)][i::3]
        s.glide(art(s, "chick"), [(t, egg_x[i], ny - 3), (t + 0.4, cx, y)], z=20 - i)
        s.hold(art(s, "chick", flip=i % 2 == 1), t + 0.4, end, cx, y, hits=[u for u in hops if u > t + 0.5],
               amp=1, fade_out=1.0, z=20 - i)
    top = ny - 5 - 2 * 6
    s.show(art(s, "minisanta"), OUTRO[0] + 0.3, end, cx + 1, top - 4, enter="top", exit="fade", exit_s=1.0, z=25)
    for a, b in DROPS:
        s.wash(a, a + 0.2, WHITE, z=2, fade_out=0.15)
    s.twinkle(OUTRO[0], end, (RED, GREEN, GOLD), count=5, z=3)
    s.windows = [(0.0, end)]


def road(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    s.wash(0, end, NIGHT, z=0)
    ry = H - 6

    def draw_road(d, im):
        d.rectangle([0, 0, W - 1, 6], fill=(50, 50, 58, 255))
        for x in range(1, W, 6):
            d.line([(x, 3), (x + 2, 3)], fill=(255, 210, 40, 255))
    s.pic(s.drawn(f"ck_road{W}", W, 7, draw_road), 0.3, end, W / 2, ry, fade_in=1.0, fade_out=1.0, z=4)
    grass = s.drawn(f"ck_sgrass{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(20, 110, 30, 255)))
    s.pic(grass, 0.3, end, W / 2, ry - 4, fade_in=1.0, fade_out=1.0, z=4)
    s.pic(grass, 0.3, end, W / 2, H - 1, fade_in=1.0, fade_out=1.0, z=4)
    hy = ry - 4
    for di, (a, b) in enumerate(DROPS):
        beats = c.beats_in(a, b - 0.2)
        go_right = di % 2 == 0
        x0, x1 = (-7, W + 7) if go_right else (W + 7, -7)
        n = max(1, len(beats))
        for i, t in enumerate(beats):
            t1 = beats[i + 1] if i + 1 < len(beats) else b - 0.2
            xa = x0 + (x1 - x0) * i / n
            xb = x0 + (x1 - x0) * (i + 1) / n
            s.pic(art(s, "hen", flip=not go_right), t, t1, xa, hy - 2, to=(xb, hy - 2), z=20)
        for t in clucks(s, a, b):
            s.show(s.word("BAWK", (CHICK, WHITE, MAGENTA, CYAN)[di], font=5), t, t + 0.4, W / 2, 6, enter=None,
                   exit=None, z=30)
    # breaks: a tractor rumbles past, the other way each time
    def draw_tractor(d, im):
        d.rectangle([2, 3, 13, 8], fill=(30, 160, 50, 255))
        d.rectangle([8, 0, 13, 3], outline=(30, 160, 50, 255))
        d.ellipse([1, 6, 6, 11], fill=(30, 30, 30, 255), outline=(240, 200, 40, 255))
        d.ellipse([11, 8, 14, 11], fill=(30, 30, 30, 255), outline=(240, 200, 40, 255))
        d.line([(4, 0), (4, 3)], fill=(80, 80, 80, 255))
    tractor = s.drawn("ck_tractor", 16, 12, draw_tractor)
    for i, (a, b) in enumerate(BREAKS):
        lr = i % 2 == 0
        s.pic(tractor, a, b, -9 if lr else W + 9, ry - 3, to=(W + 9 if lr else -9, ry - 3), z=22)
        s.snow(a, b, count=5, speed=10, z=6)
    # intro: the hen waits at the roadside
    s.show(art(s, "hen"), 0.4, DROPS[0][0], 6, hy - 2, enter="fade", enter_s=1.0, exit=None,
           hits=clucks(s, 0.5, DROPS[0][0]), amp=1, z=20)
    a = OUTRO[0]

    def draw_snowman(d, im):
        d.ellipse([1, 9, 11, 19], fill=(245, 245, 255, 255))
        d.ellipse([3, 3, 9, 10], fill=(245, 245, 255, 255))
        d.rectangle([3, 1, 9, 3], fill=(20, 20, 20, 255))
        d.rectangle([5, 0, 7, 1], fill=(20, 20, 20, 255))
        d.point((7, 6), fill=(255, 130, 10, 255))
        d.line([(3, 10), (9, 10)], fill=(220, 20, 20, 255))
    s.show(s.drawn("ck_snowman", 13, 20, draw_snowman), a, end, W - 8, ry - 13, enter="bottom", exit="fade",
           exit_s=1.0, z=18)
    s.show(art(s, "hen"), a, end, 8, hy - 2, enter="left", exit="fade", exit_s=1.0, z=20)
    s.show(art(s, "minisanta"), a + 0.5, end, 9, hy - 10, enter="top", exit="fade", exit_s=1.0, z=21)
    s.snow(a, end, count=8, speed=8, z=6)
    s.show(s.word("NOEL", RED, font=6, shade=GOLD), a + 0.8, end, W / 2, 8, enter="pop", exit="fade", exit_s=1.0, z=30)
    s.windows = [(0.0, end)]


def build(s):
    if s.W <= 13:
        vane(s)
    elif s.W <= 17:
        nest(s)
    else:
        road(s)
