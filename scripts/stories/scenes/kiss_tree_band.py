"""KISS 'Rock And Roll All Nite' - the band introduced one by one on the mega trees over the intro's fire / pinwheel
(user 2026-12-14: "we need something more than the guitar on the intro on the tree"). --overlay, cuts nothing:

    python matrix_scenes.py stories/scenes/kiss_tree_band.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_band.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

kiss_tree.py's gold guitar (7.0-12.8) is taken off the rows first (kiss_tree has it from 7.0 to 8.3 only now).
One member per bar of the riff's second half, each popping on with a ring in their colour and striking their rock
poses (kiss_common.POSES) on the beats:
  6.7  the gold guitar flies up the tree and spins on the beats
  8.4  Candy (guitar): kick, jump        10.1  Holly (drums): sticks up, twirl
  11.7 Rudy (bass): stomp, stomp          13.4  Snow (singer) last: arms up, rock horns - into verse 1
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image  # noqa: E402

import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, ICE, RED, SILVER, WHITE, fit  # noqa: E402

PREFIX = "kiss_tree_band"
ORDER = [("candy", RED, ("candy_kick", "candy_jump")), ("holly", GREEN, ("holly_sticks", "holly_sticks2")),
         ("deer", GOLD, ("deer_stomp", "deer_stomp2")), ("snow", ICE, ("snow_up", "snow_horns"))]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    big0 = lambda name, k=0.85: fit(s, name, FW * k, fmax=3.0, fy=FY)   # noqa: E731
    bars = [b for b in c.bars_in(6.5, 15.2)]                 # 6.733 8.382 10.054 11.702 13.374 15.023
    s.windows = [(0.0, 0.0)]                                 # cut nothing: the fire / pinwheel stay underneath
    big = lambda name, k=0.85: halo(big0(name, k))           # noqa: E731

    def halo(key):
        """The sprite with a 1-LED dark outline: readable over the bright fire, the fire still showing all round
        (v7's dark panels read as a lost transparent background - user)."""
        im = s.images[key]
        w, h = im.size
        out = Image.new("RGBA", (w + 2, h + 2), (0, 0, 0, 0))
        a = im.getchannel("A")
        grown = Image.new("L", (w + 2, h + 2), 0)
        for dx in (0, 1, 2):
            for dy in (0, 1, 2):
                grown.paste(255, (dx, dy), a)
        out.paste(Image.new("RGBA", (w + 2, h + 2), (12, 4, 8, 255)), (0, 0), grown)
        out.paste(im, (1, 1), im)
        return s.image(key.rsplit("/", 1)[1][:-4] + "_halo", out)

    # bar 1: the gold guitar flies up and spins on the beats
    g = big("guitar", 0.9)
    s.show(g, bars[0] + 0.05, bars[1], X, H * 0.5, enter="bottom", enter_s=0.35, exit="top", exit_s=0.25,
           hits=c.beats_in(bars[0] + 0.5, bars[1] - 0.3), amp=3, z=20)

    # then one member per bar
    for k, (who, col, poses) in enumerate(ORDER):
        a = bars[k + 1]
        b = bars[k + 2] if k + 2 < len(bars) else 15.023
        last = k == len(ORDER) - 1
        base = big(C.POSES[who][0])
        bw, bh = s.size(base)
        y = H * 0.62
        s.ring(a, X, y, col, r=W * 0.9, width=2, dur=0.5, z=18)
        s.ring(a + 0.15, X, y, WHITE, r=W * 0.7, width=1, dur=0.45, z=18)
        # base frame with the poses on the beats (beats 2 and 4: pose 1, beat 3: pose 2)
        bt = c.beats_in(a + 0.3, b - 0.1)
        segs, t = [], a
        for j, h in enumerate(bt):
            pk = big(poses[j % 2])
            if h > t + 0.05:
                segs.append((base, t, h))
            segs.append((pk, h, min(b, h + 0.3)))
            t = min(b, h + 0.3)
        if t < b:
            segs.append((base, t, b))
        for i, (key, p, q) in enumerate(segs):
            kw, kh = s.size(key)
            yy = y + (bh - kh) / 2
            if i == 0:
                s.show(key, p, q, X, yy, enter="pop", enter_s=0.2, exit=None, z=20)
            elif i == len(segs) - 1:
                s.show(key, p, q, X, yy, enter=None, exit="fade" if last else "top", exit_s=0.25, z=20)
            else:
                s.pic(key, p, q, X, yy, z=20)
        if who == "snow":          # the singer: pyro at both sides of the tree into the verse
            C.pyro(s, a + 0.2, b, X - FW * 0.55, H, round(FW * 0.3), round(H * 0.45), step=0.07, z=19)
            C.pyro(s, a + 0.2, b, X + FW * 0.55, H, round(FW * 0.3), round(H * 0.45), step=0.07, z=19)
    _ = (SILVER,)
