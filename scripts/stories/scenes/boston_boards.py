"""Stella Lefty 'Boston' - the smaller matrices, each with its own story (picked by --model).

  "Matrix - 1L" 48x32 --overlay         her drawn face sings here; where she rests (>= 3 s) hearts and presents
  "Matrix - 2R" 48x32                   a big piano keyboard: the keys go down on the beat, coloured notes fly up
  "Window Frame-Upper-1 Matrix" 13x27   the harbour lighthouse, its beam swinging round
  "Window Frame-Upper-3 Matrix" 17x27   an ice skate hanging by its laces, swinging, frost stars round it
  "Matrix Seeds" 28x41                  the lobster-trap Christmas tree, a row higher each part, a lobster on top
  "Matrix-mini-left,Matrix-mini-right"  a mother duck and her ducklings in scarves march across both minis
  "Matrix - ColL,Matrix - ColR"         railway crossing lamps, winking in turn
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
from boston_common import BLUE, GOLD, GREEN, ICE, PARTS, RED, SNOW, WHITE, backdrop, every, hot, parts, paste, rgba, steps  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "bos_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
IDX = {nm: i for i, (nm, _) in enumerate(PARTS)}


def fd_(nm, p, q):
    return C.fades(nm, p <= .3, q >= C.END)


def rests(s):
    seq = next(x for x in sys.argv if x.endswith(".xsq"))
    tr = next(e for e in ET.parse(seq).getroot().find("ElementEffects") if e.get("name") == "Lyrics")
    ph = sorted((int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000) for x in tr.findall("EffectLayer")[0] if x.get("label"))
    gaps, last = [], .3
    for a, b in ph + [(C.END, C.END)]:
        if a - last >= 3:
            gaps.append((last + .3, a - .3))
        last = max(last, b)
    c = s.cues
    for g, (a, b) in enumerate(gaps):
        nm = next(n for n, (x, y) in PARTS if x <= (a + b) / 2 < y)
        backdrop(s, nm, a, b, .7, fade_in=.3, fade_out=.3)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            f = dict(fade_out=.3) if q >= b else {}
            for j, x in enumerate((2, 17, 32)):
                n = (g + j + k) % 3
                im = C.heart_im(14, (RED, GOLD, ICE)[n]) if (g + j) % 2 else C.gift_im(14, (RED, GREEN, BLUE)[n], (GOLD, WHITE)[j % 2])
                paste(s, f"r{(g + j) % 2}{n}{j % 2}", im, p, q, at=(x, 9 + (3 if (j + k) % 2 else -2)), z=8, **f)
    print("rests filled:", len(gaps))
    s.windows = gaps


def keys(s):
    c = s.cues
    W, H = s.W, s.H
    n, kw = 8, 6
    cols = (RED, GREEN, GOLD, ICE)
    ky = 14

    def board(down):
        def draw(d, im):
            d.rectangle([0, ky - 2, W - 1, ky - 1], fill=rgba(C.WOOD))
            for i in range(n):
                x = i * kw
                on = i in down
                d.rectangle([x, ky + (1 if on else 0), x + kw - 2, H - (1 if on else 3)], fill=rgba(cols[i % 4] if on else WHITE))
            for i in (0, 1, 3, 4, 5):
                x = i * kw + kw - 3
                d.rectangle([x, ky, x + 3, ky + 8], fill=rgba((52, 48, 110)))
        return s.drawn("kb" + "_".join(map(str, sorted(down))), W, H, draw)
    tune = (0, 4, 2, 5, 1, 6, 3, 7)
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .8, **fd)
        st = steps(c, a, b, 2 if hot(nm) else 1)
        for k, (p, q) in enumerate(st):
            f = fd_(nm, p, q)
            i = tune[(k + IDX[nm]) % 8]
            down = {i, (i + 3) % 8} if hot(nm) else {i}
            s.pic(board(down), p, q, W / 2, H / 2, z=10, **f)
            col = (k + IDX[nm]) % 4
            note = s.drawn(f"nt{col}", 7, 9, lambda d, im, v=cols[col]: (d.line([(5, 0), (5, 7)], fill=rgba(v)), d.line([(6, 0), (6, 3)], fill=rgba(v)), d.ellipse([0, 5, 5, 8], fill=rgba(v))))
            if q - p > .2 and p + 1 < b and (hot(nm) and k % 2 == 0 or not hot(nm)):
                s.pic(note, p, p + 1.0, i * kw + 3, ky - 4, to=(i * kw + 3 + (4 if k % 4 < 2 else -4), -5), z=8)
    s.windows = [(0.0, c.duration)]


def light(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .7, **fd)
        s.twinkle(a, b, (WHITE, C.COLS[nm][1]), count=3, z=2)
        for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
            beam = (0, 1, 0, -1)[k % 4]
            paste(s, f"lh{beam}", C.lighthouse_im(s.W, s.H, beam), p, q, z=8, **fd_(nm, p, q))
    s.windows = [(0.0, c.duration)]


def skate(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .7, **fd)
        s.twinkle(a, b, (WHITE, C.COLS[nm][0], GOLD), count=5, z=2)
        for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
            lean = (-1, 0, 1, 0)[k % 4]
            paste(s, f"sk{lean}", C.skates_im(W, H, lean), p, q, z=8, **fd_(nm, p, q))
        if hot(nm):
            for i, t in enumerate(c.bars_in(a, b - .8)):
                s.ring(t, W / 2, H * .55, (GOLD, ICE, WHITE)[i % 3], r=16, width=2, dur=.8, z=5)
    s.windows = [(0.0, c.duration)]


def traps(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .6, **fd)
        rows = min(5, 1 + IDX[nm])
        for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
            paste(s, f"tp{rows}_{k % 4}", C.traps_im(s.W, s.H, rows, k % 4), p, q, z=8, **fd_(nm, p, q))
        C.snowfall(s, a, b, max(3, int((b - a) / 1.6)), z=4, seed=int(a))
    s.windows = [(0.0, c.duration)]


def ducks(s):
    c = s.cues
    names = ("Matrix-mini-left", "Matrix-mini-right")
    vs = [s.on(n) for n in names]
    W, H = vs[0].W, vs[0].H
    offs = [(0, W), (W + 4, 2 * W + 4)]
    troop = [(16, 0, RED, False)] + [(9, -14 - 11 * j, (GREEN, BLUE, RED, GREEN)[j], True) for j in range(4)]
    total = 74                                                             # the parade never leaves the minis empty
    dist = 0.0
    for nm, a, b, fd in parts(s):
        for v in vs:
            backdrop(v, nm, a, b, .75, **fd)
            v.pic(v.drawn("snowy", W, 5, lambda d, im: d.rectangle([0, 0, W, 5], fill=rgba(SNOW))), a, b, W / 2, H - 2, z=4, **fd)
            v.twinkle(a, b, (WHITE,), count=2, z=2)
        step = 4.0 if hot(nm) else 2.6
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            f = fd_(nm, p, q)
            for j, (h, off, scarf, small) in enumerate(troop):
                hop = 2 if hot(nm) and (k + j) % 2 else 0
                im = C.duck_im(h, (k + j) % 2, scarf, small)
                for v, (x0, x1), x in [(v, o, (dist % total) + off - 10 + r * total) for v, o in zip(vs, offs) for r in (-1, 0, 1, 2)]:
                    if x + step + im.width > x0 and x < x1:
                        paste(v, f"dk{j}{(k + j) % 2}", im, p, q, at=(x - x0, H - 3 - h - hop), to=(x + step - x0, H - 3 - h - hop), z=12 - j, **f)
            dist += step
    s.windows = [(0.0, c.duration)]


def crossing(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        for j, v in enumerate((s.on("Matrix - ColL"), s.on("Matrix - ColR"))):
            backdrop(v, nm, a, b, .7, **fd)
            for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
                side = (k + j) % 2
                paste(v, f"xg{side}", C.crossing_im(v.W, v.H, side), p, q, z=8, **fd_(nm, p, q))
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    (rests if "1l" in m else keys if "2r" in m else light if "upper-1" in m else skate if "upper-3" in m else traps if "seeds" in m
     else crossing if "col" in m else ducks)(s)
