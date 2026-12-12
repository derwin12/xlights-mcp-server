"""PAW Patrol Theme - Matrix Garage Left (48x27, --overlay over the native layers; the theme video plays on Garage
Right). Original art only.

    python matrix_scenes.py stories/scenes/paw_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

  hook runs      PAW rises in on each 'paw', PATROL takes its place on 'patrol' (red / blue two-tone on a night-blue
                 card), sky rings on 'double' / 'roll' / 'go'
  verse          a seaside town street by day: rooftops, the sea behind, the hovercraft passing; houses' windows
                 blink on the beats
  roll call      the street again, a paw print in each name's colour pops along the rooftops
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import (BLUE, MINT, PUP_COLOURS, PUPS, RED, ROLL, SKY, VERSE1, VERSE2, WHITE, YELLOW,  # noqa: E402
                        art, choruses, times)

PREFIX = "paw_garage_left"


def street(s, W, H, phase):
    def draw(d, im):
        for y in range(H):
            f = y / (H - 1)
            d.line([(0, y), (W - 1, y)], fill=(int(40 + 90 * f), int(120 + 80 * f), int(220 + 20 * f), 255))
        d.rectangle([0, H - 12, W - 1, H - 9], fill=(54, 168, 216, 255))                # the sea behind
        cols = [(240, 102, 60), (252, 108, 216), (48, 198, 90), (255, 216, 0), (236, 28, 60), (54, 120, 216)]
        for k, x0 in enumerate(range(0, W, 8)):
            h = 8 + (k * 5) % 6
            top = H - h
            d.rectangle([x0, top, x0 + 6, H - 1], fill=cols[k % 6] + (255,))
            d.polygon([(x0 - 1, top), (x0 + 3, top - 3), (x0 + 7, top)], fill=(130, 60, 40, 255))
            for yy in range(top + 2, H - 2, 3):
                lit = (yy // 3 + phase + k) % 2 == 0
                d.point((x0 + 2, yy), fill=((255, 240, 160) if lit else (60, 60, 90)) + (255,))
                d.point((x0 + 4, yy), fill=((60, 60, 90) if lit else (255, 240, 160)) + (255,))
    return s.drawn(f"paw_street{W}x{H}p{phase}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    card = s.drawn(f"paw_gcard{W}x{H}", W, H, lambda d, im: [d.line([(0, y), (W - 1, y)], fill=(
        4, int(12 + 20 * y / H), int(50 + 60 * y / H), 255)) for y in range(H)])
    for k, h in enumerate(choruses(s)):
        a, b = h["a"], h["z"]
        s.pic(card, a, b, W / 2, H / 2, fade_in=0.2, fade_out=0.3, z=10)
        pats = h["town"]
        paws = h["santa"]
        for j, p in enumerate(paws):
            t = next((x for x in pats if x > p), p + 0.5)
            nxt = next((x for x in paws if x > t), b)
            w1 = s.word("PAW", (WHITE, YELLOW)[(k + j) % 2], font=6, scale=2, shade=(RED, BLUE)[(k + j) % 2])
            w2 = s.word("PATROL", (RED, BLUE)[(k + j) % 2], font=6, shade=(WHITE, YELLOW)[(k + j) % 2])
            s.show(w1, p - 0.05, t - 0.02, W / 2, H / 2, enter="bottom", enter_s=0.15, exit=None, z=14)
            s.show(w2, t - 0.02, min(nxt - 0.05, t + 1.6), W / 2, H / 2, enter="pop", enter_s=0.15, exit="fade", z=14)
        for t in h["thunder"]:
            if a <= t <= b:
                s.ring(t, W / 2, H / 2, SKY, r=34, width=2, dur=0.7, z=16)
        s.twinkle(a, b, (SKY, MINT), count=6, steps=25, z=11)
        wins.append((a, b))
    frames = [street(s, W, H, p) for p in range(2)]
    a, b = VERSE1[0] + 0.05, VERSE2[1] - 0.05
    marks = [a] + c.beats_in(a + 0.3, b - 0.3) + [b]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        s.pic(frames[k % 2], p, q, W / 2, H / 2, fade_in=0.3 if p == a else 0, fade_out=0.3 if q == b else 0, z=10)
    hc = art(s, "hovercraft", 1)
    hw, hh = s.size(hc)
    by = (times(s, "bay", *VERSE1) or [VERSE1[0] + 3])[0]
    s.glide(hc, [(by - 1.0, -hw / 2, H - 11 - hh / 2 + 3), (by + 2.5, W + hw / 2, H - 11 - hh / 2 + 3)], z=11)
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    for j, (t, name) in enumerate(calls):
        pp = art(s, "paw", 1, recolor={"W": {"marshall": "R", "rubble": "Y", "chase": "B", "rocky": "G",
                                              "zuma": "O", "skye": "P"}[name]})
        s.show(pp, t - 0.05, b, 4 + j * 8, 5, enter="pop", enter_s=0.12, exit="fade", z=14)
        s.ring(t, 4 + j * 8, 5, PUP_COLOURS[name], r=10, width=1, dur=0.5, z=15)
    wins.append((a, b))
    s.windows = wins
