"""The Beat Farmers 'Happy Boy' - storybook scenes on the mega trees (--overlay; 32x75 AAA / AA Super, 28x50 AA Mega).

    python matrix_scenes.py stories/scenes/happy_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/happy_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. the stroll (intro + verse 1): the sun rises at the top of the tree, clouds drift, the cowboy walks up the tree in
   stride frames on the beats; HUBBA pops on each 'hubba' fill
2. chorus 1: HAPPY / BOY stack on the words, the sun bounces on the beats, gold rings
3. verse 2: Spot trots up the tree, the red car zips across on 'car', Spot comes back as an angel (wings + halo) and
   floats up to the top; a present drops in on 'box' and lands at the foot of the tree
   (chorus 2 is left to the shaders + tree_layers)
4. the instrumental: the railroad - two rails and ties up the tree, the Southern Pacific diesel comes down at the
   viewer, then again with a Christmas wreath on its nose
5. verse 3: a calendar flips a day per beat ('a month and a half'), the dresser's top drawer opens on 'drawer', the
   present pops out, HA HA on 'laugh'
6. last chorus + outro: the cowboy in a Santa hat hops at the foot of the tree, a gold star on top, HAPPY on every
   'happy', notes rise on the 'ra pa pa' outro, twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from happy_common import (BREAK, CREAM, DEEP, GOLD, GREEN, RED, SKY, SP_ORANGE, SUN, WHITE, art,  # noqa: E402
                          calendar, choruses, dresser, hubbas, sky, times, walker, wreath)

PREFIX = "happy_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def stroll(s, a, b):
    k = big(s)
    s.pic(sky(s, "hb_treesky"), a, b, s.W / 2, s.H / 2, fade_in=1.5, fade_out=0.4, z=1)
    s.glide(art(s, "sun", k), [(a, CX, Y(30)), (a + 6, CX, Y(9)), (b, CX, Y(9))], z=3)
    s.glide(art(s, "cloud", k), [(a, -10, Y(22)), (b, s.W + 10, Y(18))], z=4)
    walk_from = max(a, 12.2)
    walker(s, [art(s, "cowboy", k), art(s, "cowboy2", k)], walk_from, b, (CX, Y(72)), (CX, Y(40)), z=20)
    for n, t in enumerate(hubbas(s, a, b)):
        s.show(s.word("HUBBA", (GOLD, RED, WHITE)[n % 3], font=6 if s.W >= 32 else 5, shade=DEEP), t, t + 1.0, CX, Y(22) + (n % 2) * 8,
               enter="pop", enter_s=0.12, exit="fade", exit_s=0.2, z=30)
    return a, b


def chorus1(s, h):
    k = big(s)
    a, b = h["a"], h["z"]
    s.show(art(s, "sun", 2 * k), a, b, CX, Y(56), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=s.cues.beats_in(a + 0.4, b), amp=2 * k, z=20)
    for n, t in enumerate(h["happy"]):
        s.show(s.word("HAPPY", (GOLD, RED, GREEN)[n % 3], font=6, shade=DEEP), t, t + 1.1, CX, Y(12), enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)
        s.ring(t, CX, Y(56), (GOLD, RED, GREEN)[n % 3], r=24, width=2, dur=0.5)
    for n, t in enumerate(h["boys"]):
        s.show(s.word("BOY", (SKY, WHITE)[n % 2], font=6, shade=(0, 40, 120)), t, t + 0.9, CX, Y(26), enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    return a, b


def spot(s, a, b):
    k = big(s)
    c = s.cues
    t_car = (times(s, "car", a, b) or [a + 1.6])[0]
    t_box = (times(s, "box", a, b) or [b - 2.5])[0]
    s.pic(sky(s, "hb_treesky"), a, b, s.W / 2, s.H / 2, fade_in=0.3, fade_out=0.3, z=1)
    walker(s, [art(s, "spot", k), art(s, "spot2", k)], a, t_car, (CX, Y(70)), (CX, Y(56)), z=20)
    car = art(s, "car", k)
    s.glide(car, [(t_car - 0.35, -16 * k, Y(56)), (t_car + 0.35, s.W + 16 * k, Y(56))], z=24)
    s.show(s.word("BEEP", WHITE), t_car - 0.2, t_car + 0.5, CX, Y(46), enter="pop", enter_s=0.08, exit="fade",
           exit_s=0.15, z=30)
    s.glide(art(s, "angel_spot", k), [(t_car + 0.5, CX, Y(56)), (b, CX, Y(10))], z=22)
    s.twinkle(t_car + 0.5, b, (GOLD, WHITE), count=6, z=3)
    s.glide(art(s, "box", k), [(t_box, CX, -6), (t_box + 0.6, CX, Y(70))], z=21)
    s.pic(art(s, "box", k), t_box + 0.6, b, CX, Y(70), fade_out=0.3, z=21)
    for t in c.bars_in(t_car + 0.5, b):
        s.ring(t, CX, Y(10) + 2, GOLD, r=8 * k, width=1, dur=0.5)
    return a, b


def train(s, a, b):
    k = big(s)
    c = s.cues
    tie = (90, 60, 30)

    def draw_rails(d, im):
        for y in range(0, s.H, 3):
            d.line([(CX - 7 * k, y), (CX + 6 * k, y)], fill=tie + (255,))
        for x in (CX - 5 * k, CX + 4 * k):
            d.line([(x, 0), (x, s.H - 1)], fill=(170, 170, 185, 255))
    s.pic(s.drawn(f"hb_rails{s.W}x{s.H}", s.W, s.H, draw_rails), a, b, s.W / 2, s.H / 2, fade_in=0.6,
          fade_out=0.6, z=2)
    loco = art(s, "loco_front", k)
    mid = (a + b) / 2
    s.pic(loco, a + 0.5, mid - 0.3, CX, Y(6), to=(CX, Y(66)), scale=(40, 130), z=20)
    s.pic(loco, mid, b - 0.3, CX, Y(6), to=(CX, Y(66)), scale=(40, 130), z=20)
    s.pic(wreath(s, k), mid, b - 0.3, CX, Y(6) + 3 * k, to=(CX, Y(66) + 5 * k), scale=(40, 130), z=21)
    for n, t in enumerate(c.bars_in(a, b)):
        s.ring(t, CX, Y(66), (SP_ORANGE, WHITE)[n % 2], r=14 * k, width=1, dur=0.4)
    return a, b


def drawer(s, a, b):
    k = big(s)
    c = s.cues
    t_look = (times(s, "drawer", a, b) or [a + 4.5])[0]
    t_laugh = (times(s, "laugh", a, b) or [t_look + 0.9])[0]
    beats = [t for t in c.beats_in(a, t_look - 0.4)]
    pages = [a] + beats + [t_look - 0.3]
    for i, (p, q) in enumerate(zip(pages, pages[1:])):
        s.pic(calendar(s, min(12, i + 1), k), p, q, CX, Y(16), z=20)
    s.pic(calendar(s, 12, k), t_look - 0.3, b, CX, Y(16), fade_out=0.3, z=20)
    dw, dh = 13 * k, 14 * k
    s.pic(dresser(s, dw, dh), a, t_look, CX, Y(62), fade_in=0.4, z=18)
    s.pic(dresser(s, dw, dh, 2 * k), t_look, b, CX, Y(62), fade_out=0.3, z=18)
    s.glide(art(s, "box_g", k), [(t_look + 0.1, CX, Y(62) - 4 * k), (t_look + 0.6, CX, Y(42))], z=22)
    s.show(art(s, "box_g", k), t_look + 0.6, b, CX, Y(42), enter=None, exit="fade", exit_s=0.3,
           hits=c.beats_in(t_look + 0.7, b), amp=2, z=22)
    for n, t in enumerate([t_laugh, t_laugh + 0.45]):
        s.show(s.word("HA", (GOLD, RED)[n], font=6, shade=DEEP), t, b, CX + (-6, 6)[n] * k / 2, Y(32) - n * 4,
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.3, z=30)
    return a, b


def finale(s, h):
    k = big(s)
    c = s.cues
    a = h["a"]
    end = c.duration - 0.1
    s.show(art(s, "cowboy", k), a, end, CX, Y(64), enter="bottom", enter_s=0.5, exit="fade", exit_s=1.0,
           hits=c.beats_in(a + 0.6, end), amp=2, z=22)
    s.show(art(s, "santa", k), a + 0.6, end, CX + 1, Y(64) - 7 * k, enter="top", exit="fade", exit_s=1.0, z=23)
    s.show(art(s, "star", k), a, end, CX, Y(7), enter="pop", exit="fade", exit_s=1.2, z=26)
    for n, t in enumerate(h["happy"]):
        s.show(s.word("HAPPY", (RED, GREEN, GOLD)[n % 3], font=6, shade=DEEP), t, t + 1.0, CX, Y(24),
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    outro = sorted(times(s, "bum", h["z"] - 1) + times(s, "ra", h["z"] - 1) + times(s, "pa", h["z"] - 1))
    for n, t in enumerate(outro[::2]):
        x = CX + (-9, 9, -3, 3)[n % 4] * k / 2
        s.glide(art(s, "note", k), [(t, x, Y(46)), (t + 0.9, x + (-2, 2)[n % 2] * k, Y(30))], z=25)
    s.twinkle(a, end, (WHITE, GOLD, RED, GREEN), count=20, z=4)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    s.windows = [stroll(s, 0.4, ch[0]["a"]), chorus1(s, ch[0]), spot(s, ch[0]["z"], ch[1]["a"]),
                 train(s, *BREAK), drawer(s, BREAK[1], ch[2]["a"]), finale(s, ch[2])]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
