"""Opalite - Matrix Seeds (28x27 QA, 28x41 production): the living room from the music video, at night.

    python matrix_scenes.py stories/scenes/opalite_seeds_room.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "Matrix Seeds" --size 28x27 --out ...

A curtained window at the back, the lamp and the couch, a little Christmas tree in the corner. The window shows the
song's sky: lightning, the moon on 'onyx night', the sun on 'sunshine', rain in the bridge storm. The lamp blinks on
the beats in the choruses; on each 'opalite' the room glows in opal colours. The Christmas tree gets more lights each
chorus and is fully lit for the finale.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_alt import alt_windows, carve, seeds_dinner, seeds_fireplace  # noqa: E402
from opalite_common import AQUA, GOLD, OPAL, PINK, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "op_seeds_room"
WALL = (30, 20, 35)
WX, WY = 14, 7                 # window centre (12x9 glass)


def window_frame(s):
    def draw(d, im):
        d.rectangle([0, 0, 17, 13], fill=(0, 0, 0, 0))
        d.rectangle([3, 1, 14, 10], outline=(200, 190, 170, 255))      # frame
        d.line([(9, 1), (9, 10)], fill=(200, 190, 170, 255))            # mullion
        d.rectangle([0, 0, 2, 13], fill=(150, 50, 80, 255))             # curtains
        d.rectangle([15, 0, 17, 13], fill=(150, 50, 80, 255))
        d.rectangle([0, 0, 17, 1], fill=(170, 60, 95, 255))             # pelmet
        for x in (1, 16):
            d.point((x, 12), fill=(100, 30, 55, 255))
    return s.drawn("window_frame", 18, 14, draw)


def glass(s, name, color):
    return s.drawn(f"glass_{name}", 10, 8, lambda d, im: d.rectangle([0, 0, 9, 7], fill=color + (255,)))


def build(s):
    """Laid out for 28x27; a taller window (production 28x41) centres the room vertically."""
    shift = (s.H - 27) // 2
    if shift:
        pic, ring = s.pic, s.ring
        s.pic = lambda key, t0, t1, x, y, *, to=None, **kw: pic(key, t0, t1, x, y + shift,
                                                                 to=(to[0], to[1] + shift) if to else None, **kw)
        s.ring = lambda t, x, y, color, **kw: ring(t, x, y + shift, color, **kw)
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.wash(0, end, WALL, z=0, fade_in=2, fade_out=2)
    s.show(window_frame(s), 0.3, end, WX, WY, enter="fade", enter_s=1.0, z=14)
    night_glass = glass(s, "night", (10, 15, 50))
    s.pic(night_glass, 0.3, end, WX, WY + 0.5, fade_in=1.0, z=8)
    s.show(art(s, "couch"), 0.5, end, 15, 22, enter="fade", enter_s=1.0, z=18)
    lamp_x, lamp_y = 2, 20

    # lamp: steady glow, blinks on beats in the choruses
    lamp = art(s, "lamp")
    marks = [0.6] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        hits = c.beats_in(a + 0.2, b) if i % 2 else []
        s.show(lamp, a, b, lamp_x, lamp_y, enter="fade" if i == 0 else None, hits=hits, amp=1, z=19)

    # the window shows the song's sky
    for h in ch:
        for b in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]:
            s.pic(glass(s, "flash", (220, 220, 255)), b, b + 0.15, WX, WY + 0.5, z=9)
            s.pic(art(s, "bolt_s"), b, b + 0.3, WX + 2, WY, z=10)
        s.pic(art(s, "moon_s"), h["onyx"], h["sky1"] + 0.4, WX - 2, WY, fade_in=0.3, z=10)
        s.twinkle(h["onyx"], h["sky1"] + 0.4, (WHITE, AQUA), count=4, z=2)
        if h["sunshine"]:
            t0 = h["sunshine"]
            s.pic(glass(s, "day", (110, 180, 255)), t0, t0 + 3.2, WX, WY + 0.5, fade_in=0.4, fade_out=0.4, z=9)
            s.glide(art(s, "sun_s"), [(t0, WX + 3, WY + 6), (t0 + 1.2, WX + 3, WY), (t0 + 3.2, WX + 3, WY)], z=10)
        for o in (h["opal1"], h["opal2"]):            # the room glows opal
            for k, col in enumerate((TEAL, PINK, (176, 128, 255))):
                s.wash(o + k * 0.5, o + k * 0.5 + 0.7, col, z=1, fade_in=0.2, fade_out=0.3)
            s.ring(o, WX, WY, PINK, r=18, width=1, dur=0.7)
            s.twinkle(o, o + 2.5, OPAL, count=10, z=3)
    st = times(s, "storm")
    if st:
        t0 = st[0] - 0.3
        s.pic(glass(s, "storm", (40, 40, 60)), t0, t0 + 5, WX, WY + 0.5, z=9)
        drop = art(s, "drop")
        for i, b in enumerate(c.beats_in(t0, t0 + 4.5)):
            for j in range(2):
                x = WX - 4 + (i * 3 + j * 5) % 9
                s.glide(drop, [(b + j * 0.2, x, WY - 3), (b + j * 0.2 + 0.6, x, WY + 3)], z=10)

    # Christmas tree in the corner: more lights each chorus, fully lit in the finale
    tx, ty = 23, 18
    tree, lit = art(s, "xtree"), art(s, "xtree_lit")
    s.show(tree, 1.0, ch[-1]["a"], tx, ty, enter="bottom", enter_s=1.0, z=17)
    for k, h in enumerate(ch[:-1]):
        s.twinkle(h["a"], h["z"], (GOLD, PINK, TEAL, WHITE)[:k + 2], count=4 + 4 * k, z=4)
    s.show(lit, ch[-1]["a"], end, tx, ty, enter=None, hits=c.beats_in(ch[-1]["a"], end)[::2], amp=1, z=17)
    s.show(art(s, "star_s"), ch[-1]["a"], end, tx, ty - 8, enter="top", z=20)
    s.twinkle(ch[-1]["z"], end, (GOLD, WHITE), count=8, z=4)

    # variety (user 2026-11-30): verse 2 and the bridge get their own scenes
    wins = alt_windows(s)
    carve(s, wins)
    for (a, b), scene in zip(wins, (seeds_dinner, seeds_fireplace)):
        scene(s, a, b)
