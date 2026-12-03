"""Jason Mraz 'Snow in San Diego' - storybook scenes on the mega trees (--overlay; 32x75 AAA / AA Super, 28x50 AA Mega).

    python matrix_scenes.py stories/scenes/sandiego_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/sandiego_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. sunny Christmas (intro + verse 1): blue sky, the sun in a Santa hat rises to the top, a palm tree wrapped in
   blinking lights on the sand at the foot, waves roll in, a gull flaps across
2. hook 1: the sky turns grey, the first flakes fall on the palm; SNOW pops on each 'snow', a snowflake on 'diego'
3. verse 2: the thermometer on the sand - the mercury stays red all verse... then drops to blue on the last bar
   (the next hook is left to the shaders + tree_layers)
4. verse 3 / bridge: the surfing Santa rides a wave down the tree, gulls, a present washes up
5. later hooks: the snowman in sunglasses on the beach, hopping on the beats, flakes falling; SNOW / heart
6. last hook + outro: a gold star on top, the lit palm and the snowman together, a big heart, red/green twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sandiego_common import (CORAL, DAY_BOT, DAY_TOP, DEEP, GOLD, GREEN, ICE, RED, SEA, SNOW_BOT, SNOW_TOP,  # noqa: E402
                             SUN, WHITE, art, beach, choruses, sky, snowfall, times, walker)

PREFIX = "sandiego_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def shore(s, a, b, snowy=False, fade_in=1.0):
    """Sea + sand along the bottom of the tree."""
    h = Y(14)
    s.pic(beach(s, s.W, h, sea_rows=max(2, h // 3), snowy=snowy), a, b, s.W / 2, s.H - h / 2, fade_in=fade_in,
          fade_out=0.4, z=5)
    return s.H - h


def palm(s, a, b, x, ground, k):
    """The palm with its lights blinking frame to frame on the beats."""
    key1, key2 = art(s, "palm", k), art(s, "palm2", k)
    h = s.size(key1)[1]
    walker(s, [key1, key2], a, b, (x, ground - h / 2 + 1), (x, ground - h / 2 + 1), z=18)


def sunny(s, a, b):
    k = big(s)
    s.pic(sky(s, "sd_treesky", DAY_TOP, DAY_BOT), a, b, s.W / 2, s.H / 2, fade_in=1.5, fade_out=0.4, z=1)
    g = shore(s, a, b)
    s.glide(art(s, "sun", k), [(a, CX, Y(34)), (a + 8, CX, Y(10)), (b, CX, Y(10))], z=3)
    palm(s, a + 1.0, b, CX - 4 * k, g + 2, k)
    wave = art(s, "wave", k)
    for i, t in enumerate(s.cues.bars_in(a + 2, b - 2)[::2]):
        s.glide(wave, [(t, -8 if i % 2 == 0 else s.W + 8, g - 1), (t + 3.0, s.W / 2, g - 1)], z=7)
    gull = [art(s, "seagull", k), art(s, "gull2", k)]
    mid = (a + b) / 2
    walker(s, gull, mid, mid + 5, (-8, Y(26)), (s.W + 8, Y(20)), z=20)
    return a, b


def first_snow(s, h):
    k = big(s)
    a, b = h["a"], h["z"]
    s.pic(sky(s, "sd_snowsky", SNOW_TOP, SNOW_BOT), a, b, s.W / 2, s.H / 2, fade_in=0.8, fade_out=0.4, z=1)
    g = shore(s, a, b, fade_in=0.3)
    palm(s, a, b, CX - 4 * k, g + 2, k)
    snowfall(s, h["lightning"], b, 0, s.W, n=10 if k == 2 else 7, scale=k, bottom=g, seed=1)
    for n, t in enumerate(h["snow"]):
        s.show(s.word("SNOW", (WHITE, ICE, GOLD)[n % 3], font=6, shade=DEEP), t, t + 1.1, CX, Y(14),
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for t in h["diego"]:
        s.show(art(s, "flake", k), t, t + 1.2, CX, Y(32), enter="pop", enter_s=0.15, exit="fade", exit_s=0.3, z=28)
    return a, b


def thermometer(s, a, b):
    k = big(s)
    s.pic(sky(s, "sd_treesky", DAY_TOP, DAY_BOT), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.4, z=1)
    g = shore(s, a, b, fade_in=0.4)
    bars = s.cues.bars_in(a, b) or [b - 2]
    drop = bars[-1] if len(bars) > 1 else b - 2
    s.show(art(s, "sun", k), a, b, CX + 3 * k, Y(10), enter="top", enter_s=0.5, exit="fade", exit_s=0.3,
           hits=s.cues.bars_in(a + 0.6, drop), amp=k, z=3)
    tk = 2 * k
    ty = Y(40)
    s.show(art(s, "thermo", tk), a + 0.5, drop, CX - 4, ty, enter="bottom", enter_s=0.5, exit=None, z=20,
           hits=s.cues.bars_in(a + 1.2, drop - 0.4), amp=1)
    s.pic(art(s, "thermo_cold", tk), drop, b, CX - 4, ty, fade_out=0.4, z=20)
    s.ring(drop, CX - 4, ty, ICE, r=18, width=2, dur=0.6)
    snowfall(s, drop, b, 0, s.W, n=10, scale=k, bottom=g, seed=2)
    return a, b


def surf(s, a, b):
    k = big(s)
    s.pic(sky(s, "sd_dusk", (40, 30, 120), (255, 130, 80)), a, b, s.W / 2, s.H / 2, fade_in=0.8, fade_out=0.4, z=1)
    g = shore(s, a, b, fade_in=0.5)
    span = b - a
    n = 2 if span > 14 else 1
    for i in range(n):
        t0 = a + 0.5 + i * span / n
        t1 = t0 + span / n - 1.0
        surfer, wave = art(s, "surfer", k, flip=bool(i % 2)), art(s, "wave", k)
        s.glide(wave, [(t0, CX, Y(6)), (t1, CX, g - 3)], z=19)
        s.glide(surfer, [(t0, CX, Y(6) - 8 * k), (t1, CX, g - 3 - 8 * k)], z=21)
    s.glide(art(s, "box", k), [(b - 4.0, -6, g + 2), (b - 2.5, CX + 6, g + 2), (b, CX + 6, g + 2)], z=22)
    gulls = [art(s, "seagull", k), art(s, "gull2", k)]
    walker(s, gulls, a + 1, a + 7, (s.W + 8, Y(16)), (-8, Y(24)), z=20)
    return a, b


def snowman(s, h):
    k = big(s)
    a, b = h["a"], h["z"]
    s.pic(sky(s, "sd_snowsky", SNOW_TOP, SNOW_BOT), a, b, s.W / 2, s.H / 2, fade_in=0.5, fade_out=0.4, z=1)
    g = shore(s, a, b, snowy=True, fade_in=0.3)
    man = art(s, "snowman", 2 * k if k == 2 else 2)
    mh = s.size(man)[1]
    s.show(man, a + 0.3, b, CX, g - mh / 2 + 3, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4,
           hits=s.cues.beats_in(a + 1.0, b)[::2], amp=k, z=20)
    snowfall(s, a, b, 0, s.W, n=12, scale=k, bottom=g, seed=3)
    for n, t in enumerate(h["snow"]):
        s.show(s.word("SNOW", (WHITE, GOLD)[n % 2], font=6, shade=(RED, GREEN)[n % 2]), t, t + 1.0, CX, Y(10),
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for t in h["diego"]:
        s.show(art(s, "heart", 2 * k), t, t + 1.2, CX, Y(26), enter="pop", enter_s=0.15, exit="fade", exit_s=0.3,
               z=29)
    return a, b


def finale(s, h):
    k = big(s)
    c = s.cues
    a = h["a"]
    end = c.duration - 0.1
    s.wash(a, end, (6, 4, 18), z=0, fade_in=0.5)
    g = shore(s, a, end, snowy=True, fade_in=0.5)
    s.show(art(s, "star", k), a, end, CX, Y(7), enter="pop", exit="fade", exit_s=1.2, z=26)
    palm(s, a, end - 1.0, 7, g + 2, 1)
    man = art(s, "snowman", k)
    s.show(man, a + 0.5, end, s.W - 5 * k - 1, g - s.size(man)[1] / 2 + 1, enter="bottom", enter_s=0.5, exit="fade",
           exit_s=1.0, hits=c.beats_in(a + 1, end)[::2], amp=k, z=22)
    for n, t in enumerate(h["snow"]):
        s.show(s.word("SNOW", (RED, GREEN, GOLD)[n % 3], font=6, shade=DEEP), t, t + 1.0, CX, Y(22),
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for t in h["diego"]:
        s.show(art(s, "heart", 2 * k), t, t + 1.4, CX, Y(36), enter="pop", enter_s=0.15, exit="fade", exit_s=0.3,
               z=29)
    snowfall(s, a, end, 0, s.W, n=8, scale=k, bottom=g, seed=4)
    s.twinkle(a, end, (WHITE, GOLD, RED, GREEN), count=18, z=4)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    w = [sunny(s, 0.4, ch[0]["a"]), first_snow(s, ch[0])]
    if len(ch) > 1:
        w.append(thermometer(s, ch[0]["z"], ch[1]["a"]))      # ch[1] itself: shaders + tree_layers
    for i in range(2, len(ch)):
        gap = (ch[i - 1]["z"], ch[i]["a"])
        if gap[1] - gap[0] > 4:
            w.append(surf(s, *gap))
        w.append(finale(s, ch[i]) if i == len(ch) - 1 else snowman(s, ch[i]))
    if len(ch) == 2:
        w.append(finale(s, ch[1]))
    s.windows = sorted(w)
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
