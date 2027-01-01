"""Boney M. 'Rivers of Babylon' - the upper windows and the Seeds, each its own story (never copies of each other).

    python matrix_scenes.py stories/scenes/rob_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/rob_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/rob_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Window 1 (13x27)  the palm by the river: the palm sways on the beats; the sky turns from dawn to day to night
                    with the song parts; rain on 'wept'; in the bridge the palm gives way to a candle, burning
                    brighter on 'meditation'
  Window 3 (17x27)  the lyre hung on a branch over the water: its strings shimmer when the song says 'sing' /
                    'song', notes drift up in the hooks; in the bridge a heart that beats on 'heart'
  Seeds (28x41)     the far city on its hill at night: a few windows lit, more each hook, the star over it bursting
                    on 'zion'; the bridge: the video's schooner on the evening sea; the last hook: sunrise over the city
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import (HIB, NIGHT, RIVER, SEA, SUN, WHITE, art, sky, stars_bg, sunset, times,  # noqa: E402
                        water)

PREFIX = "rob_windows"


def parts():
    return [(n, a, b) for n, (a, b) in RC.PARTS]


def bridge_span():
    br = [(a, b) for n, a, b in parts() if n.startswith("br")]
    return br[0] if br else (0, 0)


def build(s):
    if s.W <= 14:
        palm_window(s)
    elif s.W <= 20:
        lyre_window(s)
    else:
        city_window(s)
    s.windows = [(0.0, s.cues.duration)]


SKIES = {"intro": ((40, 10, 40), (150, 60, 50)), "ch": ((10, 60, 140), (60, 150, 200)),
         "v": ((8, 30, 90), (30, 90, 150)), "inst": ((10, 70, 150), (90, 170, 210)),
         "br": (NIGHT, (20, 30, 80)), "outro": ((60, 16, 40), (170, 70, 50))}


def sky_for(name):
    for k, v in SKIES.items():
        if name.startswith(k):
            return v
    return SKIES["ch"]


def palm_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    ba, bb = bridge_span()
    for n, a, b in parts():
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.3:
            continue
        top, bot = sky_for(n)
        s.pic(sky(s, f"pw{n[:2]}", top, bot), a, b, W / 2, H / 2, fade_in=0.5 if a < 1 else 0,
              fade_out=0.6 if b >= end else 0, z=1)
    # the river along the bottom, rolling
    t, k = 0.3, 0
    while t < end - 0.05:
        q = min(end, t + 0.2)
        s.pic(water(s, W, 4, (k % 12) / 12, key="pww"), t, q, W / 2, H - 2, fade_in=0.5 if k == 0 else 0,
              fade_out=0.6 if q >= end else 0, z=4)
        t, k = q, k + 1
    # the palm, swaying (flipped every other beat), except in the bridge
    palm = art(s, "palm", 1)
    palmf = art(s, "palm", 1, flip=True)
    pw, ph = s.size(palm)
    beats = [0.3] + [x for x in c.beats_in(0.5, end - 0.3) if not (ba - 0.2 <= x < bb)] + [end]
    for j, (p, q) in enumerate(zip(beats, beats[1:])):
        if ba - 0.2 <= p < bb:
            continue
        q = min(q, ba) if p < ba else q
        s.pic((palm, palmf)[j % 2], p, q, W / 2, H - 4 - ph / 2, fade_in=0.5 if j == 0 else 0,
              fade_out=0.6 if q >= end else 0, z=6)
    # rain on 'wept'
    dr = art(s, "drop", 1)
    for t in times(s, "wept"):
        for j in range(10):
            tj = t + 0.15 * j
            x = 1 + (j * 5) % (W - 2)
            s.glide(dr, [(tj, x, -2), (tj + 0.9, x, H - 4)], z=8)
    # the bridge: a candle, brighter on 'meditation'
    if bb > ba:
        cd = art(s, "candle", 1)
        cw, chh = s.size(cd)
        s.pic(cd, ba, bb, W / 2, H - 4 - chh / 2, fade_in=0.6, fade_out=0.6, z=6)
        for t in times(s, "meditat", ba, bb):
            s.ring(t, W / 2, H - 4 - chh + 1, SUN, r=7, width=1, dur=0.8, z=8)
        s.twinkle(ba, bb, (SUN,), count=3, z=2)
    # the sun / moon in each part's sky
    sun, moon = art(s, "sun", 1), art(s, "moon", 1)
    for n, a, b in parts():
        a, b = max(a, 0.3), min(b, end)
        if b - a < 1.0 or n.startswith("br"):
            continue
        night = n.startswith("v")
        s.pic(moon if night else sun, a, b, W / 2 + (2 if night else 0), 5 if not night else 6,
              fade_in=0.6, fade_out=0.6, z=3)


def lyre_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    ba, bb = bridge_span()
    s.pic(sky(s, "lw", (6, 30, 70), (16, 80, 120)), 0.3, end, W / 2, H / 2, fade_in=0.5, fade_out=0.6, z=1)
    # the willow branch across the top, its fronds hanging down
    def branch(d, im):
        d.line([(0, 1), (W - 1, 3)], fill=(120, 80, 40, 255))
        for x in range(1, W, 3):
            d.line([(x, 2), (x + (1 if x % 2 else -1), 9 + x % 4)], fill=(72, 152, 24, 255))
    s.pic(s.drawn(f"rob_willow{W}", W, 14, branch), 0.3, end, W / 2, 7, fade_in=0.5, fade_out=0.6, z=8)
    t, k = 0.3, 0
    while t < end - 0.05:
        q = min(end, t + 0.2)
        s.pic(water(s, W, 5, (k % 12) / 12, key="lww"), t, q, W / 2, H - 2.5, fade_in=0.5 if k == 0 else 0,
              fade_out=0.6 if q >= end else 0, z=4)
        t, k = q, k + 1
    ly = art(s, "lyre", 1)
    lw, lh = s.size(ly)
    ly_y = 9 + lh / 2
    for a, b in ((0.3, ba if bb > ba else end), (bb, end)):
        if b - a > 0.5:
            s.pic(ly, a, b, W / 2, ly_y, fade_in=0.5, fade_out=0.6, z=6)
    # strings shimmer on 'sing' / 'song'
    sh = s.drawn("rob_lstr", lw - 4, lh - 5, lambda d, im: [d.line([(x, 0), (x, lh - 6)], fill=(255, 255, 255, 255))
                                                          for x in range(1, lw - 4, 2)])
    for t in times(s, "sing") + times(s, "song"):
        for j in range(4):
            s.pic(sh, t + 0.12 * 2 * j, t + 0.12 * (2 * j + 1), W / 2, ly_y, z=7)
    # notes drift up from the lyre through every hook
    nt = art(s, "note", 1)
    for n, a, b in parts():
        if not n.startswith("ch"):
            continue
        for j, t in enumerate(c.beats_in(a + 0.3, b - 1.0)[::2]):
            x = W / 2 + (j % 3 - 1) * 4
            s.glide(nt, [(t, x, ly_y), (t + 1.6, x + (2 if j % 2 else -2), -4)], z=9)
    # the bridge: a heart beating on 'heart'
    if bb > ba:
        hrt = art(s, "heart", 1)
        s.hold(hrt, ba, bb, W / 2, ly_y, hits=times(s, "heart", ba, bb) + c.bars_in(ba + 0.5, bb - 0.5)[::2],
               amp=2, fade_in=0.6, fade_out=0.6, z=6)
        for t in times(s, "heart", ba, bb):
            s.ring(t, W / 2, ly_y, HIB, r=9, width=1, dur=0.7, z=8)


def city_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    ba, bb = bridge_span()
    hooks = [(a, b) for n, a, b in parts() if n.startswith("ch")]
    last = hooks[-1] if hooks else (end - 10, end)
    # night sky with stars over the hill, until the last hook's sunrise
    night_end = last[0]
    for a, b in ((0.3, ba if bb > ba else night_end), (bb, night_end)):
        if b - a > 0.5:
            s.pic(stars_bg(s, W, H, seed=7), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    hill = s.drawn(f"rob_hill{W}", W, 10, lambda d, im: d.ellipse([-6, 0, W + 5, 19], fill=(36, 90, 12, 255)))
    ct = art(s, "city", 1)
    cw, chh = s.size(ct)
    cy = H - 9 - chh / 2
    dark = art(s, "city", 1, recolor={"C": "w"})
    for a, b in ((0.3, ba if bb > ba else end), (bb, end)):
        if b - a <= 0.5:
            continue
        s.pic(hill, a, b, W / 2, H - 5, fade_in=0.5, fade_out=0.6, z=3)
        # lit windows: dark until the first hook, then lit
        h0 = hooks[0][0] if hooks else a
        if a < h0:
            s.pic(dark, a, min(b, h0), W / 2, cy, fade_in=0.5, z=4)
        s.pic(ct, max(a, h0), b, W / 2, cy, fade_in=0.4, fade_out=0.6, z=4)
    st = art(s, "star", 1)
    for t in times(s, "zion"):
        if ba <= t < bb:
            continue
        s.show(st, t - 0.05, t + 2.2, W / 2, cy - chh / 2 - 6, enter="pop", exit="fade", z=10)
        s.ring(t, W / 2, cy - chh / 2 - 6, SUN, r=14, width=1, dur=0.8, z=11)
    s.twinkle(hooks[0][0] if hooks else 0.3, end, (SUN, WHITE), count=4, z=2)
    # the bridge: the schooner on the evening sea
    if bb > ba:
        s.pic(sunset(s, W, H - 8, key="cws"), ba, bb, W / 2, (H - 8) / 2, fade_in=0.6, fade_out=0.6, z=1)
        t, k = ba, 0
        while t < bb - 0.05:
            q = min(bb, t + 0.2)
            s.pic(water(s, W, 9, (k % 12) / 12, key="cww"), t, q, W / 2, H - 4.5, fade_in=0.6 if k == 0 else 0,
                  fade_out=0.6 if q >= bb else 0, z=3)
            t, k = q, k + 1
        bt = art(s, "boat", 1)
        bw, bh = s.size(bt)
        s.pic(bt, ba, bb, -bw / 2, H - 9 - bh / 2 + 1, to=(W + bw / 2, H - 9 - bh / 2 + 1), z=5)
    # the last hook: the sun rises behind the city
    a, b = last[0], end
    if b - a > 1:
        s.pic(sunset(s, W, H, key="cwr"), a, b, W / 2, H / 2, fade_in=1.5, fade_out=0.6, z=1)
        sun = art(s, "sun", 1)
        s.pic(sun, a, a + 4.0, W / 2, H - 8, to=(W / 2, 7), z=2)
        s.pic(sun, a + 4.0, b, W / 2, 7, fade_out=0.6, z=2)
