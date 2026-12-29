"""One More Time - Matrix - 2R (48x32): the crew joins in. (Matrix - 1L carries the worker's singing face.)

    python matrix_scenes.py stories/scenes/omt_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

A building site at night (girders, a work lamp). One small worker dances from the groove; every vest throw on the
garage brings ONE MORE worker into the line (up to five), each a half step behind the last, each in his own
vest. CELEBRATE pops across the top on the sung word. Breakdown: snow, the crew sways. Final: all in gold sequins,
confetti; a bow at the end.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import (BEAT, BREAKDOWN, END, FILTERED, GOLD, GREEN, GROOVE, HIVIS, HOOKS, ORANGE, PINK, RED,  # noqa: E402
                        STAGE, WHITE, dance, throws, times, worker_key)
from omt_worker import pin  # noqa: E402

PREFIX = "omt_2r"
CREW_VESTS = ["lime", "orange", "pink", "green", "red"]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    h = 16
    floor = H - 2
    y = floor - h / 2
    s.wash(0, end, STAGE, z=0, fade_in=1.0, fade_out=1.0)

    def site(d, im):
        g = (70, 70, 85, 255)
        for x in (4, W - 5):
            d.line([x, 3, x, floor], fill=g)
        for yy in (3, 11):
            d.line([4, yy, W - 5, yy], fill=g)
        for x0 in range(4, W - 8, 8):
            d.line([x0, 3, x0 + 8, 11], fill=(45, 45, 58, 255))
        d.rectangle([0, floor + 1, W - 1, H - 1], fill=(40, 40, 50, 255))
        pin(im)

    bg = s.drawn(f"omt_site{W}x{H}", W, H, site)
    s.pic(bg, GROOVE[0] - 2, end, W / 2, H / 2, fade_in=1.5, fade_out=1.0, z=2)
    lamp = s.drawn("omt_worklamp", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=ORANGE + (255,)))
    for t in c.bars_in(GROOVE[0], end):
        s.pic(lamp, t, t + BEAT * 2, W - 5, 2, z=6)

    # the line: slot positions, joining order from the middle outwards
    slots = [W / 2, W / 2 - 9, W / 2 + 9, W / 2 - 18, W / 2 + 18]
    joins = [GROOVE[0]] + throws(s)[:4]
    final = HOOKS[-1][0]
    for i, (x, t0) in enumerate(zip(slots, joins)):
        t0 = c.beat_after(t0 + 2 * BEAT) if i else t0
        # walk in from the nearer edge for one bar, then dance
        side = -1 if x < W / 2 else 1
        x_in = W + 6 if side > 0 else -6
        if i:
            run = [worker_key(s, ("run1", "run2")[j % 2], h, CREW_VESTS[i], flip=side > 0) for j in range(8)]
            ts = [t0 + j * BEAT / 2 for j in range(9)]
            for j in range(8):
                f0, f1 = j / 8, (j + 1) / 8
                s.pic(run[j], ts[j], ts[j + 1], x_in + (x - x_in) * f0, y, to=(x_in + (x - x_in) * f1, y), z=20)
            t0 = ts[-1]
        dance(s, s, t0, final, x, y, h, vest=CREW_VESTS[i], offset=i % 2, z=20 + i)
        dance(s, s, final, END[0], x, y, h, vest="gold", offset=i % 2, z=20 + i)
        s.pic(worker_key(s, "bow", h, "gold"), END[0], end, x, y, fade_out=1.0, z=20 + i)

    # CELEBRATE across the top
    for n, t in enumerate(times(s, "celebrat")):
        col = (HIVIS, ORANGE, PINK, GREEN, RED)[n % 5] if t < final else (GOLD, WHITE)[n % 2]
        s.show(s.word("CELEBRATE", col, font=5, shade=(30, 10, 40)), t, t + 1.0, W / 2, 7, enter="pop",
               enter_s=0.15, exit="fade", exit_s=0.25, z=40)
    s.snow(BREAKDOWN[0], FILTERED[0] + 8, count=5, speed=8, z=5)
    s.twinkle(final, END[1] - 0.3, (GOLD, WHITE, PINK, HIVIS), count=8, z=4)
    s.windows = [(0.0, end)]
