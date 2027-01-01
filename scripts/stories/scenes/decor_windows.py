"""Bob Rivers 'Decorations' - the window matrices and Matrix Seeds, each its own story (user: window matrices own story).

    python matrix_scenes.py stories/scenes/decor_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/decor_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/decor_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Window 1 (13 wide) - the electric meter: its disc mark races faster each part (once a bar in the verses, every
  beat in the hooks, twice a beat in the last hook), the usage bar under it climbs green -> amber -> red, sparks on
  'power' and 'stations'; at three in the morning it is still spinning; at the end the mark stops and the bar drops.
Window 3 (17 wide) - the blow-mold snowman on the lawn: glowing, hopping on the hook beats with a ring per
  'decorations', snow in winter, a halo on 'amen', the star above him at the manger; on the summer beach the sun
  comes out and he melts into a puddle with a pair of shades; the last hook he is back, lit up, until the end.
Seeds (28 wide) - the overloaded power strip: a new plug goes in every bar of each hook, sparks on the beats, a
  flame on 'fire', a green glow on 'radiation'; the neighbour's shout - the breaker trips, the room goes dark; the
  manger - a nutcracker marches; the beach - a beach ball bounces; the end - the plug is pulled.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import (AMEN, BULB, C9, CHORUS1, CHORUS2, FALA, FINAL, FIRE, HOLLY, INTRO, LIGHTS, MANGER,  # noqa: E402
                          NEIGHBOUR, OUTRO, ROOF, SURF, TINSEL, WHITE, WINTER, art, meter, sky, snowfall, sun, times)

PREFIX = "decor_windows"
ROOM = ((30, 18, 12), (70, 40, 20))


def room(s, a, b, key="dc_wroom", fi=0.5, fo=0.5, top=ROOM[0], bot=ROOM[1]):
    s.pic(sky(s, key, top, bot), a, b, s.W / 2, s.H / 2, fade_in=fi, fade_out=fo, z=1)


def parts(end):
    """(start, end, speed) - dial passes per beat: verse 0.25, hook 1, last hook 2."""
    return [(INTRO[0] + 0.3, CHORUS1[0], 0.25), (CHORUS1[0], NEIGHBOUR[0], 1.0), (NEIGHBOUR[0], AMEN[0], 0.5),
            (AMEN[0], FALA[0], 0.5), (FALA[0], FINAL[0], 1.0), (FINAL[0], OUTRO[0], 2.0), (OUTRO[0], end, 0.0)]


def meter_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    room(s, 0.3, end, fo=2.0)
    mw, mh = 11, 15
    my = 9
    s.pic(meter(s, mw, mh), 0.3, end, W / 2, my, fade_in=0.8, fade_out=2.0, z=4)
    mark = s.drawn("dc_mark", 2, 1, lambda d, im: d.line([(0, 0), (1, 0)], fill=(255, 40, 40, 255)))
    disc_y = my - mh / 2 + mh // 2 + 1 + 0.5
    x0, x1 = W / 2 - 3.5, W / 2 + 3.5
    for a, b, speed in parts(end):
        if speed <= 0:
            s.pic(mark, a, b, W / 2, disc_y, fade_out=2.0, z=6)
            continue
        beats = c.beats_in(a, b)
        step = max(1, round(1 / speed)) if speed < 1 else 1
        marks = [a] + beats[::step] + [b]
        for t0, t1 in zip(marks, marks[1:]):
            if speed > 1:
                mid = (t0 + t1) / 2
                s.pic(mark, t0, mid, x0, disc_y, to=(x1, disc_y), z=6)
                s.pic(mark, mid, t1, x0, disc_y, to=(x1, disc_y), z=6)
            else:
                s.pic(mark, t0, t1, x0, disc_y, to=(x1, disc_y), z=6)
    # the usage bar climbs part by part
    levels = [(INTRO[0] + 0.3, 2), (LIGHTS[0], 3), (ROOF[0], 4), (CHORUS1[0], 6), (CHORUS2[0], 7),
              (NEIGHBOUR[0], 7), (WINTER[0], 6), (AMEN[0], 7), (MANGER[0], 7), (FALA[0], 8), (FINAL[0], 10),
              (OUTRO[0], 1)]
    for (a, n), (b, _) in zip(levels, levels[1:] + [(end, 0)]):
        def draw(d, im, n=n):
            for k in range(n):
                col = (40, 200, 60) if k < 4 else ((230, 170, 40) if k < 7 else (240, 40, 40))
                d.rectangle([0, 9 - k, 6, 9 - k], fill=col + (255,))
        bar = s.drawn(f"dc_usage{n}", 7, 10, draw)
        s.pic(bar, a, b, W / 2, H - 6, fade_out=2.0 if b == end else 0, z=4)
    for t in times(s, "power") + times(s, "station"):
        s.show(art(s, "spark"), t, t + 0.5, W / 2 + 4, my - 5, enter="pop", exit="fade", exit_s=0.2, z=8)
        s.ring(t, W / 2, my, TINSEL, r=8, width=1, dur=0.4)


def snowman_melt(s, f, key="dc_melt"):
    """The blow-mold snowman (7x9, like ART 'snowman') melting, f 0..1: shorter and wider, a puddle spreading, his
    shades on top; at 1 just the puddle, the shades and the carrot."""
    w, h = 11, 10

    def draw(d, im):
        if f >= 0.99:
            d.ellipse([0, h - 3, w - 1, h - 1], fill=(200, 225, 255, 255))
            d.line([(3, h - 3), (7, h - 3)], fill=(16, 16, 22, 255))
            d.point((5, h - 2), fill=(255, 140, 30, 255))
            return
        body_h = max(2, round(4 * (1 - 0.5 * f)))
        head = max(2, round(4 * (1 - 0.5 * f)))
        spread = round(2 * f)
        d.ellipse([max(0, 0 + round(f * 2) - spread), h - 2, min(w - 1, w - 1), h - 1], fill=(200, 225, 255, 255))
        d.ellipse([2 - spread, h - 1 - body_h - 1, 8 + spread, h - 2], fill=(240, 245, 255, 255))
        top = h - 2 - body_h - head
        d.ellipse([3, top, 7, top + head], fill=(240, 245, 255, 255))
        d.line([(3, top + 1), (7, top + 1)], fill=(16, 16, 22, 255))       # shades
        d.point((5, top + 2), fill=(255, 140, 30, 255))
    return s.drawn(f"{key}{round(f * 100)}", w, h, draw)


def snowman_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    night = ((2, 2, 14), (16, 14, 50))
    sm = art(s, "snowman", 1)
    sw, sh = s.size(sm)
    y = H - 2 - sh / 2
    lawn = s.drawn(f"dc_wlawn{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(30, 110, 50, 255)))
    snowy = s.drawn(f"dc_wsnowlawn{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(220, 230, 245, 255)))
    # intro -> neighbour: night lawn, he glows; hops on the hook beats
    a, b = INTRO[0] + 0.3, WINTER[0]
    room(s, a, b, key="dc_wnight", top=night[0], bot=night[1], fo=0.3)
    s.pic(lawn, a, b, W / 2, H - 1, fade_in=0.5, z=2)
    hooks = c.beats_in(CHORUS1[0], NEIGHBOUR[0])
    s.show(art(s, "snowman", 1), a, b, W / 2, y, enter="fade", enter_s=0.8, exit=None, hits=hooks, amp=2, z=6)
    for t in times(s, "decorat", a, b):
        s.ring(t, W / 2, y, C9[round(t) % len(C9)], r=12, width=1, dur=0.6)
    s.twinkle(LIGHTS[0], CHORUS1[0], C9, count=5, z=3)
    # winter: snow; amen: halo; manger: the star
    a, b = WINTER[0], FALA[0]
    room(s, a, b, key="dc_wwinter", top=(6, 8, 30), bot=(40, 60, 110), fi=0.3, fo=0.5)
    s.pic(snowy, a, b, W / 2, H - 1, z=2)
    s.pic(art(s, "snowman", 1), a, b, W / 2, y, z=6)
    snowfall(s, a, AMEN[0], 0, W, n=6, seed=31, key="flake_s", z=10)
    s.show(art(s, "halo"), AMEN[0], AMEN[1], W / 2, y - sh / 2 - 2, enter="top", enter_s=0.4, exit="fade",
           exit_s=0.3, z=8)
    s.show(art(s, "star"), MANGER[0], b, W / 2, 5, enter="top", enter_s=0.6, exit="fade", exit_s=0.4,
           hits=c.bars_in(MANGER[0] + 1, b - 1), amp=1, z=8)
    # the beach: the sun comes out, he melts
    a, b = FALA
    s.pic(sky(s, "dc_wday", (90, 170, 230), (200, 230, 250)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    sand = s.drawn(f"dc_wsand{W}", W, 5, lambda d, im: d.rectangle([0, 0, W - 1, 4], fill=(230, 200, 140, 255)))
    s.pic(sand, a, b, W / 2, H - 2.5, fade_in=0.5, fade_out=0.5, z=2)
    s.show(sun(s, 3), a, b, W - 5, 5, enter="top", enter_s=0.8, exit="fade", exit_s=0.5, z=3)
    bars = c.bars_in(a + 1, b - 0.5)
    steps = [a] + bars + [b]
    for k, (t0, t1) in enumerate(zip(steps, steps[1:])):
        f = min(1.0, k / max(1, len(steps) - 3))
        s.pic(snowman_melt(s, f), t0, t1, W / 2, H - 5 - 5, z=6)
    # the last hook: he is back, lit up, colour rings on the beats
    a, b = FINAL[0], end
    room(s, a, b, key="dc_wnight2", top=night[0], bot=night[1], fi=0.4, fo=2.0)
    s.pic(lawn, a, b, W / 2, H - 1, fade_out=2.0, z=2)
    s.show(art(s, "snowman", 1), a, b, W / 2, y, enter="bottom", enter_s=0.5, exit="fade", exit_s=2.0,
           hits=c.beats_in(a + 0.6, OUTRO[0]), amp=2, z=6)
    for k, t in enumerate(c.bars_in(a, OUTRO[0])):
        s.ring(t, W / 2, y, C9[k % len(C9)], r=12, width=1, dur=0.6)
    s.twinkle(a, b, C9, count=6, z=3)


def strip(s, n, key="dc_strip"):
    """The power strip on the floor with n plugs in it (cords rising), max 6."""
    w, h = 24, 14

    def draw(d, im):
        d.rectangle([0, h - 4, w - 1, h - 1], fill=(235, 235, 235, 255))
        d.rectangle([1, h - 3, 2, h - 2], fill=(240, 40, 40, 255))                 # the switch, lit
        cords = [(40, 168, 64), (230, 230, 230), (40, 168, 64), (30, 30, 34), (224, 40, 48), (64, 64, 216)]
        for k in range(6):
            x = 5 + k * 3
            d.point((x, h - 3), fill=(40, 40, 40, 255))
            if k < n:
                d.rectangle([x - 1, h - 6, x + 1, h - 4], fill=(30, 30, 34, 255))
                for y in range(0, h - 6):
                    d.point((x + (1 if (y // 3) % 2 else 0) - (k % 2), y), fill=cords[k] + (255,))
    return s.drawn(f"{key}{n}", w, h, draw)


def flame(s, k):
    return s.drawn(f"dc_flame{k}", 5, 7, lambda d, im: (d.polygon([(2, 0 + k), (4, 4), (3, 6), (1, 6), (0, 4)],
                                                                  fill=(255, 140, 30, 255)),
                                                        d.polygon([(2, 3), (3, 5), (1, 5)], fill=(255, 230, 90, 255))))


def ball(s):
    def draw(d, im):
        d.ellipse([0, 0, 6, 6], fill=(255, 255, 255, 255))
        d.pieslice([0, 0, 6, 6], 0, 60, fill=(224, 40, 48, 255))
        d.pieslice([0, 0, 6, 6], 120, 180, fill=(64, 64, 216, 255))
        d.pieslice([0, 0, 6, 6], 240, 300, fill=(224, 208, 88, 255))
    return s.drawn("dc_ball", 7, 7, draw)


def seeds(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    sx, sy = W / 2, H - 7
    # the strip fills plug by plug through the hooks
    a, b = INTRO[0] + 0.3, NEIGHBOUR[0]
    hey = (times(s, "hey", *NEIGHBOUR) or [NEIGHBOUR[0] + 3])[0]
    room(s, a, hey, fo=0.0)
    plugs = [(a, 1)]
    for k, t in enumerate(c.bars_in(CHORUS1[0], NEIGHBOUR[0])[::2]):
        plugs.append((t, min(6, 2 + k)))
    marks = plugs + [(hey, 0)]
    for (t0, n), (t1, _) in zip(marks, marks[1:]):
        s.pic(strip(s, n), t0, t1, sx, sy, fade_in=0.8 if t0 == a else 0, z=5)
        if n > 1:
            s.show(art(s, "spark"), t0, t0 + 0.4, sx - 7 + (n - 1) * 3, sy + 1, enter="pop", exit="fade",
                   exit_s=0.15, z=8)
    for t in c.beats_in(CHORUS2[0], NEIGHBOUR[0])[1::2]:
        s.show(art(s, "spark"), t, t + 0.3, sx + ((t * 7) % 10) - 5, sy, enter="pop", exit="fade", exit_s=0.1, z=8)
    fire = times(s, "fire", *CHORUS2)
    if fire:
        f0 = fire[0]
        t, k = f0, 0
        while t < f0 + 3.0:
            s.pic(flame(s, k % 2), t, t + 0.2, sx + 6, sy - 3, z=9)
            t += 0.2
            k += 1
    rad = times(s, "radiat", *CHORUS2)
    if rad:
        s.wash(rad[0], rad[0] + 2.0, (60, 160, 40), z=0, fade_in=0.3, fade_out=0.8)
        s.ring(rad[0], sx, sy, (120, 255, 80), r=20, width=2, dur=0.8)
    # the shout: the breaker trips, dark (one dim spark)
    s.ring(hey, sx, sy, WHITE, r=16, width=1, dur=0.3)
    a, b = hey, WINTER[0]
    s.pic(strip(s, 6, key="dc_stripdark"), a, b, sx, sy, z=5)
    # winter -> amen: the strip glows on, calmer; the moon outside
    a, b = WINTER[0], MANGER[0]
    room(s, a, b, key="dc_wroom2", fi=0.4, fo=0.4)
    s.pic(strip(s, 6), a, b, sx, sy, fade_in=0.4, fade_out=0.4, z=5)
    s.twinkle(a, b, C9, count=6, z=3)
    for t in times(s, "amen", a, b):
        s.wash(t, t + 1.5, (90, 80, 40), z=2, fade_in=0.2, fade_out=0.8)
    # the manger: a nutcracker marches back and forth
    a, b = MANGER
    room(s, a, b, key="dc_wbeth", top=(2, 2, 20), bot=(24, 16, 50), fi=0.4, fo=0.4)
    nut, nutf = art(s, "nutcracker"), art(s, "nutcracker", flip=True)
    beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for k, (t0, t1) in enumerate(zip(beats, beats[1:])):
        f0 = (k % 8) / 8
        x = 5 + (W - 10) * (f0 if (k // 8) % 2 == 0 else 1 - f0)
        s.pic((nut, nutf)[k % 2], t0, t1, x, H - 8, z=6)
    s.show(art(s, "star"), a + 0.5, b, W / 2, 5, enter="top", enter_s=0.5, exit="fade", exit_s=0.4, z=4)
    # the beach: a beach ball bounces on the 'fa's
    a, b = FALA
    s.pic(sky(s, "dc_sday", (90, 170, 230), (200, 230, 250)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    sand = s.drawn(f"dc_ssand{W}", W, 6, lambda d, im: d.rectangle([0, 0, W - 1, 5], fill=(230, 200, 140, 255)))
    s.pic(sand, a, b, W / 2, H - 3, fade_in=0.5, fade_out=0.5, z=2)
    s.show(sun(s, 3), a, b, W - 5, 5, enter="top", enter_s=0.6, exit="fade", exit_s=0.5, z=3)
    fa = times(s, "fa", a, b) or c.beats_in(a, b)[::2]
    marks = fa + [b]
    bl = ball(s)
    for k, (t0, t1) in enumerate(zip(marks, marks[1:])):
        xa, xb = (6, W - 6) if k % 2 == 0 else (W - 6, 6)
        mid = (t0 + t1) / 2
        s.pic(bl, t0, mid, xa, H - 9, to=((xa + xb) / 2, 6), z=6)
        s.pic(bl, mid, t1, (xa + xb) / 2, 6, to=(xb, H - 9), z=6)
    # the last hook: all plugs, sparks per 'decorations'; the end: the plug is pulled
    a, b = FINAL[0], end
    room(s, a, b, key="dc_wroom3", fi=0.4, fo=1.5)
    pull = OUTRO[0] + 3.0
    s.pic(strip(s, 6), a, pull, sx, sy, fade_in=0.4, z=5)
    s.pic(strip(s, 5), pull, b, sx, sy, fade_out=1.5, z=5)
    plug = s.drawn("dc_pulled", 3, 6, lambda d, im: (d.rectangle([0, 3, 2, 5], fill=(30, 30, 34, 255)),
                                                      d.line([(1, 0), (1, 2)], fill=(64, 64, 216, 255))))
    s.glide(plug, [(pull, sx - 7 + 5 * 3, sy - 2), (pull + 0.4, sx - 7 + 5 * 3, sy - 14), (b, sx - 7 + 5 * 3, sy - 14)],
            z=7)
    for t in times(s, "decorat", a, b) + times(s, "power", a, b):
        for dx in (-6, 0, 6):
            s.show(art(s, "spark"), t, t + 0.4, sx + dx, sy - 2, enter="pop", exit="fade", exit_s=0.15, z=8)
    s.twinkle(a, pull, C9, count=8, z=3)


def build(s):
    if s.W <= 13:
        meter_window(s)
    elif s.W <= 17:
        snowman_window(s)
    else:
        seeds(s)
    s.windows = [(0.0, s.cues.duration)]
