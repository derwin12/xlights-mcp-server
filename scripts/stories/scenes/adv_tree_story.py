"""'That Time Of Year' - storybook pages for the mega trees (user 2026-12-24: "add some story book scenery to the mega
trees"). Used by adv_tree.py. Backgrounds run all the way round the cone; figures stay within half its width.

intro village (windows light up) / v1 Pip's lantern walk / v2 toy train round the cone / v3 sunrise in the pine forest /
t2 gingerbread cottage being iced / v4 bauble balloons over the hills. The ride keeps its native effects.
"""
import math

from PIL import Image, ImageDraw

import adv_common as C
from adv_common import EMBER, FLAME, LIME, MINT, ORCHID, P, PLUM, SALMON, SKY, SNOW, SPRUCE, STRAW, WHITE, paste, pip_im, rgba, sky, steps


def canvas(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def hills_im(w, h, base, cols, amp=2.5):
    """Rolling hills that join up at the seam; base = top of the back hill."""
    im, d = canvas(w, h)
    for j, col in enumerate(cols):
        for x in range(w):
            y = base + j * (h - base) / len(cols) + amp * math.sin(2 * math.pi * (x / w * (j + 1)) + j * 2)
            d.line([(x, y), (x, h)], fill=rgba(col))
    return im


def wrap(s, name, im, p, q, x0, y0, x1, y1, z):
    """A thing travelling round the cone: also drawn one turn away, so it comes back at the seam."""
    for off in (-s.W, 0, s.W):
        a, b = x0 + off, x1 + off
        if max(a, b) + im.width > 0 and min(a, b) < s.W:
            paste(s, name, im, p, q, at=(a, y0), to=(b, y1), z=z)


def house_im(w, h, wall, roof, lit):
    im, d = canvas(w, h)
    r = round(h * .4)
    d.rectangle([1, r, w - 2, h - 1], fill=rgba(wall))
    d.polygon([(0, r), ((w - 1) / 2, 0), (w - 1, r)], fill=rgba(WHITE))
    d.polygon([(2, r), ((w - 1) / 2, 3), (w - 3, r)], fill=rgba(roof))
    glow = rgba(FLAME if lit else (40, 44, 100))
    for x in (2, w - 4):
        d.rectangle([x, r + 2, x + 1, r + 4], fill=glow)
    d.rectangle([w // 2 - 1, h - 5, w // 2, h - 1], fill=rgba(PLUM))
    return im


def pine_im(w, h, col=SPRUCE, snow=True):
    im, d = canvas(w, h)
    m = (w - 1) / 2
    d.rectangle([m - .5, h - 3, m + .5, h - 1], fill=rgba(C.WOOD))
    for i in range(3):
        y0, y1 = h * i * .24, h * (.40 + i * .26) - 1
        hw = m * (.55 + .225 * i)
        d.polygon([(m, y0), (m + hw, y1), (m - hw, y1)], fill=rgba(col))
        if snow:
            d.line([(m - hw, y1), (m - hw * .3, y1)], fill=rgba(WHITE))
    return im


def train_im(k, cols):
    """An engine and two wagons, 15 x 11, travelling right."""
    im, d = canvas(15, 11)
    d.rectangle([9, 3, 11, 8], fill=rgba(cols[0]))
    d.rectangle([9, 5, 14, 8], fill=rgba(cols[0]))
    d.rectangle([10, 4, 10, 5], fill=rgba(FLAME))
    d.rectangle([13, 2, 13, 4], fill=rgba(STRAW))
    for x, c in ((0, cols[1]), (5, cols[2])):
        d.rectangle([x, 5, x + 3, 8], fill=rgba(c))
        d.rectangle([x + 1, 3, x + 2, 4], fill=rgba(cols[(x // 5 + 1) % 3]))
    for x in (0, 3, 5, 8, 10, 13):
        d.point((x, 9 + (0 if (x + k) % 2 else 1)), fill=rgba(WHITE))
        d.point((x, 9), fill=rgba(WHITE))
    return im


def balloon_im(w, cols, k=0):
    h = round(w * 1.7)

    def draw(p):
        p.dot(7, 7, 6.8, cols[0])
        p.dot(7, 7, 3.6, cols[1], 6.8)
        p.box(.6, 6, 13.4, 8.4, WHITE if k % 2 else STRAW)
        for x0, x1 in ((3, 5), (11, 9)):
            p.line([(x0, 12.6), (x1, 18.6)], STRAW, .9)
        p.box(4, 18, 10, 23, C.WOOD, 1)
        p.box(5, 16.4, 9, 18.6, cols[1], .5)
    return C.big(w, h, draw)


def cottage_im(w, h, stage, k):
    """A gingerbread cottage as wide as the front of the tree; stage 0..5 adds icing, sweets, windows, wreath."""
    im, d = canvas(w, h)
    bread, dark = (190, 106, 48), (140, 72, 30)
    r = round(h * .46)
    d.rectangle([w - 5, round(r * .3), w - 4, r - 3], fill=rgba(SALMON))
    d.rectangle([w - 6, round(r * .3), w - 3, round(r * .3)], fill=rgba(WHITE))
    d.rectangle([1, r, w - 2, h - 1], fill=rgba(bread))
    d.polygon([(0, r), ((w - 1) / 2, 2), (w - 1, r)], fill=rgba(dark))
    m = (w - 1) / 2
    if stage >= 1:
        d.line([(0, r), (m, 2), (w - 1, r)], fill=rgba(WHITE), width=2)
    if stage >= 2:
        for x in range(0, w, 3):
            d.line([(x, r), (x, r + 1 + (x // 3) % 2)], fill=rgba(WHITE))
    glow = FLAME if stage >= 3 else (70, 40, 60)
    for x in (2, w - 5):
        d.rectangle([x, r + 5, x + 2, r + 8], fill=rgba(glow))
    d.rectangle([m - 1.5, h - 9, m + 1.5, h - 1], fill=rgba(EMBER if stage >= 3 else dark))
    if stage >= 4:
        sweets = (EMBER, LIME, ORCHID, SKY, FLAME)
        for i in range(5):
            u = i / 4
            x, y = 2 + (w - 5) * u, r - 3 - (r - 9) * (1 - abs(u * 2 - 1))
            d.rectangle([x, y, x + 1, y + 1], fill=rgba(sweets[(i + k) % 5]))
        for i, y in enumerate(range(r + 3, h - 1, 3)):
            for x in (0, w - 1):
                d.point((x, y), fill=rgba(sweets[(i + k) % 5]))
    if stage >= 5:
        d.ellipse([m - 2, r - 8, m + 2, r - 4], outline=rgba(LIME))
        d.point((round(m), r - 4), fill=rgba(EMBER))
    return im


PIP13 = """
......O......
.....OOO.....
....LLLLL....
...LLLLLLL...
...TTTTTTT...
...WWWWWWW...
...WBWWWBW...
...WWWEWWW...
...SWWWWWS...
....WWWWW....
...PTPTPTP...
...WWWWWPP...
..WWWBWWPTW..
..WWWWWWPPW..
..WWWBWWWWW..
..WWWWWWWWW..
...WWWWWWW...
""".split()


def tall_pip(h, k, pose):
    """Pip 13 wide and h high: the foot of the cone spreads the strings, so there he has to be drawn about twice as tall."""
    im, d = canvas(13, len(PIP13))
    pal = dict(O=ORCHID, L=LIME, T=STRAW, W=WHITE, B=C.BLUE, E=EMBER, S=SALMON, P=PLUM)
    for y, row in enumerate(PIP13):
        for x, ch in enumerate(row):
            if ch != ".":
                im.putpixel((x, y), rgba(pal[ch]))
    v = k % 2
    for sg in (-1, 1):
        x = 6 + sg * 5
        if pose == "cheer" or sg > 0:
            y = 9 - v
            d.line([(x - sg, 11), (x, y + 1)], fill=rgba(WHITE))
        else:
            y = 13 + v
            d.point((x, y - 1), fill=rgba(WHITE))
        d.line([(x, y), (x + sg, y)], fill=rgba(EMBER))
    return im.resize((13, h), Image.NEAREST)


def pages(s, two):
    """Draw all the pages; returns their time windows."""
    c = s.cues
    W, H = s.W, s.H
    X, FW = W / 2, 15 if W >= 30 else 13
    wins = []
    T = "b" if two else "a"

    def bg(nm, top, bot, k=1.0):
        a, b = P[nm]
        a = max(a, .5)
        s.pic(sky(s, top, bot, k), a, b, X, H / 2, z=2, fade_in=.4, fade_out=.4)
        wins.append((a, b))
        return a, b

    def whole(name, im, a, b, z):
        paste(s, f"{name}{W}{T}", im, a, b, z=z, fade_in=.4, fade_out=.4)

    # intro: a sleeping village; one more window lights every other bar, the moon climbs behind it
    a, b = bg("intro", (10, 16, 70), (60, 60, 140) if not two else (90, 40, 120))
    s.twinkle(a, b, (WHITE, STRAW), count=6, z=3)
    whole("vhill", hills_im(W, H, round(H * .74), ((150, 176, 226), SNOW)), a, b, 6)
    moon = s.drawn("adv_tmoon", 9, 9, lambda d, im: (d.ellipse([0, 0, 8, 8], fill=rgba(STRAW)), d.rectangle([5, 2, 6, 3], fill=rgba(WHITE))))
    s.pic(moon, a, b, X + 1, H * .5, to=(X + 1, H * .14), z=4, fade_in=.6, fade_out=.4)
    walls = ((EMBER, PLUM), (SKY, EMBER), (LIME, PLUM), (ORCHID, SKY), (SALMON, SPRUCE), (MINT, PLUM))
    walls = walls[3:] + walls[:3] if two else walls
    bars = c.bars_in(a + 2, b)
    hw, hh = (10, 15) if W >= 30 else (9, 12)
    spots = [(X - 11, .60), (X + 1, .57), (X + 11, .62), (X - 5, .74), (X + 6, .77), (X - 16, .75)]
    for i, (x, f) in enumerate(spots):
        on = bars[min(len(bars) - 1, 1 + i * 2)] if bars else a
        for lit, p, q in ((0, a, on), (1, on, b)):
            im = house_im(hw, hh, C.dim(walls[i][0], .85), walls[i][1], lit)
            wrap(s, f"vh{W}{T}{i}{lit}", im, p, q, x, H * f, x, H * f, 8 + i)
        s.ring(on, x + hw / 2, H * f + hh * .6, FLAME, r=7, width=2, dur=.8, z=20)

    # v1: Pip walks through the hills with his lantern, the pines sliding past behind him
    a, b = bg("v1", (20, 30, 110), (150, 70, 150) if not two else (40, 130, 150))
    s.twinkle(a, b, (WHITE,), count=4, z=3)
    whole("whill", hills_im(W, H, round(H * .70), (C.dim(SPRUCE, .55), (70, 110, 205))), a, b, 5)
    st = steps(c, a, b, 1)
    speed = W / 18
    for j, (sz, y) in enumerate(((round(H * .30), .44), (round(H * .24), .50), (round(H * .32), .42))):
        im = pine_im(max(7, W // 4) | 1, sz, SPRUCE if j % 2 else (30, 130, 80))
        for k, (p, q) in enumerate(st):
            x0 = (j * W / 3 - k * speed) % W
            wrap(s, f"wp{W}{j}", im, p, q, x0, H * y, x0 - speed, H * y, 6)
    ph = round(H * .46)
    for k, (p, q) in enumerate(st):
        im = tall_pip(ph, k, "point")
        y = H * .86 - ph
        paste(s, f"wpip{W}{k % 2}", im, p, q, at=(X - im.width / 2 - 1, y), z=14)
        lamp = s.drawn(f"adv_lamp{k % 2}", 5, 12, lambda d, im_, k=k: (d.rectangle([1, 0, 3, 0], fill=rgba(STRAW)), d.rectangle([0, 1, 4, 11], fill=rgba(EMBER)),
                                                                     d.rectangle([1, 3, 3, 9], fill=rgba(FLAME if k % 2 else (255, 236, 150)))))
        s.pic(lamp, p, q, X + im.width / 2 - 1, y + ph * .5 + 6 - (k % 2), z=16)
        if k % 4 == 0:
            s.ring(p, X + im.width / 2 - 1, y + ph * .5 + 6, FLAME, r=9, width=2, dur=.9, z=12)

    # v2: a toy train climbs the cone on a spiral track, two turns up
    a, b = bg("v2", (14, 70, 90), (40, 150, 130) if not two else (150, 60, 120))
    turns = 2.6
    im, d = canvas(W, H)
    drop = H * .82 / turns                                            # rows climbed per turn
    y_of = lambda u: H * .93 - u * drop                                # noqa: E731   u = turns travelled
    for i in range(round(W * turns)):
        x, y = i % W, y_of(i / W)
        d.point((x, round(y) + 1), fill=rgba(STRAW))
        if i % 3 == 0:
            d.line([(x, round(y) + 2), (x, round(y) + 3)], fill=rgba(C.WOOD))
    whole("track", im, a, b, 6)
    small = pine_im(7, 12 if W >= 30 else 9)
    for j in range(5):                                                 # little pines between the tracks
        x = (j * W * .37 + 2) % W
        y = y_of((x / W) + j * .5) - drop * .5 - small.height * .4
        wrap(s, f"tp{W}", small, a, b, x, y, x, y, 5)
    st = steps(c, a, b, 2)
    cols = (EMBER, LIME, SKY) if not two else (ORCHID, FLAME, MINT)
    for k, (p, q) in enumerate(st):
        u0, u1 = turns * k / len(st), turns * (k + 1) / len(st)
        im = train_im(k, cols)
        x0, x1 = (u0 % 1) * W, (u0 % 1) * W + (u1 - u0) * W
        wrap(s, f"tr{T}{k % 2}", im, p, q, x0 - 8, y_of(u0) - 10, x1 - 8, y_of(u1) - 10, 14)
        if k % 4 == 0:
            puff = s.drawn("adv_tpuff", 4, 3, lambda d, im_: d.ellipse([0, 0, 3, 2], fill=rgba(WHITE)))
            s.pic(puff, p, p + .8, (x0 + 5) % W, y_of(u0) - 10, to=((x0 + 2) % W, y_of(u0) - 16), z=12, fade_out=.4)

    # v3: night turns to morning in the pine forest, a big sun comes up between the trees
    a, b = P["v3"]
    marks = [a + (b - a) * i / 4 for i in range(5)]
    tops = ((14, 20, 90), (60, 40, 130), (150, 70, 140), (90, 150, 230))
    bots = ((50, 50, 130), (170, 70, 120), (255, 130, 70), (255, 200, 120))
    for i in range(4):
        s.pic(sky(s, tops[i], bots[i], .95), marks[i], marks[i + 1], X, H / 2, z=2, fade_in=.4 if i == 0 else 0, fade_out=.4 if i == 3 else 0)
    wins.append((a, b))
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        n = len(steps(c, a, b, 1))
        y0, y1 = (H * (.80 - .56 * j / n) for j in (k, k + 1))
        sun = C.item_im("sun", FW, k)
        paste(s, f"tsun{FW}{k % 2}", sun, p, q, at=(X - FW / 2, y0 - FW / 2), to=(X - FW / 2, y1 - FW / 2), z=4)
    whole("fhill", hills_im(W, H, round(H * .82), (C.dim(SPRUCE, .7), (190, 220, 200))), a, b, 8)
    for j, (x, f, sz) in enumerate(((X - 15, .50, .40), (X + 7, .52, .38), (X - 6, .68, .26), (X + 1, .72, .22))):
        im = pine_im(max(7, round(H * sz * .42)) | 1, round(H * sz), (SPRUCE, (24, 120, 90), LIME, SPRUCE)[(j + two) % 4])
        wrap(s, f"fp{W}{T}{j}", im, a, b, x, H * f, x, H * f, 9 + j)

    # t2: the gingerbread cottage gets its icing and sweets, a step every bar or two; smoke from the chimney
    a, b = bg("t2", (60, 10, 90), (170, 70, 130) if not two else (30, 90, 170))
    s.twinkle(a, b, (WHITE, SALMON), count=5, z=3)
    whole("chill", hills_im(W, H, round(H * .84), ((230, 190, 230), WHITE), 1.5), a, b, 5)
    ch = round(H * .48)
    st = steps(c, a, b, 1)
    for k, (p, q) in enumerate(st):
        stage = min(5, k * 6 // max(1, round(len(st) * .6)))
        paste(s, f"cot{W}{stage}{k % 5 if stage >= 4 else 0}", cottage_im(FW, ch, stage, k), p, q, at=(X - FW / 2, H * .91 - ch), z=10)
        if k % 4 == 0:
            puff = s.drawn("adv_tpuff2", 5, 4, lambda d, im_: d.ellipse([0, 0, 4, 3], fill=rgba(SNOW)))
            s.pic(puff, p, p + 1.8, X + FW / 2 - 4, H * .91 - ch, to=(X + FW / 2 - 1, H * .24), z=6, fade_out=.8)
    for j, x in enumerate((X - FW / 2 - 7, X + FW / 2 + 1)):              # lollipop trees either side
        lol, d = canvas(7, round(H * .3))
        d.rectangle([3, 6, 3, lol.height], fill=rgba(WHITE))
        d.ellipse([0, 0, 6, 6], fill=rgba((EMBER, LIME)[(j + two) % 2]))
        d.arc([1, 1, 5, 5], 0, 250, fill=rgba(WHITE))
        wrap(s, f"lol{W}{T}{j}", lol, a, b, x, H * .62, x, H * .62, 8)

    # v4: balloons striped like baubles rise over the hills, Pip waves from the ground
    a, b = bg("v4", (30, 90, 200), (130, 200, 220) if not two else (230, 150, 190))
    whole("bhill", hills_im(W, H, round(H * .80), (LIME, SPRUCE)), a, b, 5)
    bw = 11 if W >= 30 else 9
    sets = ((EMBER, FLAME), (ORCHID, MINT), (PLUM, SALMON), (EMBER, LIME))
    st = steps(c, a, b, 1)
    for j, (x, lag) in enumerate(((X - 12, 0), (X + 1, .22), (X + 9, .5), (X - 6, .62))):
        im0 = [balloon_im(bw, sets[(j + two) % 4], v) for v in (0, 1)]
        for k, (p, q) in enumerate(st):
            u0, u1 = (max(0, (m / len(st) - lag) / .75) for m in (k, k + 1))
            if u1 <= 0:
                continue
            y0, y1 = H * .92 - H * 1.2 * u0, H * .92 - H * 1.2 * u1
            wrap(s, f"bal{bw}{(j + two) % 4}{k % 2}", im0[k % 2], p, q, x, y0, x, y1, 4 if lag == 0 else 7)
    ph = round(H * .38)
    for k, (p, q) in enumerate(st):
        im = tall_pip(ph, k, "cheer")
        paste(s, f"bpip{W}{k % 2}", im, p, q, at=(X - im.width / 2, H * .90 - ph), z=14)
    return wins
