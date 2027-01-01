"""Sia 'Round and Round' - the three windows, each its own story.

    python matrix_scenes.py stories/scenes/sia_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/sia_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/sia_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1  a spinning top on the sill, spinning all song: slow in the verses, fast in the choruses, hopping on each
           'round round round', sparks on 'found'; it wobbles and topples over at the end
  Upper-3  the clock: hands creep round in the verses, race round in the choruses, chime rings on each triple; the
           hands meet at twelve on the last line and a star pops
  Seeds    a snow globe with a Christmas tree inside: shaken (snow swirls) on every 'round round round', the tree's
           lights come on more each part, a heart inside on the last line
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, NIGHT, PINK, RED, WHITE, art, sky, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
KIND = "top" if "Upper-1" in M else "clock" if "Upper-3" in M else "globe"
PREFIX = f"sia_win_{KIND}"
FAST = ("ch1", "ch2", "tag")


def build(s):
    {"top": top, "clock": clock, "globe": globe}[KIND](s)
    s.windows = [(0.0, s.cues.duration)]


def backs(s, key):
    end = s.cues.duration - 0.2
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.2), min(b, end)
        top, bot = {"intro": (NIGHT, (40, 10, 30)), "v1": ((10, 14, 40), (40, 30, 70)), "pre1": (NIGHT, (24, 20, 60)),
                    "ch1": ((30, 4, 20), (70, 10, 40)), "v2": ((6, 24, 14), (30, 60, 40)), "pre2": (NIGHT, (24, 20, 60)),
                    "ch2": ((30, 4, 20), (70, 10, 40)), "tag": ((30, 6, 24), (80, 20, 50))}[name]
        s.pic(sky(s, f"{key}{name}", top, bot), a, b, s.W / 2, s.H / 2, fade_in=0.3, fade_out=0.3, z=1)


def top(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    backs(s, "wt")
    sill = s.drawn("sia_wt_sill", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(120, 70, 30, 255)))
    s.pic(sill, 0.2, end, X, H - 1, fade_in=0.3, fade_out=0.5, z=5)
    th = s.size(art(s, "top", 1))[1]
    y = H - 2 - th / 2
    cols = {"intro": None, "v1": None, "pre1": {"R": "P"}, "ch1": {"G": "Y"}, "v2": {"R": "G", "G": "R"},
            "pre2": {"R": "P", "G": "M"}, "ch2": {"G": "Y"}, "tag": {"R": "P", "G": "Y"}}
    hops = set(round(t, 2) for t in C.triples(s))
    last = C.first(s, "yeah", C.part("tag")[0], end, end - 5)
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.4), min(b, last + 1.0)
        if b <= a:
            continue
        rc = cols[name]
        step = 0.06 if name in FAST else 0.12
        C.spinner(s, lambda k, rc=rc: art(s, "top", 1, flip=k % 2 == 1, recolor=rc), a, b, X, y, step=step,
                  steps=2, z=10)
        if name in FAST:
            s.twinkle(a, b, (GOLD, WHITE, PINK), count=4, z=4)
    for t in C.triples(s):                         # hop on each 'round round round'
        for k in range(3):
            s.ring(t + 0.45 * k, X, y, (PINK, WHITE, GOLD)[k], r=W * 0.7, width=1, dur=0.45, z=12)
    for t in times(s, "found"):
        C.sparks(s, t, X, y - 3, n=6, spread=6, dur=0.4, seed=int(t * 10))
    # the end: wobble, topple, lie still
    tp = art(s, "top", 1, recolor={"R": "P", "G": "Y"})
    from PIL import Image
    im = s.images[tp]
    for k, ang in enumerate((10, -14, 20, -30, 60, 90)):
        rot = im.rotate(ang, expand=True, resample=Image.NEAREST)
        key = s.image(f"sia_wt_tilt{ang}", rot)
        p = last + 1.0 + k * 0.18
        s.pic(key, p, p + 0.18 if k < 5 else end, X + ang / 20, H - 2 - s.size(key)[1] / 2,
              fade_out=0.6 if k == 5 else 0, z=10)
    _ = (hops, GREEN, RED, MINT)


def clock(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    backs(s, "wc")
    d = 15
    y = H * 0.4
    last = C.first(s, "yeah", C.part("tag")[0], end, end - 5)
    face = C.clock(s, d, 0, 0, rim=GOLD)
    s.pic(face, 0.3, end, X, y, fade_in=0.4, fade_out=0.8, z=9)
    t, m = 0.3, 0.0
    while t < last - 0.02:
        name = next(n for n, (a, b) in C.PARTS if a <= t < b)
        q = min(last, t + 0.08)
        m += 2.5 if name in FAST else 0.5          # minutes per step: race in the choruses
        s.pic(C.clock_hand(s, d, round(m / 2.5), 24, d / 2 - 2, RED), t, q, X, y, z=11)
        s.pic(C.clock_hand(s, d, round(m / 60) % 12, 12, d / 2 - 4, (30, 30, 40)), t, q, X, y, z=10)
        t = q
    # hands meet at twelve
    s.pic(C.clock_hand(s, d, 0, 24, d / 2 - 2, RED), last, end, X, y, fade_out=0.8, z=11)
    s.pic(C.clock_hand(s, d, 0, 12, d / 2 - 4, (30, 30, 40)), last, end, X, y, fade_out=0.8, z=10)
    s.show(art(s, "star", 1), last + 0.3, end, X, y - d / 2 - 4, enter="pop", exit="fade", z=12)
    pend = s.drawn("sia_wc_pend", 3, 6, lambda dr, im: (dr.line([(1, 0), (1, 3)], fill=GOLD + (255,)),
                                                       dr.ellipse([0, 3, 2, 5], fill=GOLD + (255,))))
    bt = c.beats_in(0.5, end - 0.5)
    for j, b0 in enumerate(bt):                     # the pendulum swings on the beats
        b1 = bt[j + 1] if j + 1 < len(bt) else end - 0.5
        x0, x1 = (X - 2, X + 2) if j % 2 == 0 else (X + 2, X - 2)
        s.pic(pend, b0, b1, x0, y + d / 2 + 4, to=(x1, y + d / 2 + 4), z=9)
    for t in C.triples(s):
        for k in range(3):
            s.ring(t + 0.45 * k, X, y, (GOLD, WHITE, PINK)[k], r=W * 0.8, width=1, dur=0.45, z=12)


def globe(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    backs(s, "wg")
    gd = W - 2
    gy = H * 0.42

    def glass(d, im):
        d.ellipse([0, 0, gd - 1, gd - 1], fill=(20, 40, 90, 255), outline=(170, 200, 255, 255))
        d.rectangle([2, gd - 5, gd - 3, gd - 1], fill=(240, 245, 255, 255))
        d.arc([3, 3, gd - 4, gd - 4], 200, 250, fill=(220, 235, 255, 255))
    gl = s.drawn("sia_wg_glass", gd, gd, glass)
    base = s.drawn("sia_wg_base", gd, 7, lambda d, im: (d.polygon([(3, 0), (gd - 4, 0), (gd - 1, 6), (0, 6)],
                                                                   fill=(150, 20, 40, 255)),
                                                        [d.point((x, 3), fill=GOLD + (255,)) for x in range(2, gd - 2, 3)]))
    s.pic(gl, 0.3, end, X, gy, fade_in=0.5, fade_out=0.8, z=3)
    s.pic(base, 0.3, end, X, gy + gd / 2 + 3, fade_in=0.5, fade_out=0.8, z=12)
    tr = C.art_big(s, "tree", 1.4)
    tw, th = s.size(tr)
    ty = gy + gd / 2 - 5 - th / 2
    s.pic(tr, 0.3, end, X, ty, fade_in=0.5, fade_out=0.8, z=5)
    # lights on the tree: more each part
    import random
    rnd = random.Random(5)
    pts = []
    while len(pts) < 24:
        x, y = rnd.uniform(-tw / 2 + 2, tw / 2 - 2), rnd.uniform(-th / 2 + 3, th / 2 - 4)
        if abs(x) < (y + th / 2) / th * tw / 2 - 1:
            pts.append((X + x, ty + y))
    lc = (RED, GOLD, PINK, WHITE, MINT)
    for i, (name, (a, b)) in enumerate(C.PARTS):
        n = min(len(pts), 3 * i)
        for k in range(n):
            col = lc[k % len(lc)]
            key = s.drawn(f"sia_wg_l{col[0]}{col[1]}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
            bt = c.beats_in(a, b)
            if name in FAST and bt:
                for j, b0 in enumerate(bt[k % 2::2]):
                    s.pic(key, b0, min(b, b0 + 0.45), *pts[k], z=7)
            else:
                s.pic(key, max(a, 0.3), min(b, end), *pts[k], z=7)
    # shaken on each triple: the globe rocks, snow swirls
    for t in C.triples(s):
        for k, dx in enumerate((-2, 2, -1, 1, 0)):
            p = t + 0.12 * k
            s.pic(gl, p, p + 0.12, X + dx, gy, z=4)
        for k in range(14):
            fl = s.drawn("sia_wg_fl", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255)))
            x0 = X + rnd.uniform(-gd / 3, gd / 3)
            y0 = gy + gd / 3
            s.glide(fl, [(t + 0.05 * k, x0, y0), (t + 0.05 * k + 0.6, x0 + rnd.uniform(-6, 6), gy - gd / 3),
                         (t + 0.05 * k + 2.6, x0 + rnd.uniform(-4, 4), gy + gd / 2 - 6)], z=8)
    last = C.first(s, "yeah", C.part("tag")[0], end, end - 5)
    s.show(C.art_big(s, "heart", 1.3), last, end, X, ty, enter="pop", exit="fade", exit_s=0.8,
           hits=c.beats_in(last + 0.4, end - 1), amp=1, z=9)
    _ = (GREEN,)
