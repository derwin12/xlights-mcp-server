"""Ella Langley 'Choosin' Texas' - drawn scenes on both mega trees (--overlay; AA Mega Super Tree 32x75, AA Mega
Tree 28x50), replacing the emoji LyricIcons. The user's shaders play between the scenes; each hook moment is a short
night-sky scene: the object rises up the tree, boots climb it on 'step', and on 'texas' the lone star climbs to the
top with red / white / blue rings and TEXAS across the middle. Ending: the star on top, the state below it.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from choosin_common import BLUE, GOLD, NIGHT, OUTRO, RED, SPRITE, WHITE, art, events, sized  # noqa: E402

PREFIX = "ct_tree"
FLAG = (RED, WHITE, BLUE)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    cx = W // 2
    kmax = 3 if H >= 70 else 2
    sc = events(s)
    for kind, a, b, t in sc:
        s.wash(a, b, NIGHT, z=1, fade_in=0.25, fade_out=0.3)
        s.twinkle(a, b, (WHITE, GOLD), count=10, z=3, fade=0.25)
        beats = c.beats_in(t, b)
        if kind == "texas":
            star = sized(s, "lonestar", kmax, W - 2, H)
            s.glide(star, [(a, cx, H + 12), (t + 0.5, cx, round(H * 0.14)), (b, cx, round(H * 0.14))], z=24)
            for j, col in enumerate(FLAG):
                s.ring(t + 0.5 + j * 0.18, cx, round(H * 0.14), col, r=H * 0.5, width=2, dur=0.7, z=12)
            s.show(s.word("TEXAS", WHITE, shade=RED), t + 0.4, b, cx, round(H * 0.5), enter="pop", enter_s=0.3,
                   exit="fade", exit_s=0.3, z=26)
            continue
        if kind == "step":
            k = fit_k = 2 if H >= 70 else 1
            for j, fl in enumerate((False, True)):
                boot = art(s, "boot", fit_k)
                x = cx + (-5, 5)[j] * k
                pts = [(a, x, H + 10)]
                steps = beats[j::2]
                for n, bt in enumerate(steps):
                    pts.append((bt, x, H - (n + 1) * (H * 0.75) / (len(steps) + 1)))
                s.glide(boot, pts + [(b, x, pts[-1][2])], z=20 + j)
            continue
        sp = sized(s, SPRITE[kind], kmax, W - 4, H * 0.5)
        y = round(H * 0.45)
        s.glide(sp, [(a, cx, H + 14), (t + 0.3, cx, y)], z=20)
        s.hold(sp, t + 0.3, b, cx, y, hits=beats[::2], amp=2, fade_out=0.3, z=20)
        s.ring(t + 0.3, cx, y, GOLD if kind not in ("santa", "gift") else RED, r=H * 0.35, width=2, dur=0.6, z=12)
    end = c.duration - 0.2
    s.wash(OUTRO, end, NIGHT, z=1, fade_in=0.4, fade_out=1.2)
    s.twinkle(OUTRO, end, (WHITE, GOLD, RED), count=14, z=3)
    star = sized(s, "lonestar", kmax, W - 2, H)
    s.show(star, OUTRO + 0.2, end, cx, round(H * 0.12), enter="top", enter_s=0.5, exit="fade", exit_s=1.2, z=24)
    s.show(sized(s, "texas", 2, W - 2, H * 0.4), OUTRO + 0.6, end, cx, round(H * 0.6), enter="bottom", enter_s=0.5,
           exit="fade", exit_s=1.2, z=22)
    for j, col in enumerate(FLAG):
        s.ring(OUTRO + 0.4 + j * 0.2, cx, round(H * 0.12), col, r=H * 0.6, width=2, dur=0.8, z=12)
    s.windows = [(0.0, 0.0)]
    for kind, a, b, _ in sc:
        print(f"  {kind:8s} {a:6.2f} - {b:6.2f}")
