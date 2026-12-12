"""PAW Patrol Theme - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: a road runs through both
windows and the rescue vehicles cross from one to the other, a new one each song part (original art).

    python matrix_scenes.py stories/scenes/paw_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  hook 1      paw prints walk from the left window to the right, one per word, the paw roundel pops in both on 'double'
  verse       the hovercraft skims across under the sun, a ring in each window on 'bay'
  the team    the helicopter flies across
  roll call   each name pops its emblem, left / right in turn
  hook 2      a vehicle crosses on each 'patrol' (police car, fire truck, police car, fire truck), red / blue siren
              rings on 'trouble'
  hook 3      the digger crawls across, bones pop up in both windows on 'double'
  peak        a big paw (left) on 'big', a small one (right) on 'small'; the fire truck races across on 'roll'
  last hook   the paw roundel in both windows from 'go', rings on each 'patrol'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import (BLUE, CHORUS1, CHORUS2, CHORUS3, FINAL, MINT, PEAK, PUP_COLOURS, PUPS, RED, ROLL,  # noqa: E402
                        SKY, VERSE1, VERSE2, WHITE, YELLOW, art, sky, times)

PREFIX = "paw_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACKS = [((30, 110, 220), (150, 210, 240)), ((0, 40, 120), (60, 150, 220))]


def road(st):
    def draw(d, im):
        d.rectangle([0, 0, st.W - 1, 3], fill=(90, 95, 110, 255))
        for x in range(1, st.W, 5):
            d.line([(x, 2), (x + 1, 2)], fill=YELLOW + (255,))
    return st.drawn(f"paw_mroad{st.W}", st.W, 4, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    xl = s.center(L)[0]
    xr = s.center(R)[0]
    ys = s.center(L)[1] - H / 2
    gy = ys + H - 4                      # the road's top on the stage

    marks = [0.3, CHORUS1[0], VERSE1[0], VERSE2[0], ROLL[0], CHORUS2[0], CHORUS3[0], PEAK[0], FINAL[0], end]
    for n, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        for k, st in enumerate(both):
            st.pic(sky(st, f"paw_mb{(n + k) % 2}", *BACKS[(n + k) % 2]), a, b, W / 2, H / 2,
                   fade_in=0.5 if a < 1 else 0, fade_out=0.5 if b >= end else 0, z=1)
            st.pic(road(st), a, b, W / 2, H - 2, fade_in=0.5 if a < 1 else 0, fade_out=0.5 if b >= end else 0, z=2)

    def cross(name, t0, t1, flip=False, y=None, z=10):
        key = art(s, name, 1, flip=flip)
        w, h = s.size(key)
        yy = gy - h / 2 if y is None else y
        x0, x1 = (-w, SW + w) if not flip else (SW + w, -w)
        s.glide(key, [(t0, x0, yy), (t1, x1, yy)], z=z)

    # hook 1: paw prints walk across, the roundel on 'double'
    a, b = CHORUS1
    steps = sorted(times(s, "paw", a, b) + times(s, "patrol", a, b))
    dbl = (times(s, "double", a, b) or [b - 1.0])[0]
    for j, t in enumerate(steps):
        pw = art(s, "paw", 1, recolor={"W": "RBYG"[j % 4]})
        x = xl - 6 + j * (xr - xl + 12) / max(1, len(steps) - 1)
        s.pic(pw, t - 0.05, dbl, x, gy - 6 - (j % 2) * 3, fade_out=0.2, z=8)
    for st in both:
        st.show(art(st, "badge_paw", 1), dbl - 0.1, b + 0.2, W / 2, H / 2 - 2, enter="pop", enter_s=0.2,
                exit="fade", z=12)
        st.ring(dbl, W / 2, H / 2 - 2, SKY, r=W, width=1, dur=0.6, z=14)

    # verse: the hovercraft, a sun, rings on 'bay'
    a, b = VERSE1
    for st in both:
        st.show(art(st, "sun", 1), a + 0.2, b, W - 6, 6, enter="fade", exit="fade", z=4)
    cross("hovercraft", a + 0.3, b - 0.2)
    for t in times(s, "bay", a, b):
        for st in both:
            st.ring(t, W / 2, H / 2, MINT, r=W * 0.8, width=1, dur=0.6, z=14)

    # the team: the helicopter flies over
    a, b = VERSE2[0], ROLL[0]
    cross("copter", a + 0.2, b - 0.1, flip=True, y=ys + 7)

    # roll call: emblems left / right in turn
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    for j, (t, name) in enumerate(calls):
        t1 = calls[j + 2][0] if j + 2 < len(calls) else ROLL[1] + 0.3
        st = both[j % 2]
        st.show(art(st, PUPS[name], 1), t - 0.05, t1, W / 2, H / 2 - 2, enter="pop", enter_s=0.12, exit=None, z=12 + j)
        st.ring(t, W / 2, H / 2 - 2, PUP_COLOURS[name], r=W, width=1, dur=0.5, z=20)

    # hook 2: a vehicle per 'patrol'; siren rings on 'trouble'
    a, b = CHORUS2
    for j, t in enumerate(times(s, "patrol", a, b)):
        cross(("policecar", "firetruck")[j % 2], t - 0.4, t + 1.6, flip=bool(j % 2), z=10 + j)
    for t in times(s, "trouble", a, b):
        for k, st in enumerate(both):
            st.ring(t + 0.1 * k, W / 2, H / 2, (RED, BLUE)[k], r=W, width=2, dur=0.6, z=20)

    # hook 3: the digger, bones on 'double'
    a, b = CHORUS3
    cross("dozer", a + 0.1, b - 0.1)
    dbl = (times(s, "double", a, b) or [b - 1.0])[0]
    for st in both:
        st.show(art(st, "bone", 1), dbl, b, W / 2, 7, enter="bottom", exit="fade", hits=c.beats_in(dbl, b), z=12)

    # peak: big paw / small paw / fire truck on 'roll'
    a, b = PEAK
    bg = (times(s, "big", a, b) or [a + 0.8])[0]
    sm = (times(s, "small", a, b) or [bg + 1.0])[0]
    rl = (times(s, "roll", a, b) or [b - 0.8])[0]
    sl.show(art(sl, "paw", 2, recolor={"W": "R"}), bg - 0.05, rl, W / 2, H / 2 - 2, enter="pop", exit="fade", z=12)
    sr.show(art(sr, "paw", 1, recolor={"W": "Y"}), sm - 0.05, rl, W / 2, H / 2 - 1, enter="pop", exit="fade", z=12)
    cross("firetruck", rl - 0.3, b + 0.4, z=14)

    # last hook: the roundel in both from 'go', rings on 'patrol'
    a, b = FINAL
    go = (times(s, "go", a, b) or [a + 0.6])[0]
    for st in both:
        st.show(art(st, "badge_paw", 1), go - 0.05, end, W / 2, H / 2 - 2, enter="pop", exit="fade", exit_s=0.6, z=12)
    for t in times(s, "patrol", a, b):
        for k, st in enumerate(both):
            st.ring(t, W / 2, H / 2 - 2, (YELLOW, WHITE)[k], r=W, width=2, dur=0.6, z=20)
