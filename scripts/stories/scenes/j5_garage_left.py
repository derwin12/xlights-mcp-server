"""Jackson 5 'Santa Claus Is Coming To Town' - Matrix Garage Left (48x27, --overlay over the native layers): the puppet
Santa's fireplace from the video's opening in the verses and the bridge (brick hearth, the fire flickering on the
beats, three stockings, a garland with ice-blue lights); at the start of each hook run the sleigh crosses a moonlit
violet sky. The rest of each hook keeps the native effects.

    python matrix_scenes.py stories/scenes/j5_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from j5_common import ICEP, SANTA, SNOW, VIOL, WHITE, art, choruses, fit, sky, verses  # noqa: E402

PREFIX = "j5_garage_left"


def hearth(s, W, H, phase):
    def draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(60, 22, 20, 255))                      # brick wall
        for y in range(2, H, 3):
            d.line([(0, y), (W - 1, y)], fill=(40, 14, 14, 255))
            off = 0 if (y // 3) % 2 else 3
            for x in range(off, W, 6):
                d.point((x, y + 1), fill=(40, 14, 14, 255))
        d.rectangle([4, 6, W - 5, 8], fill=(120, 76, 44, 255))                          # mantel
        for x in range(4, W - 4):                                                       # garland with lights
            d.point((x, 9 + (x % 6 == 3)), fill=(30, 110, 60, 255))
            if x % 4 == (phase * 2) % 4:
                d.point((x, 10), fill=(ICEP if (x // 4) % 2 else WHITE) + (255,))
        fx0, fx1, fy0 = W // 2 - 10, W // 2 + 9, 13                                      # firebox
        d.rectangle([fx0 - 2, fy0 - 2, fx1 + 2, H - 1], fill=(150, 140, 136, 255))
        d.rectangle([fx0, fy0, fx1, H - 1], fill=(14, 6, 6, 255))
        d.rectangle([fx0 + 3, H - 3, fx1 - 3, H - 2], fill=(90, 50, 30, 255))          # logs
        import random
        rnd = random.Random(phase + 3)
        for x in range(fx0 + 3, fx1 - 2):                                               # flames
            top = H - 4 - rnd.randint(2, 7)
            for y in range(top, H - 3):
                f = (y - top) / max(1, H - 4 - top)
                col = (255, 230, 120) if f > 0.7 else (250, 140, 40) if f > 0.35 else (220, 50, 30)
                d.point((x, y), fill=col + (255,))
        for k, x in enumerate((8, W // 2 - 2, W - 12)):                                # stockings on the mantel
            col = (SANTA, (67, 105, 232), (194, 51, 175))[k]
            d.rectangle([x, 8, x + 3, 9], fill=SNOW + (255,))
            d.rectangle([x, 10, x + 3, 14], fill=col + (255,))
            d.rectangle([x + 2, 13, x + 5, 15], fill=col + (255,))
    return s.drawn(f"j5_hearth{W}x{H}p{phase}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    frames = [hearth(s, W, H, p) for p in range(2)]
    for a, b in verses(s):
        a, b = a + 0.1, b - 0.1
        if b - a < 2:
            continue
        marks = [a] + c.beats_in(a + 0.3, b - 0.3) + [b]
        for k, (p, q) in enumerate(zip(marks, marks[1:])):
            s.pic(frames[k % 2], p, q, W / 2, H / 2, fade_in=0.4 if p == a else 0, fade_out=0.4 if q == b else 0,
                  z=10)
        wins.append((a, b))
    team = art(s, "santasleigh", 1)
    tw, th = s.size(team)
    mn = fit(s, "moon", 10)
    for k, h in enumerate(choruses(s)):
        if not h["santa"]:
            continue
        t = h["santa"][0] - 0.4
        b = t + 4.0
        s.pic(sky(s, "j5_glsky2", (20, 50, 150), (100, 170, 250)), t, b, W / 2, H / 2, fade_in=0.3, fade_out=0.4, z=10)
        s.twinkle(t, b, (ICEP, WHITE), count=8, steps=30, z=11)
        s.pic(mn, t, b, W - 9, 8, fade_in=0.3, fade_out=0.4, z=12)
        flip = bool(k % 2)
        x0, x1 = (-tw / 2, W + tw / 2) if not flip else (W + tw / 2, -tw / 2)
        key = art(s, "santasleigh", 1, flip=flip)
        s.glide(key, [(t + 0.2, x0, 18), (t + 2.0, W / 2, 11), (b - 0.3, x1, 6)], z=14)
        wins.append((t, b))
    _ = VIOL
    s.windows = wins
