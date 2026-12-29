"""Justin Bieber "Baby" (copied from Chicken Techno) - the mega tree stars (Mega Super Star / Mega Star): busy all song instead of dark between chorus hits.

    python matrix_scenes.py stories/scenes/hitroad_star.py F:/ShowFolderQA/Beat-Farmers-Happy-Boy.xsq \
        --model "Mega Super Star" --size 30x30 --out ...

Verses / bridge: a slow opal colour wash that breathes per bar (teal -> pink -> lavender -> aqua) under a soft twinkle.
Choruses: a ring bursting from the centre on every beat (alternating colours), a sweep up the star every bar, white
flashes on 'lightning strikes', a moon-white glow on 'onyx night', an opal burst (rings in all four opal colours plus
a dense twinkle) on each 'opalite', gold on 'sunshine'. The finale ends on a gold star that sparkles out.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baby_common import PALETTE as P, WHITE, choruses, times  # noqa: E402

PREFIX = "baby_star"
CHORUS_RINGS = P.chorus_sets       # the song's colour story (song_palette.py)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    cx, cy = s.W / 2, s.H / 2
    ch = choruses(s)
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:          # verse / bridge / outro: breathing opal wash, one colour per bar
            bars = [a] + c.bars_in(a + 0.3, b) + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                if q - p > 0.3:
                    half = (q - p) / 2
                    s.wash(p, q, P.verse4[k % 4], z=0, fade_in=half * 0.8, fade_out=half * 0.8)
            s.twinkle(a, b, P.twinkle("verse"), count=20, steps=50, z=2)
        else:                   # chorus: rings on every beat, a sweep up each bar
            h = ch[i // 2]
            cols = CHORUS_RINGS[min(i // 2, 2)]
            for k, t in enumerate(c.beats_in(a, b)):
                s.ring(t, cx, cy, cols[k % len(cols)], r=s.W * 0.75, width=4, dur=0.45)
            for k, t in enumerate(c.bars_in(a, b)):
                s.sweep(t, t + 0.6, cols[(k + 1) % len(cols)], ("bottom", "top")[k % 2], z=10)
            s.twinkle(a, b, cols + (WHITE,), count=30, steps=16, z=2)
            for t in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:4]:
                s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
            s.wash(h["onyx"], h["sky1"], (200, 220, 255), z=5, fade_in=0.3, fade_out=0.3)
            for o in (h["opal1"], h["opal2"]):
                for k, col in enumerate(P.burst[:4]):
                    s.ring(o + k * 0.15, cx, cy, col, r=s.W, width=5, dur=0.7, z=20)
                s.twinkle(o, o + 2.0, P.burst, count=60, steps=12, z=25)
            if h["sunshine"]:
                s.wash(h["sunshine"], h["sunshine"] + 1.5, P.glow, z=6, fade_in=0.2, fade_out=0.6)
    st = times(s, "mine")
    if st:
        for t in (st[0], st[0] + 1.0):
            s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
    # finale: the song's glow colour sparkling out
    t = ch[-1]["z"]
    s.wash(t, end, P.glow, z=8, fade_in=0.5, fade_out=2.0)
    s.twinkle(t, end, (WHITE, P.glow), count=40, steps=20, z=12)
