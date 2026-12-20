"""Aerosmith 'Dream On' - the mega trees (--overlay over the calm native layers of the verses; cut only inside each scene).

    python matrix_scenes.py stories/scenes/dream_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/dream_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

In every drop the WHOLE tree is neon bands racing round (four steps a beat) with the upright 8-bit guitarist in front; the
sung title stands on the tree as stacked letters DREAM, then ON. Quiet parts: a giant guitar, the day going by, the cup,
the hourglass. Objects and letters are at most half the tree wide. The second tree has its own band styles and colours.
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dream_common as C  # noqa: E402
from dream_common import (ACID, AQUA, FUCH, HOT, P, SUN, VIO, WHITE,  # noqa: E402
                          fit, guitar, hero_tall, hourglass, ons, steps, times, trip)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "dream_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    wins = []
    bands = {"rise1": ("rays", "warm", 0.6), "drop1": ("spiral", "full", 0.7), "drop2": ("tunnel", "hot", 0.7),
             "wave1": ("wave", "ice", 0.6), "wave2": ("flower", "acid", 0.65), "wave3": ("spiral", "full", 0.7),
             "scream": ("rays", "ice", 0.85), "drop3": ("melt", "full", 0.8)}
    if TWO:
        bands = {"rise1": ("rays", "acid", 0.6), "drop1": ("tunnel", "acid", 0.7), "drop2": ("spiral", "full", 0.7),
                 "wave1": ("flower", "hot", 0.6), "wave2": ("wave", "full", 0.65), "wave3": ("melt", "acid", 0.7),
                 "scream": ("spiral", "ice", 0.85), "drop3": ("spiral", "hot", 0.8)}

    def stack(text, cols, shade):
        """Stacked letters stretched to half the tree wide and nearly its height."""
        im = s.images[C.vtext(s, text, cols, shade)]
        h = min(H - 4, round(len(text) * H * 0.19))
        big = im.resize((FW - 2, h), Image.NEAREST)
        return s.drawn(f"dream_stack{text}{W}_{cols[0][0]}-{cols[0][2]}", FW - 2, h, lambda d, cv: cv.paste(big, (0, 0)))

    def player(a, b, ways, div=1, hide=()):
        for k, (p, q) in enumerate(steps(c, a, b, div)):
            if any(p < v - 0.02 and q > u + 0.02 for u, v in hide):
                continue
            key = hero_tall(s, k % 4, ways[k % len(ways)], FW, round(H * 0.78))
            s.pic(key, p, q, X, H - s.size(key)[1] / 2 - 2, z=20)

    def bands_behind(a, b, style, ramp, dim, div, rev):
        """trip(), but the bands right behind the player / title are dimmed so the figure stands out."""
        top = round(H * 0.16)
        for k, (p, q) in enumerate(steps(c, a, b, div)):
            key = C.psy(s, style, ramp, -k if rev else k, dim, True)

            def draw(d, cv, key=key):
                im = np.array(s.images[key]).astype(float)
                dist = np.abs(np.arange(W) + 0.5 - X)
                f = np.clip(0.3 + (dist - FW / 2) * 0.23, 0.3, 1.0)
                im[top:, :, :3] *= f[None, :, None]
                cv.paste(Image.fromarray(im.astype("uint8")), (0, 0))
            s.pic(s.drawn("dream_behind" + key.split("dream_psy")[-1].replace(".png", ""), W, H, draw), p, q, X, H / 2, z=1)

    def scene(a, b):
        wins.append((a, b))

    # ------------------------------------------------------------ the drops: the whole tree
    for nm, (sty, ramp, dim) in bands.items():
        a, b = P[nm]
        cuts = [a, b] if b - a < 14 else [a, (c.bars_in((a + b) / 2, b) or [(a + b) / 2])[0], b]
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            bands_behind(p, q, (sty, {"spiral": "rays", "tunnel": "flower", "melt": "spiral"}.get(sty, sty))[k], ramp, min(1.0, dim * 1.25),
                         6 if nm == "scream" else 4, k == 1)
        oo = ons(s, a - 0.3, b)
        words = []
        for k, (t, u) in enumerate(oo):
            q = min(oo[k + 1][0] if k + 1 < len(oo) else u + 1.0, u + 1.1, b)
            s.show(stack("DREAM", ((WHITE, SUN), (SUN, WHITE), (WHITE, AQUA))[k % 3], (AQUA, HOT, ACID)[k % 3]), t, u, X, H / 2,
                   enter="pop", enter_s=0.1, exit=None, z=30)
            s.show(stack("ON", ((SUN, SUN), (WHITE, WHITE), (SUN, SUN))[k % 3], (HOT, ACID, FUCH)[k % 3]), u, q, X, H / 2,
                   enter="pop", enter_s=0.1, exit=None, z=30)
            words.append((t, q))
        player(a, b, (1, 3, 5, 2) if not TWO else (4, 6, 2, 1), 2 if nm in ("rise1", "scream") else 1, words)
        for k, t in enumerate(c.bars_in(a, b - 0.5)):
            s.ring(t, X, H * 0.5, WHITE, r=H * 0.8, width=5, dur=0.7, z=12)
        scene(a, b)

    # ------------------------------------------------------------ quiet moments
    cols = (SUN, AQUA, HOT, ACID) if not TWO else (FUCH, ACID, AQUA, SUN)
    for a, b in ((12.4, 24.8), (142.04, 148.0)):                     # the giant guitar, a string a beat
        s.wash(a, b, (20, 4, 60), z=0, fade_in=0.8, fade_out=0.8)
        st = steps(c, a, b, 1)
        for k, (p, q) in enumerate(st):
            s.pic(guitar(s, FW, round(H * 0.9), cols[(k // 4) % 4], k % 5), p, q, X, H / 2, z=20,
                  fade_in=0.8 if k == 0 else 0, fade_out=0.8 if k == len(st) - 1 else 0)
        s.twinkle(a, b, (VIO, AQUA, HOT), count=14, z=3)
        scene(a, b)
    dusk = (times(s, "dusk") or [59.58])[0]
    a, b = dusk - 4.0, dusk + 2.8                                    # a day goes by
    trip(s, a, b, "wave", "warm", 0.5, 2, wrap=True)
    sun, moon = fit(s, "sun", FW, fmax=3, fy=FY), fit(s, "moon", FW * 0.8, fmax=3, fy=FY)
    sh = s.size(sun)[1]
    s.pic(sun, a, dusk + 0.3, X, H * 0.25, to=(X, H + sh / 2), z=20)
    s.pic(moon, dusk - 0.2, dusk + 1.4, X, H * 0.7, to=(X, H * 0.3), fade_in=0.2, fade_out=0.2, z=20)
    s.pic(sun, dusk + 1.2, b, X, H + sh / 2, to=(X, H * 0.4), z=22)
    scene(a, b)
    win = (times(s, "win") or [86.35])[0]
    s.wash(win, win + 2.3, (70, 0, 80), z=0, fade_out=0.4)
    s.show(fit(s, "cup", FW, fmax=3, fy=FY), win, win + 2.3, X, H * 0.5, enter="pop", exit="fade", hits=c.beats_in(win + 0.4, win + 2), amp=4, z=20)
    s.burst(win, win + 1.4, (SUN, FUCH), n=12, z=14)
    scene(win, win + 2.3)
    a, b = win + 2.4, P["break1"][1]
    trip(s, a, b, "melt", "calm", 0.5, 2, wrap=True)
    st = steps(c, a, b, 1)
    for k, (p, q) in enumerate(st):
        s.pic(hourglass(s, FW, round(H * 0.8), k / len(st)), p, q, X, H / 2, z=20)
    scene(a, b)
    trip(s, 148.17, 163.4, "spiral" if TWO else "wave", "calm", 0.5, 2, wrap=True)
    player(148.17, 163.4, (0,) if not TWO else (4,))
    scene(148.17, 163.4)
    a, b = P["outro"]
    trip(s, a, b, "wave", "calm", 0.45, 1, wrap=True, fade=0.6)
    s.pic(moon, a + 0.6, b, X, H * 0.8, to=(X, H * 0.3), fade_in=0.8, fade_out=1.2, z=20)
    scene(a, b)
    s.windows = sorted(wins)
