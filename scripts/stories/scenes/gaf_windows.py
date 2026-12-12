"""Gene Autry 'Frosty The Snowman' - the house windows, each its own story, a new scene per song part (user
2026-12-07: "provide a few more variations in the upper windows and seed matrices").

    python matrix_scenes.py stories/scenes/gaf_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/gaf_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/gaf_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Song parts: verse 1 | the magic | instrumental A | instrumental B | the sun | the village | goodbye | finale.

Upper-1 (13x27) - the hat on the fence post:
  the hat waits on a snowy post | sparkles stream from it, it flies off on 'hat', a gold spiral climbs after it |
  the robin on the empty post | big snowflakes drift down past the moon | the sun melts the post's snow cap, drips |
  a traffic light: changes on the bars, red on 'stop' | the hat floats back on 'back', a heart | the hat hops on the
  'thump's
Upper-3 (17x27) - the robin's window:
  the robin on its branch | a giant snowflake spins and pops on the beats, sparkles | the robin flies off and back |
  the owl on the branch under the moon, blinking | the street lamp lights up as the sun goes down |
  the lamp, the car's headlights sweep by on 'traffic', a red flash on 'stop' | a kid waves goodbye, a heart on 'cry' |
  the robin again, hopping on the 'thump's
Seeds (28x27; prod 28x41 - everything sits on the ground line) - the woodland friends:
  the bunny in the snow | the bunny and the robin dance on the beats in sparkles | the horse at the fence |
  the fawn under the stars | the sun rises over the pines, the snow glitters | Frosty with his broom parades through
  the woods, the bunny hops after him | the bunny waves, a heart on 'cry' | everyone hops on the 'thump's
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import (BREAK, FINAL, GOODBYE, MAGIC, MUSTARD, SCARF, SKY, VERSE2, WHITE, art, frosty,  # noqa: E402
                        pines, sky, snowfield, times)

PREFIX = "gaf_windows"
DUSK = ((40, 70, 110), (150, 180, 210))
NIGHT = ((8, 14, 32), (40, 60, 96))
DAY = ((90, 140, 190), (196, 222, 244))
WARM = ((120, 110, 150), (250, 200, 150))
BROWN, BROWN_D, SNOWC = (132, 78, 48, 255), (84, 48, 26, 255), (246, 249, 255, 255)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def parts(s):
    """The song parts every window changes scene on."""
    end = s.cues.duration - 0.1
    sun = first(s, "sun", 90, 105, 97.8)
    broom = first(s, "broom", VERSE2[0], VERSE2[1], 109.0)
    mid = BREAK[0] + (BREAK[1] - BREAK[0]) / 2
    return {"verse": (0.3, MAGIC[0]), "magic": (MAGIC[0], MAGIC[1] + 0.2), "breakA": (BREAK[0], mid),
            "breakB": (mid, BREAK[1]), "sun": (BREAK[1], broom - 1.5), "village": (broom - 1.5, GOODBYE[0]),
            "goodbye": (GOODBYE[0], FINAL[0]), "final": (FINAL[0], end)}


def backdrop(s, key, cols, a, b, fade=0.6, z=1):
    s.pic(sky(s, key, *cols), a, b, s.W / 2, s.H / 2, fade_in=fade, fade_out=fade, z=z)


def ground(s, a, b, key, z=3, fade=0.6):
    g = snowfield(s, key, rows=5)
    s.pic(g, a, b, s.W / 2, s.H - 2.5, fade_in=fade, fade_out=fade, z=z)


def moon(s, a, b, x, y, z=2):
    m = s.drawn("gaf_wmoon", 6, 6, lambda d, im: (d.ellipse([0, 0, 5, 5], fill=(246, 240, 214, 255)),
                                                  d.ellipse([2, -1, 7, 4], fill=(0, 0, 0, 0))))
    s.pic(m, a, b, x, y, fade_in=0.8, fade_out=0.6, z=z)


def drifting_flakes(s, a, b, n=6, z=6):
    fl = art(s, "flake", 1)
    span = (b - a) / n
    for k in range(n):
        t = a + k * span
        x = 2 + (k * 5) % max(1, s.W - 4)
        s.glide(fl, [(t, x, -3), (t + 2.0, x + 2, s.H * 0.45), (t + 4.0, x - 1, s.H + 3)], z=z)


# ---------------------------------------------------------------- Upper-1: the hat on the fence post
def hat_window(s):
    c = s.cues
    W, H = s.W, s.H
    P = parts(s)
    end = P["final"][1]
    top = H - 15
    post = s.drawn("gaf_w1post", 5, 12, lambda d, im: (d.rectangle([0, 0, 4, 11], fill=BROWN),
                                                         d.rectangle([0, 0, 4, 1], fill=SNOWC)))
    bare = s.drawn("gaf_w1postbare", 5, 12, lambda d, im: d.rectangle([0, 0, 4, 11], fill=BROWN))
    hat = art(s, "hat", 1)
    hw, hh = s.size(hat)
    hy = top - hh / 2

    # verse 1: the hat waits on the snowy post
    a, b = P["verse"]
    backdrop(s, "gaf_w1sky", DUSK, a, b, fade=1.0)
    ground(s, a, b, "gaf_w1snow")
    s.pic(post, a, b, W / 2, H - 9, fade_in=1.0, fade_out=0.4, z=4)
    s.pic(hat, a + 0.7, b, W / 2, hy, fade_in=0.8, fade_out=0.3, z=8)
    s.snow(a, b, count=3, speed=6, z=2)

    # the magic: sparkles stream out, it flies off on 'hat', a gold spiral climbs after it
    a, b = P["magic"]
    backdrop(s, "gaf_w1sky", DUSK, a, b, fade=0.3)
    ground(s, a, b, "gaf_w1snow", fade=0.3)
    s.pic(post, a, b, W / 2, H - 9, fade_in=0.3, fade_out=0.4, z=4)
    hat_t = first(s, "hat", a, a + 6, a + 3.1)
    s.show(hat, a, hat_t, W / 2, hy, enter=None, hits=c.beats_in(a + 0.2, hat_t - 0.3), amp=1, z=8)
    sp = art(s, "sparkle", 1)
    for k, t in enumerate(c.beats_in(a, hat_t + 1.5)):
        x = W / 2 + (-3, 2, -1, 3)[k % 4]
        s.glide(sp, [(t, x, hy - 2), (t + 1.2, x + (1 if k % 2 else -1), -4)], z=9)
    s.glide(hat, [(hat_t, W / 2, hy), (hat_t + 1.2, W / 2 + 2, -hh)], z=8)
    dot = s.drawn("gaf_w1dot", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(214, 194, 48, 255)))
    for k, t in enumerate(c.beats_in(hat_t + 1.5, b - 1.0)):
        x0 = W / 2 + (4 if k % 2 else -4)
        s.glide(dot, [(t, x0, H - 14), (t + 0.6, W / 2, H - 20), (t + 1.2, W - 1 - x0, 2)], z=9)

    # instrumental A: the robin on the empty post
    a, b = P["breakA"]
    backdrop(s, "gaf_w1sky", DUSK, a, b)
    ground(s, a, b, "gaf_w1snow")
    s.pic(post, a, b, W / 2, H - 9, fade_in=0.6, fade_out=0.6, z=4)
    rb = art(s, "robin", 1)
    rw, rh = s.size(rb)
    s.glide(rb, [(a + 0.5, -rw, top - 8), (a + 2.0, W / 2, top - rh / 2)], z=8)
    s.show(rb, a + 2.0, b - 1.5, W / 2, top - rh / 2, enter=None, hits=c.bars_in(a + 2.5, b - 2), amp=1, z=8)
    s.glide(rb, [(b - 1.5, W / 2, top - rh / 2), (b, W + rw, top - 12)], z=8)
    s.snow(a, b, count=3, speed=6, z=2)

    # instrumental B: big snowflakes drift down past the moon
    a, b = P["breakB"]
    backdrop(s, "gaf_w1night", NIGHT, a, b, fade=0.8)
    moon(s, a, b, W - 4, 5)
    ground(s, a, b, "gaf_w1snow")
    s.twinkle(a + 0.5, b - 0.3, ((246, 249, 255), (126, 182, 212)), count=4, steps=40, z=2)
    drifting_flakes(s, a + 0.5, b - 4, n=10)

    # the sun: the post's snow cap melts, drips
    a, b = P["sun"]
    backdrop(s, "gaf_w1warm", WARM, a, b)
    ground(s, a, b, "gaf_w1snow")
    sun_t = first(s, "sun", a, b, a + 2.8)
    sun = art(s, "sun", 1)
    s.glide(sun, [(a, W / 2, -8), (sun_t, W / 2, 5), (b, W / 2, 5)], z=3)
    s.pic(post, a, sun_t + 2.0, W / 2, H - 9, fade_in=0.6, fade_out=1.5, z=4)
    s.pic(bare, sun_t + 0.5, b, W / 2, H - 9, fade_in=1.5, fade_out=0.6, z=4)
    drop = s.drawn("gaf_w1drop", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(126, 182, 212, 255)))
    for k, t in enumerate(c.beats_in(sun_t + 0.5, b - 0.6)):
        x = W / 2 - 2 + (k * 3) % 5
        s.glide(drop, [(t, x, H - 14), (t + 0.7, x, H - 4)], z=6)

    # the village: a traffic light, changing on the bars, red on 'stop'
    a, b = P["village"]
    backdrop(s, "gaf_w1town", ((40, 40, 80), (220, 150, 170)), a, b)

    def box(d, im):
        d.rectangle([0, 0, 8, 19], fill=(36, 42, 58, 255))
        d.rectangle([3, 20, 5, 26], fill=(36, 42, 58, 255))
        for y in (2, 8, 14):
            d.ellipse([2, y, 6, y + 4], fill=(20, 22, 30, 255))
    s.pic(s.drawn("gaf_w1light", 9, 27, box), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=4)
    lamps = {"R": (230, 40, 50), "Y": (240, 200, 40), "G": (40, 200, 90)}
    keys = {k: s.drawn(f"gaf_w1lamp{k}", 5, 5, lambda d, im, col=col: d.ellipse([0, 0, 4, 4], fill=col + (255,)))
            for k, col in lamps.items()}
    ys = {"R": 4.5, "Y": 10.5, "G": 16.5}
    stop = first(s, "stop", a, b, 126.9)
    bars = [a + 0.5] + c.bars_in(a + 1.0, stop - 0.3)
    seq = "GYR"
    for k, t in enumerate(bars):
        t1 = bars[k + 1] if k + 1 < len(bars) else stop
        col = seq[k % 3]
        s.pic(keys[col], t, t1, W / 2, ys[col], z=6)
    s.pic(keys["R"], stop, b, W / 2, ys["R"], fade_out=0.4, z=6)
    s.ring(stop, W / 2, ys["R"], SCARF, r=8, width=1, dur=0.5, z=8)

    # goodbye: the hat floats back on 'back', a heart
    a, b = P["goodbye"]
    backdrop(s, "gaf_w1sky", DUSK, a, b)
    ground(s, a, b, "gaf_w1snow")
    s.pic(post, a, b, W / 2, H - 9, fade_in=0.6, fade_out=0.3, z=4)
    back = first(s, "back", a, b, 137.0)
    s.glide(hat, [(back - 0.8, W / 2 - 2, -hh), (back + 0.8, W / 2, hy)], z=8)
    s.pic(hat, back + 0.8, b, W / 2, hy, fade_out=0.3, z=8)
    cry = first(s, "cry", a, b, 136.2)
    s.show(art(s, "heart", 1), cry, cry + 3.0, W / 2, 4, enter="pop", exit="fade", z=10)
    s.snow(a, b, count=3, speed=6, z=2)

    # finale: the hat hops on every 'thump'
    a, b = P["final"]
    backdrop(s, "gaf_w1sky", DUSK, a, b, fade=1.0)
    ground(s, a, b, "gaf_w1snow", fade=1.0)
    s.pic(post, a, b, W / 2, H - 9, fade_in=0.3, fade_out=1.0, z=4)
    thumps = times(s, "thump", a, b)
    s.show(hat, a, b, W / 2, hy, enter=None, exit="fade", exit_s=1.0, hits=c.beats_in(a + 0.5, a + 12)[::2] + thumps,
           amp=2, z=8)
    s.snow(a, b, count=3, speed=6, z=2)
    s.windows = [(0.0, end)]


# ---------------------------------------------------------------- Upper-3: the robin's window
def robin_window(s):
    c = s.cues
    W, H = s.W, s.H
    P = parts(s)
    end = P["final"][1]
    branch = s.drawn("gaf_w3branch", W, 3, lambda d, im: (d.line([(0, 1), (W - 1, 2)], fill=BROWN_D),
                                                           d.line([(0, 0), (W - 4, 1)], fill=SNOWC)))
    rb = art(s, "robin", 1)
    rw, rh = s.size(rb)
    by = 12
    perch = (W / 2 + 1, by - rh / 2)

    def branch_scene(a, b, cols=DUSK, key="gaf_w3sky"):
        backdrop(s, key, cols, a, b)
        ground(s, a, b, "gaf_w3snow")
        s.pic(branch, a, b, W / 2, by, fade_in=0.6, fade_out=0.6, z=4)

    # verse 1: the robin on its branch
    a, b = P["verse"]
    branch_scene(a, b)
    s.show(rb, a + 1.0, b, *perch, enter="right", exit="fade", hits=c.beats_in(a + 1.5, b - 0.8)[::2], amp=1, z=8)
    s.snow(a, b, count=3, speed=6, z=2)

    # the magic: a giant snowflake spins and pops on the beats, sparkles round it
    a, b = P["magic"]
    backdrop(s, "gaf_w3night", NIGHT, a, b)
    big = art(s, "flake", 3)
    s.show(big, a + 0.3, b, W / 2, H / 2 - 2, enter="pop", exit="fade", hits=c.beats_in(a + 0.8, b - 0.5), amp=1,
           z=8)
    s.twinkle(a + 0.3, b, ((214, 194, 48), (246, 249, 255)), count=6, steps=40, z=3)
    alive = first(s, "alive", a, b, a + 13)
    s.ring(alive, W / 2, H / 2 - 2, MUSTARD, r=14, width=2, dur=0.7, z=10)

    # instrumental A: the robin flies off and back
    a, b = P["breakA"]
    branch_scene(a, b)
    s.pic(rb, a + 0.5, a + 8, *perch, fade_in=0.5, z=8)
    s.glide(rb, [(a + 8, *perch), (a + 9.2, W + rw, -rh)], z=9)
    s.glide(rb, [(b - 6, -rw, -rh), (b - 4.8, *perch)], z=9)
    s.show(rb, b - 4.8, b, *perch, enter=None, exit="fade", hits=c.beats_in(b - 4.5, b - 0.5)[::2], amp=1, z=8)
    s.snow(a, b, count=3, speed=6, z=2)

    # instrumental B: the owl on the branch under the moon, blinking
    a, b = P["breakB"]
    branch_scene(a, b, NIGHT, "gaf_w3night")
    moon(s, a, b, 4, 4)
    owl = art(s, "owl", 1)
    ow, oh = s.size(owl)
    oy = by - oh / 2 + 1
    s.pic(owl, a + 0.8, b, W / 2 + 2, oy, fade_in=0.8, fade_out=0.6, z=8)
    lid = s.drawn("gaf_w3lid", ow, 2, lambda d, im: d.rectangle([1, 0, ow - 2, 1], fill=BROWN))
    for t in c.bars_in(a + 2, b - 1)[::2]:
        s.pic(lid, t, t + 0.2, W / 2 + 2, oy - oh / 2 + 3.5, z=9)
    s.twinkle(a + 0.5, b, ((246, 249, 255), (126, 182, 212)), count=5, steps=40, z=2)

    # the sun goes down and the street lamp lights; the village: headlights, a red flash on 'stop'
    a = P["sun"][0]
    b = P["village"][1]
    backdrop(s, "gaf_w3dusk", WARM, a, P["sun"][1] + 1.0)
    backdrop(s, "gaf_w3night2", NIGHT, P["sun"][1], b, z=2)
    ground(s, a, b, "gaf_w3snow")

    def lamp(d, im):
        d.rectangle([7, 6, 8, 25], fill=(36, 66, 122, 255))
        d.rectangle([5, 1, 10, 5], fill=(36, 66, 122, 255))
        d.rectangle([6, 2, 9, 4], fill=(255, 236, 160, 255))
        d.rectangle([5, 25, 10, 26], fill=(36, 66, 122, 255))
    s.pic(s.drawn("gaf_w3lamp", 17, 27, lamp), a + 0.3, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=6)

    def glow(d, im):
        for y in range(6, 27):
            half = 1 + (y - 6) * 0.22
            v = 1.0 - 0.45 * (y - 6) / 20
            d.line([(round(8 - half), y), (round(8 + half), y)], fill=(int(150 * v), int(118 * v), int(54 * v), 255))
    s.pic(s.drawn("gaf_w3glow", 17, 27, glow), P["sun"][1] - 0.5, b, W / 2, H / 2, fade_in=1.2, fade_out=0.6, z=3)
    sun = art(s, "sun", 1)
    sun_t = first(s, "sun", a, P["sun"][1], a + 2.8)
    s.glide(sun, [(a, 4, -8), (sun_t, 4, 5), (P["sun"][1] - 2, 4, 5), (P["sun"][1] + 1, 4, H + 8)], z=3)
    s.snow(P["sun"][1], b, count=4, speed=8, z=5)
    traffic = first(s, "traffic", a, b, 120.9)
    car = art(s, "car", 1)
    cw, ch_ = s.size(car)
    s.glide(car, [(traffic, -cw, H - 4 - ch_ / 2), (traffic + 2.4, W + cw, H - 4 - ch_ / 2)], z=9)
    stop = first(s, "stop", a, b, 126.9)
    s.ring(stop, W / 2, 3, SCARF, r=10, width=2, dur=0.6, z=10)
    s.wash(stop, stop + 0.6, (60, 8, 18), z=2, fade_out=0.4)

    # goodbye: a kid waves, a heart on 'cry'
    a, b = P["goodbye"]
    backdrop(s, "gaf_w3sky", DUSK, a, b)
    ground(s, a, b, "gaf_w3snow")
    for k, (name, x) in enumerate((("kid2", 4.5), ("kid1", W - 4.5))):
        kid = art(s, name, 1)
        kw, kh = s.size(kid)
        s.show(kid, a + 0.3 + 0.3 * k, b, x, H - 4 - kh / 2, enter="bottom", exit="fade",
               hits=c.beats_in(a + 0.8, b - 0.5)[k::2], amp=2, z=8)
    cry = first(s, "cry", a, b, 136.2)
    s.show(art(s, "heart", 1), cry, cry + 3.0, W / 2, 8, enter="pop", exit="fade", z=10)
    s.snow(a, b, count=3, speed=6, z=2)

    # finale: the robin again, hopping on the thumps
    a, b = P["final"]
    branch_scene(a, b)
    thumps = times(s, "thump", a, b)
    s.show(rb, a + 1.0, b, *perch, enter="right", exit="fade", hits=c.beats_in(a + 1.5, a + 15)[::2] + thumps,
           amp=2, z=8)
    s.show(art(s, "heart", 1), a + 3, a + 9, W / 2, 4, enter="pop", exit="fade", z=10)
    s.snow(a, b, count=3, speed=6, z=2)
    s.windows = [(0.0, end)]


# ---------------------------------------------------------------- Seeds: the woodland friends
def woods_window(s):
    c = s.cues
    W, H = s.W, s.H
    P = parts(s)
    end = P["final"][1]
    gy = H - 5                                           # the ground line (taller windows: same ground, more sky)

    def on_ground(key):
        return gy - s.size(key)[1] / 2

    def woods(a, b, cols=DUSK, key="gaf_seedsky", pine=(60, 90, 120), pkey="gaf_seedpines", fade=0.6):
        backdrop(s, key, cols, a, b, fade=fade)
        s.pic(pines(s, pkey, h=8, color=pine), a, b, W / 2, H - 9, fade_in=fade, fade_out=fade, z=2)
        ground(s, a, b, "gaf_seedsnow", fade=fade)

    bunny = art(s, "bunny", 1)
    bw, bh = s.size(bunny)
    rb = art(s, "robin", 1)

    # verse 1: the bunny in the snow
    a, b = P["verse"]
    woods(a, b, fade=1.0)
    s.glide(bunny, [(a + 0.7, -bw, on_ground(bunny)), (a + 2.7, W / 2 - 4, on_ground(bunny))], z=8)
    s.show(bunny, a + 2.7, b, W / 2 - 4, on_ground(bunny), enter=None, exit="fade",
           hits=c.bars_in(a + 3, b - 1)[::2], amp=2, z=8)
    s.snow(a, b, count=4, speed=6, z=3)

    # the magic: the bunny and the robin dance on the beats in sparkles
    a, b = P["magic"]
    woods(a, b, NIGHT, "gaf_seednight", (40, 64, 96), "gaf_seednpines")
    beats = c.beats_in(a + 0.4, b - 0.4)
    s.show(bunny, a + 0.2, b, W / 2 - 6, on_ground(bunny), enter="left", exit="fade", hits=beats[::2], amp=3, z=8)
    s.show(rb, a + 0.6, b, W / 2 + 7, on_ground(rb), enter="right", exit="fade", hits=beats[1::2], amp=3, z=8)
    s.twinkle(a + 0.3, b, ((214, 194, 48), (246, 249, 255)), count=10, steps=40, z=4)

    # instrumental A: the horse at the fence
    a, b = P["breakA"]
    woods(a, b)
    horse = art(s, "horse", 1)
    fence = s.drawn("gaf_seedfence", W, 5, lambda d, im: (d.line([(0, 1), (W - 1, 1)], fill=BROWN),
                                                          d.line([(0, 3), (W - 1, 3)], fill=BROWN),
                                                          [d.line([(x, 0), (x, 4)], fill=BROWN_D)
                                                           for x in range(1, W, 6)]))
    s.pic(fence, a, b, W / 2, gy - 3, fade_in=0.6, fade_out=0.6, z=6)
    s.show(horse, a + 0.5, b, W / 2, on_ground(horse) - 1, enter="left", exit="right",
           hits=c.bars_in(a + 1.5, b - 1)[::2], amp=1, z=8)
    s.snow(a, b, count=4, speed=6, z=3)

    # instrumental B: the fawn under the stars
    a, b = P["breakB"]
    woods(a, b, NIGHT, "gaf_seednight", (40, 64, 96), "gaf_seednpines")
    moon(s, a, b, W - 5, 5)
    s.twinkle(a + 0.5, b, ((246, 249, 255), (126, 182, 212)), count=8, steps=50, z=2)
    deer = art(s, "deer", 1)
    s.show(deer, a + 0.5, b, W / 2 + 2, on_ground(deer), enter="right", exit="fade",
           hits=c.bars_in(a + 1, b - 1)[::3], amp=2, z=8)

    # the sun rises over the pines, the snow glitters
    a, b = P["sun"]
    woods(a, b, WARM, "gaf_seedwarm")
    sun_t = first(s, "sun", a, b, a + 2.8)
    sun = art(s, "sun", 1)
    s.glide(sun, [(a, W / 2, H - 8), (sun_t, W / 2, 8), (b, W / 2, 7)], z=2)
    s.ring(sun_t, W / 2, 8, MUSTARD, r=16, width=2, dur=0.9, z=5)
    s.twinkle(sun_t, b, ((255, 255, 255), (255, 236, 160)), count=8, steps=30, z=7)

    # the village: Frosty parades through the woods with his broom, the bunny hops after him
    a, b = P["village"]
    woods(a, b, ((60, 60, 110), (230, 170, 190)), "gaf_seeddusk")
    fr = frosty(s, 0.8)
    fw, fh = s.size(fr)
    br = art(s, "broom", 1)
    period = 7.0
    t = a + 0.5
    while t + period <= b + 0.5:
        s.glide(fr, [(t, -fw, on_ground(fr) + 1), (t + period, W + fw, on_ground(fr) + 1)], z=9)
        s.glide(br, [(t, -fw + 7, gy - 6), (t + period, W + fw + 7, gy - 6)], z=10)
        s.glide(bunny, [(t + 1.4, -bw, on_ground(bunny)), (t + period + 1.4, W + bw, on_ground(bunny))], z=8)
        t += period
    stop = first(s, "stop", a, b, 126.9)
    s.show(art(s, "stop", 1), stop - 0.1, b, W - 6, 7, enter="pop", exit="fade", z=12)

    # goodbye: the bunny waves, a heart on 'cry'
    a, b = P["goodbye"]
    woods(a, b)
    s.show(bunny, a + 0.3, b, W / 2 + 3, on_ground(bunny), enter="left", exit="fade",
           hits=c.bars_in(a + 1, b), amp=2, z=8)
    cry = first(s, "cry", a, b, 136.2)
    s.show(art(s, "heart", 1), cry, cry + 4, W / 2 + 3, 5, enter="pop", exit="fade", z=10)
    s.snow(a, b, count=4, speed=6, z=3)

    # finale: everyone hops on the thumps
    a, b = P["final"]
    woods(a, b, fade=1.0)
    thumps = times(s, "thump", a, b)
    hops = c.beats_in(a + 0.5, a + 15)[::2] + thumps
    s.show(bunny, a + 0.2, b, 8, on_ground(bunny), enter="left", exit="fade", exit_s=1.0, hits=hops, amp=2, z=8)
    s.show(rb, a + 1.0, b, W - 7, on_ground(rb), enter="right", exit="fade", exit_s=1.0, hits=hops[::2], amp=3,
           z=8)
    s.show(art(s, "heart", 1), a + 2.0, b, W / 2, 6, enter="pop", exit="fade", exit_s=1.0, hits=thumps, amp=1, z=9)
    s.snow(a, b, count=4, speed=6, z=3)
    s.windows = [(0.0, end)]
    _ = SKY, WHITE, DAY


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        hat_window(s)
    elif s.W == 17 or "Upper-3" in m:
        robin_window(s)
    else:
        woods_window(s)
