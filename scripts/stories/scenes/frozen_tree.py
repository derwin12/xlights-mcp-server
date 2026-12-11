"""'Do You Want to Build a Snowman?' - storybook scenes on the mega trees (--overlay, over the shaders).

    python matrix_scenes.py stories/scenes/frozen_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/frozen_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: snow falls on the north mountain; Anna's five knocks ring out low on the tree
2. hook 1: a snowman is built up the tree - big ball rolls in, middle, head - and becomes the little snowman friend,
   who hops on the beats
3. hook 2: Elsa's blue door rises; little Anna knocks at its foot (a ring per knock-beat); the door frosts over and
   shuts on the last word with a white flash
4. the storm: a dark sea, the ship rocking on the waves, lightning; the ship goes under
5. finale: the door again - Elsa sits high up in her frozen room with snow falling, Anna in her mourning cloak sits
   at the foot of the door; an ice crystal bursts on the last 'snowman', snow until the end, the little snowman
   comes back at the very end
Width (user 2026-12-04): objects stay <= half the tree wide (the cone shows ~half its strings).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from frozen_common import (CROCUS, DOOR, ELSA, FJORD, MAGENTA, FROST_BOT, FROST_TOP, MINT, MOURN, NAVY, NIGHT, WHITE,  # noqa: E402
                           art, art_big, choruses, door_big, knocks, sky, snowfall, times)

PREFIX = "frozen_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def mountain(s, w, h):
    def draw(d, im):
        d.polygon([(0, h - 1), (w // 2, 0), (w - 1, h - 1)], fill=(150, 200, 235, 255))
        d.polygon([(w // 2 - w // 6, h // 3), (w // 2, 0), (w // 2 + w // 6, h // 3)], fill=(255, 255, 255, 255))
    return s.drawn(f"fz_mtn{w}x{h}", w, h, draw)


def intro(s, a, b):
    s.pic(sky(s, "fz_dawn", (20, 30, 80), (120, 170, 220)), a, b, s.W / 2, s.H / 2, fade_in=1.5, fade_out=0.4, z=1)
    s.pic(mountain(s, 14, Y(18)), a, b, CX, s.H - Y(18) / 2, fade_in=2.0, fade_out=0.4, z=4)
    snowfall(s, a + 0.5, b, CX - 8, CX + 8, n=8, seed=1)
    for t in knocks(a, b):
        s.ring(t, CX, Y(40), ELSA, r=Y(10), width=1, dur=0.35)
    return a, b


def build_snowman(s, h):
    a, b = h["a"], h["z"]
    s.wash(a, b, (10, 14, 40), z=0, fade_in=0.4, fade_out=0.4)
    base = s.H - 4
    F = 1.5                                   # user 2026-12-04: the snowman build 50 % larger
    bl, bm, bs = art_big(s, "ball_l", F), art_big(s, "ball_m", F), art_big(s, "ball_s", F)
    bars = s.cues.bars_in(a, b) or [a]
    t1 = a
    t2 = bars[1] if len(bars) > 1 else a + 1.6
    snow = h["snow"]
    t3 = snow[0] if snow and snow[0] > t2 + 0.2 else t2 + 1.2
    t4 = t3 + 1.2
    # the big ball rolls in from the side, the middle drops on, the head pops on, then he comes alive
    yl, ym, ys = base - 3 * F, base - 9 * F, base - 14 * F
    s.glide(bl, [(t1, CX - 12 * F, yl), (t1 + 0.8, CX, yl), (t4, CX, yl)], z=10)
    s.glide(bm, [(t2, CX, Y(20)), (t2 + 0.5, CX, ym), (t4, CX, ym)], z=11)
    s.glide(bs, [(t3 - 0.4, CX, Y(8)), (t3, CX, ys), (t4, CX, ys)], z=12)
    s.ring(t3, CX, ys, WHITE, r=8 * F, width=1, dur=0.4)
    olaf = art_big(s, "olaf_up", F)
    oh = s.size(olaf)[1]
    s.show(olaf, t4, b, CX, base + 1 - oh / 2, enter="fade", enter_s=0.15, exit="fade", exit_s=0.4,
           hits=s.cues.beats_in(t4 + 0.3, b - 0.4), amp=2, z=14)
    s.show(art_big(s, "heart", F), t4 + 0.3, t4 + 2.5, CX, base + 1 - oh - 6, enter="pop", exit="fade", exit_s=0.4,
           z=16)
    snowfall(s, a + 0.2, b, CX - 8, CX + 8, n=6, seed=2, z=6)
    return a, b


def door_hook(s, h):
    a, b = h["a"], h["z"]
    s.wash(a, b, (40, 8, 18), z=0, fade_in=0.4, fade_out=0.4)
    dw, dh = 13, min(Y(40), s.H - 10)
    dy = s.H - 2 - dh / 2
    snow = h["snow"]
    bye = times(s, "bye", a, b + 1)
    shut = bye[0] if bye else b - 1.0
    frost_at = snow[-1] if snow else a + (b - a) / 2
    s.show(door_big(s, dw, dh), a, frost_at, CX + 3, dy, enter="bottom", enter_s=0.6, exit=None, z=8)
    s.pic(door_big(s, dw, dh, frost=0.35), frost_at, shut, CX + 3, dy, z=8)
    s.pic(door_big(s, dw, dh, frost=0.8), shut, b, CX + 3, dy, fade_out=0.4, z=8)
    anna, anna_k = art(s, "anna"), art(s, "anna_k")
    ay = s.H - 2 - 5.5
    beats = s.cues.beats_in(a + 0.6, shut)
    prev = a + 0.6
    for n, t in enumerate(beats):          # knock on every beat: the knocking pose, a ring on the door
        s.pic(anna, prev, t, CX - 6, ay, z=12)
        s.pic(anna_k, t, min(t + 0.2, shut), CX - 6, ay, z=12)
        if n % 2 == 0:
            s.ring(t, CX + 1, ay - 2, ELSA, r=4, width=1, dur=0.3)
        prev = min(t + 0.2, shut)
    s.pic(anna, prev, b, CX - 6, ay, fade_out=0.4, z=12)
    s.wash(shut, shut + 0.15, WHITE, z=30)
    for t in snow:
        s.show(art(s, "flake"), t, t + 1.2, CX + 3, dy - dh / 2 - 5, enter="pop", exit="fade", exit_s=0.3, z=20)
    return a, b


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, z=30):
    """A word as a vertical stack of letters (a tree shows only ~half its width)."""
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        s.show(key, t0 + i * stagger, t1, x, ytop + i * step + s.size(key)[1] / 2, enter="top", enter_s=0.25,
               exit="fade", exit_s=0.25, z=z)


def conversation(s, h):
    """User 2026-12-04: "with two mega trees ... a bit of a conversation between the two" - in the second hook the
    AAA tree (Anna) asks with a picture - the snowman and a big '?' - and the AA tree (Elsa's frozen door) answers in
    words: GO AWAY, then OK BYE. The tree that speaks brightens; the other waits dim."""
    a, b = h["a"], h["z"]
    asker = s.H > 60                                     # AAA Mega Super Tree (75 rows) asks, AA Mega Tree answers
    go = (times(s, "go", a, b) or [a + 5.2])[0]
    ok = (times(s, "okay", a, b) or [go + 2.4])[0]
    bye = (times(s, "bye", a, b + 1) or [ok + 1.0])[0]
    end = min(b, bye + 1.6)
    if asker:
        s.wash(a, go, (60, 10, 40), z=0, fade_in=0.4, fade_out=0.3)         # Anna's turn: warm
        s.wash(go, end, (18, 4, 14), z=0, fade_in=0.3, fade_out=0.4)        # waiting for the answer
        anna, anna_k = art(s, "anna"), art(s, "anna_k")
        ay = s.H - 2 - s.size(anna)[1] / 2
        q = s.word("?", WHITE, font=6, scale=3)
        qy = Y(14)
        s.show(q, a + 0.3, go - 0.1, CX, qy, enter="pop", exit="fade", exit_s=0.3,
               hits=s.cues.beats_in(a + 0.8, go - 0.4), amp=2, z=20)
        ol = art(s, "olaf")
        s.show(ol, a + 0.9, go - 0.1, CX, qy + s.size(q)[1] / 2 + s.size(ol)[1] / 2 + 3, enter="pop",
               exit="fade", exit_s=0.3, z=18)
        beats = s.cues.beats_in(a + 0.6, go)
        prev = a + 0.4
        for n, t in enumerate(beats):                     # she bounces / knocks while she asks
            s.pic(anna, prev, t, CX, ay, z=12)
            s.pic(anna_k, t, min(t + 0.2, go), CX, ay, z=12)
            prev = min(t + 0.2, go)
        s.pic(anna, prev, bye, CX, ay, z=12)              # she waits for the answer ...
        s.glide(anna, [(bye, CX, ay), (end, -6, ay)], z=12)   # ... and walks away on 'bye'
        s.ring(a + 0.3, CX, qy, MAGENTA, r=Y(20), width=1, dur=0.5)
    else:
        dw, dh = 13, min(Y(26), s.H - 10)               # short door: the words stack above it
        dy = s.H - 2 - dh / 2
        s.wash(a, go, (4, 8, 20), z=0, fade_in=0.4, fade_out=0.3)            # silent while Anna asks
        s.wash(go, end, (10, 40, 70), z=0, fade_in=0.2, fade_out=0.4)       # Elsa's turn: ice
        s.pic(door_big(s, dw, dh, frost=0.0), a, end, CX, dy, fade_in=0.4, fade_out=0.4, z=4)
        for ox, oy in ((-3, 4), (3, 9), (-2, dh - 8)):                      # frost crystals on her door
            s.show(art(s, "flake_s"), a + 0.6, end, CX + ox, dy - dh / 2 + oy, enter="fade", enter_s=0.5,
                   exit="fade", exit_s=0.4, z=5)
        mid = go + (ok - go) * 0.45
        vword(s, "GO", go, mid, CX - 4, 2, WHITE, shade=FJORD)
        vword(s, "AWAY", mid - 0.15, ok - 0.1, CX + 4, 2, WHITE, shade=FJORD)
        vword(s, "OK", ok, bye, CX - 4, 2, ELSA, shade=NAVY)
        vword(s, "BYE", bye, end, CX + 4, 2, ELSA, shade=NAVY)
        for t in (go, ok):
            s.ring(t, CX, dy, ELSA, r=dw, width=1, dur=0.4)
        s.wash(bye, bye + 0.12, WHITE, z=30)                               # the door shuts
    return a, end


def sea(s, n, w, h):
    import math

    def draw(d, im):
        for x in range(w):
            top = int(h * 0.35 + math.sin((x + n * 3) / 3.0) * h * 0.18)
            for y in range(max(0, top), h):
                f = (y - top) / max(1, h - top)
                d.point((x, y), fill=(int(22 + 20 * (1 - f)), int(32 + 60 * (1 - f)), int(94 + 60 * (1 - f)), 255))
            d.point((x, max(0, top)), fill=(200, 235, 255, 255))
    return s.drawn(f"fz_sea{w}x{h}_{n}", w, h, draw)


def storm(s, a, b):
    s.pic(sky(s, "fz_storm", (4, 6, 20), NAVY), a, b, s.W / 2, s.H / 2, fade_in=1.0, fade_out=0.6, z=1)
    sh = Y(26)
    sink = b - 3.0
    beats = s.cues.beats_in(a, b)
    marks = [a] + beats + [b]
    ship = art(s, "ship")
    sy = s.H - sh + 1
    for i, (t0, t1) in enumerate(zip(marks, marks[1:])):
        s.pic(sea(s, i % 4, s.W, sh), t0, t1, s.W / 2, s.H - sh / 2, z=10)
        if t0 < sink:
            rock = -2 if i % 2 else 0
            s.pic(ship, t0, min(t1, sink), CX, sy + rock, to=(CX, sy - 2 - rock), z=8)
    s.glide(ship, [(sink, CX, sy - 1), (sink + 2.0, CX, sy + 12)], z=8)
    for t in beats[3::5]:                   # lightning
        s.wash(t, t + 0.1, WHITE, z=4)
        s.morph(t, t + 0.3, ((CX + 3, 0), (CX + 3, 0)), ((CX - 3, Y(30)), (CX - 3, Y(30))), WHITE, head=1,
                duration=40, z=5)
    return a, b


def finale(s, a, end):
    """User 2026-12-04 (v2 at ~3:00: "what is this image"): the frosty door read as static and Elsa was too small -
    a clean door with a few crystals, Anna and Elsa 1.5x, a darker room, snow only round Elsa, no tree-wide twinkle."""
    F = 1.5
    s.pic(sky(s, "fz_frostdark", (4, 6, 22), (24, 46, 96)), a, end, s.W / 2, s.H / 2, fade_in=1.0, fade_out=1.2,
          z=1)
    dw, dh = 13, Y(30)
    dy = s.H - 2 - dh / 2
    s.show(door_big(s, dw, dh, key="fz_doorF"), a, end, CX, dy, enter="fade", enter_s=1.0, exit="fade", exit_s=1.2,
           z=8)
    for dx, yy in ((-4, dy - dh / 2 + 3), (4, dy - dh / 2 + 3), (-4, dy + 2)):     # frost crystals on the door
        s.show(art(s, "flake_s"), a + 1.5, end, CX + dx, yy, enter="fade", enter_s=1.0, exit="fade", exit_s=1.2,
               z=9)
    cloak = art_big(s, "anna_cloak", F)
    s.show(cloak, a + 1.0, end, CX - 2, s.H - 1 - s.size(cloak)[1] / 2, enter="fade", enter_s=1.0, exit="fade",
           exit_s=1.2, z=12)
    elsa = art_big(s, "elsa_sit", F)
    eh = s.size(elsa)[1]
    ey = max(eh / 2 + 6, dy - dh / 2 - eh / 2 - 2)
    tail = end - 7.0
    short = s.H < 60                          # AA Mega Tree (50 rows): no room above Elsa - the snowman takes her place
    s.show(elsa, a + 2.0, tail if short else end, CX + 1, ey, enter="fade", enter_s=1.0, exit="fade", exit_s=1.2,
           z=12)
    snowfall(s, a + 2.0, end, CX - 7, CX + 7, n=5, seed=5, bottom=ey + eh / 2, z=14)
    for k, t in enumerate(s.cues.bars_in(a + 3, end - 2)[::2]):          # Elsa's ice drifts off her hands
        side = (-1, 1)[k % 2]
        s.glide(art(s, "flake_s"), [(t, CX + side * 3, ey), (t + 2.0, CX + side * 7, ey - 8)], z=15)
    last = times(s, "snowman", a, end)
    if last:
        t = last[-1]
        s.ring(t, CX, ey, ELSA, r=Y(30), width=2, dur=1.0)
        fl = art(s, "flake", 1 if short else 2)
        fh = s.size(fl)[1]
        s.show(fl, t, t + 2.5, CX, max(fh / 2 + 1, ey - eh / 2 - fh / 2 - 1), enter="pop", exit="fade", exit_s=0.8,
               z=20)
    olaf = art(s, "olaf")
    oh = s.size(olaf)[1]
    oy = ey + eh / 2 - oh / 2 if short else max(oh / 2 + 1, ey - eh / 2 - oh / 2 - 2)
    s.show(olaf, tail, end, CX, oy, enter="fade", enter_s=1.5, exit="fade", exit_s=1.2, z=16)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    end = s.cues.duration - 0.1
    w = [intro(s, 0.4, ch[0]["a"]), build_snowman(s, ch[0]), conversation(s, ch[1])]
    w.append(storm(s, ch[3]["a"], ch[3]["z"]))
    w.append(finale(s, ch[4]["a"], end))
    s.windows = sorted(w)
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
