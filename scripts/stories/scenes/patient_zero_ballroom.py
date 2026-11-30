"""Patient Zero - Matrix - 2R (48x32): a candlelit ballroom, after the music video's ballroom scenes.

    python matrix_scenes.py stories/scenes/patient_zero_ballroom.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Matrix - 2R" --size 48x32 --out ...

A chandelier glows over a couple (gold gown, tux). In the choruses they twirl - each turns on every beat - under
coloured chandelier sparkle: 'devil' drops a red masquerade mask over him, 'halo' a gold halo over her, 'patient zero'
bursts a red ring from the chandelier. In the verses they sway; 'bet' deals cards on the side table. 'loves' sends
hearts up between them. In the long instrumental gaps the room dims to snow and a moon, and at the end they waltz out.
All drawn pixel art (no emoji).
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import ART, GOLD, GREEN, ICE, RED, WHITE, art, runs  # noqa: E402

PREFIX = "pz_ballroom"
ROOM = (28, 6, 12)                     # deep burgundy
GX, MX, DY = 18, 30, 23                # her x, his x, dancers' centre row

ART.update({
    "gown": """
...HHH...
..HHHHH..
..HCCCH..
..HCCCH..
...CCC...
...YYY...
..YYYYY..
.CYYYYYC.
.C.YYY.C.
...YYY...
..YYYYY..
..YYYYY..
.YYYYYYY.
.YYYYYYY.
YYYYYYYYY
yyyyyyyyy""",
    "tux": """
...bbb...
..bbbbb..
..bCCCb..
..CCCCC..
...CCC...
..SSWSS..
.SSSWSSS.
.SSSRSSS.
C.SSWSS.C
..SSSSS..
..SSSSS..
..SS.SS..
..SS.SS..
..SS.SS..
..SS.SS..
.SSS.SSS.""",
    "chandelier": """
.......Y.......
.......Y.......
....YYYYYYY....
..Y..Y.Y.Y..Y..
.YYYYYYYYYYYYY.
.W..W..W..W..W.
.Y..Y..Y..Y..Y.
..YYYYYYYYYYY..
.....Y.Y.Y.....""",
    "mask": """
R.........R
RRRR...RRRR
RWWRRRRRWWR
.RRRR.RRRR.
..R.....R..""",
    "moon": """
..wWWW...
.wWWW....
wWWW.....
wWW......
wWW......
wWWW.....
.wWWW....
..wWWWW..
....www..""",
    "table": """
BBBBBBBBB
.b.....b.
.b.....b.
.b.....b.""",
})


def flipped(s, name):
    key = art(s, name)
    return s.image(f"{name}_f", s.images[key].transpose(Image.FLIP_LEFT_RIGHT))


def twirl(s, name, x, beats, t0, t1, odd):
    """Turn on every beat: the sprite and its mirror image swap."""
    keys = [art(s, name), flipped(s, name)][::-1 if odd else 1]
    ts = [t0] + [b for b in beats if t0 < b < t1]
    s.flash(keys, ts, x, DY, z=20, end=t1)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = runs(s)
    gaps = [(181.0, 203.4), (233.8, 252.4)]          # instrumental stretches (a couple of stray ad-libs inside)
    out = end - 8.0                                    # they waltz out

    # the room: burgundy wash, chandelier; dims to night during the gaps
    marks = [0.0] + [t for g in gaps for t in g] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if i % 2 == 0:
            s.wash(a, b, ROOM, z=0, fade_in=1.0, fade_out=1.0)
            s.show(art(s, "chandelier"), a + 0.3, b, 24, 5, enter="fade", exit="fade", z=18)
            s.twinkle(a, b, (GOLD, WHITE), count=4, z=2)
        else:
            s.snow(a, b, count=6, speed=6, z=2)
            s.show(art(s, "moon"), a, b, 41, 6, enter="top", exit="fade", z=18)

    # dancers: twirl in choruses, sway (hop every 2 beats) elsewhere
    spans = [(1.0, ch[0][0])] + [(z, a) for (_, z), (a, _) in zip(ch, ch[1:])] + [(ch[-1][1], out)]
    for a, b in spans:
        hits = c.beats_in(a + 0.3, b)[::2]
        s.show(art(s, "gown"), a, b, GX, DY, enter="fade" if a < 2 else None, hits=hits, amp=1, z=20)
        s.show(art(s, "tux"), a, b, MX, DY, enter="fade" if a < 2 else None, hits=hits[1:] if len(hits) > 1 else [],
               amp=1, z=20)
    for a, z in ch:
        beats = c.beats_in(a, z)
        twirl(s, "gown", GX, beats, a, z, False)
        twirl(s, "tux", MX, beats, a, z, True)
        s.twinkle(a, z, (RED, GOLD, GREEN, WHITE), count=10, z=3)
        for b in c.bars_in(a, z)[::2]:
            s.sweep(b, b + 0.6, (90, 20, 30), "left", band=(12, 31), z=1)
        pz = c.w("patient", z - 6)
        s.ring(pz + 0.2, 24, 5, RED, r=30, width=2, dur=0.9)
        for word, key, x, y in (("devil", "mask", MX, DY - 6), ("halo", "halo_s", GX, DY - 10)):
            try:
                t = c.w(word, a)
            except KeyError:
                continue
            if t < z:
                s.show(art(s, key), t, t + 2.4, x, y, enter="top", exit="fade", z=25)

    for t in [t for w, t, _ in c.words if w.startswith("bet")]:      # cards dealt on the side table
        s.show(art(s, "table"), t - 0.3, t + 2.6, 42, 29, enter="fade", exit="fade", z=17)
        s.flash([art(s, "card_back"), art(s, "card")], [t, t + 0.35], 42, 23, z=24, end=t + 2.4)
    for i, t in enumerate([t for w, t, _ in c.words if w.startswith("love")]):
        s.glide(art(s, "heart_s"), [(t, 24, 22), (t + 2.2, 22 + (i % 3) * 2, -3)], z=25)
    for t in [t for w, t, _ in c.words if w.startswith("fever")]:
        s.twinkle(t, t + 3, (RED, GOLD), count=14, z=3)

    # the end: snow falls, they waltz out to the left together, the moon stays
    s.snow(out, end, count=6, speed=6, z=2)
    s.show(art(s, "moon"), out, end, 41, 6, enter="top", z=18)
    s.glide(art(s, "gown"), [(out, GX, DY), (end - 1, -6, DY)], z=20)
    s.glide(art(s, "tux"), [(out, MX, DY), (end - 1, 6, DY)], z=20)
