"""Fast Car - dual story on Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the couple.

    python matrix_scenes.py stories/scenes/fastcar_minis.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Matrix-mini-left,Matrix-mini-right" --out ...

He (purple cap, guitar) is in the left window, she (red top) in the right; the wall between them is the gap.
  verse 1  he strums on the beats, she sways; on 'plan' a map floats over the wall to her; 'fly' sends a plane across
  choruses they ride: the blue car drives through both windows (left to right, again every 2 bars), the skyline rises
           on 'city lights', hearts cross the wall on 'belonged'
  verse 2  her checkout job (a register in her window, dollars on 'work'), he plays on; on 'shelter' / 'house' a little
           house appears over his head
  bridge   the bar: a beer by him, the bills by her (dollars blow out), hearts ping-pong over the wall
  end      the plane carries them off ('fly ... leave'): it crosses both windows and climbs away under the stars
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import AMBER, GOLD, ICE, NIGHT, RED, WHITE, art, choruses, times  # noqa: E402

PREFIX = "fc_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 4
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
        s.on(m).twinkle(0, end, (WHITE, ICE), count=3, z=2)
    him, her, guitar = art(s, "him"), art(s, "her"), art(s, "guitar")
    hx, sx = lx - 2, rx + 2

    def people(a, b, him_hits, her_hits):
        if b - a < 0.3:
            return
        s.show(him, a, b, hx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=him_hits, amp=1, z=20)
        s.show(guitar, a, b, hx + 2, y + 2, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=him_hits, amp=1,
               z=21)
        s.show(her, a, b, sx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=her_hits, amp=1, z=20)

    fly_t = times(s, "fly")[-1]
    marks = [0.6] + [t for h in ch for t in (h["a"], h["z"])] + [fly_t]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if i % 2 == 0:                                   # verses: the two of them
            people(a, b, c.beats_in(a + 0.5, b), c.bars_in(a + 0.5, b))
            k = i // 2
            if k == 0:
                for t in times(s, "plan", a, b):
                    s.glide(art(s, "map"), [(t, hx + 6, y - 10), (t + 1.2, (lx + rx) / 2, y - 14),
                                            (t + 2.4, sx - 5, y - 10), (t + 4.0, sx - 5, y - 10)], z=24)
                for t in times(s, "fly", a, b):
                    s.glide(art(s, "plane"), [(t, lx - 16, ly - 7), (t + 3.0, rx + 16, ly - 9)], z=24)
            elif k == 1:                                 # her checkout job, the house
                s.pic(art(s, "register"), a + 0.4, b - 0.3, sx + 7, y + 3, fade_in=0.4, z=22)
                for t in times(s, "work", a, b) + times(s, "checkout", a, b) + times(s, "job", a, b):
                    s.glide(art(s, "dollar"), [(t, sx + 7, y - 2), (t + 1.6, sx + 8, y - 14)], z=24)
                for t in times(s, "shelter", a, b) + times(s, "house", a, b)[:1]:
                    s.show(art(s, "house"), t, min(t + 4, b), hx, ly - 6, enter="top", exit="fade", z=24)
            elif k == 2:                                 # the bar and the bills
                s.pic(art(s, "beer"), a + 0.4, b - 0.3, hx + 8, y + 4, fade_in=0.4, z=22)
                for t in c.bars_in(a + 1, b - 1)[::2]:
                    s.glide(art(s, "dollar"), [(t, sx + 6, y), (t + 1.6, sx + 9, y - 14)], z=24)
                bars = c.bars_in(a + 1, b - 1)[::2]
                for j, (p, q) in enumerate(zip(bars, bars[1:])):
                    xa, xb = (hx + 6, sx - 6) if j % 2 == 0 else (sx - 6, hx + 6)
                    s.glide(art(s, "heart_s"), [(p, xa, y - 9), ((p + q) / 2, (xa + xb) / 2, y - 16), (q, xb, y - 9)], z=24)
        else:                                            # chorus: the ride
            h = ch[i // 2]
            car = art(s, "car_side")
            runs = [a] + c.bars_in(a + 0.5, b)[1::2]
            for p, q in zip(runs, runs[1:] + [b]):
                if q - p > 0.5:
                    s.glide(car, [(p, lx - 18, y + 1), (q, rx + 18, y + 1)], z=20)
            road = s.drawn("mini_road", 25, 2, lambda d, im: d.rectangle([0, 0, 24, 1], fill=(40, 40, 50, 255)))
            for x in (lx, rx):
                s.pic(road, a, b, x, y + 6, fade_in=0.3, fade_out=0.3, z=10)
            for x in (lx, rx):
                s.show(art(s, "skyline_s"), h["city"], b, x, ly - 4, enter="bottom", enter_s=0.8, exit="fade", z=8)
            for m in (L, R):
                s.on(m).twinkle(h["city"], h["city"] + 3, (GOLD, WHITE, AMBER), count=10, z=4)
            s.glide(art(s, "heart"), [(h["belong"], lx + 4, y - 6), (h["belong"] + 1.2, (lx + rx) / 2, y - 14),
                                      (h["belong"] + 2.4, rx - 4, y - 6)], z=25)
            s.ring(h["belong"] + 2.4, rx - 4, y - 6, RED, r=10, width=2, dur=0.5)
    # the end: they fly away
    plane = art(s, "plane", 2)
    s.glide(plane, [(fly_t, lx - 20, y - 2), (fly_t + 4.0, (lx + rx) / 2, y - 6), (end - 1.0, rx + 4, ly - 10),
                    (end, rx + 30, ly - 16)], z=26)
    for m in (L, R):
        s.on(m).twinkle(fly_t, end, (WHITE, GOLD, ICE), count=8, z=4)
    s.ring(fly_t + 4.0, (lx + rx) / 2, y - 6, GOLD, r=16, width=2, dur=0.8)
