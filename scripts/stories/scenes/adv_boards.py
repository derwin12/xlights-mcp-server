"""'That Time Of Year' - the smaller matrices, each with its own story (picked by --model).

  "Matrix - 1L" 48x32 --overlay    the singing snowman's stage; where he rests (>= 3 s) paper snowflakes and Pip
  "Matrix - 2R" 48x32              the biscuit bakery: biscuits step along the belt on the beat, iced under the nozzle
  "Window Frame-Upper-1 Matrix" 13x27   one tall striped candle burning down over the whole song
  "Window Frame-Upper-3 Matrix" 17x27   a grandfather clock, its hands creeping to midnight at the last chorus
  "Matrix Seeds" 28x41             a fir tree in the window: another row of baubles each part, gifts pile up under it
  "Matrix-mini-left,Matrix-mini-right"  a washing line of mittens across both minis, swinging with the song
  "Matrix - ColL,Matrix - ColR"    two nutcrackers on guard; the jaws clack in turn, left then right
  "TV-Right" 150x100               a stone fireplace, one more stocking per part
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_common as C  # noqa: E402
from adv_common import (BLUE, EMBER, FLAME, LIME, MINT, ORCHID, PARTS, PLUM, SKY, SNOW, SPRUCE, STRAW, WHITE, backdrop,  # noqa: E402
                        clock_im, dim, fireplace_im, hot, item_im, nutcracker_im, parts, paste, pip_im, rgba, steps)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "adv_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
IDX = {nm: i for i, (nm, _) in enumerate(PARTS)}


def every(c, a, b, n):
    st = steps(c, a, b, 1)[::n]
    return [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]


def fades(nm, k, q, b):
    return dict(fade_in=1.2 if nm == "intro" and k == 0 else 0, fade_out=1.0 if nm == "outro" and q == b else 0)


def rests(s):
    """Around the singing face: only in his rests."""
    import xml.etree.ElementTree as ET
    seq = next(x for x in sys.argv if x.endswith(".xsq"))
    tr = next(e for e in ET.parse(seq).getroot().find("ElementEffects") if e.get("name") == "Lyrics - Singing Tree Male")
    ph = sorted((int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000) for x in tr.findall("EffectLayer")[0] if x.get("label"))
    gaps, last = [], .3
    for a, b in ph + [(C.END, C.END)]:
        if a - last >= 3:
            gaps.append((last + .3, a - .3))
        last = max(last, b)
    c = s.cues
    for g, (a, b) in enumerate(gaps):
        nm = next(n for n, (x, y) in PARTS if x <= (a + b) / 2 < y)
        backdrop(s, nm, a, b, .6, fade_in=.3, fade_out=.3)
        st = steps(c, a, b, 1)
        for k, (p, q) in enumerate(st):
            f = dict(fade_in=.3 if k == 0 else 0, fade_out=.3 if k == len(st) - 1 else 0)
            for j, (x, z) in enumerate(((3, 13), (32, 13))):
                paste(s, f"sf{z}{(k + j) % 2}", item_im("flake", z, k + j), p, q, at=(x, 2 + 8 * ((j + g) % 2) + (k + j) % 2), z=6, **f)
            im = pip_im(28, k, ("cheer", "point", "stand")[g % 3])
            paste(s, f"rp{g % 3}{k % 2}", im, p, q, at=(s.W / 2 - im.width / 2, s.H - 28), z=10, **f)
    s.windows = gaps


SHAPES = ("star", "heart", "tree", "moon")


def biscuit(kind, iced, sz=12):
    """A biscuit cut out in a holiday shape; iced = colour or None."""
    src = item_im(kind, sz, 0).getchannel("A")
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    im.paste(Image.new("RGBA", (sz, sz), rgba((214, 140, 74))), (0, 0), src)
    if iced:
        small = src.resize((sz - 4, sz - 4), Image.NEAREST)
        im.paste(Image.new("RGBA", small.size, rgba(iced)), (2, 2), small)
        d = ImageDraw.Draw(im)
        for x, y in ((5, 6), (7, 8), (6, 4)):
            if im.getpixel((x, y))[3]:
                d.point((x, y), fill=rgba(WHITE))
    return im


def bakery(s):
    c = s.cues
    W, H = s.W, s.H
    ice = (EMBER, LIME, ORCHID, SKY, WHITE)
    by = H - 9
    count = 0

    def belt(k):
        im = Image.new("RGBA", (W, 9), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W - 1, 5], fill=rgba((110, 116, 150)))
        d.line([(0, 0), (W - 1, 0)], fill=rgba(WHITE))
        for x in range(-1, W + 4, 8):
            d.ellipse([x, 1, x + 4, 5], fill=rgba((60, 64, 100)))
            d.point((x + 2 + (1, 0, -1, 0)[k % 4], 3 + (0, 1, 0, -1)[k % 4]), fill=rgba(FLAME))
        d.rectangle([0, 6, W - 1, 8], fill=rgba(PLUM))
        return im

    def machine(k):
        im = Image.new("RGBA", (16, 12), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 15, 6], fill=rgba(SPRUCE))
        d.rectangle([2, 2, 6, 4], fill=rgba(FLAME if k % 2 else STRAW))
        d.rectangle([9, 2, 13, 4], fill=rgba(ice[k % 5]))
        d.polygon([(5, 7), (10, 7), (8, 11), (7, 11)], fill=rgba(WHITE))
        return im
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .55, **fd)
        st = every(c, a, b, 1 if hot(nm) else 2)
        for k, (p, q) in enumerate(st):
            f = fades(nm, k, q, b)
            paste(s, f"belt{count % 4}", belt(count), p, q, at=(0, by), z=8, **f)
            paste(s, f"mach{count % 10}", machine(count), p, q, at=(W / 2 - 8, 0), z=16, **f)
            for j in range(-1, 5):                                 # biscuits 12 apart, one place per step
                x = j * 12
                idx = count - j
                stop = x >= 12
                col = ice[idx % 5] if stop else None
                im = biscuit(SHAPES[idx % 4], col)
                paste(s, f"bis{SHAPES[idx % 4]}{idx % 5 if stop else 'x'}", im, p, q, at=(x, by - 12), to=(x + 12, by - 12), z=12, **f)
            drop = s.drawn(f"adv_ice{(count) % 5}", 2, 3, lambda d, im, k=count: d.rectangle([0, 0, 1, 2], fill=rgba(ice[k % 5])))
            s.pic(drop, p, p + min(.3, (q - p) * .7), W / 2, 12, to=(W / 2, by - 6), z=14)
            count += 1
        for t in c.bars_in(a, b - 1.3)[::2]:                       # a puff of steam
            puff = s.drawn("adv_puff", 5, 4, lambda d, im: d.ellipse([0, 0, 4, 3], fill=rgba(SNOW)))
            for x in (6, W - 7):
                s.pic(puff, t, t + 1.2, x, 10, to=(x + 2, -3), z=6, fade_out=.4)
    s.windows = [(0.0, c.duration)]


def taper(s):
    c = s.cues
    W, H = s.W, s.H

    def draw(left, k):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        top = H - 4 - left
        m = W // 2
        for y in range(top, H - 4):
            d.line([(m - 2, y), (m + 2, y)], fill=rgba(EMBER if (y - top + 60) % 6 < 2 else WHITE))
        d.rectangle([1, H - 4, W - 2, H - 3], fill=rgba(FLAME))
        d.rectangle([3, H - 2, W - 4, H - 1], fill=rgba((200, 120, 40)))
        o = (0, 1, 0, -1)[k % 4]
        d.polygon([(m + o, top - 8), (m + 2, top - 3), (m, top - 1), (m - 2, top - 3)], fill=rgba(FLAME))
        d.line([(m, top - 4), (m, top - 2)], fill=rgba(WHITE))
        return im
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .6, **fd)
        s.twinkle(a, b, (SNOW, C.COLS[nm][1]), count=4, z=2)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            left = round(15 - 11 * p / C.END)
            paste(s, f"tap{left}_{k % 4}", draw(left, k), p, q, z=8, **fades(nm, k, q, b))
        if hot(nm):
            for t in c.bars_in(a, b - .8):
                s.ring(t, W / 2, 7 + round(11 * t / C.END), C.COLS[nm][0], r=14, width=2, dur=.8, z=5)
    s.windows = [(0.0, c.duration)]


def clock(s):
    c = s.cues
    W, H = s.W, s.H
    mid = C.P["final"][0]
    for nm, a, b, fd in parts(s):
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            m = min(1.0, round(p / mid * 24) / 24)
            t0, t1 = ((-1, 1) if k % 2 else (1, -1))
            h = (p + q) / 2
            paste(s, f"clk{m:.2f}_{t0}", clock_im(W, H, t0, m), p, h, z=8, **fades(nm, k, h, b))
            paste(s, f"clk{m:.2f}_0", clock_im(W, H, 0, m), h, q, z=8, **fades(nm, 9, q, b))
            _ = t1
    for t in c.beats_in(mid, C.END - 3)[::2]:
        s.ring(t, W / 2, 11, (EMBER, LIME, ORCHID)[int(t * 2) % 3], r=16, width=2, dur=.6, z=20)
    s.windows = [(0.0, c.duration)]


def fir(s):
    c = s.cues
    W, H = s.W, s.H
    balls = (EMBER, FLAME, ORCHID, SKY, WHITE)

    def draw(rows, k, gifts):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        m = (W - 1) / 2
        d.rectangle([m - 1.5, H - 7, m + 1.5, H - 2], fill=rgba(C.WOOD))
        for i in range(5):
            y0, y1, w = 3 + i * 5, 12 + i * 6, 4 + i * 2.2
            d.polygon([(m, y0), (m + w, y1), (m - w, y1)], fill=rgba(SPRUCE if i % 2 else (28, 140, 90)))
            d.line([(m - w, y1), (m + w, y1)], fill=rgba(LIME))
        for i in range(min(rows, 10)):
            y = 10 + i * 2.7
            w = (y - 4) * .34
            for j in range(3):
                x = m + (j - 1) * w + (i % 2) * 1.4 - .7
                col = balls[(i + j * 2 + k) % 5]
                d.rectangle([x, y, x + 1, y + 1], fill=rgba(col))
        if rows > 0:
            st = C.star_pts(m, 4, 4 if k % 2 else 3.2)
            d.polygon(st, fill=rgba(FLAME))
        for g in range(gifts):
            x = (1, W - 8, 8, W - 14)[g % 4]
            y = H - 2 - (5, 6, 4, 5)[g % 4]
            d.rectangle([x, y, x + 6, H - 2], fill=rgba((ORCHID, EMBER, SKY, MINT)[g % 4]))
            d.line([(x + 3, y), (x + 3, H - 2)], fill=rgba(STRAW))
        return im
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .55, **fd)
        s.twinkle(a, b, (SNOW,), count=3, z=2)
        i = IDX[nm]
        for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
            paste(s, f"fir{i}_{k % 5}", draw(i, k, min(4, i // 2)), p, q, z=8, **fades(nm, k, q, b))
    s.windows = [(0.0, c.duration)]


def minis(s):
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    pairs = ((EMBER, STRAW), (LIME, WHITE), (ORCHID, MINT), (SKY, STRAW), (SPRUCE, WHITE), (PLUM, C.SALMON))

    def mitten(col, cuff, lean):
        def draw(p):
            o = lean * 1.6
            p.box(4, 1, 15, 6, cuff, 1)
            p.poly([(5, 6), (14, 6), (15.6 + o, 18), (4.4 + o, 18)], col)
            p.dot(10 + o, 18, 5.8, col, 5)
            p.dot(17 + o, 13, 3, col)
            p.poly(C.star_pts(9.8 + o * .6, 13, 3.4, 4, .4), cuff)
        return C.big(10, 12, draw)
    for nm, a, b, fd in parts(s):
        for i, v in enumerate((sl, sr)):
            backdrop(v, nm, a, b, .55, **fd)
            v.pic(v.drawn("adv_line", W, 5, lambda d, im: d.arc([-6, -14, W + 5, 4], 0, 180, fill=rgba(WHITE))), a, b, W / 2, 4, z=6, **fd)
            st = every(c, a, b, 1 if hot(nm) else 2)
            for k, (p, q) in enumerate(st):
                f = fades(nm, k, q, b)
                for j in range(2):
                    n = (i * 2 + j + IDX[nm]) % 6
                    lean = 1 if (k + i + j) % 2 else -1
                    hop = 2 if hot(nm) and (k + i * 2 + j) % 4 == 0 else 0
                    paste(v, f"mt{n}_{lean}", mitten(*pairs[n], lean), p, q, at=(2 + j * 11, 6 - hop + j), z=10, **f)
                    if hop:
                        v.burst(p, p + .4, (FLAME, WHITE), n=5, at=(7 + j * 11, 12), z=14)
    s.windows = [(0.0, c.duration)]


def guards(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    for nm, a, b, fd in parts(s):
        for j, v in enumerate((cl, cr)):
            backdrop(v, nm, a, b, .5, **fd)
            for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
                w = min(v.W, 16) if v.W > 10 else v.W
                im = nutcracker_im(w, v.H, k + j, (EMBER, SKY)[j])
                paste(v, f"nut{j}_{(k + j) % 2}", im, p, q, at=((v.W - w) / 2, 0), z=8, **fades(nm, k, q, b))
    s.windows = [(0.0, c.duration)]


def hearth(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        hung = min(6, 1 + IDX[nm] // 2)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            paste(s, f"fp{hung}_{k % 4}", fireplace_im(s.W, s.H, k % 4, hung), p, q, z=4, **fades(nm, k, q, b))
    s.windows = [(0.0, c.duration)]
    _ = (BLUE, dim, math)


def build(s):
    m = MODEL.lower()
    (rests if "1l" in m else bakery if "2r" in m else taper if "upper-1" in m else clock if "upper-3" in m else fir if "seeds" in m
     else guards if "col" in m else hearth if "tv" in m else minis)(s)
