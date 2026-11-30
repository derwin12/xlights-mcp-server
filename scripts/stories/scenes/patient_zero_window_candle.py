"""Patient Zero - left upper window (13x27): a candle on the sill on a snowy night.

    python matrix_scenes.py stories/scenes/patient_zero_window_candle.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Window Frame-Upper-1 Matrix" --size 13x27 --out ...

The flame flickers every other beat all song. Its colour follows the words: red with a trident shadow on 'devil', a gold
halo on 'halo', green on 'toxins', blue on 'sick'; it flares with a ring on 'patient zero', sends hearts up on 'loves'
and goes out with smoke at the end. Snow outside the glass, a soft night-blue sky.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import GOLD, GREEN, ICE, NIGHT, RED, WHITE, art, runs  # noqa: E402

PREFIX = "pz_window_candle"
CX, FLAME_Y, CANDLE_Y = 6, 15, 21


def flicker(s, t0, t1, keys):
    """Flame swaps between its two shapes every other beat."""
    bs = [b for b in s.cues.beats_in(t0, t1)][::2]
    if not bs or bs[0] > t0 + 0.05:
        bs = [t0] + bs
    s.flash([art(s, k) for k in keys], bs, CX, FLAME_Y, z=22, end=t1)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    out = end - 5.5                       # the flame goes out here
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.snow(0, end, count=3, speed=6, z=2)
    s.show(art(s, "candle"), 0.5, end, CX, CANDLE_Y, enter="bottom", enter_s=1.2, z=20)

    # what colours the flame, and when (word -> flame, extra)
    events = []
    for word, flame in (("devil", "flame_red"), ("halo", "flame_gold"), ("toxin", "flame_green"), ("sick", "flame_blue")):
        t = 0
        while True:
            try:
                t = c.w(word, t + 0.1)
            except KeyError:
                break
            events.append((t, word, flame))
    events.sort()
    marks = [1.7] + [t for t, _, _ in events] + [out]
    look = ["flame_gold"] + [f for _, _, f in events]
    for i, f in enumerate(look):
        a, nxt = marks[i], marks[i + 1]
        if nxt - a < 0.1:
            continue
        b = nxt if f == "flame_gold" else min(nxt, a + 3.0)   # coloured flames last up to 3 s, then back to gold
        flicker(s, a, b, [f, "flame_gold2"] if f == "flame_gold" else [f, f])
        if nxt - b > 0.1:
            flicker(s, b, nxt, ["flame_gold", "flame_gold2"])
    for t, word, _ in events:
        if word == "devil":
            s.show(art(s, "trident_s"), t, t + 2.6, CX, 6, enter="fade", exit="fade", z=18)
        elif word == "halo":
            s.show(art(s, "halo_s"), t, t + 2.6, CX, 9, enter="top", exit="fade", z=24)
            s.twinkle(t, t + 2.6, (GOLD, WHITE), count=8, z=3)
        elif word == "toxin":
            for i in range(3):
                s.glide(art(s, "bubble"), [(t + i * 0.4, CX - 1 + i, 11), (t + i * 0.4 + 1.4, CX - 2 + 2 * i, 1)], z=21)
        elif word == "sick":
            s.twinkle(t, t + 2.5, (ICE, WHITE), count=10, z=3)

    for a, z in runs(s):                 # patient zero: the flame flares and the room flashes
        pz = c.w("patient", z - 6)
        s.ring(pz + 0.3, CX, FLAME_Y, GOLD, r=14, width=2, dur=0.8)
        s.ring(pz + 0.7, CX, FLAME_Y, RED, r=14, width=2, dur=0.8)
        for b in c.bars_in(a, z):
            s.sweep(b, b + 0.5, (60, 30, 0), "bottom", z=1)

    loves = [t for w, t, _ in c.words if w.startswith("love")]
    for i, t in enumerate(loves):          # hearts float up off the flame
        s.glide(art(s, "heart_s"), [(t, CX + (i % 3) - 1, 12), (t + 2.2, CX + ((i * 2) % 5) - 2, -3)], z=25)

    # out: smoke curls up, the window goes dark
    for i in range(4):
        s.glide(art(s, "smoke"), [(out + i * 0.6, CX, 12), (out + i * 0.6 + 2.5, CX + (1 if i % 2 else -1), -2)], z=21)
    s.show(art(s, "star_s"), out + 2.5, end, CX, 4, enter="fade", exit="fade", z=24)
