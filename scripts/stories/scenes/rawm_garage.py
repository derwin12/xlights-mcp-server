"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - the garage doors (no music video: the upload is a visualizer).

    python matrix_scenes.py stories/scenes/rawm_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ
    python matrix_scenes.py stories/scenes/rawm_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ

RIGHT DOOR = THE COMPLETE STORY (house rule 1): the city at night while the film sample talks; the video's sound ring
wakes up; hearts pop on 'stuck', balloons at the party; the convertible pulls up, the bag of cash drops in, everyone
sleeps; the rise drives out of town towards the dawn (RUN / AWAY on every chop); drop 1 = the video's own picture -
palms under the aqua-to-coral sky, the white sound ring pulsing, the car bouncing along with beach balls; a kite up in
the clouds over the city; a night drive under the street lights (a heart on 'lips'); a plane takes off; drop 2 at the
pier - the ferris wheel, a speedboat and a gator; the last run: fireworks over the ocean; they drive off into the sunset.
GETAWAY (user 2026-12-22: the song is used with GTA 6 - generic crime-game touches, no logos / names / characters):
neon art-deco hotels, the bag is cash, a police cruiser on their tail (light bar flashing) from the rise on, and a
wanted level at the right edge climbing 1 -> 5 stars and blinking out in the last run - they got away.
LEFT DOOR = the view out of the side window, no words: the same places scrolling past - city lights, palms, the sea,
the pier's wheel lights, fireworks - with the ring's spectrum bars bouncing along the bottom in the drops.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rawm_common as C  # noqa: E402
from rawm_common import (AQUA, BERRY, DUSK, FLAM, LEMON, MANGO, P, PALM, PEACH, SEA, VIO, WHITE,  # noqa: E402
                         ball, balloon, cash, cop, deco, boat, gator, wanted, bounce, car, cloud, ferris, firework, heart, kite, lamp, moon, palm, plane,
                         runaways, sea, skyline, sky, sound_ring, steps, suitcase, times, zz)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Garage Right"
LEFT = "Left" in MODEL
PREFIX = "rawm_garage_l" if LEFT else "rawm_garage_r"
NIGHT = ((14, 10, 50), (60, 30, 90))
DAWN = ((60, 60, 140), (230, 120, 110))
DAY = ((70, 190, 225), (240, 150, 140))           # the video's sky: aqua over coral
DUSKY = ((90, 50, 150), (240, 110, 70))
SUNSET = ((40, 20, 90), (230, 90, 60))


def build(s):
    (left if LEFT else right)(s)
    s.windows = [(0.0, s.cues.duration)]


def backdrop(s, a, b, cols, dim=0.55, z=1, fade=0.0, sun=None):
    s.pic(sky(s, *cols, dim, sun=sun), a, b, s.W / 2, s.H / 2, z=z, fade_in=fade, fade_out=fade)


def scroll(s, key, a, b, y, speed, x0=None, z=10):
    """A thing passing the car right -> left at `speed` px/s, from x0 (default: just off the right edge)."""
    w = s.size(key)[0]
    x0 = s.W + w / 2 + 1 if x0 is None else x0
    x1 = x0 - speed * (b - a)
    s.pic(key, a, b, x0, y, to=(x1, y), z=z)


def passing(s, a, b, keys, y_of, speed, gap, z=10, start=0.0):
    """A stream of things scrolling past from a to b, one every `gap` px."""
    W = s.W
    k = 0
    t = a - start
    while t < b:
        key = keys[k % len(keys)]
        w = s.size(key)[0]
        travel = (W + w + 2) / speed
        p, q = max(a, t), min(b, t + travel)
        if q - p > 0.05:
            x0 = W + w / 2 + 1 - speed * (p - t)
            s.pic(key, p, q, x0, y_of(key), to=(x0 - speed * (q - p), y_of(key)), z=z)
        t += gap / speed
        k += 1


def right(s):
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2
    road = H - 3

    def say(text, t0, t1, y=7, c1=WHITE, c2=FLAM, x=mid, hop=True, z=34):
        key = C.title(s, text, c1, c2, 2 if len(text) <= 5 else 1)
        if s.size(key)[0] > W - 2:
            key = C.title(s, text, c1, c2, 1)
        s.show(key, t0, t1, x, y, enter="pop", enter_s=0.15, exit="fade", exit_s=0.15, z=z,
               hits=c.beats_in(t0 + 0.3, t1 - 0.3) if hop else (), amp=2)

    def road_strip(a, b, col=(70, 60, 100), dash=LEMON, z=4):
        def draw(d, im):
            d.rectangle([0, 0, W - 1, 3], fill=col + (255,))
        s.pic(s.drawn(f"rawm_road{W}_{col[0]}", W, 4, draw), a, b, mid, H - 2, z=z)

    def driving(a, b, body=FLAM, x=mid, w=30, lights=False, hop=True, z=22):
        """The convertible holding at x, wheels turning, hopping on every beat."""
        st = steps(c, a, b, 2)
        for k, (p, q) in enumerate(st):
            key = car(s, w, body, k, lights=lights)
            h = s.size(key)[1]
            y = road - h / 2 - (1 if hop and k % 2 == 0 and q - p < 0.4 else 0)
            s.pic(key, p, q, x, y, z=z)

    def chase(a, b, x, w=22, z=21):
        """A police cruiser on their tail at x, its light bar flashing red / blue every half beat (user 2026-12-22:
        the song is used with GTA 6 - generic crime-game touches only, no logos / names / characters)."""
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            key = cop(s, w, k)
            s.pic(key, p, q, x, road - s.size(key)[1] / 2 - (1 if k % 4 == 1 else 0), z=z)

    # the wanted level at the right edge: up a star as the chase heats up, cleared once they get away
    levels = [(P["rise1"][0], 1), ((P["rise1"][0] + P["rise1"][1]) / 2, 2), (P["drop1"][0], 3), (P["pre"][0], 4),
              (P["drop2"][0], 5), (P["lastrun"][0], 5)]
    for k, ((t0, n), (t1, _)) in enumerate(zip(levels, levels[1:])):
        s.show(wanted(s, n, 5, 5, vertical=True), t0, t1, W - 3.5, 18, enter="pop" if k == 0 else None, exit=None, z=40)
        s.ring(t0, W - 3.5, 18 + 14 - 6 * (n - 1) - 12, WHITE, r=8, width=2, dur=0.4, z=39)
    a = P["lastrun"][0]
    for k, (p, q) in enumerate(steps(c, a, a + 4 * C.BEAT * 4, 2)):       # the stars blink out: escaped
        if k % 2 == 0:
            s.pic(wanted(s, max(0, 5 - k // 4), 5, 5, vertical=True), p, q, W - 3.5, 18, z=40)

    # ------------------------------------------------------------ intro: the city at night (the film sample talks)
    a, b = P["intro"]
    backdrop(s, 0.2, b, NIGHT, 0.6, fade=1.5)
    for k, (p, q) in enumerate(zip([0.2] + c.bars_in(2, b - 1)[1::2], c.bars_in(2, b - 1)[1::2] + [b])):
        s.pic(deco(s, W, round(H * 0.55), k), p, q, mid, H - H * 0.275, z=6, fade_in=1.5 if k == 0 else 0)
    s.pic(moon(s, 9), 1.0, b, W - 9, 8, fade_in=2.0, z=5)
    s.twinkle(1.0, b, (WHITE, LEMON), count=6, z=2)

    # ------------------------------------------------------------ build: the sound ring wakes up over the city
    a, b = P["build"]
    backdrop(s, a, b, NIGHT, 0.7)
    s.pic(skyline(s, W, round(H * 0.5), 2), a, b, mid, H - H * 0.25, z=6)
    s.pic(moon(s, 9), a, b, W - 9, 8, z=5)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        u = (p - a) / (b - a)
        sz = round(14 + 12 * u)
        s.pic(sound_ring(s, sz, k, WHITE, (FLAM, AQUA, LEMON, VIO)[k // 4 % 4]), p, q, mid, H * 0.38, z=8,
              fade_in=1.0 if k == 0 else 0)

    # ------------------------------------------------------------ verse 1: stuck on you; the party; the car; packed
    a, b = P["verse1"]
    run1 = (times(s, "run", a, b) or [58.25])[0]
    backdrop(s, a, b, NIGHT, 0.75)
    city = skyline(s, W, round(H * 0.45), 1)
    s.pic(city, a, run1 - 0.2, mid, H - H * 0.225, z=6)
    for k, t in enumerate(times(s, "stuck", a, run1)):
        hk = heart(s, 9 + 2 * k, (FLAM, VIO, MANGO)[k % 3])
        x = W * (0.25, 0.5, 0.75)[k % 3]
        bounce(s, hk, t, run1 - 0.2, x, 12 + 4 * (k % 2), amp=2, z=20)
    for k, t in enumerate(times(s, "party", a, b)):
        s.burst(t, t + 0.9, (LEMON, FLAM, AQUA), n=10, at=(W * (0.3, 0.7)[k % 2], H * 0.4), z=14)
        for j, col in enumerate((AQUA, LEMON, FLAM, PALM)):
            x = W * (0.15 + 0.23 * j)
            s.pic(balloon(s, 5, col), t, run1 + 1.5, x, H + 6, to=(x + (2, -2)[j % 2], -10), z=18)
    say("PARTY", (times(s, "party", a, b) or [56.6])[0], run1 - 0.2, 7, WHITE, MANGO)
    # the getaway car pulls up; "run away"; the suitcase drops in; ooh = the moon winks
    s.pic(city, run1 - 0.2, b, mid, H - H * 0.225, z=6)
    road_strip(run1 - 0.2, b)
    cw = 30
    ck = car(s, cw, FLAM, 0)
    s.pic(ck, run1 - 0.2, run1 + 1.2, -cw, road - s.size(ck)[1] / 2, to=(mid, road - s.size(ck)[1] / 2), z=22)
    driving(run1 + 1.2, b, hop=True)
    rw = runaways(s, a, b) or [60.17]
    say("RUN", run1, rw[-1] + 0.1 if rw[-1] > run1 + 0.5 else run1 + 1.6, 8, WHITE, AQUA)
    say("AWAY", rw[-1] + 0.15, rw[-1] + 2.4, 8, LEMON, FLAM)
    ooh = (times(s, "ooh", a, b) or [62.83])[0]
    s.pic(moon(s, 13), ooh, ooh + 2.8, W - 10, 9, fade_in=0.3, fade_out=0.4, z=12)
    bag = (times(s, "bag", a, b) or [70.0])[0]
    sc = cash(s, 10)                                               # the bag is full of cash
    s.pic(sc, bag - 0.1, bag + 0.6, mid - 6, -6, to=(mid - 6, road - 13), z=21)
    s.pic(sc, bag + 0.6, b, mid - 6, road - 13, z=21)
    say("TONIGHT", (times(s, "tonight", a, b) or [70.8])[0], (times(s, "sleep", a, b) or [71.9])[0], 7, WHITE, VIO, hop=False)
    for k, t in enumerate(times(s, "sleep", a, b)):
        for j in range(3):
            s.pic(zz(s, 3 + j), t + 0.15 * j, b, 10 + 5 * j, 18 - 4 * j, to=(14 + 5 * j, 6 - 4 * j), fade_out=0.3, z=24)

    # ------------------------------------------------------------ rise 1: out of town towards the dawn
    a, b = P["rise1"]
    bars = [a] + c.bars_in(a + 0.5, b - 0.5)[::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        u = k / max(1, len(bars) - 2)
        top = tuple(round(NIGHT[0][i] + (DAWN[0][i] - NIGHT[0][i]) * u) for i in range(3))
        bot = tuple(round(NIGHT[1][i] + (DAWN[1][i] - NIGHT[1][i]) * u) for i in range(3))
        backdrop(s, p, q, (top, bot), 0.75, sun=(round(W * 0.75), round(H * 0.85 - u * 10), 6, MANGO))
    road_strip(a, b)
    keys = [skyline(s, 24, 18, k, (60, 52, 110)) for k in range(2)] + [palm(s, 22, 1, 0), palm(s, 26, -1, 1, True)]
    passing(s, a, b, keys, lambda k: road - 2 - s.size(k)[1] / 2, 18, 30, z=8)
    driving(a, b, FLAM, W * 0.47)
    chase((a + b) / 2, b, 4)
    hook = [(t, w.lower().strip("',.!?")) for w, t, _ in c.words if a <= t < b and w.lower().strip("',.!?") in ("run", "away")]
    for k, (t, w) in enumerate(hook):
        nxt = min([u for u, _ in hook if u > t + 0.05] + [t + 0.9, b])
        if nxt - t < 0.15:
            continue
        say(w.upper(), t, nxt, 7, WHITE if w == "run" else LEMON, (AQUA, FLAM, VIO, MANGO)[k % 4], x=W * 0.5, hop=False)

    # ------------------------------------------------------------ the drops: the video's own picture, bouncing
    def coast(a, b, body, rings):
        backdrop(s, a, b, DAY, 0.8)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            s.pic(sound_ring(s, 24, k, WHITE, rings[k // 4 % len(rings)]), p, q, mid, 13, z=6)
            s.pic(sea(s, W, 7, k, SEA, AQUA), p, q, mid, H - 3.5 - 4, z=5)
        road_strip(a, b, (200, 150, 120), z=4)
        palms = [palm(s, 24 + 4 * j, (-1, 0, 1)[j % 3], j % 2, j % 2 == 1) for j in range(3)]
        passing(s, a, b, palms, lambda k: road - 1 - s.size(k)[1] / 2, 24, 22, z=9)
        driving(a, b, body, mid + 4)
        chase(a, b, 9)
        for k, t in enumerate(c.bars_in(a, b - 1.0)[::2]):          # beach balls bouncing across the sand
            bk = ball(s, 6, k)
            x0, x1 = (W + 4, -4) if k % 2 == 0 else (-4, W + 4)
            s.glide(bk, [(t, x0, road - 4), (t + 0.25, (3 * x0 + x1) / 4, road - 14), (t + 0.5, (x0 + x1) / 2, road - 4),
                         (t + 0.75, (x0 + 3 * x1) / 4, road - 12), (t + 1.0, x1, road - 4)], z=24)

    a, b = P["drop1"]
    coast(a, b, FLAM, (FLAM, AQUA, LEMON, VIO))
    s.ring(a, mid, 13, WHITE, r=50, width=5, dur=0.8, z=30)
    for w_, pre, c2 in (("LIGHTS", "lights", VIO), ("FEELING", "feeling", FLAM), ("HERO", "hero", MANGO)):
        for t in times(s, pre, a, b):
            say(w_, t - 0.2, t + 1.6, 7, WHITE, c2)
    for k, t in enumerate(runaways(s, a, b)):
        say("RUN", t, t + 0.55, 7, WHITE, AQUA, hop=False)
        say("AWAY", t + 0.55, t + 1.7, 7, LEMON, FLAM, hop=False)
    for t in times(s, "away", a, b):
        if not any(abs(t - u) < 1.0 for u in runaways(s, a, b)):
            say("AWAY", t, t + 0.8, 7, LEMON, (VIO, FLAM)[round(t) % 2], hop=False)

    # ------------------------------------------------------------ break: the car parks, the ring breathes
    a, b = P["break"]
    backdrop(s, a, b, DUSKY, 0.6)
    s.pic(sound_ring(s, 26, 0, WHITE, PEACH), a, b, mid, 14, scale=(100, 70), z=6)
    s.pic(car(s, 30, FLAM, 0), a, b, mid - 6, road - 7.5, z=22)

    # ------------------------------------------------------------ verse 2: up in the clouds, high as a kite
    a, b = P["verse2"]
    backdrop(s, a, b, DAY, 0.7)
    cl = [cloud(s, 14), cloud(s, 10)]
    passing(s, a, b, cl, lambda k: 6 if s.size(k)[0] > 12 else 16, 6, 40, z=5)
    city = skyline(s, W, 14, 3, (90, 80, 140))
    s.pic(city, a, b, mid, H - 7, z=6)
    kt = (times(s, "kite", a, b) or [132.4])[0]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        u = (p - a) / (b - a)
        y = H - 16 - min(1.0, max(0.0, (p - a) / max(0.1, kt - a))) * (H - 30)
        s.pic(kite(s, 11, k), p, q, W * (0.22 + 0.05 * ((k % 4) - 1.5) / 1.5), max(y, 24), z=14)
        _ = u
    say("UP", (times(s, "up", a, b) or [131.18])[0], kt, 7, WHITE, AQUA)
    say("HIGH", kt - 0.05, kt + 1.4, 7, LEMON, VIO)
    for k, t in enumerate(times(s, "stay", a, b)):
        say("STAY", t, t + 1.2, 7, WHITE, FLAM)
        s.pic(heart(s, 9, FLAM), t, b, W * (0.2, 0.32)[k % 2], 20, fade_out=0.3, z=18)

    # ------------------------------------------------------------ pre: a night drive under the street lights
    a, b = P["pre"]
    backdrop(s, a, b, NIGHT, 0.75)
    road_strip(a, b, (60, 52, 90))
    passing(s, a, b, [lamp(s, 22)], lambda k: road - 11 - 1, 26, 26, z=8)
    s.pic(moon(s, 9), a, b, 9, 8, z=5)
    driving(a, b, FLAM, W * 0.45, lights=True)
    chase((a + b) / 2, b, 3)
    for t in times(s, "drivin", a, b):
        say("DRIVE", t, t + 1.4, 7, WHITE, MANGO)
    for t in times(s, "lips", a, b):
        s.show(heart(s, 13, FLAM), t, t + 2.0, W * 0.45, 14, enter="pop", exit="fade", z=26,
               hits=c.beats_in(t + 0.3, t + 1.7), amp=2)
    there = (times(s, "there", a, b) or [156.8])[0]
    for j, x0 in enumerate((-8, W + 8)):
        s.pic(heart(s, 9, (VIO, FLAM)[j]), there - 1.2, there, x0, 12, to=(mid + (-4, 4)[j], 12), z=26)
    s.show(heart(s, 15, FLAM), there, b, mid, 12, enter="pop", exit="fade", z=27, hits=c.beats_in(there + 0.3, b - 0.3))

    # ------------------------------------------------------------ rise 2: the plane takes off into the morning
    a, b = P["rise2"]
    backdrop(s, a, b, DAWN, 0.8, sun=(W - 12, H - 10, 7, MANGO))
    road_strip(a, b, (90, 80, 120))
    pk = plane(s, 26)
    s.pic(pk, a, b, -14, H - 9, to=(W + 14, 4), z=22)
    ck0 = cop(s, 22, 0)
    s.pic(ck0, a + 1.0, b, -12, road - s.size(ck0)[1] / 2, to=(W * 0.3, road - s.size(ck0)[1] / 2), z=21)   # too late
    for k, (p, q) in enumerate(steps(c, a, b, 2)):
        s.pic(C.title(s, ("GO", "GO", "GO!")[min(2, k // 8)], WHITE, (AQUA, FLAM, LEMON)[k % 3], 1), p, q, mid, 9, z=30) if k % 2 == 0 else None

    # ------------------------------------------------------------ drop 2: the pier, the ferris wheel and the sea
    a, b = P["drop2"]
    backdrop(s, a, b, DAY, 0.8)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        s.pic(sea(s, W, 12, k, SEA, AQUA), p, q, mid, H - 6, z=5)
        s.pic(ferris(s, 30, k, lit=k % 6), p, q, W * 0.28, H - 12 - 17.7 + 6, z=8)
        s.pic(sound_ring(s, 16, k, WHITE, (FLAM, LEMON)[k // 8 % 2]), p, q, W * 0.78, 9, z=6)
    def pier(d, im):
        d.rectangle([0, 0, W - 1, 1], fill=PEACH + (255,))
        for x in range(2, W, 6):
            d.line([(x, 2), (x, 5)], fill=(150, 110, 80, 255))
    s.pic(s.drawn(f"rawm_pier{W}", W, 6, pier), a, b, mid, H - 8, z=10)
    for k, (p, q) in enumerate(steps(c, a, b, 2)):
        bk = boat(s, 16, k)                                   # a speedboat races the waves, a gator peeks out
        s.pic(bk, p, q, (-10 + (p - a) * 9) % (W + 20) - 10, H - 4, z=11)
        if k % 16 in (4, 5, 6, 7):
            s.pic(gator(s, 10, k % 2 == 0), p, q, W * 0.55, H - 2.5, z=12)
        key = car(s, 22, AQUA if (k // 8) % 2 else FLAM, k)
        s.pic(key, p, q, W * 0.7, H - 11 - s.size(key)[1] / 2 - (1 if k % 2 == 0 else 0), z=22)
    for t in runaways(s, a, b):
        say("RUN", t, t + 0.45, 7, WHITE, AQUA, hop=False)
        say("AWAY", t + 0.45, t + 1.2, 7, LEMON, FLAM, hop=False)
    for t in times(s, "every", a, b):
        say("EVERY", t, t + 0.9, 7, WHITE, VIO, hop=False)
        say("MINUTE", t + 0.9, t + 2.6, 7, LEMON, MANGO, hop=False)

    # ------------------------------------------------------------ the last run: fireworks over the ocean
    a, b = P["lastrun"]
    backdrop(s, a, b, SUNSET, 0.75, sun=(round(mid), H - 9, 8, MANGO))
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        s.pic(sea(s, W, 9, k, (30, 40, 110), FLAM), p, q, mid, H - 4.5, z=6)
    for k, t in enumerate(c.beats_in(a, b - 0.6)[::2]):
        col = (FLAM, LEMON, AQUA, PALM, VIO, MANGO)[k % 6]
        x, y = W * (0.15 + 0.7 * ((k * 37) % 10) / 10), 18 + (k * 13) % 8
        for f in range(4):
            s.pic(firework(s, 21, col, f), t + f * 0.12, t + f * 0.12 + (0.12 if f < 3 else 0.5), x, y + (f == 3), z=12,
                  fade_out=0.3 if f == 3 else 0)
    for t in runaways(s, a, b):
        say("RUN", t, t + 0.4, 7, WHITE, FLAM, hop=False)
        say("AWAY", t + 0.4, t + 1.05, 7, LEMON, VIO, hop=False)
    driving(a, b, FLAM, W * 0.25)

    # ------------------------------------------------------------ outro: off into the sunset
    a, b = P["outro"]
    backdrop(s, a, b, SUNSET, 0.7, fade=0.0, sun=(round(mid), H - 9, 8, MANGO))
    ck = car(s, 30, FLAM, 0)
    s.pic(ck, a, b, W * 0.25, road - 7.5, to=(W + 20, road - 7.5), z=22)
    s.pic(heart(s, 11, FLAM), a + 0.5, b, mid, 10, fade_in=0.5, fade_out=1.0, z=26)


def left(s):
    """Out of the side window: the same places as the right door, scrolling past; no words."""
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2

    def bars(a, b, cols):
        """The ring's spectrum as bars bouncing along the bottom."""
        n = 8
        bw = W // n
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            def draw(d, im, k=k):
                for j in range(n):
                    h = 1 + ((j * 7 + k * 5) % 6)
                    d.rectangle([j * bw + 1, 10 - min(10, h), j * bw + bw - 2, 10], fill=cols[(j + k // 2) % len(cols)] + (255,))
            s.pic(s.drawn(f"rawm_eq{W}_{k % 16}_{cols[0][0]}", W, 11, draw), p, q, mid, H - 5.5, z=16)

    for nm, (a, b) in C.PARTS:
        a = max(a, 0.2)
        if nm in ("intro", "build", "verse1"):
            backdrop(s, a, b, NIGHT, 0.6 if nm == "intro" else 0.7, fade=1.5 if nm == "intro" else 0)
            passing(s, a, b, [skyline(s, 30, 16, k) for k in range(3)], lambda k: H - 8, 6, 30, z=6)
            if nm != "intro":
                s.twinkle(a, b, (LEMON, WHITE), count=5, z=3)
        elif nm == "rise1":
            backdrop(s, a, b, DAWN, 0.7)
            passing(s, a, b, [palm(s, 20, 1, 0), skyline(s, 20, 12, 1), palm(s, 24, -1, 1, True)], lambda k: H - s.size(k)[1] / 2, 22, 26, z=6)
        elif nm in ("drop1", "break"):
            backdrop(s, a, b, DAY, 0.8 if nm == "drop1" else 0.6)
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(sea(s, W, 8, k, SEA, AQUA), p, q, mid, H - 4, z=4)
            passing(s, a, b, [palm(s, 22 + 3 * j, (-1, 1)[j % 2], j % 2) for j in range(3)], lambda k: H - 6 - s.size(k)[1] / 2 + 4,
                    30 if nm == "drop1" else 8, 18, z=8)
            if nm == "drop1":
                bars(a, b, (FLAM, LEMON, AQUA, VIO))
        elif nm == "verse2":
            backdrop(s, a, b, DAY, 0.65)
            passing(s, a, b, [cloud(s, 12), cloud(s, 8)], lambda k: 6 if s.size(k)[0] > 10 else 14, 5, 22, z=5)
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(balloon(s, 5, (FLAM, LEMON, AQUA, PALM)[k // 4 % 4]), p, q, W * 0.3 + (k % 2), H * 0.45, z=10)
        elif nm == "pre":
            backdrop(s, a, b, NIGHT, 0.7)
            passing(s, a, b, [lamp(s, 18)], lambda k: H - 9, 26, 20, z=8)
            passing(s, a, b, [skyline(s, 30, 12, k, (50, 44, 90)) for k in range(2)], lambda k: H - 6, 8, 30, z=5)
        elif nm == "rise2":
            backdrop(s, a, b, DAWN, 0.8)
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(cloud(s, 12), p, q, W - (k * 6) % (W + 12), 8 + (k % 3) * 5, z=6)
        elif nm == "drop2":
            backdrop(s, a, b, DAY, 0.8)
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(ferris(s, 22, k, lit=k % 6), p, q, W * 0.72, H - 13, z=8)
                s.pic(sea(s, W, 6, k, SEA, AQUA), p, q, mid, H - 3, z=6)
            bars(a, b, (AQUA, MANGO, PALM, FLAM))
        elif nm == "lastrun":
            backdrop(s, a, b, SUNSET, 0.75)
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(sea(s, W, 7, k, (30, 40, 110), FLAM), p, q, mid, H - 3.5, z=6)
            for k, t in enumerate(c.beats_in(a + 0.25, b - 0.6)[::2]):
                col = (LEMON, AQUA, FLAM, VIO, PALM, MANGO)[k % 6]
                x, y = W * (0.2 + 0.6 * ((k * 53) % 10) / 10), 6 + (k * 7) % 9
                for f in range(4):
                    s.pic(firework(s, 13, col, f), t + f * 0.12, t + f * 0.12 + (0.12 if f < 3 else 0.5), x, y, z=12,
                          fade_out=0.3 if f == 3 else 0)
        else:
            backdrop(s, a, b, SUNSET, 0.6, fade=0.8, sun=(round(mid), H - 6, 6, MANGO))
    _ = (BERRY, DUSK, PEACH, PALM)
