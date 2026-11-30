"""Opalite - right upper window (17x27): the music video's pet rock on its pedestal in the clouds, with the cactus.

    python matrix_scenes.py stories/scenes/opalite_window_rock.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...

Clouds drift past a soft sky; the rock hops on the beats in the choruses. 'lightning' strikes beside it, 'onyx night'
turns the sky dark with a moon and stars, and on each 'opalite' the rock turns into an opal (sparkles, a ring). The
sun rises behind it on 'sunshine'; the bridge 'storm' rains on it. At the end it wears a Santa hat in the snow.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_alt import alt_windows, carve, rock_wedding, rock_umbrella  # noqa: E402
from opalite_common import AQUA, GOLD, LAV, OPAL, PINK, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "op_window_rock"
CX, ROCK_Y, PED_Y = 8, 14, 21
DUSK = (25, 30, 80)
DARK = (4, 4, 18)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    hat_t = end - 9

    # sky: dusk blue, dark for each 'onyx night'
    nights = [(h["onyx"], h["sky1"] + 0.4) for h in ch]
    marks = [0.0]
    for a, b in nights:
        s.wash(marks[-1], a, DUSK, z=0, fade_in=1.5 if marks[-1] == 0 else 0.3, fade_out=0.3)
        s.wash(a, b, DARK, z=0)
        s.pic(art(s, "moon_s"), a, b, 13, 3, fade_in=0.3, z=8)
        s.twinkle(a, b, (WHITE, AQUA), count=6, z=2)
        marks.append(b)
    s.wash(marks[-1], end, DUSK, z=0, fade_in=0.3, fade_out=2)

    # clouds drifting left, one every 2 bars
    cloud = art(s, "cloud")
    for i, b in enumerate(c.bars[::2]):
        if b > end - 2:
            break
        y = (4, 7, 2)[i % 3]
        s.glide(cloud, [(b, s.W + 6, y), (b + 7.0, -6, y)], z=6)

    s.show(art(s, "pedestal"), 0.3, end, CX, PED_Y + 1, enter="fade", enter_s=1.0, z=16)
    s.show(art(s, "cactus"), 0.8, end, 2, 22, enter="bottom", enter_s=0.8, z=17)

    # the rock: plain, opal on 'opalite' (3.2 s), hops on beats in the choruses
    opal_ts = sorted(t for h in ch for t in (h["opal1"], h["opal2"]))
    segs, t = [], 0.6
    for o in opal_ts:
        segs.append((t, o, "rock"))
        segs.append((o, min(o + 3.2, end), "rock_opal"))
        t = o + 3.2
    segs.append((t, end, "rock"))
    in_ch = lambda x: any(h["a"] <= x <= h["z"] for h in ch)  # noqa: E731
    for i, (a, b, k) in enumerate(segs):
        if b - a < 0.1:
            continue
        hits = [x for x in c.beats_in(a + 0.2, b) if in_ch(x)]
        s.show(art(s, k), a, b, CX, ROCK_Y, enter="fade" if i == 0 else None, enter_s=1.0, hits=hits, amp=1, z=20)
        if k == "rock_opal":
            s.ring(a, CX, ROCK_Y, PINK, r=12, width=1, dur=0.6)
            s.ring(a + 0.25, CX, ROCK_Y, TEAL, r=14, width=1, dur=0.6)
            s.twinkle(a, b, OPAL, count=10, z=3)

    for h in ch:
        for k, b in enumerate(c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]):
            s.pic(art(s, "bolt_s"), b, b + 0.3, (14, 4, 13)[k], 6, z=22)
            s.wash(b, b + 0.12, WHITE, z=1)
        if h["sunshine"]:
            t0 = h["sunshine"]
            s.glide(art(s, "sun_s"), [(t0, 13, 12), (t0 + 1.5, 13, 4), (t0 + 3.5, 13, 4)], z=7)
            s.twinkle(t0, t0 + 3.5, (GOLD, WHITE), count=5, z=2)

    st = times(s, "storm")
    if st:
        t0 = st[0] - 0.3
        s.show(art(s, "storm"), t0, t0 + 5, CX, 3, enter="top", exit="fade", z=18)
        drop = art(s, "drop")
        for i, b in enumerate(c.beats_in(t0, t0 + 4.2)):
            for j in range(3):
                x = 2 + (i * 5 + j * 6) % 14
                s.glide(drop, [(b + j * 0.15, x, 6), (b + j * 0.15 + 0.9, x - 1, 27)], z=19)
        s.pic(art(s, "bolt_s"), st[0] + 0.3, st[0] + 0.6, 13, 9, z=22)

    # the end: Santa hat and snow
    s.show(art(s, "santa_hat"), hat_t, end, CX, ROCK_Y - 5, enter="top", z=22)
    s.snow(hat_t, end, count=4, speed=6, z=4)
    s.twinkle(hat_t, end, (PINK, LAV, WHITE), count=4, z=2)

    # variety (user 2026-11-30): verse 2 and the bridge get their own scenes
    wins = alt_windows(s)
    carve(s, wins)
    for (a, b), scene in zip(wins, (rock_wedding, rock_umbrella)):
        scene(s, a, b)
