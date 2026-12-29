"""Alex Warren 'Ordinary' - the mega trees (--overlay; cut only inside each scene).

    ... --model "AA Mega Super Tree" --size 32x75 --overlay   /   --model "AA Mega Tree" --size 28x50 --overlay

Choruses: the whole cone is stained glass, the panes glowing round it on the beat, stacked hook words down the front
(TOUCH / DUST). Quieter moments: an hourglass on 'time', the paint running down on 'masterpiece', the vine climbing on
'vine', an angel rising on 'angels', one tall candle through the hushed chorus, the couple lifted into the sunset at the
end. Objects at most half the tree wide; the second tree has its own glass colours.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
from ord_common import (CREAM, GLASS, GOLD, P, PERI, ROSE, TEAL, WHITE, WINE, angel_im, block_im, candle_im, dust, glass_im,  # noqa: E402
                        hourglass_im, paste, put, rgba, sky, steps, times, vtext)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "ord_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    wins = []
    sets = [GLASS, (PERI, GOLD, TEAL, CREAM, ROSE, WINE), (ROSE, CREAM, PERI, GOLD, WINE, TEAL), (TEAL, GOLD, ROSE, PERI, CREAM, GOLD)]
    if TWO:
        sets = sets[2:] + sets[:2]

    def stack(text, cols, shade):
        im = s.images[vtext(s, text, cols, shade)]
        h = min(H - 4, round(len(text) * H * .17))
        big = im.resize((FW - 2, h), Image.NEAREST)
        return s.drawn(f"ord_stack{text}{W}_{cols[0][0]}{cols[0][2]}_{shade[0]}", FW - 2, h, lambda d, cv: cv.paste(big, (0, 0)))

    def vine(t, b, grow_s):
        """A vine winding up round the cone, leaves and grapes, from the bottom."""
        n = 8
        for g in range(1, n + 1):
            def draw(d, im, g=g):
                top = H - 1 - (H - 3) * g / n
                y = H - 1
                while y > top:
                    x = (X + W * .5 * math.sin((H - y) / H * 4 * math.pi)) % W
                    d.rectangle([x - 1, y, x + 1, y], fill=rgba(C.LEAF_D))
                    if y % 6 == 0:
                        sg = 1 if (y // 6) % 2 else -1
                        d.polygon([(x, y), (x + 4 * sg, y - 2), (x + 4 * sg, y + 2)], fill=rgba(C.LEAF))
                    if y % 12 == 3:
                        for gx, gy in ((-1, 1), (1, 1), (0, 3), (-1, 3), (1, 3), (0, 5)):
                            d.rectangle([x + gx, y + gy, x + gx + 1, y + gy + 1], fill=rgba(C.GRAPE))
                    y -= 1
            p = t + (g - 1) * grow_s / n
            put(s, f"tvine{W}_{g}", draw, p, p + grow_s / n if g < n else b, z=16, fade_out=.3 if g == n else 0)

    # ------------------------------------------------------------ the intro: the tree is a harp, its strings plucked with the record
    a, b = 0.0, P["intro"][1] + .2
    s.pic(sky(s, (24, 20, 66), (70, 50, 120), .7), a, b, X, H / 2, z=1, fade_out=.3)
    def cone(ring=(), bow=0):                                            # the tree IS the harp: six strings on each half
        ring = dict(ring)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for x in range(W):
            u = (x % (W / 2)) / (W / 2)
            top, foot = round(H * (.10 + .04 * math.sin(2 * math.pi * u))), round(H * (.97 - .10 * u))
            d.line([(x, top - 3), (x, top)], fill=rgba(GOLD))
            d.point((x, top - 3), fill=rgba((255, 226, 130)))
            d.line([(x, foot), (x, H - 1)], fill=rgba(GOLD))
            d.line([(x, foot + 2), (x, H - 1)], fill=rgba((84, 66, 160)))
        y0, y1 = round(H * .15), round(H * .86)
        for half in (0, 1):
            for n in range(6):
                x = int((half * 6 + n + .3) * W / 12)
                k = ring.get(n, 0)
                if k >= 1:
                    d.rectangle([x, y0, x + 1, y1], fill=rgba(C.NOTE_COL[n]))
                    d.line([(x + (bow > 0), y0 + H // 6), (x + (bow > 0), y1 - H // 6)], fill=rgba(WHITE))
                else:
                    d.line([(x, y0), (x, y1)], fill=rgba(C.dim(C.NOTE_COL[n], .2 + .6 * k)))
        return im
    C.harp(s, W, H, 0, 0, a, b, z=16, draw=cone)
    wins.append((a, b))

    # ------------------------------------------------------------ the choruses: a cone of stained glass
    for i, nm in enumerate(("ch1a", "ch1b", "ch2a", "ch2b", "final")):
        a, b = P[nm]
        if nm in ("ch1b", "ch2b"):                                # the second half opens on the glass, then gives the tree back
            b = max(times(s, "dust", a, b) + [a + 9]) + 3.0
        cols = sets[i % 4]
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            lit = min(1.0, .2 + (p - a) / 3.5) if nm in ("ch1a", "ch2a") else 1.0
            v = round(lit * 10) / 10
            paste(s, f"tg{W}_{i % 4}_{v}_{k % 3}", glass_im(W, H, v, k % 3, 7 if W > 30 else 6, 3 + i, arch=False, cols=cols), p, q, z=2)
        for t in times(s, "vine", a, b):
            vine(t - .6, t + 2.6, 1.6)
        for k, t in enumerate(times(s, "angels", a, b)):
            z = FW - 2
            for j, (p, q) in enumerate(steps(c, t, min(b, t + 4.2), 1)):
                im = angel_im(z, j, CREAM if not TWO else ROSE)
                im = im if im.width <= FW else im.crop(((im.width - FW) // 2, 0, (im.width + FW) // 2, im.height))
                u0, u1 = (p - t) / 4.2, (q - t) / 4.2
                y0, y1 = H * (.6 - .4 * u0), H * (.6 - .4 * u1)
                put(s, f"disc{FW}", lambda d, im_: d.ellipse([0, 0, FW - 1, z + 3], fill=rgba((40, 44, 110))), p, q, W=FW, H=z + 4,
                    at=(X - FW / 2, y0 - 2), to=(X - FW / 2, y1 - 2), z=18)
                paste(s, f"ta{FW}_{j % 2}", im, p, q, at=(X - im.width / 2, y0), to=(X - im.width / 2, y1), z=20)
        for t in times(s, "touch", a, b):
            s.show(stack("TOUCH", (WHITE, CREAM), ROSE if not TWO else PERI), t, t + 1.2, X, H * .52, enter="pop", enter_s=.1, exit="fade", exit_s=.2, z=30)
        for t in times(s, "dust", a, b):
            s.show(stack("DUST", (WHITE, CREAM), GOLD if not TWO else TEAL), t, t + 1.4, X, H * .5, enter="pop", enter_s=.1, exit="fade", exit_s=.4, z=30)
            dust(s, t, t + 2.4, 0, W, 0, H, n=26, seed=i, z=28, size=2)
        for t in c.bars_in(a, b - .7)[::4]:
            s.ring(t, X, H * .5, WHITE, r=H * .6, width=4, dur=.8, z=14)
        if nm == "final":
            s.twinkle(a, b, (WHITE, GOLD), count=8, z=12)
        wins.append((a, b))

    # ------------------------------------------------------------ verse 1: the hourglass, then the paint runs down
    t0 = (times(s, "time", 8, 30) or [18.0])[0]
    t1 = (times(s, "masterpiece", 8, 30) or [23.6])[0]
    s.pic(sky(s, (14, 40, 64), (40, 96, 104), .6), t0 - .4, t1, X, H / 2, z=1, fade_in=.6)
    gh = round(H * .5)
    for k in range(6):
        p = t0 + (t1 - t0) * k / 6
        im = hourglass_im(FW - 1, gh, k / 6)
        paste(s, f"thg{W}_{k}", im, p, t0 + (t1 - t0) * (k + 1) / 6, at=(X - im.width / 2, H * .3), z=12)
    end = P["pre1"][0] + 1.0
    s.pic(sky(s, (14, 40, 64), (60, 120, 124), .75), t1, end, X, H / 2, z=1, fade_out=.6)      # never a black cone under the paint
    n = 8
    for g in range(1, n + 1):
        def paint(d, im, g=g):
            cw = 4
            for j in range(0, W, cw):
                h = min(H, H * g / n * (.7 + .3 * ((j * 7) % 5) / 4) * (1.25 if g == n else 1))
                if g == n:
                    h = H
                d.rectangle([j, 0, j + cw - 1, h - 1], fill=rgba(sets[0][(j // cw) % 6]))
                d.ellipse([j, h - 3, j + cw - 1, h + 1], fill=rgba(sets[0][(j // cw) % 6]))
        p = t1 + (g - 1) * .15
        put(s, f"tpaint{W}_{g}", paint, p, p + .15 if g < n else end, z=20, fade_out=.8 if g == n else 0)
    wins.append((t0 - .4, end))

    # ------------------------------------------------------------ the hush: one tall candle
    a, b = P["hush"]
    s.pic(sky(s, (30, 12, 44), (120, 34, 60), .6), a, b, X, H / 2, z=1, fade_in=.6)
    s.twinkle(a, b, (GOLD, ROSE) if not TWO else (PERI, ROSE), count=5, z=3)
    ch = round(H * .74)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        im = candle_im(ch, k, CREAM, w=9)
        paste(s, f"tcnd{W}_{k % 4}", im, p, q, at=(X - im.width / 2, H - ch), z=10)
    for t in c.bars_in(a, b - 1.4)[::2]:
        s.ring(t, X, H * .38, GOLD, r=FW, width=2, dur=1.2, z=6)
    wins.append((a, b))

    # ------------------------------------------------------------ outro: the finished golden heart lifts into the sunset
    a, b = P["outro"][0], C.END
    s.pic(sky(s, (60, 40, 110), (240, 130, 60), .85), a, b, X, H / 2, z=1, fade_out=1.0)
    paste(s, f"theart{W}", block_im(FW, FW, 5), a, b, at=(X - FW / 2, H * .55), to=(X - FW / 2, H * .2), z=10, fade_out=.9)
    wins.append((a, b))
    s.windows = sorted(wins)
