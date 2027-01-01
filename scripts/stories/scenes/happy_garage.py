"""The Beat Farmers 'Happy Boy' - the two garage matrices (Matrix Garage Left + Right, 48x27 QA, Custom models).

    python matrix_scenes.py stories/scenes/happy_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/happy_garage.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ
    (production: Matrix Garage Right is a 66x44 Matrix - run it with --size 66x44; the street stretches to fit)

No video on the matrices (user), so both doors are one 96-wide street (left 0-47, right 48-95):
  the stroll   blue sky, the sun over the gap, a row of houses; the cowboy walks from the left door to the right;
               HUBBA calls on the left door, the echo answers on the right
  chorus 1     HAPPY on the left door, BOY on the right; the sun bounces on the beats
  verse 2      Spot trots in, the car drives across both doors on 'car', angel Spot rises on the right door, the
               present drops onto the left door's pavement on 'box'
  chorus 2     HAPPY / BOY in Christmas colours, cowboy hats tossed up on 'happy'
  the break    the railroad from the video: rails, the Southern Pacific diesel pulling boxcars across both doors,
               twice (the second time the boxcars carry presents)
  verse 3      the calendar flips on the left door, the dresser on the right; the drawer opens on 'drawer', the present
               pops out, HA HA across both doors on 'laugh'
  chorus 3     the Santa-hat cowboy and Spot (angel) one on each door, HAPPY / BOY, RA / PA on the outro, red/green
               twinkle, MERRY / XMAS at the very end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from happy_common import (BREAK, DEEP, GOLD, GREEN, NIGHT, RED, SKY, SP_ORANGE, WHITE, art, calendar,  # noqa: E402
                          choruses, dresser, hubbas, sky, times, walker)

DOOR = 48


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"happy_garage_{SIDE}"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    off = 0 if SIDE == "left" else DOOR
    left = SIDE == "left"
    ch = choruses(s)
    ground = H - 2

    sx = W / DOOR      # production's right door is a 66x44 matrix: stretch the shared street to its width

    def X(gx):
        return (gx - off) * sx

    def glide(key, pts, z=20, dx=0):
        s.glide(key, [(t, X(x) + dx, y) for t, x, y in pts], z=z)

    def mine(text_l, text_r):
        return text_l if left else text_r

    def big_word(text, col, t0, t1, y=6, shade=DEEP):
        s.show(s.word(text, col, font=6, shade=shade), t0, t1, W / 2, y, enter="pop", enter_s=0.1, exit="fade",
               exit_s=0.15, z=30)

    day = sky(s, "hb_gsky")
    road = s.drawn(f"hb_road{W}", W, 2, lambda d, im: (d.rectangle([0, 0, W - 1, 1], fill=(70, 70, 80, 255)),
                                                       [d.point((x, 1), fill=(255, 220, 40, 255))
                                                        for x in range(2, W, 6)]))

    # 1 the stroll
    a, b = 0.4, ch[0]["a"]
    s.pic(day, a, ch[1]["a"], W / 2, H / 2, fade_in=1.5, fade_out=0.3, z=1)
    s.pic(road, a, ch[1]["a"], W / 2, H - 1, fade_in=1.5, fade_out=0.3, z=6)
    s.pic(art(s, "sun", 2), a, b, X(48), 8, fade_in=2.0, z=3)
    for gx, name in ((8, "house"), (30, "house2"), (64, "house"), (86, "house2")):
        s.pic(art(s, name), a, ch[1]["a"], X(gx), H - 7, fade_in=1.0, fade_out=0.3, z=5)
    glide(art(s, "cloud"), [(a, -10, 5), (ch[1]["a"], 106, 3)], z=4)
    t_walk = min(12.3, b - 3)
    pts = ((-8, H - 9), (104, H - 9))
    if left:
        walker(s, [art(s, "cowboy"), art(s, "cowboy2")], t_walk, b, (X(pts[0][0]), pts[0][1]),
               (X(pts[1][0]), pts[1][1]), z=20)
    else:
        walker(s, [art(s, "cowboy"), art(s, "cowboy2")], t_walk, b, (X(pts[0][0]), pts[0][1]),
               (X(pts[1][0]), pts[1][1]), z=20)
    for n, t in enumerate(hubbas(s, a, b)):
        big_word("HUBBA", (GOLD, RED)[n % 2], t + (0 if left else 0.45), t + 1.2)

    # 2 chorus 1: HAPPY / BOY, the sun bounces
    h = ch[0]
    s.show(art(s, "sun", 2), h["a"], h["z"], X(48), 8, enter=None, exit="fade", exit_s=0.2,
           hits=c.beats_in(h["a"] + 0.1, h["z"]), amp=2, z=3)
    for t in (h["happy"] if left else h["boys"]):
        big_word(mine("HAPPY", "BOY"), mine(GOLD, RED), t, t + 0.9, y=6)

    # 3 verse 2: Spot, the car, angel Spot, the present
    a, b = h["z"], ch[1]["a"]
    t_car = (times(s, "car", a, b) or [a + 1.6])[0]
    t_box = (times(s, "box", a, b) or [b - 2.5])[0]
    if left:
        walker(s, [art(s, "spot"), art(s, "spot2")], a, t_car, (-6, ground - 4), (40, ground - 4), z=20)
    glide(art(s, "car", flip=True), [(t_car - 0.6, 104, ground - 3), (t_car + 0.6, -12, ground - 3)], z=24)
    if not left:
        glide(art(s, "angel_spot"), [(t_car + 0.6, 56, ground - 6), (b, 70, 4)], z=22)
        s.twinkle(t_car + 0.6, b, (GOLD, WHITE), count=5, z=7)
    else:
        s.ring(t_car, 40, ground - 4, WHITE, r=10, width=1, dur=0.4)
        s.glide(art(s, "box"), [(t_box, 24, -4), (t_box + 0.5, 24, ground - 4)], z=21)
        s.pic(art(s, "box"), t_box + 0.5, b, 24, ground - 4, fade_out=0.3, z=21)

    # 4 chorus 2: Christmas colours, hats tossed
    h = ch[1]
    for n, t in enumerate(h["happy"] if left else h["boys"]):
        big_word(mine("HAPPY", "BOY"), (RED, GREEN, GOLD)[n % 3], t, t + 0.9, y=H / 2)
    for n, t in enumerate(h["happy"]):
        x = W / 2 + (-12, 12)[n % 2]
        s.glide(art(s, "hat"), [(t, x, H + 2), (t + 0.5, x, 3), (t + 1.0, x, H + 2)], z=24)
    for t in c.bars_in(h["a"], h["z"]):
        s.ring(t, X(48), H / 2, (RED, GREEN)[int(t) % 2], r=30, width=2, dur=0.5)

    # 5 the break: the freight train, twice
    a, b = BREAK
    s.pic(sky(s, "hb_gdusk", (60, 130, 220), (250, 200, 120)), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.5, z=1)
    rails = s.drawn(f"hb_rails{W}", W, 3, lambda d, im: (d.rectangle([0, 1, W - 1, 1], fill=(170, 170, 185, 255)),
                                                       [d.point((x, 2), fill=(110, 70, 30, 255))
                                                        for x in range(0, W, 2)]))
    s.pic(rails, a, b, W / 2, H - 1.5, fade_in=0.8, fade_out=0.5, z=6)
    loco, car = art(s, "loco", flip=True), art(s, "boxcar")
    lw, cw = s.size(loco)[0], s.size(car)[0] + 1
    mid = (a + b) / 2
    for pas, (t0, t1) in enumerate(((a + 0.4, mid - 0.2), (mid, b - 0.3))):
        cars = 4
        length = lw + cars * cw
        x0, x1 = 96 + lw / 2 + 2, -length - 4
        glide(loco, [(t0, x0, H - 7), (t1, x1, H - 7)], z=20)
        for i in range(cars):
            dx = lw / 2 + cw / 2 + i * cw
            glide(car, [(t0, x0, H - 6), (t1, x1, H - 6)], z=19, dx=dx)
            if pas == 1:
                glide(art(s, ("box", "box_g")[i % 2]), [(t0, x0, H - 13), (t1, x1, H - 13)], z=19, dx=dx)
    for n, t in enumerate(c.bars_in(a, b)[::2]):
        s.ring(t, X(48), H - 6, (SP_ORANGE, WHITE)[n % 2], r=24, width=1, dur=0.4)

    # 6 verse 3: the calendar, the dresser, HA HA
    a, b = BREAK[1], ch[2]["a"]
    t_look = (times(s, "drawer", a, b) or [a + 4.5])[0]
    t_laugh = (times(s, "laugh", a, b) or [t_look + 0.9])[0]
    s.wash(a, b, (40, 25, 15), z=0, fade_in=0.3, fade_out=0.3)
    if left:
        pages = [a] + c.beats_in(a, t_look - 0.4) + [t_look - 0.3]
        for i, (p, q) in enumerate(zip(pages, pages[1:])):
            s.pic(calendar(s, min(12, i + 1), 2), p, q, W / 2, H / 2, z=20)
        s.pic(calendar(s, 12, 2), t_look - 0.3, b, W / 2, H / 2, fade_out=0.3, z=20)
    else:
        s.pic(dresser(s, 22, 16), a, t_look, W / 2, H - 8, fade_in=0.4, z=18)
        s.pic(dresser(s, 22, 16, 3), t_look, b, W / 2, H - 8, fade_out=0.3, z=18)
        s.glide(art(s, "box_g", 2), [(t_look + 0.1, W / 2, H - 14), (t_look + 0.5, W / 2, 7)], z=22)
        s.pic(art(s, "box_g", 2), t_look + 0.5, b, W / 2, 7, fade_out=0.3, z=22)
    for n in range(3):
        t = t_laugh + n * 0.35
        gx = 20 + n * 28
        if (gx < DOOR) == left:
            s.show(s.word("HA", (GOLD, RED, GREEN)[n], font=6, shade=DEEP), t, b, X(gx), 5 + (n % 2) * 4,
                   enter="pop", enter_s=0.1, exit="fade", exit_s=0.3, z=30)

    # 7 chorus 3 + outro: Christmas
    h = ch[2]
    a = h["a"]
    s.wash(a, end, NIGHT, z=0, fade_in=0.3)
    if left:
        s.show(art(s, "cowboy"), a, end, W / 2, H - 9, enter="bottom", enter_s=0.5, exit="fade", exit_s=1.0,
               hits=c.beats_in(a + 0.6, end), amp=2, z=20)
        s.show(art(s, "santa"), a + 0.6, end, W / 2 + 1, H - 16, enter="top", exit="fade", exit_s=1.0, z=21)
    else:
        s.show(art(s, "angel_spot"), a, end, W / 2, H - 7, enter="bottom", enter_s=0.5, exit="fade", exit_s=1.0,
               hits=c.beats_in(a + 0.6, end)[1::2], amp=2, z=20)
    for t in (h["happy"] if left else h["boys"]):
        big_word(mine("HAPPY", "BOY"), mine(RED, GREEN), t, t + 0.9, y=5)
    outro = sorted(times(s, "bum", h["z"] - 1) + times(s, "ra", h["z"] - 1) + times(s, "pa", h["z"] - 1))
    for n, t in enumerate(outro):
        if (n % 2 == 0) == left:
            s.show(s.word(("RA", "PA")[n % 2], (GOLD, WHITE)[n % 2], font=6, shade=DEEP), t, t + 0.3,
                   W / 2 + (-12, 12)[(n // 2) % 2], 5, enter="pop", enter_s=0.06, exit="fade", exit_s=0.1, z=30)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=10, z=4)
    t = max(a + 1, end - 3.5)
    big_word(mine("MERRY", "XMAS"), mine(RED, GREEN), t, end, y=H / 2 - 6, shade=GOLD if left else WHITE)
    s.windows = [(0.0, end)]
