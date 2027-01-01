"""'That Time Of Year' - the mega trees (--overlay; the native layers show through elsewhere).

t1 (59.8): the cone wrapped as one huge present. t3 (138.5): candles climbing round it, one ring more every beat. slow: one tall
candle under the stars. final + outro: the whole cone is the Christmas tree. The second tree has swapped colours.
The other parts are storybook pages, see adv_tree_story.py; only the ride keeps its native effects.
Accents: Fill wipes, Shape bursts and Fan blades in turn, not a white ring every time.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from adv_common import EMBER, FLAME, LIME, MINT, ORCHID, P, SKY, STRAW, WHITE, big_tree_im, paste, present_cone_im, sky, steps  # noqa: E402
from chx_fx import SHAPE  # noqa: E402
import rawm_props as R  # noqa: E402
import adv_tree_story  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "adv_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, FW = W / 2, 15 if W >= 30 else 13
    wins = []
    pop = (EMBER, LIME, ORCHID, SKY) if not TWO else (MINT, ORCHID, STRAW, EMBER)

    def accents(a, b, every=2, z=30):
        for k, t in enumerate(c.bars_in(a, b - 1)[::every]):
            obj = ("Star", "Circle", "Hexagon", "Present")[k % 4]
            R.add(s, "Shape", t, t + .9, SHAPE.format(obj=obj, cy=50, g=50, life=40, size=2, th=3, n=1), (pop[k % 4], WHITE), z, "")

    a, b = P["t1"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"pc{W}_{k % 2}", present_cone_im(W, H, k, TWO), p, q, z=4, fade_in=.3 if k == 0 else 0, fade_out=.3 if q == b else 0)
    accents(a, b)
    wins.append((a, b))

    a, b = P["t3"]                                                   # candles: a new ring of flames each beat, from the bottom
    s.pic(sky(s, (60, 16, 40), (120, 40, 30), .8), a, b, X, H / 2, z=1, fade_in=.4, fade_out=.4)
    rows = 5
    sz = 14 if W >= 30 else 9

    def stub(k, col):                                                # plain pixels: a small candle must stay crisp
        im = Image.new("RGBA", (7, sz), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        f = round(sz * .45)
        d.polygon([(3 + (k % 2), 0), (5, f - 2), (3, f), (1, f - 2)], fill=C.rgba(FLAME))
        d.point((3, f - 2), fill=C.rgba(WHITE))
        d.rectangle([1, f + 1, 5, sz - 1], fill=C.rgba(col))
        d.line([(5, f + 1), (5, sz - 1)], fill=C.rgba(C.dim(col, .7)))
        return im
    bars = c.beats_in(a, b)
    for r in range(rows):
        t0 = bars[min(len(bars) - 1, r)] if bars else a
        y = H - (r + 1) * H / rows
        n = 3
        for k, (p, q) in enumerate(steps(c, t0, b, 1)):
            for j in range(n):
                x = j * W / n + (r % 2) * W / n / 2
                if x + 7 <= W:
                    paste(s, f"cdl{sz}_{(k + j + r) % 2}_{(j + r) % 3}", stub(k + j + r, (WHITE, *pop)[(j + r) % 3]), p, q,
                          at=(x, y + (H / rows - sz) / 2), z=8)
    wins.append((a, b))

    a, b = P["slow"]
    s.pic(sky(s, (6, 12, 60), (50, 30, 120), .9), a, b, X, H / 2, z=1, fade_in=.6)
    s.twinkle(a, b, (WHITE, pop[2], SKY), count=6, z=3)

    def tall(k):
        def draw(p):
            t = (0, 1.2, 0, -1.2)[k % 4]
            p.box(6, 15, 10, 23, WHITE if not TWO else STRAW)
            for y in (16, 18.4, 20.8):
                p.poly([(6, y + 1), (10, y), (10, y + .9), (6, y + 1.9)], pop[0])
            p.poly([(8 + t * .5, 7), (10.6, 12.4), (8, 15), (5.4, 12.4)], FLAME)
            p.poly([(8 + t * .3, 10), (9.2, 13), (8, 14.6), (6.8, 13)], WHITE)
        return C.big(round(H * 16 / 24), H, draw)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        im = tall(k)
        paste(s, f"tall{W}_{k % 4}", im, p, q, at=(X - im.width / 2, 0), z=10)
    for t in c.bars_in(a, b - 1.4)[::2]:
        s.ring(t, X, H * .48, FLAME, r=FW, width=2, dur=1.2, z=6)
    wins.append((a, b))

    a, b = P["final"][0], C.END
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"xt{W}_{k % 6}", big_tree_im(W, H, k, two=TWO), p, q, z=4, fade_out=1.2 if q >= b else 0)
    accents(a, b - 3, 1)
    wins.append((a, b))
    s.windows = sorted(wins + adv_tree_story.pages(s, TWO))
