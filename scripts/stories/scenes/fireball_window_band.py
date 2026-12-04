"""Pitbull 'Fireball' - right upper window (Window Frame-Upper-3 Matrix, 17x27): the band.

    python matrix_scenes.py stories/scenes/fireball_window_band.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...

Verses: the band's acoustic guitar (from the video) rocking on the bars, gold notes floating up on the beats.
Hooks: the guitar is on fire - flames lick up both sides on the beats, sparks rise, a ring on each 'fireball'.
Variety (user: windows switch scene in verse 2 and the bridge): verse 2 a crystal chandelier swaying, gold sparkle;
the bridge 'taking it down': the chandelier drops a step on each 'down'. The end: the guitar fades under a gold star.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402

PREFIX = "fb_window_band"
CX = 8


def guitar(s, a, b, hits=()):
    s.show(art(s, "guitar"), a, b, CX + 0.5, 15, enter="fade", enter_s=0.4, exit="fade", exit_s=0.4, hits=hits,
           amp=1, z=20)


def notes(s, a, b):
    for k, t in enumerate(s.cues.beats_in(a, b - 1.6)[::2]):
        x = CX + (-5, 5, -4, 4)[k % 4]
        s.glide(art(s, "note"), [(t, x, 14), (t + 1.6, x + (1, -1)[k % 2], -3)], z=24)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0)
    for i, (a, b) in enumerate(vs):
        if i == 1:                       # verse 2: the chandelier
            s.show(art(s, "chandelier"), a, b, CX + 0.5, 6, enter="top", enter_s=0.6, exit="fade", exit_s=0.4,
                   hits=c.bars_in(a + 0.5, b), amp=1, z=20)
            s.twinkle(a, b, (GOLD, CREAM, WHITE), count=8, z=4)
        elif i == 3:                     # bridge 'taking it down': the chandelier drops a step per 'down'
            downs = times(s, "down", a, b)
            pts = [(a, CX + 0.5, 4)]
            for k, t in enumerate(downs):
                pts += [(t - 0.05, CX + 0.5, pts[-1][2]), (t + 0.2, CX + 0.5, 4 + (k + 1) * 14 / max(1, len(downs)))]
            pts.append((b, CX + 0.5, pts[-1][2]))
            pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
            s.glide(art(s, "chandelier"), pts, z=20)
            for t in downs:
                s.ring(t, CX, 22, (GOLD, EMBER)[int(t) % 2], r=10, width=2, dur=0.4)
            s.twinkle(a, b, (GOLD, WHITE), count=6, z=4)
        else:
            guitar(s, a, b, c.bars_in(a + 0.5, b))
            notes(s, a, b)
    for h in ch:
        a, b = h["a"], h["z"]
        guitar(s, a, b, c.bars_in(a + 0.5, b)[::2])
        fl = [art(s, "flame"), art(s, "flame2")]
        beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
        for i, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(fl[i % 2], p, q, 3, 21 - (i % 2), z=22)
            s.pic(fl[(i + 1) % 2], p, q, 14, 21 - ((i + 1) % 2), z=22)
        spark = s.drawn("spark", 1, 1, lambda d, im: d.point((0, 0), fill=GOLD + (255,)))
        for k, t in enumerate(c.beats_in(a, b - 1.0)):
            x = (2, 15, 4, 13, 8)[k % 5]
            s.glide(spark, [(t, x, 20), (t + 1.0, x, 2)], z=24)
        for t in h["balls"]:
            s.ring(t, CX, 13, (RED, GOLD, GREEN)[int(t) % 3], r=14, width=2, dur=0.6)
            s.wash(t, t + 0.2, EMBER, z=5, fade_out=0.15)
    t = vs[-1][0]
    s.show(art(s, "star"), t, end, CX + 0.5, 4, enter="top", enter_s=0.8, exit="fade", exit_s=1.5, z=26)
    s.windows = [(0.0, end)]
