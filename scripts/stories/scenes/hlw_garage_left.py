"""'This Is Halloween' - Matrix Garage Left (48x27, --overlay over the native layers; the film clip plays on Garage
Right).

    python matrix_scenes.py stories/scenes/hlw_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

  verses / pre   Halloween Town at night: crooked rooftops and the town hall against a purple sky, the moon; the
                 windows flicker orange on the beats, a bat flits over now and then
  hook runs      from the start of each hook run: HALLOWEEN in orange / purple rises out of the grave grass, ghosts swirl
                 round it, a toxic-green ring on each 'scream'
  start / end    a title card: THIS IS / HALLOWEEN with a little jack-o'-lantern, purple sparkle (first 4.5 s and the
                 last 4.5 s)
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import (GHOST, MOONY, ORANGE, PURPLE, TOXIC, WHITE, art, choruses, verses)  # noqa: E402

PREFIX = "hlw_garage_left"


def town(s, W, H, phase):
    """Halloween Town skyline; `phase` 0/1 swaps which windows are lit."""
    def draw(d, im):
        for y in range(H):                                                           # purple night sky
            f = y / (H - 1)
            d.line([(0, y), (W - 1, y)], fill=(int(30 + 40 * f), int(6 + 14 * f), int(60 + 60 * f), 255))
        d.ellipse([W - 13, 2, W - 4, 11], fill=MOONY + (255,))                       # the moon
        d.point((W - 9, 5), fill=(200, 160, 30, 255))
        roof = (84, 70, 110, 255)
        houses = [(0, 9, 13), (8, 7, 10), (14, 12, 16), (27, 8, 12), (34, 10, 9), (43, 5, 13)]
        for k, (x0, w, h) in enumerate(houses):
            top = H - h
            d.rectangle([x0, top, x0 + w - 1, H - 1], fill=roof)
            d.polygon([(x0 - 1, top), (x0 + w // 2 + (k % 2), top - 5 + (k % 3)), (x0 + w, top)], fill=roof)
            for yy in range(top + 2, H - 2, 3):
                for xx in range(x0 + 1, x0 + w - 1, 3):
                    lit = ((xx + yy) // 3 + phase + k) % 3 != 0
                    d.point((xx, yy), fill=(ORANGE if lit else (60, 30, 20)) + (255,))
        d.rectangle([20, H - 16, 23, H - 13], fill=(84, 70, 110, 255))               # town hall spire
        d.polygon([(19, H - 16), (21, H - 22), (24, H - 16)], fill=PURPLE + (255,))
        for x in range(W):                                                            # grave grass
            d.line([(x, H - 1 - (x % 3 == 1)), (x, H - 1)], fill=((40, 130, 20) if x % 2 else TOXIC) + (255,))
    return s.drawn(f"hlw_town{W}x{H}p{phase}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    frames = [town(s, W, H, p) for p in range(2)]
    bt = art(s, "bat2", 1)
    bw, _ = s.size(bt)
    for a, b in verses(s):
        a, b = max(a, 4.9), b - 0.1
        if b - a < 2:
            continue
        marks = [a] + c.beats_in(a + 0.3, b - 0.3) + [b]
        for k, (p, q) in enumerate(zip(marks, marks[1:])):
            fi, fo = (0.4 if p == a else 0), (0.4 if q == b else 0)
            s.pic(frames[k % 2], p, q, W / 2, H / 2, fade_in=fi, fade_out=fo, z=10)
        for j in range(int((b - a) / 5)):
            t0 = a + 1 + j * 5
            s.glide(bt, [(t0, -bw, 5 + j % 3), (t0 + 2.4, W + bw, 3 + j % 4)], z=12)
        wins.append((a, b))
    gh = art(s, "ghost", 1)
    for k, h in enumerate(choruses(s)):
        t = h["a"] + 0.05
        b = min(t + 5.0, h["z"] - 0.1)
        if any(not (b <= p or t >= q) for p, q in wins):
            continue
        bg = s.drawn(f"hlw_gnight{W}x{H}", W, H, lambda d, im: [d.line([(0, y), (W - 1, y)], fill=(
            int(20 + 30 * y / H), 4, int(40 + 50 * y / H), 255)) for y in range(H)])
        s.pic(bg, t, b, W / 2, H / 2, fade_in=0.3, fade_out=0.4, z=10)
        word = s.word("HALLOWEEN", (ORANGE, MOONY)[k % 2], font=6, shade=(PURPLE, TOXIC)[k % 2])
        ww, wh = s.size(word)
        s.glide(word, [(t, W / 2, H + wh / 2), (t + 0.6, W / 2, H / 2 + 2)], z=14)
        s.pic(word, t + 0.6, b, W / 2, H / 2 + 2, fade_out=0.4, z=14)
        pts = []
        for j in range(13):
            f = j / 12
            ang = 2 * math.pi * f * 1.2 + k
            pts.append((t + f * (b - t), W / 2 + 18 * math.cos(ang), H / 2 + 7 * math.sin(ang)))
        s.glide(gh, pts, z=12)       # behind the word
        for sc in h["scream"]:
            if t <= sc <= b:
                s.ring(sc, W / 2, H / 2, TOXIC, r=30, width=2, dur=0.7, z=16)
        wins.append((t, b))
    # the title card at the start and the end
    panel = s.drawn(f"hlw_titlepanel{W}x{H}", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1],
                                                                            fill=(16, 4, 26, 255)))
    w1 = s.word("THIS IS", WHITE, font=5)
    w2 = s.word("HALLOWEEN", ORANGE, font=6, shade=PURPLE)
    w1w, w1h = s.size(w1)
    w2w, w2h = s.size(w2)
    pk = art(s, "pumpkin", 1)
    for a, b in ((0.3, 4.8), (c.duration - 4.6, c.duration - 0.1)):
        s.pic(panel, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.4, z=30)
        s.show(w1, a + 0.3, b, W / 2, 4, enter="top", exit="fade", z=32)
        s.show(w2, a + 0.7, b, W / 2, 12, enter="pop", exit="fade", z=32)
        s.show(pk, a + 1.2, b, W / 2, H - 6, enter="bottom", exit="fade", z=32)
        s.twinkle(a + 0.4, b, (PURPLE, GHOST), count=6, steps=25, z=31)
        s.ring(a + 0.7, W / 2, 12, ORANGE, r=30, width=2, dur=0.8, z=33)
        wins.append((a, b))
    s.windows = wins
