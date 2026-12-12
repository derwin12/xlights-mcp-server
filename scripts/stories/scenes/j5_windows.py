"""Jackson 5 'Santa Claus Is Coming To Town' - the upper windows and Matrix Seeds, each one place that changes as
Santa gets closer (not an item parade like Meet Me Next Christmas).

    python matrix_scenes.py stories/scenes/j5_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/j5_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/j5_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

  Upper-1  the chimney on a snowy roof under the night sky, smoke curling up; on each 'town' Santa's hat drops down it
           (a puff of white); the backdrop deepens part by part
  Upper-3  the night window: a moon, twinkling stars, snow; a shooting star on each 'santa', the sleigh crosses the
           moon on each run's last 'town'
  Seeds    the town: a skyline whose windows light up a few more on every title line ('coming to town'), snow on the
           street, a tree in the square; the sleigh lands on the rooftops at the end of each run
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from j5_common import ICEP, PARTS, SNOW, WHITE, art, choruses, fit, lines, sky, snowfield, times  # noqa: E402

PREFIX = "j5_windows"
NIGHTS = [((20, 50, 150), (90, 160, 240)), ((10, 70, 160), (80, 190, 240)), ((40, 30, 140), (130, 110, 240)),
          ((30, 60, 170), (150, 180, 250))]


def model(s):
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Seeds"


def chimney(s, w, h):
    def draw(d, im):
        d.rectangle([0, 3, w - 1, h - 1], fill=(130, 44, 36, 255))                       # brick stack
        for y in range(5, h, 3):
            d.line([(0, y), (w - 1, y)], fill=(96, 30, 26, 255))
            off = 0 if (y // 3) % 2 else 2
            for x in range(off, w, 4):
                d.point((x, y + 1), fill=(96, 30, 26, 255))
        d.rectangle([0, 0, w - 1, 2], fill=SNOW + (255,))                                 # snow cap
    return s.drawn(f"j5_chim{w}x{h}", w, h, draw)


def roof(s, w, h):
    def draw(d, im):
        for y in range(h):
            d.line([(0, y), (w - 1, y)], fill=(70, 40, 60, 255) if y > 1 else SNOW + (255,))
    return s.drawn(f"j5_roof{w}x{h}", w, h, draw)


def town(s, w, h, lit, seed=5):
    """Night skyline; `lit` = how many of its windows are on (they come on in a fixed random order)."""
    rnd = random.Random(seed)
    blocks, wins = [], []
    x = 0
    while x < w:
        bw, bh = rnd.randint(4, 7), rnd.randint(h // 2, h)
        blocks.append((x, bw, bh))
        for yy in range(h - bh + 2, h - 1, 2):
            for xx in range(x + 1, x + bw - 1, 2):
                wins.append((xx, yy))
        x += bw + rnd.randint(0, 1)
    rnd.shuffle(wins)
    on = set(wins[:lit])

    def draw(d, im):
        for x0, bw, bh in blocks:
            d.rectangle([x0, h - bh, x0 + bw - 1, h - 1], fill=(26, 22, 74, 255))
            d.line([(x0, h - bh), (x0 + bw - 1, h - bh)], fill=SNOW + (255,))           # snow on the roofs
        for xx, yy in wins:
            d.point((xx, yy), fill=((255, 214, 120) if (xx, yy) in on else (40, 36, 96)) + (255,))
    return s.drawn(f"j5_town{w}x{h}l{lit}", w, h, draw), len(wins)


def build(s):
    m = model(s)
    W, H = s.W, s.H
    c = s.cues
    end = c.duration - 0.3
    hooks = choruses(s)
    for n, (name, (a, b)) in enumerate(PARTS):
        b = min(b, end)
        if b - a < 1.0:
            continue
        s.pic(sky(s, f"j5_w{n % 4}", *NIGHTS[n % 4]), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    s.twinkle(0.3, end, (ICEP, WHITE), count=max(3, W // 5), steps=50, z=2)

    if "Upper-1" in m:
        rf = roof(s, W, 5)
        s.pic(rf, 0.3, end, W / 2, H - 2.5, fade_in=0.5, fade_out=0.5, z=3)
        cw, ch = W - 5, 12
        ck = chimney(s, cw, ch)
        cy = H - 5 - ch / 2
        s.pic(ck, 0.3, end, W / 2, cy, fade_in=0.5, fade_out=0.5, z=6)
        puff = s.drawn("j5_puff", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=(170, 176, 200, 255)))
        t, k = 0.6, 0                                        # smoke curls up all song
        while t < end - 2:
            x = W / 2 + (-1, 1)[k % 2]
            s.glide(puff, [(t, x, cy - ch / 2 - 1), (t + 1.2, x + (2, -2)[k % 2], 8), (t + 2.0, x, -2)], z=4)
            t += 0.9
            k += 1
        hat = art(s, "santahat", 1)
        hw, hh = s.size(hat)
        for a, b, t in lines(s):                             # Santa's hat drops down the chimney on 'town'
            s.glide(hat, [(t - 0.6, W / 2, -hh), (t - 0.1, W / 2, cy - ch / 2 - hh / 2 + 1),
                          (t + 0.3, W / 2, cy - ch / 2 + hh / 2)], z=5)
            s.ring(t + 0.3, W / 2, cy - ch / 2, WHITE, r=W * 0.6, width=1, dur=0.5)
    elif "Upper-3" in m:
        mn = fit(s, "moon", W * 0.5)
        mw, mh = s.size(mn)
        my = H * 0.3
        s.pic(mn, 0.3, end, W / 2, my, fade_in=0.6, fade_out=0.6, z=3)
        s.snow(0.3, end, count=3, speed=5, z=6)
        dot = s.drawn("j5_shoot", 1, 1, lambda d, im: d.point((0, 0), fill=WHITE + (255,)))
        for k, t in enumerate(times(s, "santa")):
            x0 = (W + 2, -2)[k % 2]
            x1 = (-2, W + 2)[k % 2]
            for j in range(4):
                s.glide(dot, [(t + j * 0.04, x0, 3 + j * 0.3), (t + 0.7 + j * 0.04, x1, 12 + j * 0.3)], z=8)
        team = art(s, "santasleigh", 1)
        tw, th = s.size(team)
        for h in hooks:
            if h["town"]:
                t = h["town"][-1]
                s.glide(team, [(t - 1.0, -tw / 2, my + 2), (t + 1.2, W + tw / 2, my - 4)], z=9)
    else:
        th_ = int(H * 0.5)
        ls = lines(s)
        _, nwin = town(s, W, th_, 0)
        steps = [0] + [round(nwin * (k + 1) / len(ls)) for k in range(len(ls))]
        times_ = [0.3] + [t for _, _, t in ls] + [end]
        ty = H - 4 - th_ / 2
        for k, (a, b) in enumerate(zip(times_, times_[1:])):
            key, _ = town(s, W, th_, steps[k])
            s.pic(key, a, b, W / 2, ty, fade_in=0.4 if k == 0 else 0, fade_out=0.4 if b == end else 0, z=4)
        s.pic(snowfield(s, "j5_wsnow", rows=4), 0.3, end, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=5)
        tree = art(s, "pine", 1)
        _, trh = s.size(tree)
        s.pic(tree, 0.3, end, W / 2, H - 3 - trh / 2, fade_in=0.4, fade_out=0.4, z=6)
        s.snow(0.3, end, count=4, speed=6, z=7)
        team = art(s, "santasleigh", 1)
        tw, th = s.size(team)
        for h in hooks:                                      # the sleigh lands on the rooftops
            if not h["town"]:
                continue
            t = h["town"][-1]
            land = H - 4 - th_ - th / 2 + 2
            s.glide(team, [(t - 1.6, W + tw / 2, 2), (t, W / 2 + 2, land), (t + 1.0, W / 2 + 2, land),
                           (t + 2.2, -tw / 2, 1)], z=10)
    s.windows = [(0.0, c.duration)]
