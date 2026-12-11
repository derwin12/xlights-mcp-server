"""'The Thunder Rolls' - Matrix-mini-left + Matrix-mini-right (one stage): the car's windshield, one half per window.

    python matrix_scenes.py stories/scenes/thunder_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

The wall between the two minis is the car's centre pillar. A new scene per part of the song:
  intro      rain beads on both halves of the glass, the neon of the motel glows red / yellow through it
  verse 1    the wipers start: one wiper per window sweeping on the beats (left on 1 and 3, right on 2 and 4)
  hook 1     lightning: a bolt jumps from one window to the other on each 'thunder' and every bar
  verse 2    the dashboard at night: the 3:30 clock on the left, the radio's green glow on the right; the
             wipers slow down (every bar)
  chorus 1   a bolt on 'thunder' crosses the pillar, both windows flash white on 'lightnin'; rain lashes
  verse 3    headlights in the rain: two lamps, one in each window, growing as he pulls in; the porch lamp
  chorus 2   wipers flat out on every beat in storm colours, bolts crossing on every 'thunder'
  outro      the rain eases on the glass, the wipers stop, the windows go dark
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (AMBER, INDIGO, NEON, NEONY, PINE, STEEL, VIOLET, WHITE, art, art_big,  # noqa: E402
                            bolt_path, choruses, rainfall, sky, times)

PREFIX = "thunder_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


WIPER_ANGLES = [86, 72, 58, 44, 30, 17, 5]          # degrees from straight up: parked along the bottom -> upright


def wiper_frame(st, ang, col):
    """One position of a wiper: the arm hinged at the bottom middle of the window, rotated `ang` degrees from straight
    up; dark arm near the pivot, the lighter rubber blade along its outer part."""
    import math
    W, H = st.W, st.H
    px, py = 1, H - 1                            # hinged at the bottom-LEFT corner, like a car's wipers (user: the pivot "in the middle .. is wrong")
    L = H * 1.1

    def draw(d, im):
        dx, dy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
        d.line([(px, py), (px + dx * L * 0.35, py + dy * L * 0.35)], fill=(70, 72, 84, 255), width=1)
        d.line([(px + dx * L * 0.35, py + dy * L * 0.35), (px + dx * L, py + dy * L)], fill=tuple(col) + (255,),
               width=2)
    return st.drawn(f"tr_wiper{W}x{H}a{ang}c{col[0]}_{col[1]}", W, H, draw)


def wiper_at(st, ang, col=(150, 160, 185)):
    """Where to centre a wiper frame: pictures are trimmed to what they draw, so draw it once and centre on its box."""
    from PIL import Image, ImageDraw

    class _Probe:
        W, H = st.W, st.H

        def drawn(self, key, w, h, fn):
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            fn(ImageDraw.Draw(im), im)
            return im
    bx = wiper_frame(_Probe(), ang, col).getbbox()
    return (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2


def wiper(st, s, t, dur, side, col=(150, 160, 185)):
    """A wiper pivoting on its hinge at the bottom of the window, sweeping the arc across the glass and back
    (user 2026-12-06: "could we use rotation to make them act like wipers"). side 0 starts on the left, 1 on the
    right. Each stroke is a quick run of angle frames."""
    angs = WIPER_ANGLES                              # both windows sweep the same way (paired wipers)
    run = angs + angs[::-1][1:]                      # out and back
    step = dur / len(run)
    for i, ang in enumerate(run):
        st.pic(wiper_frame(st, ang, col), t + i * step, t + (i + 1) * step, *wiper_at(st, ang, col), z=25)
    STROKES.setdefault(id(st), (st, []))[1].append((t, t + dur, angs[0], col))


STROKES = {}


def park_wipers(gap=3.5):
    """Between strokes less than `gap` s apart the arm rests where the last stroke ended (real wipers park on the
    glass), so they don't vanish between sweeps."""
    for st, strokes in STROKES.values():
        strokes.sort()
        for (a0, a1, rest, col), (b0, _, _, _) in zip(strokes, strokes[1:]):
            if 0.05 < b0 - a1 < gap:
                st.pic(wiper_frame(st, rest, col), a1, b0, *wiper_at(st, rest, col), z=25)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    ch = choruses(s)
    storm = ("tr_mstorm", (6, 6, 26), (30, 30, 70))

    def bg(a, b, key=storm, fi=0.6, fo=0.4):
        for st in (sl, sr):
            st.pic(sky(st, key[0], *key[1:]), a, b, st.W / 2, st.H / 2, fade_in=fi, fade_out=fo, z=1)

    def rain(a, b, n=10):
        for st in (sl, sr):
            rainfall(st, a, b, n=n, z=5)

    def jump(t, k):
        """A bolt in one window, then the other a beat-fraction later (it crosses the pillar)."""
        for i, st in enumerate((sl, sr) if k % 2 == 0 else (sr, sl)):
            b_ = bolt_path(st, 9, st.H - 2, seed=k * 2 + i)
            st.pic(b_, t + i * 0.12, t + i * 0.12 + 0.3, st.W / 2 + (-4, 4)[(k + i) % 2], st.H / 2, fade_out=0.15, z=28)
            st.wash(t + i * 0.12, t + i * 0.12 + 0.08, (190, 190, 255), z=3)

    # intro: rain on the glass, neon glowing through
    a, b = 0.4, 17.6
    bg(a, b, fi=1.5)
    rain(a + 0.5, b, n=8)
    sl.pic(sl.word("VAC", WHITE, font=6, shade=NEON), a + 2, b, sl.W / 2, 8, fade_in=1.5, fade_out=0.5, z=4)
    sr.pic(sr.word("ANCY", WHITE, font=6, shade=NEON), a + 2, b, sr.W / 2, 8, fade_in=1.5, fade_out=0.5, z=4)
    for st in (sl, sr):
        st.twinkle(a + 1, b, (NEON, NEONY, STEEL), count=8, steps=30, z=3)
    # verse 1: the wipers
    a, b = b, ch[0]["a"]
    bg(a, b)
    rain(a, b, n=10)
    for t in c.bars_in(a + 0.5, b - 1.6):
        for side, st in enumerate((sl, sr)):
            wiper(st, s, t + side * 0.15, 1.5, side)
    # hook 1: bolts jump the pillar
    h = ch[0]
    a, b = h["a"], h["z"]
    bg(a, b, fi=0.2)
    rain(a, b, n=14)
    for k, t in enumerate(sorted(h["thunder"] + c.bars_in(a + 1, b - 0.5))):
        jump(t, k)
    # verse 2: the dashboard - 3:30 on the left, the radio's glow on the right; slow wipers
    a, b = b, ch[1]["a"]
    bg(a, b, key=("tr_mdash", (4, 4, 14), (16, 18, 40)))
    sl.show(art(sl, "clock"), a + 0.5, b, sl.W / 2, sl.H / 2 + 2, enter="fade", exit="fade", z=10)
    # the car radio (user 2026-12-06: the "FM" read as "PM" at 1:02): a green lit dial with a tuning needle, two knobs
    def radio(d, im):
        d.rectangle([0, 0, 20, 10], fill=(28, 28, 36, 255), outline=(90, 92, 105, 255))
        d.rectangle([2, 2, 18, 5], fill=(6, 60, 34, 255))
        for x in range(3, 18, 2):
            d.point((x, 5), fill=(8, 160, 92, 255))                        # dial marks
        d.line([(11, 2), (11, 5)], fill=(255, 80, 60, 255))               # the tuning needle
        for kx in (4, 16):
            d.ellipse([kx - 2, 7, kx + 1, 9], fill=(150, 150, 165, 255))    # knobs
    rad = sr.drawn("tr_radio21x11", 21, 11, radio)
    sr.show(rad, a + 0.5, b, sr.W / 2, sr.H / 2 + 2, enter="fade", exit="fade", z=10)
    for t in c.bars_in(a + 1, b - 1)[::2]:                                 # the dial glows a little brighter now and then
        sr.pic(sr.drawn("tr_radioglow", 15, 2, lambda d, im: d.rectangle([0, 0, 14, 1], fill=(40, 200, 120, 255))),
               t, t + 0.5, sr.W / 2, sr.H / 2 + 2 - 1.5, fade_in=0.15, fade_out=0.3, z=11)
    for t in c.bars_in(a + 0.5, b - 1.0):
        for side, st in enumerate((sl, sr)):
            wiper(st, s, t + side * 0.15, 0.9, side, col=(90, 100, 130))
    rain(a, b, n=6)
    # chorus 1: bolts across, white flashes on 'lightnin'
    h = ch[1]
    a, b = h["a"], h["z"]
    bg(a, b, fi=0.2)
    rain(a, b, n=18)
    for k, t in enumerate(h["thunder"] + c.bars_in(a + 1, b - 0.5)[::2]):
        jump(t, k)
    for t in h["strike"]:
        for st in (sl, sr):
            st.wash(t, t + 0.25, WHITE, z=30, fade_out=0.2)
    for t in c.bars_in(a, b - 1.4):
        for side, st in enumerate((sl, sr)):
            wiper(st, s, t + side * 0.12, 1.3, side, col=(140, 130, 190))
    # verse 3: headlights in the rain, one lamp per window, growing
    a, b = b, ch[2]["a"]
    bg(a, b)
    rain(a, b, n=10)
    drive_t = (times(s, "drive", a, b) or [a + 12])[0]

    def lamp(f):
        return s.drawn(f"tr_mlamp{f}", f, f, lambda d, im: d.ellipse([0, 0, f - 1, f - 1], fill=(255, 240, 190, 255)))
    for f, (p, q) in ((2, (a + 1, drive_t - 2)), (4, (drive_t - 2, drive_t)), (8, (drive_t, b - 0.3))):
        sl.pic(lamp(f), p, q, sl.W - 6, sl.H / 2 + 3, fade_in=0.3, z=12)
        sr.pic(lamp(f), p, q, 6, sr.H / 2 + 3, fade_in=0.3, z=12)
    for t in times(s, "lightnin", a, b) + times(s, "flashes", a, b):
        jump(t, 7)
    # chorus 2: wipers flat out, bolts on every 'thunder'
    h = ch[2]
    a, b = h["a"], h["z"]
    bg(a, b, key=("tr_mstorm2", (12, 4, 30), (50, 20, 80)), fi=0.2)
    rain(a, b, n=22)
    for k, t in enumerate(c.beats_in(a, b - 1.0)):
        if k % 2 == 0:                       # flat out = twice a bar, still a blade, not a flash
            for side, st in enumerate((sl, sr)):
                wiper(st, s, t + side * 0.1, 0.9, side, col=(150, 140, 200))
    for k, t in enumerate(h["thunder"] + h["strike"]):
        jump(t, k + 3)
    # outro: the rain eases, wipers stop, dark
    a, b = b, end
    bg(a, b, fo=2.5)
    rain(a, b - 20, n=10)
    rain(b - 20, b - 6, n=3)
    for t in c.bars_in(a, a + 16):
        for side, st in enumerate((sl, sr)):
            wiper(st, s, t + side * 0.2, 1.4, side, col=(90, 100, 130))
    park_wipers()
    s.windows = [(0.0, end)]
