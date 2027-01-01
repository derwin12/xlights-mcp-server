"""'Friends In Low Places' - the house windows, each its own story.

    python matrix_scenes.py stories/scenes/flp_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/flp_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/flp_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - the whiskey bottle: full through verse 1, it glints on every 'whiskey' and the amber drops a step
  after each chorus ('where the whiskey drowns'); empty at the end.
Upper-3 (17x27) - the jukebox: its arch glows, the window pulses on the bars, notes float up; the record turns.
Seeds (28x27; prod 28x41 centres the 27-row stage) - the Oasis's neon sign: OASIS over a beer mug and BAR, dim and
  buzzing in the verses, full bright in the choruses, blinking on each 'low'; it switches off at the end.
The sing-along finale (user 2026-12-06: "put a dancer in each of the window matrices at the end"): in the last chorus
each window becomes a little dance floor with one line dancer in step with the garage door (pink shirt in Upper-1,
denim in Upper-3, whiskey in Seeds), walking off with the others at the end.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import BEER, NEON, STAGE, WHISKEY, WHITE, art, art_big, choruses, sky, times  # noqa: E402

PREFIX = "flp_windows"


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


def bottle_window(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    ch = choruses(s)
    s.pic(sky(s, "flp_w1bg", (10, 4, 20), (40, 20, 10)), 0.3, end, W / 2, H / 2, fade_in=1.0, fade_out=1.5, z=1)

    def bottle(level):
        def draw(d, im):
            d.rectangle([5, 0, 7, 1], fill=(84, 48, 20, 255))                 # cork
            d.rectangle([5, 2, 7, 6], fill=(14, 70, 34, 255))                 # neck
            d.rectangle([3, 7, 9, 8], fill=(14, 70, 34, 255))
            d.rectangle([2, 9, 10, 24], fill=(14, 70, 34, 255))               # glass
            top = 24 - round(level * 15)
            if level > 0:
                d.rectangle([3, max(top, 10), 9, 23], fill=(174, 90, 36, 255))   # whiskey
            d.rectangle([3, 19, 9, 22], fill=(255, 246, 214, 255))             # label, low so the level shows
            d.line([(4, 20), (8, 20)], fill=(84, 48, 20, 255))
        return s.drawn(f"flp_w1bottle{round(level * 100)}", 13, 25, draw)
    marks = [0.5] + [h["z"] for h in ch] + [end]
    levels = [1.0, 0.75, 0.5, 0.25, 0.0]
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(bottle(levels[min(k, 4)]), a, b, W / 2, H / 2 + 1, fade_in=0.5 if k == 0 else 0.2,
              fade_out=1.5 if b == end else 0.2, z=6)
    glint = s.drawn("flp_glint", 3, 3, lambda d, im: (d.point((1, 0), fill=(255, 255, 255, 255)),
                                                       d.line([(0, 1), (2, 1)], fill=(255, 255, 255, 255)),
                                                       d.point((1, 2), fill=(255, 255, 255, 255))))
    for t in times(s, "whiskey"):
        s.show(glint, t, t + 0.6, 4, 12, enter="pop", exit="fade", z=10)
        s.wash(t, t + 0.3, (90, 50, 10), z=2, fade_out=0.25)
    s.windows = [(0.0, end)]


def jukebox_window(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    s.pic(sky(s, "flp_w3bg", (14, 4, 24), (30, 10, 30)), 0.3, end, W / 2, H / 2, fade_in=1.0, fade_out=1.5, z=1)
    jb = art_big(s, "jukebox", 1.2)
    jw, jh = s.size(jb)
    y = H - jh / 2
    s.pic(jb, 0.8, end, W / 2, y, fade_in=1.0, fade_out=1.5, z=6)
    glow = s.drawn("flp_w3glow", 9, 3, lambda d, im: d.rectangle([0, 0, 8, 2], fill=(255, 200, 80, 255)))
    for t in c.bars_in(1.0, end - 1.0):
        s.pic(glow, t, t + 0.5, W / 2, y + 1, fade_out=0.4, z=7)
    note = art(s, "note", 1)
    for k, t in enumerate(c.beats_in(2.0, end - 2.0)[::3]):
        x = (4, 12, 7, 14, 3)[k % 5]
        s.glide(note, [(t, x, H - jh - 2), (t + 1.8, x + (1 if k % 2 else -1), -3)], z=8)
    s.windows = [(0.0, end)]


def sign_window(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    ch = choruses(s)
    s.wash(0.3, end, (8, 3, 14), z=0, fade_in=1.0, fade_out=1.0)
    oasis = s.word("OASIS", NEON, font=5, shade=WHITE)
    bar = s.word("BAR", BEER, font=5)
    mug = art(s, "mug", 1)
    ow, oh = s.size(oasis)
    mw, mh = s.size(mug)
    yo, ym, yb = 5, 5 + oh / 2 + 2 + mh / 2, H - 4
    stop = 216.0
    # verses: buzzing, a blink now and then
    marks = [min(m, stop) for m in [1.0] + [t for h in ch for t in (h["a"], h["z"])] + [stop]]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b <= a:
            continue
        chorus = i % 2 == 1
        t, k = a, 0
        while t < b - 0.05:
            dur = (3.2, 0.12, 1.7, 0.1, 2.4, 0.18)[k % 6] if not chorus else b - a
            if k % 2 == 0:
                s.pic(oasis, t, min(b, t + dur), W / 2, yo, z=10)
            t += dur
            k += 1
        s.pic(mug, a, b, W / 2, ym, z=10)
        s.pic(bar, a, b, W / 2, yb, z=10)
    for h in ch:
        for t in h["low"]:
            s.wash(t, t + 0.2, (120, 20, 80), z=1, fade_out=0.15)
    # the sign switches off at the end
    s.pic(oasis, stop, stop + 1.2, W / 2, yo, fade_out=0.2, z=10)
    s.pic(mug, stop, stop + 2.0, W / 2, ym, fade_out=1.0, z=10)
    s.windows = [(0.0, end)]


def build(s):
    from flp_garage_left import solo
    m = model_arg()
    last = choruses(s)[-1]
    if s.W == 13 or "Upper-1" in m:
        bottle_window(s)
        solo(s, last, 0, travel=0.0, cover=True)          # 13 wide: dance on the spot
    elif s.W == 17 or "Upper-3" in m:
        jukebox_window(s)
        solo(s, last, 1, travel=0.0, cover=True)
    else:
        sign_window(s)
        solo(s, last, 2, travel=0.5, cover=True)
