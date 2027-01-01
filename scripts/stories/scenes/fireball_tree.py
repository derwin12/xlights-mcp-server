"""Pitbull 'Fireball' - storybook scenes on the mega trees (--overlay; 32x75 AAA Super, 28x50 AA Mega Tree).

    python matrix_scenes.py stories/scenes/fireball_tree.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

1. intro 'like the roof on fire': a little house at the foot of the tree, flames leap off its roof on each 'fire';
   'I'm a fireball' - a fireball shoots up the tree out of the roof and bursts at the top
2. 'I was born in a flame / everyone would know my name': a flame grows from the bottom, FLAME pops on 'flame',
   NAME on 'name', I'M ON FIRE rings on each 'fire'
3. the second drop: the fireball bounces up and down the tree on the beats, FIRE / BALL on the sung word
4. the bridge 'we're taking it down / bringing it back': the fireball steps DOWN the tree on each 'down', then climbs
   back up on each 'back'
5. the end 'I'm a fireball': the fireball rises to the top and turns into the Christmas star, twinkle all round
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import CREAM, DEEP, EMBER, GOLD, GREEN, RED, WHITE, art, fire_words, times  # noqa: E402

PREFIX = "fireball_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def ball(s, t0, t1, pts=None, x=None, y=None, z=24):
    """A flickering fireball: two frames swapped every beat (or glided along pts)."""
    k = big(s)
    a, b = art(s, "fireball", k), art(s, "fireball2", k)
    if pts:
        s.glide(a, pts, z=z)
        return
    beats = [t0] + [t for t in s.cues.beats_in(t0 + 0.1, t1 - 0.1)] + [t1]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic((a, b)[i % 2], p, q, x, y, z=z)


def roof_fire(s):
    c = s.cues
    t0, t1 = 9.6, 31.6
    k = big(s)
    hy = Y(66)
    s.show(art(s, "house", k), t0, t1, CX, hy, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4, z=20)
    roof = hy - 6 * k
    for n, t in enumerate(fire_words(s, t0, 29.0)):
        for j, dx in enumerate((-4, 0, 4)):
            key = art(s, ("flame", "flame2")[(n + j) % 2], k)
            s.glide(key, [(t + j * 0.08, CX + dx * k / 2, roof), (t + 0.9, CX + dx * k / 2 + (1, -1, 1)[j], roof - Y(16)),
                          (t + 1.1, CX + dx * k / 2, roof - Y(20))], z=22)
        s.ring(t, CX, roof, EMBER, r=14, width=2, dur=0.5)
    # 'mr worldwide' + 'baby baby' : warm glow, hearts pop up the tree on the babies
    for n, t in enumerate(times(s, "baby", 22.0, 29.7)[::2]):
        s.show(art(s, "heart", k), t, t + 0.6, CX + (-6, 6)[n % 2], Y(38) - n % 4 * Y(6), enter="pop", enter_s=0.1,
               exit="fade", exit_s=0.2, z=26)
    tb = times(s, "fireball", 29.0, 31.0)
    tb = tb[0] if tb else 29.9
    ball(s, tb, tb + 1.2, pts=[(tb, CX, roof), (tb + 1.2, CX, Y(10))])
    s.wash(tb + 1.2, tb + 1.5, WHITE, z=40, fade_out=0.25)
    for k2, col in enumerate((WHITE, GOLD, EMBER, RED)):
        s.ring(tb + 1.2 + k2 * 0.12, CX, Y(10), col, r=40, width=4, dur=0.8)
    for t in c.beats_in(9.6, 29.0)[::4]:
        s.twinkle(t, t + 1.0, (GOLD, CREAM), count=4, z=2)
    return t0, t1


def born_flame(s, a, b):
    k = big(s)
    flame = [art(s, "flame", 3 * k), art(s, "flame2", 3 * k)]
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):     # the flame grows taller over the span
        y = Y(70) - round((p - a) / (b - a) * Y(16))
        s.pic(flame[i % 2], p, q, CX, y, z=18)
    for t in times(s, "flame", a, b):
        s.show(s.word("FLAME", GOLD, font=6, shade=DEEP), t, t + 2.0, CX, Y(12), enter="top", enter_s=0.2, z=30)
        s.wash(t, t + 0.25, EMBER, z=5, fade_out=0.2)
    for t in times(s, "name", a, b):
        s.show(s.word("NAME", WHITE, font=6, shade=RED), t, t + 2.0, CX, Y(24), enter="pop", enter_s=0.2, z=30)
    for t in times(s, "best", a, b):
        s.show(s.word("BEST", GREEN, font=6, shade=(0, 80, 20)), t, t + 1.6, CX, Y(18), enter="pop", z=30)
    for n, t in enumerate(times(s, "fire", a, b)):
        s.ring(t, CX, Y(50), (RED, GOLD, GREEN)[n % 3], r=30, width=3, dur=0.7)
        s.show(s.word("FIRE", (RED, GOLD)[n % 2], font=6, shade=DEEP), t, t + 1.4, CX, Y(30), enter="pop",
               enter_s=0.15, exit="fade", exit_s=0.3, z=30)
    return a, b


def bounce(s, a, b):
    c = s.cues
    lo, hi = Y(64), Y(14)
    beats = c.beats_in(a, b)
    pts = []
    for i, t in enumerate(beats):
        pts.append((t, CX + (-3, 3)[i // 2 % 2] * big(s), lo if i % 2 == 0 else hi))
    if len(pts) > 1:
        ball(s, a, b, pts=pts)
    for i, t in enumerate(beats[::2]):
        s.ring(t, CX, lo + 4, (RED, GOLD, GREEN, WHITE)[i % 4], r=18, width=2, dur=0.45)
    tb = times(s, "fireball", a - 1.5, a + 1.0)
    if tb:
        t = tb[0]
        s.show(s.word("FIRE", RED, font=6, shade=DEEP), t, t + 2.0, CX, Y(30), enter="left", enter_s=0.2, z=30)
        s.show(s.word("BALL", GOLD, font=6, shade=DEEP), t + 0.3, t + 2.0, CX, Y(40), enter="right", enter_s=0.2,
               z=30)
    return a - 1.5, b


def down_back(s, a, b):
    downs = times(s, "down", a, b)
    backs = times(s, "back", a, b)
    steps = len(downs) or 1
    top, bot = Y(10), Y(66)
    pts = [(a, CX, top)]
    for i, t in enumerate(downs):
        y = top + (bot - top) * (i + 1) / steps
        pts += [(t - 0.05, CX, pts[-1][2]), (t + 0.25, CX, y)]
    for i, t in enumerate(backs):
        y = bot - (bot - top) * (i + 1) / max(1, len(backs))
        pts += [(t - 0.05, CX, pts[-1][2]), (t + 0.25, CX, y)]
    pts.append((b, CX, top))
    pts = [p for i, p in enumerate(pts) if i == 0 or p[0] > pts[i - 1][0]]
    ball(s, a, b, pts=pts)
    for t in downs:
        s.show(s.word("DOWN", (GOLD if int(t) % 2 else EMBER), font=6, shade=DEEP), t, t + 0.8, CX, 6,
               enter="top", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
    for t in backs:
        s.show(s.word("BACK", (GREEN if int(t) % 2 else WHITE), font=6, shade=(0, 70, 20)), t, t + 0.8, CX, Y(70) - 6,
               enter="bottom", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        s.ring(t, CX, Y(40), RED, r=20, width=2, dur=0.4)
    return a, b


def finale(s, a):
    end = s.cues.duration - 0.1
    k = big(s)
    tb = times(s, "fireball", a)
    tb = tb[-1] if tb else end - 6
    ball(s, a, tb, pts=[(a, CX, Y(66)), (tb, CX, Y(10))])
    s.wash(tb, tb + 0.3, WHITE, z=40, fade_out=0.25)
    s.show(art(s, "star", 2 * k), tb, end, CX, Y(10), enter="pop", enter_s=0.2, exit="fade", exit_s=1.5, z=26)
    for k2, col in enumerate((GOLD, RED, GREEN, WHITE)):
        s.ring(tb + k2 * 0.15, CX, Y(10), col, r=40, width=4, dur=0.9)
    s.twinkle(a, end, (WHITE, GOLD, RED, GREEN), count=24, z=4)
    for t in times(s, "baby", a, tb)[::3]:
        s.show(art(s, "heart", k), t, t + 0.5, CX + (-7, 7)[int(t * 2) % 2], Y(40), enter="pop", enter_s=0.1,
               exit="fade", exit_s=0.2, z=26)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    s.windows = [roof_fire(s), born_flame(s, 61.0, 75.0), bounce(s, 154.4, 171.4),
                 down_back(s, 171.6, 200.6), finale(s, 226.0)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
