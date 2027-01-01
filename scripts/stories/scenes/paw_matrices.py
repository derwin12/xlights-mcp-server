"""PAW Patrol Theme - Matrix - 2R (48x32, --overlay) as the rescue team's control screen (original art). The singing
face (RescueKid) stays on 1L all song, so 2R carries its own story.

    python matrix_scenes.py stories/scenes/paw_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

  hook 1      the screen boots: a frame draws in, a paw print per 'paw' / 'patrol', the paw roundel on 'double'
  verse       the bay on the screen: sea, sun and the lookout tower; a ring on 'bay'
  the team    six dim emblem slots wait on the screen (3 x 2)
  roll call   each name lights its slot (a ring in its colour)
  hook 2      a road: a vehicle races across on each 'patrol', siren rings on 'trouble'
  hook 3      bones rain, the paw roundel on 'double'
  peak        a big paw on 'big', a small one on 'small', rings rolling out on 'roll'
  last hook   the six emblems pop back one per beat from 'go'; white flash on the last 'patrol'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import (BLUE, CHORUS1, CHORUS2, CHORUS3, FINAL, MINT, PEAK, PUP_BADGES, PUP_COLOURS, PUPS,  # noqa: E402
                        RED, ROLL, SKY, VERSE1, VERSE2, WHITE, YELLOW, art, fit, sky, times)

PREFIX = "paw_mx_2r"
SCREEN = ((4, 16, 44), (10, 40, 90))
DAY = ((40, 120, 220), (150, 210, 240))


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    wins = []

    def back(a, b, cols=SCREEN, key="paw_2rscr"):
        s.pic(sky(s, key, *cols), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=10)
        wins.append((a, b))

    frame = s.drawn(f"paw_2rframe{W}x{H}", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=SKY + (255,)))

    # hook 1
    a, b = 0.3, CHORUS1[1]
    back(a, b)
    s.pic(frame, a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.3, z=12)
    steps = sorted(times(s, "paw", *CHORUS1) + times(s, "patrol", *CHORUS1))
    dbl = (times(s, "double", *CHORUS1) or [b - 1])[0]
    for j, t in enumerate(steps):
        pw = art(s, "paw", 1, recolor={"W": "RBYG"[j % 4]})
        s.pic(pw, t - 0.05, dbl, 8 + j * 10, H - 8 - (j % 2) * 8, fade_out=0.2, z=14)
    s.show(art(s, "badge_paw", 2), dbl - 0.1, b, W / 2, H / 2, enter="pop", exit="fade", z=16)
    s.ring(dbl, W / 2, H / 2, SKY, r=40, width=2, dur=0.7, z=18)

    # verse: the bay
    a, b = VERSE1
    back(a, b, DAY, "paw_2rday")
    wv = art(s, "wave", 1)
    ww, wh = s.size(wv)
    for k in range(3):
        s.pic(wv, a, b, ww / 2 + k * ww, H - wh / 2, fade_in=0.3, fade_out=0.3, z=12)
    s.show(art(s, "sun", 1), a + 0.2, b, 8, 7, enter="fade", exit="fade", z=12)
    tw = fit(s, "lookout", 14)
    _, th = s.size(tw)
    s.show(tw, a + 0.4, b, W - 10, H - wh - th / 2 + 1, enter="bottom", exit="fade", z=13)
    for t in times(s, "bay", a, b):
        s.ring(t, W / 2, H / 2, MINT, r=40, width=2, dur=0.7, z=18)

    # the team + roll call: six slots, each lit on its name
    a, b = VERSE2
    back(a, b)
    s.pic(frame, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=12)
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    slots = [(8 + 16 * (j % 3), 9 + 15 * (j // 3)) for j in range(6)]
    for j, (t, name) in enumerate(calls[:6]):
        x, y = slots[j]
        dim = art(s, PUPS[name], 1, recolor={ch: "K" for ch in "RBYGPOSWyFot"})
        lit = art(s, PUPS[name], 1)
        s.pic(dim, a + 0.4, t, x, y, fade_in=0.4, z=14)
        s.show(lit, t - 0.05, b, x, y, enter="pop", enter_s=0.12, exit="fade", exit_s=0.3, z=15)
        s.ring(t, x, y, PUP_COLOURS[name], r=14, width=1, dur=0.5, z=18)

    # hook 2: the road
    a, b = CHORUS2
    back(a, b, DAY, "paw_2rday")
    rd = s.drawn(f"paw_2rroad{W}", W, 5, lambda d, im: (d.rectangle([0, 0, W - 1, 4], fill=(90, 95, 110, 255)),
                                                        [d.line([(x, 2), (x + 2, 2)], fill=YELLOW + (255,))
                                                         for x in range(1, W, 6)]))
    s.pic(rd, a, b, W / 2, H - 3, fade_in=0.3, fade_out=0.3, z=12)
    for j, t in enumerate(times(s, "patrol", a, b)):
        v = art(s, ("policecar", "firetruck", "dozer", "copter")[j % 4], 1, flip=bool(j % 2))
        vw, vh = s.size(v)
        y = 8 if j % 4 == 3 else H - 5 - vh / 2
        x0, x1 = (-vw / 2, W + vw / 2) if j % 2 == 0 else (W + vw / 2, -vw / 2)
        s.glide(v, [(t - 0.4, x0, y), (t + 1.4, x1, y)], z=14)
    for t in times(s, "trouble", a, b):
        for k, col in enumerate((RED, BLUE, RED)):
            s.ring(t + 0.12 * k, W / 2, H / 2, col, r=40, width=2, dur=0.6, z=18)

    # hook 3: bones and the roundel
    a, b = CHORUS3
    back(a, b)
    bone = art(s, "bone", 1)
    for j in range(12):
        tj = a + 0.1 + j * 0.3
        x = 4 + (j * 11) % (W - 8)
        s.glide(bone, [(tj, x, -2), (tj + 1.3, x, H + 2)], z=13)
    dbl = (times(s, "double", a, b) or [b - 1])[0]
    s.show(art(s, "badge_paw", 2), dbl - 0.1, b, W / 2, H / 2, enter="pop", exit="fade", z=16)
    s.ring(dbl, W / 2, H / 2, SKY, r=40, width=2, dur=0.7, z=18)

    # peak
    a, b = PEAK
    back(a, b)
    bg = (times(s, "big", a, b) or [a + 0.8])[0]
    sm = (times(s, "small", a, b) or [bg + 1.0])[0]
    rl = (times(s, "roll", a, b) or [b - 0.8])[0]
    s.show(art(s, "paw", 3, recolor={"W": "R"}), bg - 0.05, sm - 0.05, W / 2, H / 2, enter="pop", exit=None, z=15)
    s.show(art(s, "paw", 1, recolor={"W": "Y"}), sm - 0.05, rl, W / 2, H / 2, enter="pop", exit="fade", z=15)
    for k, col in enumerate((RED, YELLOW, BLUE, WHITE)):
        s.ring(rl + 0.12 * k, W / 2, H / 2, col, r=40, width=2, dur=0.6, z=18)

    # last hook: the six emblems one per beat from 'go'
    a, b = FINAL
    back(a, end)
    go = (times(s, "go", a, b) or [a + 0.6])[0]
    bts = ([go] + c.beats_in(go + 0.2, end - 0.5))[:6]
    for j, t in enumerate(bts):
        x, y = slots[j]
        s.show(art(s, PUP_BADGES[j], 1), t, end, x, y, enter="pop", enter_s=0.12, exit="fade", exit_s=0.5, z=15)
    for t in times(s, "patrol", a, b)[-1:]:
        s.wash(t, t + 0.25, WHITE, z=30, fade_out=0.2)
    s.windows = wins
