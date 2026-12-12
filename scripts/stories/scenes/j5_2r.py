"""Jackson 5 'Santa Claus Is Coming To Town' - Matrix - 2R (48x32): scenes, no face (user 2026-12-08: one singer for
every part - the kid on 1L sings; "remove the santa singing character"). The video's bright glitter backdrop:

    python matrix_scenes.py stories/scenes/j5_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  hooks     a big present bobs to the beat, a star pops beside it on each 'town'
  verses    a pine tree in the snow, flakes falling
  list      the list book; a tick on 'twice', a heart on 'nice'
  sleeping  a little house under the moon, zzz rising; its windows light on 'awake'
  toys      the toys pop up on their words
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from j5_common import (BRIDGE, ICEP, MAGEN, VERSE2, VERSE3, WHITE, WINTER, art, choruses, first, fit, sky,  # noqa: E402
                       times, verses)

PREFIX = "j5_2r"
BACKS = [((30, 60, 200), (120, 70, 230)), ((60, 30, 190), (40, 150, 240))]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    hooks = choruses(s)
    runs = [(h["a"], h["z"]) for h in hooks]
    marks = sorted({0.2, end} | {x for r in runs for x in r})
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.5:
            continue
        s.pic(sky(s, f"j5_2rb{k % 2}", *BACKS[k % 2]), a, b, W / 2, H / 2, fade_in=0.3 if a < 1 else 0,
              fade_out=0.3 if b >= end else 0, z=1)
        hook = any(abs(a - r[0]) < 0.01 for r in runs)
        s.twinkle(a, b, (WHITE, ICEP, MAGEN), count=14 if hook else 7, steps=20 if hook else 45, z=2)
    cx, cy = W / 2, H / 2
    sleep = first(s, "sleeping", *BRIDGE, 52.6)
    awake = first(s, "awake", *BRIDGE, 55.6)
    gift = fit(s, "gift", 24)
    for a, b in runs:                                        # hooks: the present bobs on the beats
        a, b = max(a, 0.2), min(b, end)
        beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(gift, p, q, cx, cy + 3 + (0 if k % 2 else -2), fade_in=0.2 if p == a else 0,
                  fade_out=0.2 if q == b else 0, z=10)
    busy = [VERSE2, BRIDGE, VERSE3]
    pine = fit(s, "pine", 20)
    for a, b in verses(s):                                   # other verse time: a pine in the snow
        cuts = [a] + [x for r in busy for x in r if a < x < b] + [b]
        for p, q in zip(cuts, cuts[1:]):
            if q - p < 1.0 or any(r[0] <= p < r[1] for r in busy):
                continue
            s.pic(pine, p, q, cx, cy + 2, fade_in=0.3, fade_out=0.3, z=10)
            s.snow(p, q, count=5, speed=6, z=11)
    a0, b0 = BRIDGE                                          # bridge: the house under the moon
    hs = fit(s, "house", 22)
    dark = fit(s, "house", 22, recolor={"Y": "n"})
    s.show(dark, a0 + 0.2, awake, cx, cy + 5, enter="bottom", exit="cut", z=10)
    s.pic(hs, awake, b0 - 0.2, cx, cy + 5, fade_out=0.3, z=10)
    s.show(art(s, "moon", 1), a0 + 0.3, b0 - 0.2, W - 8, 7, enter="fade", exit="fade", z=10)
    for k in range(4):
        t0 = sleep + k * 0.8
        if t0 < awake - 0.4:
            s.glide(art(s, "zzz", 1), [(t0, cx + 6, cy - 3), (t0 + 1.6, cx + 12, 1)], z=12)

    # stars on 'town' in the hooks
    for h in hooks:
        for k, t in enumerate(h["town"]):
            s.show(art(s, "star", 1), t, t + 1.0, (8, W - 8)[k % 2], 9, enter="pop", exit="fade", z=14)

    # the list: he holds up the book; a tick on 'twice', a heart on 'nice'
    a0, b0 = VERSE2
    lst = first(s, "list", a0, b0, 33.2) - 0.2
    nice = first(s, "nice", a0, b0 + 1, 38.0)
    s.show(fit(s, "book", 26), lst, nice + 1.0, cx, cy + 2, enter="bottom", exit="fade", z=13)
    for word, name in (("twice", "tick"), ("nice", "heart")):
        for t in times(s, word, a0, b0 + 1)[:1]:
            s.show(art(s, name, 1), t, nice + 1.0, W - 8, 10, enter="pop", exit="fade", z=14)

    # the toys pop up round him on their words
    a0, b0 = VERSE3
    spots = [(7, 8), (W - 7, 8), (7, H - 7), (W - 7, H - 7), (7, H / 2), (W - 7, H / 2)]
    for k, (word, name) in enumerate((("horn", "horn"), ("drum", "drum"), ("doll", "doll"),
                                      ("elephant", "elephant"), ("boat", "boat"), ("car", "toycar"))):
        for t in times(s, word, a0, b0)[:1]:
            x, y = spots[k]
            s.show(art(s, name, 1), t, b0 - 0.2, x, y, enter="pop", exit="fade", z=14)
    _ = WINTER
    s.windows = [(0.0, c.duration)]
