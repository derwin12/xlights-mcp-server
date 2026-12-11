"""Pentatonix 'Meet Me Next Christmas' - Matrix Garage Left (48x27): the title line in two-tone letters over the
native layers (--overlay; windows only around each title line). The words pop in as sung - MEET ME, then NEXT,
then XMAS with a ribbon of bulbs - and the colours change each time (user 2026-12-08: two-colour text to emphasise
a lyric; not on the lyric matrix TV-Right).

    python matrix_scenes.py stories/scenes/mmnc_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import BOKEH, COAT, GOLDB, PINEG, ROSE, SPOT, WHITE, bulbs, times  # noqa: E402

PREFIX = "mmnc_garage_left"
SETS = [(WHITE, COAT, GOLDB, COAT), (GOLDB, COAT, WHITE, PINEG), (WHITE, PINEG, COAT, WHITE),
        (WHITE, SPOT, WHITE, BOKEH), (ROSE, WHITE, GOLDB, COAT)]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    for n, t in enumerate(times(s, "christmas")):
        meets = [x for x in times(s, "meet", t - 3.0, t)]
        a = (meets[-1] if meets else t - 1.2) - 0.1
        nxt = [x for x in times(s, "next", a, t)]
        b = t + 1.8
        if wins and a < wins[-1][1] + 0.3:
            continue
        f1, s1, f2, s2 = SETS[n % len(SETS)]
        dark = s.drawn("mmnc_glbg", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], fill=(6, 6, 24, 255)))
        s.pic(dark, a, b, W / 2, H / 2, fade_in=0.15, fade_out=0.3, z=1)
        s.pic(bulbs(s, "mmnc_glbulbs"), a, b, W / 2, 2.5, z=3)
        s.show(s.word("MEET ME", f1, font=6, shade=s1), a, b, W / 2, 8, enter="pop", exit="fade", enter_s=0.2,
               z=10)
        nt = nxt[0] if nxt else (a + t) / 2
        s.show(s.word("NEXT", f2, font=5, shade=s2), nt, b, W / 2 - 10, 18, enter="left", exit="fade",
               enter_s=0.2, z=10)
        s.show(s.word("XMAS", f2, font=5, shade=s2), t, b, W / 2 + 10, 18, enter="right", exit="fade",
               enter_s=0.2, hits=c.beats_in(t + 0.3, b - 0.3), amp=1, z=10)
        wins.append((a, b))
    s.windows = wins
