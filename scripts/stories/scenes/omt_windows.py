"""One More Time - the two upper windows and Matrix Seeds (one file, the story picks by model).

    python matrix_scenes.py stories/scenes/omt_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/omt_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/omt_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

Upper-1  traffic cones: one more cone drops onto the stack on every sung 'one more time'; the top cone's
         reflective band flashes on the beats in the hooks; snow settles on it in the breakdown; a star on top at the end
Upper-3  the vest on a hanger: it always shows the vest the dancer is wearing now (swings on the beats, a flash when
         it changes); gold sequins sparkle in the final
Seeds    the tower crane: its hook swings on the beat and lifts a new load each part - a vest, a cone, a hard hat,
         a present, a Christmas tree - up to the top; the final load is the star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import (BEAT, BREAKDOWN, BUILD, END, FILTERED, GOLD, GREEN, GROOVE, HIVIS, HOOKS, INTRO,  # noqa: E402
                        ORANGE, RED, RIDE, STAGE, WHITE, omt, throws, vest_at, vest_key)
from omt_worker import HAT, HAT_D, STRIPE, VESTS, pin  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "omt_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def cone(s, w, h, lit=False):
    def draw(d, im):
        for y in range(h - 1):
            half = 1 + (w // 2 - 1) * y / max(1, h - 2)
            band = h // 3 <= y <= h // 3 + max(0, h // 5)
            col = (WHITE if lit else STRIPE) if band else ORANGE
            d.line([w / 2 - half, y, w / 2 + half - 1, y], fill=col + (255,))
        d.rectangle([0, h - 1, w - 1, h - 1], fill=(200, 70, 0, 255))
    return s.drawn(f"omt_cone{w}x{h}{'L' if lit else ''}", w, h, draw)


def star(s, r, col=GOLD):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((r + rr * math.cos(a), r + rr * math.sin(a)))
    return s.drawn(f"omt_wstar{r}{col[0]}", 2 * r + 1, 2 * r + 1, lambda d, im: d.polygon(pts, fill=col + (255,)))


def cones(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    s.wash(0, end, STAGE, z=0, fade_in=1.0, fade_out=1.0)
    cw, ch = 9, 6
    hits = omt(s)
    step = 2
    n_max = (H - ch) // step
    hits = hits[:n_max]
    tops = []
    for i, t in enumerate(hits):
        y = H - ch / 2 - i * step
        key = cone(s, cw, ch)
        s.glide(key, [(t - 0.35, W / 2, -ch), (t, W / 2, y)], z=10 + i)
        nxt = hits[i + 1] if i + 1 < len(hits) else end
        s.pic(key, t, end, W / 2, y, fade_out=1.0, z=10 + i)
        tops.append((t, nxt, y))
    # the top cone's band flashes on the beats in the hooks
    for t0, t1, y in tops:
        for a, b in HOOKS:
            for bt in c.beats_in(max(a, t0), min(b, t1)):
                s.pic(cone(s, cw, ch, lit=True), bt, bt + 0.12, W / 2, y, z=40)
    s.snow(BREAKDOWN[0], BREAKDOWN[1], count=3, speed=6, z=5)
    top_y = tops[-1][2] - ch if tops else H / 2
    s.show(star(s, 3), END[0] - 4 * BEAT, end, W / 2, max(4, top_y - 2), enter="top", exit="fade", exit_s=1.0, z=45)
    s.windows = [(0.0, end)]


def hanger(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    s.wash(0, end, (8, 6, 22), z=0, fade_in=1.0, fade_out=1.0)
    hook = s.drawn(f"omt_hanger{W}", W - 2, 4, lambda d, im: [
        d.line([(W - 2) / 2, 0, (W - 2) / 2, 1], fill=(190, 190, 200, 255)),
        d.line([0, 3, (W - 2) / 2, 1], fill=(190, 190, 200, 255)),
        d.line([(W - 2) / 2, 1, W - 3, 3], fill=(190, 190, 200, 255))])
    vh = 14
    marks = sorted({1.0, end} | {t + BEAT for t in throws(s)})
    for a, b in zip(marks, marks[1:]):
        v = vest_at(s, a + 0.01)
        key = vest_key(s, v, vh)
        beats = c.beats_in(a, b) + [b]
        t = a
        for i, bt in enumerate(beats):
            dx = (-1, 1)[i % 2] if any(p <= t < q for p, q in HOOKS + [RIDE, BUILD]) else 0
            if v == "gold":
                key = vest_key(s, v, vh, i)
            s.pic(key, t, bt, W / 2 + dx, 6 + vh / 2, fade_in=1.0 if t == 1.0 else 0,
                  fade_out=1.0 if bt >= end - 1e-3 else 0, z=20)
            s.pic(hook, t, bt, W / 2 + dx, 4, z=21)
            t = bt
        if a > 1.0:
            s.wash(a, a + 0.15, WHITE, z=30, fade_out=0.12)
    s.twinkle(HOOKS[-1][0], END[1] - 0.3, (GOLD, WHITE), count=4, z=4)
    s.windows = [(0.0, end)]


def crane(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    s.wash(0, end, STAGE, z=0, fade_in=1.0, fade_out=1.0)
    mast_x, jib_y = 6, 4

    def frame(d, im):
        y = (230, 190, 0, 255)
        d.line([mast_x, jib_y, mast_x, H - 1], fill=y)
        d.line([mast_x + 2, jib_y, mast_x + 2, H - 1], fill=y)
        for yy in range(jib_y, H, 3):
            d.line([mast_x, yy, mast_x + 2, yy + 3], fill=(170, 140, 0, 255))
        d.line([1, jib_y, W - 2, jib_y], fill=y)
        d.line([mast_x + 1, jib_y - 3, W - 2, jib_y], fill=(170, 140, 0, 255))
        d.line([mast_x + 1, jib_y - 3, 1, jib_y], fill=(170, 140, 0, 255))
        d.rectangle([0, H - 2, W - 1, H - 1], fill=(50, 50, 60, 255))
        d.point((W - 2, jib_y - 1), fill=RED + (255,))
        pin(im)

    s.pic(s.drawn(f"omt_crane{W}x{H}", W, H, frame), 0.5, end, W / 2, H / 2, fade_in=1.0, fade_out=1.0, z=5)
    hx = round(W * 0.62)
    # loads per part
    loads = [(GROOVE[0], HOOKS[0][0], "vest"), (HOOKS[0][0], RIDE[0], "cone"), (RIDE[0], HOOKS[1][1], "hat"),
             (BREAKDOWN[0], FILTERED[1], "present"), (BUILD[0], BUILD[1], "tree"), (HOOKS[-1][0], END[1] - 0.2, "star")]

    def load_key(kind):
        if kind == "vest":
            return vest_key(s, "lime", 8)
        if kind == "cone":
            return cone(s, 9, 8)
        if kind == "hat":
            return s.drawn("omt_crhat", 11, 6, lambda d, im: [d.pieslice([1, 0, 9, 9], 180, 360, fill=HAT + (255,)),
                                                              d.rectangle([0, 5, 10, 5], fill=HAT_D + (255,))])
        if kind == "present":
            return s.drawn("omt_crgift", 10, 9, lambda d, im: [d.rectangle([0, 2, 9, 8], fill=RED + (255,)),
                                                               d.rectangle([4, 2, 5, 8], fill=GOLD + (255,)),
                                                               d.rectangle([0, 4, 9, 5], fill=GOLD + (255,)),
                                                               d.line([2, 0, 4, 2], fill=GOLD + (255,)),
                                                               d.line([7, 0, 5, 2], fill=GOLD + (255,))])
        if kind == "tree":
            return s.drawn("omt_crtree", 11, 13, lambda d, im: [d.polygon([(5, 0), (10, 11), (0, 11)], fill=GREEN + (255,)),
                                                                d.rectangle([4, 11, 6, 12], fill=(110, 60, 20, 255)),
                                                                d.point((3, 8), fill=RED + (255,)),
                                                                d.point((7, 6), fill=GOLD + (255,))])
        return star(s, 5)

    for a, b, kind in loads:
        key = load_key(kind)
        lw, lh = s.size(key)
        y_lo, y_hi = H - 2 - lh / 2, jib_y + 3 + lh / 2
        bars = c.bars_in(a, b)
        lift = bars[len(bars) // 2] if bars else a
        # down to the ground (already hooked), then up - swinging a pixel on each beat
        bts = c.beats_in(a, b) + [b]
        t = a
        for i, bt in enumerate(bts):
            if t >= b - 0.01:
                break
            f0 = 0 if t < lift else min(1, (t - lift) / max(1e-3, (b - lift) * 0.7))
            f1 = 0 if bt < lift else min(1, (bt - lift) / max(1e-3, (b - lift) * 0.7))
            dx = (-1, 1)[i % 2] if kind != "star" or t < b - 4 else 0
            ya, yb = y_lo + (y_hi - y_lo) * f0, y_lo + (y_hi - y_lo) * f1
            s.pic(key, t, bt, hx + dx, ya, to=(hx + dx, yb) if ya != yb else None, z=20)
            cable_len = max(1, round(ya - lh / 2 - jib_y))
            ck = s.drawn(f"omt_ccable{cable_len}", 1, cable_len, lambda d, im, n=cable_len: d.line([0, 0, 0, n - 1], fill=(150, 150, 160, 255)))
            s.pic(ck, t, bt, hx + dx, jib_y + cable_len / 2 + 0.5, z=19)
            t = bt
    s.snow(BREAKDOWN[0], FILTERED[0], count=5, speed=8, z=4)
    s.twinkle(HOOKS[-1][0], END[1] - 0.3, (GOLD, WHITE, RED, GREEN), count=8, z=3)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if "Upper-1" in m:
        cones(s)
    elif "Upper-3" in m:
        hanger(s)
    else:
        crane(s)
