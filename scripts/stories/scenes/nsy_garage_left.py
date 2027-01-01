"""*NSYNC 'Merry Christmas, Happy Holidays' - Matrix Garage Left (48x27, --overlay over the native layers; the video
plays on Garage Right).

    python matrix_scenes.py stories/scenes/nsy_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

  verses / pre / bridge  the video's 'Goodwill to all men' dinner: a green banner with GOODWILL in white over a long
                         table in a red cloth, a garland of bulbs along the top; the bowls steam on the beats and the
                         bulbs take turns
  hook runs              from the run's first 'merry': the sleigh rides the video's giant ocean wave - it surfs in on
                         the crest, the wave curls under it and it lifts off into the night sky (4 s)
  start / end            the *NSYNC logo (user 2026-12-09: "add an NSYNC Logo on the matrix either at the start or
                         end"): a gold star + NSYNC in white over a scarlet underline on a dark panel, gold sparkle; it
                         pops in on the first 4.5 s and again over the last 4.5 s
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nsy_common import AMBER, LIME, SCARLET, SNOW, WHITE, XGREEN, art, choruses, sky, verses  # noqa: E402

PREFIX = "nsy_garage_left"


def dinner(s, W, H, phase):
    """The Goodwill dinner: banner, garland, table, bowls; `phase` 0/1 swaps the lit bulbs and the steam puffs."""
    def draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(40, 10, 12, 255))                        # dark red hall
        for x in range(W):                                                               # garland with bulbs
            y = 1 + (x % 8 in (3, 4))
            d.point((x, y), fill=(20, 110, 50, 255))
            if x % 4 == 2:
                lit = ((x // 4) + phase) % 2 == 0
                col = (SCARLET, AMBER, XGREEN, WHITE)[(x // 4) % 4]
                d.point((x, y + 1), fill=(col if lit else tuple(v // 4 for v in col)) + (255,))
        d.rectangle([5, 4, W - 6, 11], fill=(20, 150, 70, 255))                          # green banner
        d.rectangle([5, 4, W - 6, 4], fill=(10, 100, 45, 255))
        d.rectangle([5, 11, W - 6, 11], fill=(10, 100, 45, 255))
        d.rectangle([2, H - 9, W - 3, H - 6], fill=SCARLET + (255,))                     # table cloth
        d.rectangle([2, H - 6, W - 3, H - 5], fill=(170, 20, 20, 255))
        for x in (4, W - 5):                                                             # legs
            d.rectangle([x, H - 5, x, H - 1], fill=(110, 70, 40, 255))
        for k, x in enumerate(range(8, W - 6, 8)):                                       # bowls + steam
            d.rectangle([x - 2, H - 11, x + 2, H - 10], fill=SNOW + (255,))
            d.point((x - 1, H - 9), fill=SNOW + (255,))
            d.point((x + 1, H - 9), fill=SNOW + (255,))
            if (k + phase) % 2 == 0:
                d.point((x - 1, H - 13), fill=(200, 200, 200, 255))
                d.point((x, H - 14), fill=(160, 160, 160, 255))
                d.point((x + 1, H - 15), fill=(120, 120, 120, 255))
    return s.drawn(f"nsy_dinner{W}x{H}p{phase}", W, H, draw)


def wave(s, W, H, curl):
    """The giant ocean wave from the video; `curl` 0..3 = how far the crest has rolled over."""
    def draw(d, im):
        import math
        base = H - 4
        for x in range(W):
            crest = base - round(10 * math.exp(-((x - (14 + curl * 5)) / 10.0) ** 2)) - 2
            d.line([(x, crest), (x, H - 1)], fill=(20, 90, 200, 255))
            d.point((x, crest), fill=(220, 245, 255, 255))
            if x % 3 == 0:
                d.point((x, min(H - 1, crest + 3)), fill=(60, 150, 230, 255))
        cx = 14 + curl * 5
        for k in range(curl + 1):                                                         # the curling lip
            d.point((cx + 2 + k, base - 12 + k), fill=(240, 250, 255, 255))
            d.point((cx + 3 + k, base - 11 + k), fill=(170, 220, 255, 255))
    return s.drawn(f"nsy_wave{W}x{H}c{curl}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    frames = [dinner(s, W, H, p) for p in range(2)]
    banner = s.word("GOODWILL", WHITE)
    bw, bh = s.size(banner)
    for a, b in verses(s):
        a, b = a + 0.1, b - 0.1
        if b - a < 2:
            continue
        marks = [a] + c.beats_in(a + 0.3, b - 0.3) + [b]
        for k, (p, q) in enumerate(zip(marks, marks[1:])):
            fi, fo = (0.4 if p == a else 0), (0.4 if q == b else 0)
            s.pic(frames[k % 2], p, q, W / 2, H / 2, fade_in=fi, fade_out=fo, z=10)
        s.pic(banner, a, b, W / 2, 8, fade_in=0.4, fade_out=0.4, z=12)
        wins.append((a, b))
    for k, h in enumerate(choruses(s)):
        if not h["santa"]:
            continue
        t = h["santa"][0] - 0.4
        b = min(t + 4.2, h["z"] - 0.1)
        s.pic(sky(s, "nsy_glsky", (6, 10, 40), (20, 40, 110)), t, b, W / 2, H / 2, fade_in=0.3, fade_out=0.4, z=10)
        s.twinkle(t, b, (WHITE, AMBER), count=6, steps=30, z=11)
        step = (b - t) / 4
        for j in range(4):
            s.pic(wave(s, W, H, j), t + j * step, t + (j + 1) * step, W / 2, H / 2,
                  fade_in=0.3 if j == 0 else 0, fade_out=0.4 if j == 3 else 0, z=12)
        flip = bool(k % 2)
        key = art(s, "santasleigh", 1, flip=flip)
        tw, th = s.size(key)
        x0, x1 = (-tw / 2, W + tw / 2) if not flip else (W + tw / 2, -tw / 2)
        s.glide(key, [(t + 0.2, x0, H - 10), (t + 2.2, W / 2, H - 14), (b - 0.2, x1, 4)], z=14)
        wins.append((t, b))
    # the *NSYNC logo at the start and the end
    panel = s.drawn(f"nsy_logopanel{W}x{H}", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1],
                                                                          fill=(10, 4, 6, 255)))
    star = s.drawn("nsy_logostar", 7, 7, lambda d, im: (
        d.polygon([(3, 0), (4, 2), (6, 2), (5, 4), (6, 6), (3, 5), (0, 6), (1, 4), (0, 2), (2, 2)], fill=AMBER + (255,)),
        d.point((3, 3), fill=WHITE + (255,))))
    word = s.word("NSYNC", WHITE, font=6)
    ww, wh = s.size(word)
    bar = s.drawn(f"nsy_logobar{ww}", ww, 1, lambda d, im: d.line([(0, 0), (ww - 1, 0)], fill=SCARLET + (255,)))
    x0 = (W - (ww + 8)) / 2
    for a, b in ((0.3, 4.8), (c.duration - 4.6, c.duration - 0.1)):
        s.pic(panel, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.4, z=30)
        s.show(star, a + 0.2, b, x0 + 3.5, H / 2 - 3, enter="pop", exit="fade", z=32)
        s.show(word, a + 0.5, b, x0 + 8 + ww / 2, H / 2, enter="pop", exit="fade", z=32)
        s.show(bar, a + 0.8, b, x0 + 8 + ww / 2, H / 2 + wh / 2 + 2, enter="left", exit="fade", z=32)
        s.twinkle(a + 0.4, b, (AMBER, WHITE), count=6, steps=25, z=31)
        s.ring(a + 0.5, W / 2, H / 2, AMBER, r=30, width=2, dur=0.8, z=33)
        wins.append((a, b))
    _ = LIME
    s.windows = wins
