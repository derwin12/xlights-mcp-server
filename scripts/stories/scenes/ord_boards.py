"""Alex Warren 'Ordinary' - the smaller matrices (the story is picked by --model).

  "Matrix - 1L" 48x32              THE SCULPTOR: he chalks a heart on a block and chips the stone away from it chunk by
                                   chunk; from the first chorus the heart shines inside, gold at the end
  "Matrix - 2R" 48x32 --overlay    the singing face; where he rests (>= 3 s) a rose window turning
  "Window Frame-Upper-1 Matrix" 13x27   the laundromat machine from the video, the wash tumbling faster in the choruses
  "Window Frame-Upper-3 Matrix" 17x27   one gothic window lighting pane by pane over the whole song
  "Matrix Seeds" 28x41             two angels gossiping on a cloud, watching a sky that goes from rain to sunset
  "Matrix-mini-left,Matrix-mini-right"  one vine creeping across both minis; it blooms in the choruses, a hummingbird
  "Matrix - ColL,Matrix - ColR"    altar candles in the quiet parts, stacked hook words and gold dust in the choruses
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
from ord_common import (COLS, CREAM, GLASS, GOLD, P, PARTS, PERI, ROSE, TEAL, WHITE, WINE, angel_im, backdrop, block_im,  # noqa: E402
                        candle_im, cloud, dust, glass_im, hot, paste, put, rgba, rose_im, steps, times, title, vine_im, vtext, washer_im)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "ord_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]


def parts(s):
    for nm, (a, b) in PARTS:
        b = min(b, s.cues.duration)
        yield nm, max(a, .25), b, dict(fade_in=1.5 if nm == "intro" else 0, fade_out=1.2 if nm == "outro" else 0)


def heart_mask(n):
    """The heart inside an n x n block (True = heart)."""
    yy, xx = np.mgrid[0:n, 0:n]
    x, y = (xx - (n - 1) / 2) / (n / 2) * 1.28, ((n - 1) / 2 - yy) / (n / 2) * 1.24 + .12
    return (x ** 2 + y ** 2 - 1) ** 3 - x ** 2 * y ** 3 <= 0


def stone_im(n, gone=0, chalk=0.0, bright=False, tint=(255, 214, 224)):
    """The block: dark rough stone in chunks round a pale heart. gone = chunks knocked off; chalk = share of the heart
    outline drawn on it (0..1); bright = the heart shows. Returns (image, number of chunks, centre of the next chunk)."""
    h = heart_mask(n)
    lab, lead, _ = C._panes(n, n, 7, 5)
    ids = [int(k) for k in np.unique(lab[~h])]
    mid = (n - 1) / 2
    where = {k: np.argwhere((lab == k) & ~h).mean(0) for k in ids}
    ids.sort(key=lambda k: -float(np.hypot(*(where[k] - mid))))                 # the corners go first
    rnd = np.random.default_rng(4).random((n, n))
    a = np.zeros((n, n, 4), "uint8")
    left = np.isin(lab, ids[gone:]) & ~h
    rock = np.where(rnd < .16, .72, 1.0) * np.where(lead, .6, 1.0)
    for ch, v in enumerate((112, 116, 136)):
        a[..., ch] = np.where(left | (h & (not bright)), v * rock, 0)
    if bright:
        yy, xx = np.mgrid[0:n, 0:n]
        sh = np.clip(1.02 - .22 * (xx + yy) / (2 * n), 0, 1)
        for ch in range(3):
            a[..., ch] = np.where(h, tint[ch] * sh, a[..., ch])
    a[..., 3] = np.where(left | h, 255, 0)
    pad = np.pad(h, 1)
    edge = h & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    if chalk > 0:                                                               # drawn from the top dip, clockwise
        yy, xx = np.mgrid[0:n, 0:n]
        ang = (np.degrees(np.arctan2(xx - mid, mid - yy)) + 360) % 360
        a[edge & (ang <= 360 * chalk)] = rgba(ROSE)
    nxt = where[ids[gone]] if gone < len(ids) else np.array([mid, mid])
    return Image.fromarray(a, "RGBA"), len(ids), (float(nxt[1]), float(nxt[0]))


def sculptor_im(pose):
    """The little sculptor, 20 x 24, facing right: up = hammer raised, hit = hammer on the chisel, draw = chalk in hand,
    cheer = both arms up. Wine apron, cream shirt, curly brown hair."""
    im = Image.new("RGBA", (20, 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin, steel, wood = rgba((255, 200, 160)), rgba((220, 228, 240)), rgba((190, 120, 70))
    d.rectangle([5, 19, 6, 25], fill=rgba((70, 110, 170)))
    d.rectangle([9, 19, 10, 25], fill=rgba((70, 110, 170)))
    d.rectangle([4, 11, 11, 19], fill=rgba(CREAM))
    d.rectangle([6, 13, 11, 20], fill=rgba((190, 40, 90)))
    d.rectangle([5, 5, 10, 10], fill=skin)
    d.rectangle([4, 3, 10, 5], fill=rgba((120, 74, 44)))
    d.rectangle([4, 5, 5, 8], fill=rgba((120, 74, 44)))
    d.point((9, 7), fill=rgba((40, 30, 50)))
    if pose == "up":
        d.line([(9, 12), (13, 7)], fill=skin, width=2)
        d.line([(13, 7), (12, 2)], fill=wood)
        d.rectangle([9, 0, 15, 2], fill=steel)
        d.line([(10, 14), (15, 14)], fill=skin, width=2)
        d.line([(15, 13), (19, 13)], fill=steel)
    elif pose == "hit":
        d.line([(9, 12), (13, 11)], fill=skin, width=2)
        d.line([(12, 11), (14, 9)], fill=wood)
        d.rectangle([13, 8, 15, 14], fill=steel)
        d.line([(16, 12), (19, 12)], fill=steel)
    elif pose == "draw":
        d.line([(10, 13), (16, 10)], fill=skin, width=2)
        d.rectangle([17, 9, 18, 10], fill=rgba(ROSE))
    else:
        d.line([(10, 12), (15, 5)], fill=skin, width=2)
        d.line([(5, 12), (1, 5)], fill=skin, width=2)
    return im


def sculptor(s):
    """User 2026-12-23: "keep the sculptor but make it clearer" (the half-carved block looked like a flower pot)."""
    c = s.cues
    W, H = s.W, s.H
    n, bx, by = 26, 21, H - 4 - 26                                              # the block and its corner
    man = (1, H - 4 - 26)
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .55 if hot(nm) else .42, **fd)
        put(s, "bench", lambda d, im: (d.rectangle([0, H - 4, W - 1, H - 1], fill=rgba((74, 60, 120))),
                                       d.line([(0, H - 4), (W - 1, H - 4)], fill=rgba((180, 170, 214)))), a, b, z=6, **fd)

    def stone(key, p, q, gone, chalk, bright, **kw):
        paste(s, f"stone_{key}", stone_im(n, gone, chalk, bright)[0], p, q, at=(bx, by), z=10, **kw)

    def him(pose, p, q, **kw):
        paste(s, f"sculptor_{pose}", sculptor_im(pose), p, q, at=man, z=22, **kw)

    # intro + verse 1: a plain block; he chalks a heart on it
    a, v0, v1 = .25, P["verse1"][0], P["verse1"][1]
    stone("c0", a, v0, 0, 0, False, fade_in=1.0)
    him("draw", a, v1, fade_in=1.0)
    m = 12
    for k in range(m):
        p, q = v0 + (v1 - v0) * .75 * k / m, v0 + (v1 - v0) * .75 * (k + 1) / m
        stone(f"c{k + 1}", p, q if k < m - 1 else v1, 0, (k + 1) / m, False)

    # pre-chorus to the end of chorus 2: a chunk falls every few bars; from the first chorus the heart shines inside
    total = stone_im(n)[1]
    a, b, shine = P["pre1"][0], P["ch2b"][1], P["ch1a"][0]
    hits = []
    for nm, x, y, _ in parts(s):
        if a <= x < b:
            hits += c.beats_in(x + .1, y - .3)[:: (2 if hot(nm) else 4)]
    drops = {hits[min(len(hits) - 1, round((k + .5) * len(hits) / total))]: k for k in range(total)}
    marks = sorted({a, shine, b, *drops})
    gone = 0
    for p, q in zip(marks, marks[1:]):
        if p in drops:
            _, _, (cx, cy) = stone_im(n, gone)
            gone += 1
            chunk = s.drawn("ord_chunk", 7, 6, lambda d, im: d.polygon([(0, 2), (3, 0), (6, 2), (5, 5), (1, 5)], fill=rgba((140, 144, 168))))
            s.pic(chunk, p, p + .55, bx + cx, by + cy, to=(bx + cx + (7 if cx > n / 2 else -5), H - 6), z=24, fade_out=.15)
        lit = p >= shine
        stone(f"g{gone}{int(lit)}", p, q, gone, 0 if lit else 1.0, lit)
    last = a
    for t in hits:
        him("up", last, t)
        him("hit", t, t + .22)
        s.burst(t, t + .35, (WHITE, GOLD), n=5, at=(bx, by + 12), z=26)
        last = t + .22
    him("up", last, b)

    # bridge + hush: finished, polished, he steps back proud; final: it turns to gold and beats; outro: still
    a, b = P["bridge"][0], P["hush"][1]
    stone("done", a, b, total, 0, True)
    him("cheer", a, a + 4)
    him("draw", a + 4, b)
    s.twinkle(a, b, (WHITE, GOLD), count=3, z=14)
    a, b = P["final"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        z = n + 2 if k % 2 == 0 else n - 1
        paste(s, f"beat{z}", block_im(z, z, 5), p, q, at=(bx + (n - z) / 2, H - 4 - z), z=10)
        him("cheer" if k % 4 < 2 else "draw", p, q)
    dust(s, a, b, 2, W - 2, 0, H, n=50, seed=4, up=True, z=8)
    paste(s, "beatend", block_im(n, n, 5), b, C.END, at=(bx, by), z=10, fade_out=1.0)
    him("cheer", b, C.END, fade_out=1.0)
    s.windows = [(0.0, c.duration)]


def face_gaps(s):
    c = s.cues
    W, H = s.W, s.H
    ts = sorted((t, max(e or 0, t + .2)) for _, t, e in c.words) + [(C.END, C.END)]
    gaps, last = [], .1
    for a, b in ts:
        if a - last >= 3:
            gaps.append((last + .3, a - .3))
        last = max(last, b)
    for a, b in gaps:
        nm = C.part_of((a + b) / 2)
        backdrop(s, nm, a, b, .4, fade_in=.3, fade_out=.3)
        st = steps(c, a, b, 1)
        for k, (p, q) in enumerate(st):
            paste(s, f"rw{k % 6}", rose_im(30, k % 6), p, q, at=(W / 2 - 15, 1), z=8, fade_in=.3 if k == 0 else 0, fade_out=.3 if k == len(st) - 1 else 0)
            for j, x in enumerate((2, W - 9)):
                paste(s, f"cd{(k + j) % 4}", candle_im(16, k + j), p, q, at=(x, H - 16), z=10, fade_in=.3 if k == 0 else 0, fade_out=.3 if k == len(st) - 1 else 0)
    s.windows = gaps


def laundry(s):
    c = s.cues
    W, H = s.W, s.H
    sets = [(ROSE, TEAL, CREAM, GOLD), (CREAM, PERI, ROSE, TEAL), (GOLD, ROSE, WHITE, PERI)]
    for i, (nm, a, b, fd) in enumerate(parts(s)):
        backdrop(s, nm, a, b, .4, **fd)
        st = steps(c, a, b, 2 if hot(nm) else 1)
        for k, (p, q) in enumerate(st):
            f = {"fade_in": 1.5 if nm == "intro" and k == 0 and q - p > 2 else 0}
            paste(s, f"wash{i % 3}_{k % 8}", washer_im(W, 20, k % 8, sets[i % 3]), p, q, at=(0, H - 20 - (1 if hot(nm) and k % 4 == 0 else 0)), z=8, **f)
        for k, t in enumerate(c.beats_in(a + .3, b - 1.6)[:: (2 if hot(nm) else 6)]):       # soap bubbles
            r = 3 + k % 2
            key = s.drawn(f"ord_bub{r}_{k % 3}", r, r, lambda d, im, r=r, k=k: d.ellipse([0, 0, r - 1, r - 1], outline=rgba((CREAM, PERI, TEAL)[k % 3])))
            x = 2 + (k * 5) % (W - 3)
            s.pic(key, t, t + 1.5, x, 8, to=(x + (1, -1)[k % 2] * 2, -2), z=12)
    s.windows = [(0.0, c.duration)]


def lancet(s):
    c = s.cues
    W, H = s.W, s.H
    lit = {"intro": .15, "verse1": .35, "pre1": .5, "ch1a": .75, "ch1b": .85, "verse2": .55, "ch2a": .95, "ch2b": 1.0, "bridge": 1.0,
           "hush": .4, "final": 1.0, "outro": 1.0}
    prev = 0.0
    for nm, a, b, fd in parts(s):
        st = steps(c, a, b, 1)[:: (1 if hot(nm) else 4)]
        st = [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]
        for k, (p, q) in enumerate(st):
            v = round((prev + (lit[nm] - prev) * min(1, (k + 1) / max(1, len(st) * .6))) * 20) / 20
            paste(s, f"lan{v:.2f}_{k % 3}", glass_im(W, H, v, k % 3, 5, 2, base=.3), p, q, z=5,
                  fade_in=1.5 if nm == "intro" and k == 0 else 0, fade_out=1.2 if nm == "outro" and q == b else 0)
        prev = lit[nm]
    s.windows = [(0.0, c.duration)]


def gossip(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .7 if hot(nm) else .5, **fd)
        if nm in ("intro", "verse1", "verse2"):
            drop = s.drawn("ord_drop", 1, 3, lambda d, im: d.line([(0, 0), (0, 2)], fill=rgba((120, 200, 215))))
            t, j = a + (1.5 if nm == "intro" else 0), 0
            while t < b - .9:                                      # rain falls out of their cloud
                s.pic(drop, t, t + .8, 3 + (j * 11) % (W - 6), 32, to=(2 + (j * 11) % (W - 6), H + 2), z=6)
                t += .35
                j += 1
        else:
            put(s, "sun", lambda d, im: (d.ellipse([W / 2 - 8, 31, W / 2 + 7, 46], fill=rgba((255, 190, 90))),), a, b, z=3, **fd)
        st = steps(c, a, b, 1)[:: (1 if hot(nm) else 2)]
        st = [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]
        for k, (p, q) in enumerate(st):
            f = dict(fade_in=1.5 if nm == "intro" and k == 0 else 0, fade_out=1.0 if nm == "outro" and q == b else 0)
            for j, x in enumerate((8, W - 8)):
                im = angel_im(17, k + j, (CREAM, ROSE)[j], (GOLD, (150, 84, 50))[j], j == 1)
                paste(s, f"g{j}{(k + j) % 2}", im, p, q, at=(x - im.width / 2, 9 + ((k + j) % 2)), z=12 + j, **f)
        for x, w_ in ((9, 20), (W - 8, 20), (W / 2, 22)):
            s.pic(cloud(s, w_), a, b, x, 28, z=16, **fd)
    for t in times(s, "jealous"):
        for j, x in enumerate((6, W - 6)):
            s.show(title(s, "!", WHITE, (TEAL, ROSE)[j]), t, t + 1.6, x, 5, enter="pop", exit="fade", z=30)
    s.windows = [(0.0, c.duration)]


def minis(s):
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    full = 2 * W + 4                                                  # one vine, 4 columns hidden behind the wall
    grow = {"intro": (0, .06), "verse1": (.06, .4), "pre1": (.4, .6), "ch1a": (.6, 1), "hush": (1, 1)}
    shades = {"hush": .35}

    def bird(k, flip):
        def draw(d, im):
            d.ellipse([3, 3, 8, 6], fill=rgba(TEAL))
            d.ellipse([7, 1, 10, 4], fill=rgba(PERI))
            d.line([(10, 3), (12, 3)], fill=rgba(CREAM))
            d.polygon([(3, 4), (0, 3), (0, 6)], fill=rgba(PERI))
            d.polygon([(4, 4), (7, 4), (4, 0) if k % 2 == 0 else (4, 8)], fill=rgba(ROSE))
        key = sl.drawn(f"ord_bird{k % 2}", 13, 9, draw)
        return sl.drawn(f"ord_bird{k % 2}f", 13, 9, lambda d, cv: cv.paste(sl.images[key].transpose(0), (0, 0))) if flip else key
    for nm, a, b, fd in parts(s):
        g0, g1 = grow.get(nm, (1, 1))
        st = steps(c, a, b, 1)[:: (1 if hot(nm) else 2)]
        st = [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]
        for v in (sl, sr):
            backdrop(v, nm, a, b, shades.get(nm, .55 if hot(nm) else .42), **fd)
        for k, (p, q) in enumerate(st):
            g = round((g0 + (g1 - g0) * (k + 1) / len(st)) * 40) / 40
            bl = 1 if hot(nm) and k % 2 == 0 else 0
            im = vine_im(full, H, g, bl, .4)
            for v, x0 in ((sl, 0), (sr, W + 4)):
                paste(v, f"vn{x0}_{g:.3f}_{bl}", im.crop((x0, 0, x0 + W, H)), p, q, z=8,
                      fade_out=1.0 if nm == "outro" and q == b else 0)
        if nm in ("ch1b", "verse2", "ch2a", "ch2b", "bridge", "final"):
            x_l, x_r = s.center(L)[0] - W / 2 - 7, s.center(R)[0] + W / 2 + 7
            y0 = s.center(L)[1]
            bars = c.bars_in(a, b - 2)[::3]
            for j, t in enumerate(bars):
                t1 = min(b, t + 3.6)
                xs = (x_l, x_r) if j % 2 == 0 else (x_r, x_l)
                n = 14
                for i in range(n):
                    p, q = t + (t1 - t) * i / n, t + (t1 - t) * (i + 1) / n
                    xa, xb = xs[0] + (xs[1] - xs[0]) * i / n, xs[0] + (xs[1] - xs[0]) * (i + 1) / n
                    s.pic(bird(i, j % 2 == 1), p, q, xa, y0 + 5 * math.sin(i * .9), to=(xb, y0 + 5 * math.sin((i + 1) * .9)), z=20)
        if hot(nm):
            for j, t in enumerate(c.bars_in(a, b - .7)):
                (sl, sr)[j % 2].burst(t, t + .6, (ROSE, CREAM), n=6, at=(W * .5, H * .4), z=14)
    s.windows = [(0.0, c.duration)]


def columns(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    for nm, a, b, fd in parts(s):
        for j, v in enumerate((cl, cr)):
            backdrop(v, nm, a, b, .4 if hot(nm) else .3, **fd)
            if hot(nm):
                dust(v, a, b - .2, 0, v.W - 1, 0, v.H, n=round((b - a) * 3), cols=(COLS[nm][0], CREAM, COLS[nm][1]), seed=j + len(nm), up=nm in ("bridge", "final"), z=6)
                continue
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                h = round(v.H * .72)
                w = min(v.W - 3, max(3, h // 4)) | 1
                im = candle_im(h, k + j, (CREAM, ROSE, GOLD)[len(nm) % 3 if nm == "hush" else 0], w=w)
                paste(v, f"cl{j}_{k % 4}_{nm == 'hush'}", im, p, q, at=((v.W - im.width) / 2, v.H - h), z=8)
    busy = 0
    evs = sorted([(t, w_) for w_ in ("vine", "touch", "dust", "angels") for t in times(s, w_)])
    for t, w_ in evs:
        if t < busy:
            continue
        for v, col in ((cl, (GOLD, WHITE)), (cr, (WHITE, ROSE))):
            txt = w_.upper() if v.H > 30 else {"vine": "VINE", "touch": "OH", "dust": "DU", "angels": "UP"}[w_][:2]
            key = vtext(v, txt, col, PERI)
            if v.size(key)[1] > v.H:
                continue
            v.show(key, t, t + 1.5, v.W / 2, v.H / 2, enter="pop", enter_s=.12, exit="fade", exit_s=.25, z=30)
        busy = t + 1.6
    s.windows = [(0.0, c.duration)]
    _ = (WINE, GLASS)


def build(s):
    m = MODEL.lower()
    (sculptor if "1l" in m else face_gaps if "2r" in m else laundry if "upper-1" in m else lancet if "upper-3" in m
     else gossip if "seeds" in m else columns if "col" in m else minis)(s)
