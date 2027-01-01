"""One More Time - caution tape along the eaves (--overlay on Eaves - Icicles, 172x16; user 2026-12-18).

    python matrix_scenes.py stories/scenes/omt_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ
    (fit_story_pictures.py then needs --size "Eaves - Icicles=172x16")

  every vest landing   a length of yellow / black caution tape races along the eave line, left to right
                       (the sweater: red / green / white tape)
  the build            the whole eave line is caution tape, crawling along - faster each 4 bars
Everything else is left to the base build's icicle looks.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import BEAT, BUILD, HIVIS, throw_plan  # noqa: E402
from omt_worker import pin  # noqa: E402

PREFIX = "omt_icicles"
BLACK = (14, 14, 14)
TAPE_H = 4


def tape(s, w, phase, cols=(HIVIS, BLACK), name="y"):
    def draw(d, im):
        for x in range(w):
            for y in range(TAPE_H):
                col = cols[((x + y + phase) // 3) % len(cols)]
                d.point((x, y), fill=col + (255,))
        pin(im)
    return s.drawn(f"omt_tape_{name}{w}_{phase}", w, TAPE_H, draw)


def build(s):
    c = s.cues
    W = s.W
    y = TAPE_H / 2
    for t, _, new in throw_plan(s):
        land = t + BEAT + 0.75
        cols = ((210, 16, 30), (24, 150, 60), (250, 250, 250)) if new == "sweater" else (HIVIS, BLACK)
        name = "x" if new == "sweater" else "y"
        seg = tape(s, 48, 0, cols, name)
        s.pic(seg, land, land + 1.3, -24, y, to=(W + 24, y), z=40)
    # the build: the eave line is caution tape, crawling - one step per 1/2, 1/4, 1/8 beat
    a, b = BUILD
    bars = c.bars_in(a, b)
    t, n = a, 0
    while t < b - 0.01:
        i = sum(1 for x in bars if x <= t)
        left = len(bars) - i
        dt = BEAT / 2 if left > 8 else (BEAT / 4 if left > 4 else BEAT / 8)
        s.pic(tape(s, W, (-n) % 6), t, min(b, t + dt), W / 2, y, fade_in=1.0 if n == 0 else 0, z=35)
        t += dt
        n += 1
    s.windows = [(0.0, 0.0)]
