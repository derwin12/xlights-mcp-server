"""Gummibar 'Ring The Bells' - Matrix Garage Right (66x44), the story door (the video plays on Garage Left).

    python matrix_scenes.py stories/scenes/gummi_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  intro  a starry night, rainbow string lights switch on one string at a time (the video's opening)
  v1     the candy village in the snow: two gingerbread houses, candy canes; three gingerbread men jump on every
         'jump' / 'up', dance on the beats between; the gold bell drops in on 'ring' / 'bells'
  ch1    the giant gold bell swings over the village: HEY on each 'hey', RING / BELLS on the title, rings out of
         the bell on every 'ding', rainbow confetti
  v2     a Christmas tree in the snow: its lights fill a notch per bar, the star flies up on 'star', it twinkles on
         'twinkle', the gingerbread men stretch on 'reach' / sway, spin round on 'turn', 1-2-3 on 'one'
  pre1   the rainbow light-up dance floor from the video, the gingerbread men jumping on it, faster into the hook
  ch2    bell + presents popping open on the beats, HEY / RING / BELLS, fireworks
  br     the snowy hill: the sled slides down on each 'slide', 'whee', snowflakes dance, the men step left on 'left'
         and right on 'right', clap on 'clap', bend to their toes on 'toes', rainbow rings on each 'wiggle'
  pre2   call and response: CAN YOU? then JUMP / RING / REACH answered by the men
  ch3    the dance floor + the bell together, fireworks over it, MERRY XMAS on 'merry'
  outro  the village at night, the string lights, out
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gummi_common as C  # noqa: E402
from gummi_common import (CYAN, GINGER, GOLD, GREEN, ICE, LEMON, NIGHT, ORANGE, PINK, PURPLE, RAINBOW, RED, SNOW,
                          WHITE, bars, beats, bell, cane, dance_floor, dancer, drop_burst, first, frames, gingerbread,
                          ginger_house, gumdrop, jumper, lollipop, part, present, sled, snowflake, star5,
                          string_lights, sway, swing_line, times, xtree)  # noqa: E402

PREFIX = "gummi_garage"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, Y = W / 2, H / 2
    end = c.duration - 0.2
    rnd = random.Random(5)
    GROUND = H - 5

    def ground(a, b, col=SNOW, z=2):
        k = s.drawn(f"g_ground{W}{col[0]}", W, 5, lambda d, im: d.rectangle([0, 0, W - 1, 4], fill=col + (255,)))
        s.pic(k, a, b, X, H - 2.5, z=z)

    def sky(a, b, z=0):
        k = s.drawn(f"g_sky{W}x{H}", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], fill=NIGHT + (255,)))
        s.pic(k, a, b, X, Y, z=z)
        s.twinkle(a, b, (WHITE, LEMON), count=8, z=1)

    def lights(a, b, n=2, z=6):
        for i in range(n):
            frames(s, lambda k: string_lights(s, W, k, sag=4), a + i * 0.6, b, X, 3 + i * 7, step=0.42, z=z)

    def village(a, b):
        ground(a, b)
        s.pic(ginger_house(s, 18, 18, PINK), a, b, 11, GROUND - 9, z=4)
        s.pic(ginger_house(s, 16, 16, CYAN), a, b, W - 10, GROUND - 8, z=4)
        s.pic(cane(s, 5, 14), a, b, 23, GROUND - 7, z=5)
        s.pic(cane(s, 5, 14, flip=True), a, b, W - 22, GROUND - 7, z=5)
        for x, col in ((3, GREEN), (28, LEMON), (W - 28, PURPLE), (W - 3, RED)):
            gk = gumdrop(s, 5, col)
            s.pic(gk, a, b, x, GROUND - 2, z=6)

    def men(a, b, hits, y=GROUND - 8, xs=(X - 13, X, X + 13), h=16, jump=True):
        for j, x in enumerate(xs):
            if jump and hits:
                jumper(s, h, a, b, x, y, hits, height=5, z=20 + j)
            else:
                dancer(s, h, a, b, x, y, every=2, z=20 + j, flip=bool(j % 2))

    def bell_ding(t, x, y, w=18, dur=0.6):
        for j, tl in enumerate((-2, 2, -1, 1, 0)):
            p = t + j * dur / 5
            s.pic(bell(s, w, tl), p, p + dur / 5, x, y, z=30)
        s.ring(t, x, y + w * 0.5, LEMON, r=W * 0.6, width=2, dur=0.6, z=29)
        s.ring(t + 0.1, x, y + w * 0.5, PINK, r=W * 0.6, width=1, dur=0.6, z=28)

    def words(text, t, q, y, cols, enter="pop"):
        s.show(s.word(text, cols[0], font=6, shade=cols[1]), t, q, X, y, enter=enter, z=36)

    # ---------------- intro
    a, b = part("intro")
    sky(a, C.part("v1")[1])
    for i in range(3):
        frames(s, lambda k: string_lights(s, W, k, sag=4), a + 0.5 + i * 1.5, b, X, 4 + i * 8, step=0.42, z=6)

    # ---------------- v1: the candy village
    a, b = part("v1")
    village(a, b)
    lights(a, b, 1)
    jumps = sorted(times(s, "jump", a, b) + times(s, "up", a, b))
    men(a + 0.1, b, jumps)
    s.snow(a, b, count=5, speed=8, z=3)
    for t in times(s, "ring", a, b) + times(s, "bells", a, b):
        bell_ding(t, X, 12, w=14)

    # ---------------- hooks
    for t in C.DROPS:
        drop_burst(s, t, X, Y)

    def hook(name, floor=False, gifts=False):
        a, b = part(name)
        col = C.COLS[name]
        if floor:
            frames(s, lambda k: dance_floor(s, W, 12, k, tile=6), a, b, X, H - 6, step=60 / 144, z=3)
            men(a, b, [], y=H - 20, jump=False)
        else:
            village(a, b)
        bx = X
        sway(s, bell(s, 18), a, b, bx, 13, amp=2, every=2, z=26)
        for t in times(s, "hey", a, b):
            words("HEY!", t, t + 0.35, 30, (WHITE, col[0]))
        for t in times(s, "ring", a, b):
            words("RING", t, t + 0.55, 30, (LEMON, RED))
        for t in times(s, "bells", a, b):
            words("BELLS!", t, t + 1.2, 30, (WHITE, col[0]))
        for t in times(s, "ding", a, b):
            bell_ding(t, bx, 13)
        for t in times(s, "jump", a, b):
            s.ring(t, X, H - 4, col[1], r=W * 0.5, width=2, dur=0.5, z=12)
        if gifts:
            pts = beats(s, a, b)[::2]
            for k, t in enumerate(pts):
                x = (8, W - 8, 20, W - 20)[k % 4]
                cc = RAINBOW[(k * 3) % len(RAINBOW)]
                for j, ld in enumerate((0.0, 0.5, 1.0)):
                    s.pic(present(s, 10, 9, cc, LEMON, ld), t + j * 0.08, t + j * 0.08 + 0.08, x, H - 9, z=24)
                s.pic(present(s, 10, 9, cc, LEMON, 1.0), t + 0.24, t + 0.8, x, H - 9, z=24, fade_out=0.3)
                s.ring(t + 0.2, x, H - 12, cc, r=12, width=1, dur=0.5, z=25)
        s.twinkle(a, b, RAINBOW[:6], count=10, steps=15, z=7)
        return a, b

    hook("ch1")
    hook("ch2", gifts=True)
    a, b = hook("ch3", floor=True)
    for t in beats(s, a + 1.0, b - 2)[::4]:                    # fireworks over the floor
        x, y = rnd.uniform(10, W - 10), rnd.uniform(5, 16)
        s.morph(t - 0.4, t, ((x, H - 12), (x, H - 12)), ((x, y), (x, y)), [WHITE, GOLD], head=2, duration=60, z=27)
        s.ring(t, x, y, rnd.choice(RAINBOW), r=14, width=1, dur=0.8, z=27)
    m = first(s, "merry", a, b + 2, 153.43)
    s.show(s.word("MERRY", RED, font=6, shade=WHITE), m, end, X, 26, enter="top", z=37)
    s.show(s.word("XMAS", GREEN, font=6, shade=WHITE), m + 0.4, end, X, 35, enter="bottom", z=37)

    # ---------------- v2: the Christmas tree
    a, b = part("v2")
    ground(a, b)
    lights(a, b, 1)
    bb = [a] + bars(s, a + 0.5, b) + [b]
    tx, ty, tw, th = X, GROUND - 15, 22, 30
    st_t = first(s, "star", a, b, 51.46)
    for i, (p, q) in enumerate(zip(bb, bb[1:])):
        lit = min(1.0, (i + 1) / (len(bb) - 2))
        s.pic(xtree(s, tw, th, lit, star=p >= st_t, phase=i), p, q, tx, ty, z=8)
    s.pic(star5(s, 7), st_t - 1.2, st_t, tx - 18, GROUND - 6, to=(tx, ty - th / 2 + 2), z=30)
    s.ring(st_t, tx, ty - th / 2 + 2, GOLD, r=20, width=2, dur=0.6)
    for t in times(s, "twinkle", a, b):
        s.twinkle(t, t + 1.0, (LEMON, WHITE, CYAN, PINK), count=40, steps=8, z=9)
    poses = {"reach": "up", "stretch": "up", "touch": "up", "wave": "wave", "shake": "clap", "stomp": "down",
             "feel": "left", "dance": "right", "turn": "left"}
    cues = sorted((t, pz) for w, pz in poses.items() for t in times(s, w, a, b))
    cues = [(a, "down")] + cues + [(b, "down")]
    for (p, pz), (q, _) in zip(cues, cues[1:]):
        for j, x in enumerate((10, W - 10)):
            pp = pz if pz not in ("left", "right") else (pz if j == 0 else ("right" if pz == "left" else "left"))
            s.pic(gingerbread(s, 16, pp), p, q, x, GROUND - 8, z=20)
    for w_, n in (("one", "1"), ("two", "2"), ("three", "3")):
        for t in times(s, w_, a, b):
            s.show(s.word(n, LEMON, font=6, shade=PINK, scale=2), t, t + 0.4, W - 10, 10, enter="pop", z=36)
    for t in times(s, "go", a, b):
        s.show(s.word("GO!", WHITE, font=6, shade=GREEN), t, min(b, t + 0.5), X, 8, enter="pop", z=36)

    # ---------------- pre-choruses: the rainbow dance floor
    for name in ("pre1",):
        a, b = part(name)
        hook_t = C.DROPS[1]
        frames(s, lambda k: dance_floor(s, W, 12, k, tile=6), a, hook_t, X, H - 6, step=60 / 144, z=3)
        jumps = sorted(times(s, "jump", a, hook_t) + times(s, "up", a, hook_t))
        men(a, hook_t, jumps, y=H - 20)
        s.twinkle(a, hook_t, RAINBOW[:6], count=12, steps=12, z=1)
        lights(a, hook_t, 1)

    # ---------------- bridge: the snowy hill
    a, b = part("br")
    hill = s.drawn(f"g_hill{W}x{H}", W, H, lambda d, im: d.polygon([(0, 14), (W - 1, H - 4), (W - 1, H - 1),
                                                                    (0, H - 1)], fill=SNOW + (255,)))
    s.pic(hill, a, b, X, Y, z=2)
    s.snow(a, b, count=8, speed=10, z=3)
    slope = lambda x: 14 + (x / (W - 1)) * (H - 18)          # noqa: E731
    sk = sled(s, 14)
    for t in times(s, "slide", a, b)[:3] + times(s, "whee", a, b):
        s.pic(sk, t, t + 1.0, -6, slope(0) - 4, to=(W + 6, slope(W - 1) - 4), z=20)
    sf = first(s, "snowflakes", a, b, 112.95)
    for j in range(6):
        x = 6 + j * (W - 12) / 5
        fk = snowflake(s, 9, (ICE, WHITE, CYAN)[j % 3])
        sway(s, fk, sf + j * 0.1, sf + 2.8, x, 8 + (j % 2) * 6, amp=2, every=1, z=24, fade_out=0.4)
    t_men = sf + 3.0
    lr = sorted([(t, "left") for t in times(s, "left", a, b)] + [(t, "right") for t in times(s, "right", a, b)] +
                [(t, "clap") for t in times(s, "clap", a, b)] + [(t, "toes") for t in times(s, "toes", a, b)] +
                [(t, "up") for t in times(s, "shake", a, b)])
    xs = [X - 10, X + 10]
    pos = 0.0
    marks = [(t_men, "down")] + lr + [(b, "down")]
    for (p, pz), (q, _) in zip(marks, marks[1:]):
        nx = pos + (-3 if pz == "left" else 3 if pz == "right" else 0)
        nx = max(-12, min(12, nx))
        for x in xs:
            s.pic(gingerbread(s, 16, pz if pz != "toes" else "toes"), p, min(q, p + 0.25), x + pos, H - 12,
                  to=(x + nx, H - 12), z=22)
            if q > p + 0.25:
                s.pic(gingerbread(s, 16, pz), p + 0.25, q, x + nx, H - 12, z=22)
        pos = nx
        if pz == "clap":
            s.wash(p, p + 0.12, WHITE, z=34, fade_out=0.1)
    for k, t in enumerate(times(s, "wiggle", a, b)):
        s.ring(t, X, H - 16, RAINBOW[(k * 2) % len(RAINBOW)], r=26, width=2, dur=0.5, z=26)

    # ---------------- pre2: call and response
    a, b = part("pre2")
    frames(s, lambda k: dance_floor(s, W, 12, k, tile=6), a, b, X, H - 6, step=60 / 144, z=3)
    for t in times(s, "can", a, b):
        words("CAN YOU?", t, t + 0.6, 10, (WHITE, PURPLE))
    for wd, text, col in (("jump", "JUMP!", GREEN), ("ring", "RING!", LEMON), ("reach", "REACH!", PINK),
                          ("ding", "DING", GOLD), ("high", "HIGH!", CYAN), ("sing", "SING!", ORANGE)):
        for t in times(s, wd, a, b):
            words(text, t, t + 0.45, 24, (WHITE, col))
    jumps = sorted(times(s, "jump", a, b) + times(s, "reach", a, b) + times(s, "high", a, b))
    men(a, b, jumps, y=H - 20, xs=(10, W - 10))

    # ---------------- outro
    a, b = part("outro")
    sky(a, end)
    village(a, end)
    lights(a, end, 2)
