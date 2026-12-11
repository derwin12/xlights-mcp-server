"""Justin Bieber 'Megamix' - the three windows, each its own story, a picture per song of the megamix.

    python matrix_scenes.py stories/scenes/bieber_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/bieber_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/bieber_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1 (tall, narrow)  hook: the rocket on its pad, launching on 'fly' / wdym: the hourglass, turned over on
          every 'mean' / waun: the phone, ringing on 'where' / aatw: the hot-air balloon rising / bab: balloons
          floating up / bf: a rose / stl: hearts stacking up
  Upper-3  hook: the stopwatch ticking, a star on 'stronger' / wdym: tick and cross on the beats / waun: the pin
          over a map / aatw: the globe / bab: the disco ball / bf: the ring sparkling / stl: the love letter, a heart
          flying out on 'love'
  Seeds    hook: shooting stars, the star growing / wdym: the clock tower at dusk / waun: a street lamp under the
          moon / aatw: the plane flying round the world / bab: the beach, the ball bouncing / bf: a Christmas tree
          with presents / stl: a rose garden, hearts rising
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CYAN, MINT, NIGHT, PINK, PLUM, STAGE, SUIT, WHITE, XGREEN, XRED, YELLOW,  # noqa: E402
                           art, beachball, clock, disco, globe, hourglass, rolling, sky, stars_bg, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
KIND = "u1" if "Upper-1" in MODEL else "u3" if "Upper-3" in MODEL else "seeds"
PREFIX = f"jb_win_{KIND}"

BACK = {"hook": (NIGHT, (40, 4, 70)), "wdym": ((0, 30, 40), SUIT), "waun": (NIGHT, PLUM),
        "aatw": ((20, 100, 200), (140, 210, 240)), "bab": ((255, 120, 140), (255, 200, 150)),
        "bf": ((50, 12, 30), (24, 6, 14)), "stl": ((70, 0, 40), (20, 0, 20)), "outro": (NIGHT, (30, 6, 50))}


def song_runs():
    out = []
    for name, (a, b) in BC.PARTS:
        sg = BC.SONG[name]
        if out and out[-1][0] == sg:
            out[-1] = (sg, out[-1][1], b)
        else:
            out.append((sg, a, b))
    return out


def frames(s, a, b, step, make, x, y, z=10):
    """An animation: make(k) -> picture key, a new frame every `step` s."""
    t, k = a, 0
    while t < b - 0.03:
        t1 = min(b, t + step)
        s.pic(make(k), t, t1, x, y, fade_in=0.25 if k == 0 else 0, fade_out=0.25 if t1 >= b else 0, z=z)
        t, k = t1, k + 1


def beat_frames(s, a, b, make, x, y, z=10):
    c = s.cues
    pts = [a] + [t for t in c.beats_in(a + 0.1, b)]
    for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
        if q - p > 0.05:
            s.pic(make(k), p, q, x, y, fade_in=0.25 if k == 0 else 0, fade_out=0.25 if q >= b else 0, z=z)


def clock_tower(s, w, h, minute):
    def draw(d, im):
        stone, dark = (120, 110, 140, 255), (70, 62, 90, 255)
        tw = 12
        x0 = (w - tw) // 2
        d.rectangle([x0, 8, x0 + tw - 1, h - 1], fill=stone)
        d.polygon([(x0 - 1, 8), (w // 2, 0), (x0 + tw, 8)], fill=dark)
        for y in range(22, h - 2, 4):
            d.rectangle([x0 + 3, y, x0 + 4, y + 1], fill=(255, 214, 120, 255))
            d.rectangle([x0 + 7, y, x0 + 8, y + 1], fill=(255, 214, 120, 255))
    base = s.drawn(f"jb_ctower{w}x{h}", w, h, draw)
    return base


def street_lamp(s, h):
    def draw(d, im):
        post = (80, 84, 100, 255)
        d.rectangle([3, 4, 3, h - 1], fill=post)
        d.rectangle([1, h - 2, 5, h - 1], fill=post)
        d.rectangle([1, 1, 5, 4], fill=(255, 214, 120, 255))
        d.line([(0, 0), (6, 0)], fill=post)
    return s.drawn(f"jb_lamp{h}", 7, h, draw)


def xmas_tree(s, w, h, k):
    lights = [PINK, CYAN, YELLOW, WHITE, XRED]

    def draw(d, im):
        d.polygon([(w // 2, 0), (0, h - 4), (w - 1, h - 4)], fill=(20, 110, 30, 255))
        d.rectangle([w // 2 - 1, h - 4, w // 2 + 1, h - 1], fill=(110, 60, 30, 255))
        n = 0
        for y in range(4, h - 5, 3):
            half = int((y / (h - 4)) * (w / 2)) - 1
            for x in range(w // 2 - half, w // 2 + half + 1, 3):
                col = lights[(n + k) % len(lights)]
                d.point((x + (y // 3) % 2, y), fill=col + (255,))
                n += 1
        d.point((w // 2, 0), fill=YELLOW + (255,))
    return s.drawn(f"jb_xtree{w}x{h}_{k % 5}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    end = c.duration - 0.2
    for sg, a, b in song_runs():
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.5:
            continue
        top, bot = BACK.get(sg, BACK["outro"])
        if sg in ("hook", "outro") or (sg == "waun" and KIND == "seeds"):
            s.pic(stars_bg(s, W, H, seed=sum(map(ord, KIND + sg)) % 97, base=top), a, b, X, H / 2, fade_in=0.4,
                  fade_out=0.4, z=1)
        else:
            s.pic(sky(s, f"w{sg}", top, bot), a, b, X, H / 2, fade_in=0.4, fade_out=0.4, z=1)
        globals().get(f"{KIND}_{sg}", lambda *a_: None)(s, a, b)
    s.windows = [(0.0, c.duration)]


# ---------------------------------------------------------------- Upper-1 (13x27)

def u1_hook(s, a, b):
    rk = art(s, "rocket", 1)
    rw, rh = s.size(rk)
    fl = times(s, "fly", a, b)
    t_go = fl[0] if fl else b
    s.pic(rk, a, min(b, t_go), s.W / 2, s.H - rh / 2, fade_in=0.4, fade_out=0 if fl else 0.4, z=10)
    if fl:
        s.pic(rk, t_go, min(b, t_go + 1.4), s.W / 2, s.H - rh / 2, to=(s.W / 2, -rh / 2), z=10)
    s.twinkle(a, b, (WHITE, YELLOW), count=3, z=3)


def u1_wdym(s, a, b):
    flips = [a] + times(s, "mean", a, b) + [b]
    for p, q in zip(flips, flips[1:]):
        n = max(1, round((q - p) / 0.3))
        for k in range(n):
            t0 = p + (q - p) * k / n
            s.pic(hourglass(s, 11, 21, k / max(1, n - 1)), t0, p + (q - p) * (k + 1) / n, s.W / 2, s.H / 2,
                  fade_in=0.25 if t0 == a else 0, fade_out=0.25 if k == n - 1 and q >= b else 0, z=10)


def u1_waun(s, a, b):
    s.show(art(s, "phone", 1), a + 0.2, b - 0.2, s.W / 2, s.H / 2, enter="bottom", exit="fade", z=10)
    for t in times(s, "where", a, b) + times(s, "now", a, b):
        s.ring(t, s.W / 2, s.H / 2 - 3, CYAN, r=12, width=1, dur=0.6, z=12)


def u1_aatw(s, a, b):
    ba = art(s, "balloonair", 1)
    bw, bh = s.size(ba)
    s.pic(ba, a + 0.1, b - 0.2, s.W / 2, s.H + bh / 2, to=(s.W / 2, bh / 2), fade_out=0.3, z=10)


def u1_bab(s, a, b):
    for j, t in enumerate(s.cues.bars_in(a, b - 2.5)):
        x = s.W / 2 + (j % 3 - 1) * 3
        s.glide(art(s, "balloon", 1, recolor={"P": "PCOBG"[j % 5]}), [(t, x, s.H + 5), (t + 3.5, x, -6)], z=10)


def u1_bf(s, a, b):
    s.show(art(s, "rose", 1), a + 0.2, b - 0.2, s.W / 2, s.H / 2 + 2, enter="bottom", exit="fade",
           hits=s.cues.beats_in(a + 0.6, b - 0.4)[::2], amp=1, z=10)


def u1_stl(s, a, b):
    hs = art(s, "heart", 1, recolor={"P": "R"})
    beats = s.cues.beats_in(a + 0.2, b - 0.3)
    for j, t in enumerate(beats[1:7:2]):
        s.show(hs, t, b - 0.2, s.W / 2, s.H - 5 - j * 9, enter="pop", exit="fade", z=10 + j)


# ---------------------------------------------------------------- Upper-3 (17x27)

def u3_hook(s, a, b):
    beat_frames(s, a, b, lambda k: clock(s, 15, (k % 30) / 30, 0.0, watch=True), s.W / 2, s.H / 2, z=10)
    for t in times(s, "strong", a, b):
        s.show(art(s, "star", 1), t - 0.05, t + 1.4, s.W / 2, s.H / 2 + 1, enter="pop", exit="fade", z=14)
        s.ring(t, s.W / 2, s.H / 2, YELLOW, r=14, width=1, dur=0.6, z=15)


def u3_wdym(s, a, b):
    beat_frames(s, a, b, lambda k: art(s, "tick" if k % 2 == 0 else "cross", 1), s.W / 2, s.H / 2, z=10)
    for t in times(s, "mean", a, b):
        s.show(art(s, "qmark", 1, recolor={"W": "B"}), t - 0.05, t + 1.2, s.W / 2, s.H / 2, enter="pop",
               exit="fade", z=14)


def u3_waun(s, a, b):
    grid = s.drawn(f"jb_map{s.W}x{s.H}", s.W, s.H, lambda d, im: [
        d.line([(x, 0), (x, s.H - 1)], fill=(0, 80, 110, 255)) for x in range(1, s.W, 4)] + [
        d.line([(0, y), (s.W - 1, y)], fill=(0, 80, 110, 255)) for y in range(2, s.H, 4)])
    s.pic(grid, a, b, s.W / 2, s.H / 2, fade_in=0.4, fade_out=0.4, z=3)
    pn = art(s, "pin", 1)
    pw, ph = s.size(pn)
    for t in times(s, "where", a, b) + times(s, "now", a, b):
        s.pic(pn, t - 0.05, t + 0.35, s.W / 2, -ph / 2, to=(s.W / 2, s.H / 2), z=10)
        s.hold(pn, t + 0.35, t + 2.0, s.W / 2, s.H / 2, fade_out=0.3, z=10)
        s.ring(t + 0.35, s.W / 2, s.H / 2 + ph / 2, PINK, r=10, width=1, dur=0.5, z=11)


def u3_aatw(s, a, b):
    frames(s, a, b, 0.2, lambda k: globe(s, 15, (k % 24) / 24), s.W / 2, s.H / 2, z=10)


def u3_bab(s, a, b):
    line = s.drawn("jb_u3line", 1, 6, lambda d, im: d.line([(0, 0), (0, 5)], fill=(150, 150, 170, 255)))
    s.pic(line, a, b, s.W / 2, 3, fade_in=0.3, fade_out=0.3, z=9)
    beat_frames(s, a, b, lambda k: disco(s, 13, (k % 16) / 16), s.W / 2, 13, z=10)
    s.twinkle(a, b, (WHITE, PINK, CYAN), count=6, z=4)


def u3_bf(s, a, b):
    s.show(art(s, "ring", 1), a + 0.2, b - 0.2, s.W / 2, s.H / 2, enter="pop", exit="fade", z=10)
    s.twinkle(a, b, (WHITE, CYAN), count=5, z=12)


def u3_stl(s, a, b):
    s.show(art(s, "letter", 1), a + 0.2, b - 0.2, s.W / 2, s.H * 0.62, enter="bottom", exit="fade", z=10)
    hs = art(s, "heart", 1)
    for t in times(s, "love", a, b) + times(s, "somebody", a, b):
        s.glide(hs, [(t, s.W / 2, s.H * 0.62), (t + 1.4, s.W / 2, -5)], z=12)


# ---------------------------------------------------------------- Seeds (28x41)

def seeds_hook(s, a, b):
    s.comets(a, b, (WHITE, YELLOW), n=3, axis="v", out=True, z=4)
    runs = []
    for t in times(s, "bigger", a, b):
        bb = [x for x in times(s, "better") if t < x < t + 3][:1]
        ss = [x for x in times(s, "strong") if t < x < t + 4][:1]
        runs.append([t] + bb + ss)
    for steps in runs:
        for j, t0 in enumerate(steps):
            t1 = steps[j + 1] if j + 1 < len(steps) else t0 + 1.4
            s.pic(art(s, "star", j + 1), t0 - 0.05, t1, s.W / 2, s.H / 2, fade_out=0.3 if j == len(steps) - 1 else 0,
                  z=10)
        s.ring(steps[-1], s.W / 2, s.H / 2, YELLOW, r=24, width=2, dur=0.7, z=12)
    rk = art(s, "rocket", 1)
    for t in times(s, "fly", a, b)[:1]:
        s.pic(rk, t - 0.2, t + 2.0, s.W / 2, s.H + 8, to=(s.W / 2, -8), z=10)


def seeds_wdym(s, a, b):
    tw = clock_tower(s, s.W, s.H - 6, 0)
    s.pic(tw, a, b, s.W / 2, (s.H - 6) / 2 + 6, fade_in=0.4, fade_out=0.4, z=5)
    beat_frames(s, a, b, lambda k: clock(s, 11, (k % 60) / 60, 0.25 + k / 720), s.W / 2, 19, z=10)
    for t in times(s, "mean", a, b):
        s.ring(t, s.W / 2, 19, BLOND, r=18, width=1, dur=0.6, z=12)


def seeds_waun(s, a, b):
    s.pic(art(s, "moon", 1), a, b, s.W - 6, 6, fade_in=0.4, fade_out=0.4, z=4)
    lp = street_lamp(s, s.H - 8)
    s.pic(lp, a, b, s.W / 2 - 6, s.H - (s.H - 8) / 2, fade_in=0.4, fade_out=0.4, z=6)
    glow = s.drawn("jb_lampglow", 15, 15, lambda d, im: d.ellipse([0, 0, 14, 14], fill=(255, 214, 120, 60)))
    s.pic(glow, a, b, s.W / 2 - 6, 11, fade_in=0.4, fade_out=0.4, z=5)
    for j, t in enumerate(s.cues.bars_in(a + 0.5, b - 1.5)):
        x = 8 + (j * 7) % (s.W - 10)
        s.glide(art(s, "dheart", 1, recolor={"W": "MPC"[j % 3]}), [(t, x, s.H + 5), (t + 3.0, x + 2, -6)], z=8)


def seeds_aatw(s, a, b):
    frames(s, a, b, 0.2, lambda k: globe(s, 21, (k % 24) / 24), s.W / 2, s.H / 2, z=8)
    pl = art(s, "plane", 1)
    t, j = a + 0.3, 0
    while t < b - 2.0:
        y = s.H / 2 + (8 if j % 2 else -10)
        s.pic(pl, t, t + 2.0, -8, y, to=(s.W + 8, y), z=12 if j % 2 else 6)
        t, j = t + 2.4, j + 1


def seeds_bab(s, a, b):
    s.pic(art(s, "sun", 1), a, b, s.W - 8, 7, fade_in=0.4, fade_out=0.4, z=4)
    rolling(s, a, b, s.W / 2, s.H - 4, s.W, 8, deep=(0, 110, 170), light=MINT, key="spool", z=8)
    beats = s.cues.beats_in(a + 0.3, b - 0.3)
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        bb = beachball(s, 9, (k % 8) / 8)
        x0 = s.W / 2 + (5 if k % 2 else -5)
        s.glide(bb, [(p, x0, s.H - 12), ((p + q) / 2, s.W / 2, s.H * 0.35), (q, s.W - x0, s.H - 12)], z=10)


def seeds_bf(s, a, b):
    beat_frames(s, a, b, lambda k: xmas_tree(s, 19, 30, k), s.W / 2, s.H - 17, z=8)
    for j, (x, col) in enumerate(((7, "P"), (21, "C"), (14, "B"))):
        gift = s.drawn(f"jb_gift{col}", 6, 5, lambda d, im, col=col: (
            d.rectangle([0, 0, 5, 4], fill=BC.PAL[col] + (255,)),
            d.line([(2, 0), (2, 4)], fill=(255, 255, 255, 255)),
            d.line([(0, 2), (5, 2)], fill=(255, 255, 255, 255))))
        s.show(gift, a + 0.5 + 0.3 * j, b - 0.2, x, s.H - 3, enter="bottom", exit="fade", z=10)
    s.twinkle(a, b, (WHITE,), count=4, z=3)


def seeds_stl(s, a, b):
    for x in (6, 14, 22):
        s.show(art(s, "rose", 1), a + 0.2 + x / 40, b - 0.2, x, s.H - 6, enter="bottom", exit="fade", z=8)
    for j, t in enumerate(s.cues.beats_in(a + 0.5, b - 1.8)[::2]):
        x = 6 + (j * 8) % (s.W - 10)
        s.glide(art(s, "heart", 1, recolor={"P": "PR"[j % 2]}), [(t, x, s.H - 12), (t + 2.2, x, -5)], z=10)
    _ = (math, XGREEN, STAGE)
