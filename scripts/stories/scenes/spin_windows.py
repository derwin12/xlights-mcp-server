"""'You Spin Me Round x Big and Chunky' - the two upper windows and Matrix Seeds (one file, the story picks by size).

    python matrix_scenes.py stories/scenes/spin_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/spin_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/spin_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - the disco: a mirror ball turns (sparkle on the beats); 'I want your love' hearts drop out of it;
  hooks: coloured light beams swing from it per beat; the verse: a record spinning instead.
Upper-3 (17x27) - the cover: the orange sunset behind pine silhouettes, the sun sinking over the song; the verse: a palm
  tree on the savanna; hooks: the sky flashes pink / cyan per bar; the end: a lit Christmas pine under a star.
Seeds (28x27) - the watering hole: water at the bottom, the hippo couple bob in it; 'chunky' / 'plumpy' = splashes;
  'love' = hearts float up; 'say my name' = gold rings; penguins slide by on the verse's bars; Santa hat at the end.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import (CREAM, CYAN, DEEP, GOLD, GREEN, NIGHT, ORANGE, PINK, PURPLE, RED, WHITE, art,  # noqa: E402
                         choruses, record, times, verses)

def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


# one prefix per model: matrix_scenes prunes a prefix's unused pictures, so a shared prefix would delete the other
# windows' pictures
PREFIX = "spin_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def flicker(s, keys, a, b, x, y, z=20, every=1):
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1)[::every] + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(keys[i % len(keys)], p, q, x, y, z=z)


def disco(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W / 2
    s.wash(0, end, NIGHT, z=0)
    vs, ch = verses(s), choruses(s)
    for i, (a, b) in enumerate(vs):
        if i == 1:      # the verse: a record spinning
            flicker(s, [record(s, k) for k in range(4)], a, b, cx, 14)
            continue
        s.show(art(s, "disco"), a, b, cx, 6, enter="top", enter_s=0.5, exit="fade", exit_s=0.3, z=20)
        s.twinkle(a, b, (WHITE, CYAN, PINK), count=6, steps=12, z=22)
        for t in times(s, "want", a, b) + times(s, "say", a, b):
            s.glide(art(s, "heart"), [(t, cx + (-3, 3)[int(t) % 2], 9), (t + 1.4, cx + (-3, 3)[int(t) % 2], 30)], z=24)
    for h in ch:
        a, b = h["a"], h["z"]
        s.show(art(s, "disco"), a, b, cx, 6, enter="pop", exit="fade", exit_s=0.3, z=20)
        cols = (PINK, CYAN, GOLD, GREEN, PURPLE)
        for k, t in enumerate(c.beats_in(a, b)):
            x1 = (1, s.W - 2)[k % 2]
            s.morph(t, t + 0.4, ((cx, 9), (cx, 9)), ((x1, 26), (x1, 26)), cols[k % len(cols)], head=2)
        for t in h["rounds"][::2]:
            s.ring(t, cx, 6, WHITE, r=10, width=1, dur=0.4)
    s.windows = [(0.0, end)]


def sunset(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2

    def sky(key, top, bot):
        def draw(d, im):
            for y in range(H):
                f = y / (H - 1)
                col = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
                d.line([(0, y), (W - 1, y)], fill=col + (255,))
        return s.drawn(key, W, H, draw)
    dusk = sky("sky_dusk", (90, 10, 30), (255, 120, 20))
    s.pic(dusk, 0.3, end, cx, H / 2, fade_in=1.0, fade_out=1.5, z=1)
    s.glide(art(s, "sun"), [(0.5, cx, 8), (end - 4, cx, H - 4)], z=3)       # the sun sinks over the song
    for x in (2, 7, 13):
        s.pic(art(s, "pine"), 0.5, end, x, H - 4, fade_in=1.0, z=10)
    s.pic(s.drawn("ground17", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(10, 30, 10, 255))),
          0.5, end, cx, H - 1, z=11)
    vs, ch = verses(s), choruses(s)
    a, b = vs[1]
    s.show(art(s, "palm"), a, b, cx + 2, H - 8, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4, z=12)
    for t in times(s, "hippo", a, b) + times(s, "wild", a, b):
        s.ring(t, cx, H - 8, GOLD, r=10, width=1, dur=0.5)
    for h in ch:
        for k, t in enumerate(c.bars_in(h["a"], h["z"])):
            s.wash(t, t + 0.35, (PINK, CYAN, PURPLE)[k % 3], z=5, fade_out=0.3)
    t = vs[-1][0] - 6
    s.show(art(s, "pine", 2), t, end, cx, H - 8, enter="bottom", exit="fade", exit_s=1.2, z=14)
    s.twinkle(t, end, (RED, GREEN, GOLD, WHITE), count=10, steps=10, z=15)
    s.show(art(s, "star"), t, end, cx, 4, enter="top", exit="fade", exit_s=1.2, z=16)
    s.windows = [(0.0, end)]


def pond(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    wy = H - 6
    s.wash(0, end, NIGHT, z=0)
    water = s.drawn(f"water{W}", W, 7, lambda d, im: (d.rectangle([0, 0, W - 1, 6], fill=(10, 40, 110, 255)),
                                                      [d.point((x, 0), fill=(0, 220, 255, 255)) for x in range(0, W, 3)]))
    s.pic(water, 0.3, end, cx, H - 3.5, fade_in=1, fade_out=1, z=15)
    him, her = art(s, "hippo"), art(s, "hippo_girl", flip=True)
    beats = c.beats_in(0.5, end)
    s.show(him, 0.5, end, 7.5, wy - 3, enter="bottom", enter_s=1.0, exit="fade", exit_s=1.0, hits=beats[::2],
           amp=1, z=12)
    s.show(her, 0.5, end, W - 7.5, wy - 3, enter="bottom", enter_s=1.0, exit="fade", exit_s=1.0, hits=beats[1::2],
           amp=1, z=12)
    for t in times(s, "love", 0, 30):
        s.glide(art(s, "heart"), [(t, cx, wy - 10), (t + 1.2, cx, 0)], z=24)
    for n, t in enumerate(times(s, "chunky") + times(s, "plumpy")):
        s.show(art(s, "splash"), t, t + 0.35, cx + (-7, 7)[n % 2], H - 7, enter="bottom", enter_s=0.08,
               exit="fade", exit_s=0.1, z=18)
    for n, t in enumerate(times(s, "name")):
        s.ring(t, cx, wy - 6, (GOLD, RED, GREEN)[n % 3], r=16, width=2, dur=0.5)
    a, b = verses(s)[1]
    for k, t in enumerate(c.bars_in(a, b)[::2]):
        s.glide(art(s, "penguin"), [(t, -3, 4), (t + 2.5, W + 3, 4)], z=20)
    for t in times(s, "shark"):
        s.glide(art(s, "fin"), [(t, W + 3, H - 6), (t + 1.6, -3, H - 6)], z=16)
    t = end - 6
    s.show(art(s, "santa"), t, end, cx - 6, wy - 12, enter="top", exit="fade", exit_s=1.0, z=13)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        disco(s)
    elif s.W == 17 or "Upper-3" in m:
        sunset(s)
    else:
        pond(s)
