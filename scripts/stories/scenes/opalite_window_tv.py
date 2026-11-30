"""Opalite - left upper window (13x27): the old TV set from the music video, on its cabinet.

    python matrix_scenes.py stories/scenes/opalite_window_tv.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "Window Frame-Upper-1 Matrix" --size 13x27 --out ...

The screen shows static between programmes; in the verses the 'Opalite' spray-bottle infomercial plays (the bottle
slides in and sprays on the beats). The screen follows the chorus words: a bolt on 'lightning', the moon on 'onyx
night', an opal on 'opalite', the sun on 'sunshine'; a storm cloud on 'storm'. A gold Christmas star sits on top of
the set at the end and the screen switches off to a dot.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_alt import alt_windows, carve, tv_phone, tv_disco  # noqa: E402
from opalite_common import AQUA, GOLD, NIGHT, OPAL, PINK, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "op_window_tv"
CX, TV_Y = 6, 10           # TV centre (13x11 set, screen 10x7 at its top-left + (1, 1))
SX, SY = 5.5, 9            # screen centre


def static(s, k):
    """A frame of TV snow filling the screen."""
    rnd = random.Random(k)

    def draw(d, im):
        for x in range(10):
            for y in range(7):
                v = rnd.choice((0, 0, 40, 90, 150))
                if v:
                    d.point((x, y), fill=(v, v, v + 20, 255))
    return s.drawn(f"static{k}", 10, 7, draw)


def cabinet(s):
    def draw(d, im):
        d.rectangle([0, 0, 12, 10], fill=(120, 75, 35, 255))
        d.rectangle([1, 2, 5, 9], outline=(70, 40, 20, 255))
        d.rectangle([7, 2, 11, 9], outline=(70, 40, 20, 255))
        d.point((5, 5), fill=(255, 200, 40, 255))
        d.point((7, 5), fill=(255, 200, 40, 255))
        d.rectangle([0, 0, 12, 0], fill=(160, 110, 60, 255))
    return s.drawn("cabinet", 13, 11, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.show(art(s, "tv"), 0.3, end, CX, TV_Y, enter="fade", enter_s=1.0, z=10)
    s.show(cabinet(s), 0.3, end, CX, 21, enter="fade", enter_s=1.0, z=10)

    ch = choruses(s)
    # programme on the screen, as (t0, t1, what)
    progs = []
    for h in ch:
        progs += [(h["lightning"], h["onyx"], "bolt_s"), (h["onyx"], h["sky1"], "moon_s"),
                  (h["sky1"], h["sky1"] + 3.5, "opal_s")]
        if h["sunshine"]:
            progs.append((h["sunshine"], h["sunshine"] + 3.0, "sun_s"))
        progs.append((h["sky2"], h["z"], "opal_s"))
    st = times(s, "storm")
    if st:
        progs.append((st[0], st[0] + 4.0, "storm_s"))
    progs.sort()

    beats = c.beats
    marks = [1.5]
    for a, b, what in progs:
        if a > marks[-1] + 0.3:
            gap = (marks[-1], a)
            # long gaps: the infomercial (bottle slides in, sprays on the beats); short ones: static
            if gap[1] - gap[0] > 8:
                infomercial(s, gap[0], gap[1])
            else:
                snow(s, gap[0], gap[1])
        show_prog(s, a, b, what)
        marks.append(b)
    if end - 4 > marks[-1]:
        infomercial(s, marks[-1], end - 4)
    # switch off: a shrinking white dot, a gold star on top of the set
    s.pic(s.drawn("dot", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 255, 255, 255))), end - 4, end - 3.4, SX + 0.5, SY, scale=(300, 100), z=20)
    s.show(art(s, "star_s"), end - 3.5, end, CX, 2, enter="top", z=22)
    s.twinkle(end - 3.5, end, (GOLD, WHITE), count=4, z=2)

    # variety (user 2026-11-30): verse 2 and the bridge get their own scenes
    wins = alt_windows(s)
    carve(s, wins)
    for (a, b), scene in zip(wins, (tv_phone, tv_disco)):
        scene(s, a, b)


def snow(s, a, b):
    bs = [a] + [t for t in s.cues.beats_in(a + 0.1, b)]
    s.flash([static(s, k) for k in range(3)], bs, SX, SY, z=15, end=b)


def show_prog(s, a, b, what):
    if what == "storm_s":
        key = s.drawn("storm_s", 9, 4, lambda d, im: (d.ellipse([0, 0, 8, 3], fill=(150, 150, 160, 255)),
                                                         d.point((3, 3), fill=(255, 210, 40, 255))))
    else:
        key = art(s, what)
    s.pic(blue_screen(s), a, b, SX, SY, z=14)
    hits = s.cues.beats_in(a + 0.2, b)[::2]
    s.show(key, a, b, SX, SY, enter="pop", enter_s=0.2, hits=hits, amp=1, z=18)
    if what == "opal_s":
        s.ring(a, SX, SY, PINK, r=8, width=1, dur=0.5)
        s.twinkle(a, min(b, a + 2.5), OPAL, count=6, z=2)
    if what == "bolt_s":
        s.wash(a, a + 0.2, WHITE, z=1)


def blue_screen(s):
    return s.drawn("bluescreen", 10, 7, lambda d, im: d.rectangle([0, 0, 9, 6], fill=(40, 70, 150, 255)))


def infomercial(s, a, b):
    """The 'Opalite' spray-bottle ad: blue screen, the bottle slides in, sprays on every other beat, a starburst blinks."""
    s.pic(blue_screen(s), a, b, SX, SY, z=14)
    bottle = art(s, "bottle_s")
    s.show(bottle, a, b, SX + 2, SY, enter="right", enter_s=0.6, exit="left", exit_s=0.4, z=18)
    spray = art(s, "spray")
    for t in s.cues.beats_in(a + 1.0, b - 0.6)[::2]:
        s.pic(spray, t, t + 0.4, SX - 2, SY - 1, z=19)
    star = art(s, "star_s")          # a 'new!' starburst blinks in the corner every other bar
    for i, bar in enumerate(s.cues.bars_in(a + 1.0, b - 0.6)):
        if i % 2:
            s.pic(star, bar, bar + 1.0, SX - 3, SY - 1, z=20)
    s.twinkle(a, b, (TEAL, AQUA), count=2, z=2)
