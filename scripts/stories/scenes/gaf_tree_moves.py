"""Gene Autry 'Frosty The Snowman' - three moves taken from the user's own Jimmy Durante 'Frosty the Snowman' mega tree
(E:/2023/ShowFolder3D, reviewed 2026-12-07; user: "go with your recommendations"). --overlay, after gaf_tree.py and
gaf_tree_layers.py; nothing is cut out of the story scenes (s.windows = [(0, 0)]).

    python matrix_scenes.py stories/scenes/gaf_tree_moves.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/gaf_tree_moves.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. bouncing line (Durante 27.6-31.9 s: a Morph comet sweeping across the middle and back every 0.6 s): one sweep per
   'thump' in the finale, alternating direction, a 3-row band at mid height.
2. box-out burst (Durante 127.9-129.9 / 144.4-146.7 s): lines race in from the sides to the middle, then up / down
   from the middle, a few quick waves, ending in all of them at once. Once after the STOP scene (the 'frosty' that
   starts the goodbye) and once on the last 'frosty' run (with the moving-head pop there).
3. shockwave run (Durante 103-115 s: Shockwaves back to back): white / icy-blue rings every other beat in the gap
   between the broom and STOP scenes.
4. FROSTY as a vertical two-tone word (white over red) on three title words between the scenes.
Everything stays in the front half of the cone (a 360 tree shows ~half its strings).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import MUSTARD, SCARF, SKY, WHITE, times  # noqa: E402
from gaf_tree import CX, vword  # noqa: E402

PREFIX = "gaf_tree_moves"
NAVY = (36, 66, 122)


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def bounce(s, thumps):
    W, H = s.W, s.H
    xl, xr = W / 4, W * 3 / 4                       # the visible front half
    ymid = H / 2
    for k, t in enumerate(thumps):
        nxt = thumps[k + 1] if k + 1 < len(thumps) else t + 0.6
        dur = max(0.3, min(0.6, nxt - t))
        a, b = (xl, xr) if k % 2 == 0 else (xr, xl)
        for dy in (-1, 0, 1):
            y = ymid + dy
            s.morph(t, t + dur, ((a, y), (a, y)), ((b, y), (b, y)), WHITE, tail=SKY, head=2, duration=60, z=60)


def box_out(s, t0, waves=3, colors=(WHITE, SKY)):
    """Lines in from the sides to the middle, then up and down from the middle; a full flash to finish."""
    W, H = s.W, s.H
    xl, xr, cx = W / 4, W * 3 / 4, W / 2
    ym = H / 2
    t = t0
    for k in range(waves):
        col, tail = colors[k % 2], colors[(k + 1) % 2]
        for y in (ym - 1, ym + 1):                   # sides -> middle
            s.morph(t, t + 0.35, ((xl, y), (xl, y)), ((cx - 1, y), (cx - 1, y)), col, tail=tail, head=2, duration=70, z=61)
            s.morph(t, t + 0.35, ((xr, y), (xr, y)), ((cx + 1, y), (cx + 1, y)), col, tail=tail, head=2, duration=70, z=61)
        for x in (xl, xr):                           # middle -> up and down at the sides
            s.morph(t + 0.25, t + 0.65, ((x, ym), (x, ym)), ((x, 1), (x, 1)), col, tail=tail, head=3, duration=70, z=61)
            s.morph(t + 0.25, t + 0.65, ((x, ym), (x, ym)), ((x, H - 2), (x, H - 2)), col, tail=tail, head=3,
                    duration=70, z=61)
        t += 0.5
    for x in (xl, cx, xr):                           # the finish: every line at once
        s.morph(t, t + 0.8, ((x, ym), (x, ym)), ((x, 1), (x, 1)), MUSTARD, tail=SCARF, head=4, duration=60, z=62)
        s.morph(t, t + 0.8, ((x, ym), (x, ym)), ((x, H - 2), (x, H - 2)), MUSTARD, tail=SCARF, head=4, duration=60,
                z=62)
    for y in (ym - 1, ym + 1):
        s.morph(t, t + 0.8, ((cx, y), (cx, y)), ((xl, y), (xl, y)), WHITE, tail=SKY, head=3, duration=60, z=62)
        s.morph(t, t + 0.8, ((cx, y), (cx, y)), ((xr, y), (xr, y)), WHITE, tail=SKY, head=3, duration=60, z=62)
    print(f"  box-out {t0:6.2f} - {t + 0.8:6.2f}")


def build(s):
    c = s.cues
    thumps = times(s, "thump", 155.0, 172.0)
    bounce(s, thumps)
    print(f"  bounce on {len(thumps)} thumps")
    # 1) after the STOP scene (ends ~129.3): the 'frosty' that opens the goodbye
    stop = first(s, "stop", 115.0, 130.0, 126.9)
    box_out(s, max(stop + 2.45, first(s, "frosty", 127.0, 131.0, 128.6)))
    # 2) the last 'frosty' run: FROSTY first, the burst from 'snowman' (with the moving-head pop)
    last = first(s, "frosty", 148.0, 156.0, 150.9)
    box_out(s, first(s, "snowman", last, last + 3.0, last + 1.1), waves=4)
    # 4) FROSTY in two-tone letters (white over scarf red, like BYE) on title words between the story scenes
    #    (user 2026-12-07: "a similar FROSTY at some points ... on the tree")
    for t0, t1 in ((17.15, 19.3), (95.03, 96.65), (last, last + 1.05)):
        t = first(s, "frosty", t0 - 0.3, t0 + 0.3, t0)
        vword(s, "FROSTY", t, t1, CX if s.W == 32 else s.W / 2, 2, WHITE, shade=SCARF, stagger=0.06, z=63)
        print(f"  FROSTY {t:6.2f} - {t1:6.2f}")
    # 3) shockwave run in the village gap (after the broom scene, before the STOP scene)
    broom = first(s, "broom", 100.0, 115.0, 109.0)
    a, b = broom + 3.7, stop - 0.7
    for k, t in enumerate(c.beats_in(a, b)[::2]):
        s.ring(t, s.W / 2, s.H * 0.55, (WHITE, SKY, NAVY)[k % 3], r=s.H * 0.55, width=2, dur=0.9, z=59)
    print(f"  shockwaves {a:6.2f} - {b:6.2f}")
    s.windows = [(0.0, 0.0)]
