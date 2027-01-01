"""Justin Bieber 'Megamix' - the two garage doors (no music video on them: the video is a title card), one story
across both, a scene set per song. Run once per door; things that cross go out of the left door's right edge and in
at the right door's left edge.

    python matrix_scenes.py stories/scenes/bieber_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/bieber_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  intro  neon MEGA (left) / MIX (right) over an equalizer; the stopwatch on 'second', the star growing on the right
  wdym   left: the clock ticking on every beat; right: tick / cross trading on the bars; 'WHAT DO / YOU MEAN?' in two colours on both on 'mean'
  waun   verse: wooden doors shut over the night city, the key to the lock, the doors slide apart on 'open' onto
         warm light and a flame of hope, shut again on 'alone' under a rain cloud; chorus: the city, map pins drop on
         'where'; in the drop the sea comes in and the dolphin leaps from door to door
  aatw   a day sky with clouds, the globe turning on the left, the hot-air balloon on the right; the plane flies
         across both doors on each 'around'
  bab    the pool party: water along both doors, the disco ball (left) and the sun in shades (right), the beach
         ball bounced across the gap on the bars, balloons on 'go'; then the boombox and the ice cream
  bf     the room at Christmas: the fireplace (left), mistletoe and snow at the window (right), the ring on
         'boyfriend', shopping bags on 'money'
  hook   space: the rocket launches on 'fly', winged hearts fly across, the stopwatch on 'second', an equalizer
         climbing on 'bigger' / 'better' / 'stronger' with a star bursting
  stl    hearts falling, the love letter on 'need', cupid's arrow shot across the gap into a heart on 'love', one
         big heart each beating to the end on 'somebody'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CYAN, MINT, NIGHT, PINK, PLUM, STAGE, SUIT, WHITE, XRED, YELLOW, art,  # noqa: E402
                           beachball, clock, disco, eq_bars, globe, hourglass, rolling, skyline, sky, stars_bg,
                           times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"jb_garage_{SIDE}"
L = SIDE == "left"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    SC = 2 if H >= 40 else 1                              # sprite scale: 2x on the 66x44 door
    P = dict(BC.PARTS)

    def spr(name, **kw):
        return art(s, name, SC, **kw)

    def bg(key, a, b, top, bot):
        s.pic(sky(s, key, top, bot), a, b, X, H / 2, fade_in=0.4, fade_out=0.4, z=1)

    def cross(key, t0, t1, y, z=20):
        """A sprite crossing both doors left -> right: this door's half of the trip."""
        w, h = s.size(key)
        tm = (t0 + t1) / 2
        if L:
            s.pic(key, t0, tm, -w / 2, y, to=(W + w / 2, y), z=z)
        else:
            s.pic(key, tm + 0.08, t1, -w / 2, y, to=(W + w / 2, y), z=z)

    def word(text, col, shade, scale=1):
        return s.word(text, col, scale, shade=shade, font=6)

    # ---------------- intro
    a, b = 0.3, P["intro"][1]
    bg("gintro", a, b, NIGHT, (40, 4, 70))
    if L:
        s.show(word("MEGA", PINK, STAGE, SC), 9.8, b, X, H * 0.38, enter="pop", exit="fade", z=22)
        for t in times(s, "second", a, b):
            n = 16
            for k in range(n):
                t0 = t + 0.1 + k * 2.0 / n
                s.pic(clock(s, 13 * SC, k / n, 0.0, watch=True), t0, t0 + 2.0 / n, X, H / 2, z=20)
    else:
        s.show(word("MIX", CYAN, STAGE, SC), 9.8, b, X, H * 0.38, enter="pop", exit="fade", z=22)
        ts = times(s, "bigger", a, b) + times(s, "better", a, b) + times(s, "strong", a, b)
        for j, t in enumerate(sorted(ts)[:3]):
            nxt = sorted(ts)[j + 1] if j + 1 < len(ts) else 9.7
            st = art(s, "star", SC + j)
            s.pic(st, t - 0.05, nxt, X, H / 2, z=20)
    beats = c.beats_in(9.8, b)
    for j, t in enumerate(beats):
        t1 = beats[j + 1] if j + 1 < len(beats) else b
        lv = [0.25 + 0.75 * abs(((i * 7 + j * 3 + (0 if L else 4)) % 10) / 9 - 0.5) * 2 for i in range(12)]
        eh = round(H * 0.3)
        s.pic(eq_bars(s, W, eh, lv, (CYAN, PINK, WHITE), key="geq"), t, t1, X, H - eh / 2, z=10)
    s.twinkle(a, b, (PINK, CYAN), count=6, z=2)

    # ---------------- wdym
    a, b = P["ch1"]
    bg("gwdym", a, b, (0, 30, 40), SUIT)
    beats = c.beats_in(a, b)
    if L:
        d = 21 if SC == 1 else 37
        for j, t in enumerate(beats):
            t1 = beats[j + 1] if j + 1 < len(beats) else b
            s.pic(clock(s, d, (j % 60) / 60, 0.15 + j / 720), t, t1, X, H / 2, z=20)
    else:
        bars = c.bars_in(a, b)
        for j, (p, q) in enumerate(zip(bars, bars[1:] + [b])):
            s.show(spr("tick" if j % 2 == 0 else "cross"), p + 0.05, q - 0.05, X, H / 2, enter="pop",
                   exit="fade", exit_s=0.2, z=20)
    # the title in two colours on every 'mean' (user: better than a '?'), line 2 a beat behind line 1
    lines = BC.wdym_title(s, W - 2)
    gap = 2 if SC == 1 else 4
    th = sum(h for _, _, h in lines) + gap
    for t in times(s, "mean", a, b + 0.3):
        y = H / 2 - th / 2
        for j, (key, w, h) in enumerate(lines):
            s.show(key, t - 0.05 + 0.12 * j, t + 1.4, X, y + h / 2, enter="left" if j == 0 else "right",
                   exit="fade", exit_s=0.25, z=26)
            y += h + gap
        s.ring(t, X, H / 2, WHITE, r=W * 0.7, width=1, dur=0.6, z=25)

    # ---------------- waun: night city, doodles, phone, pins, the dolphin across the gap
    a, b = P["v1"][0], P["ch2"][1]
    bg("gwaun", a, b, NIGHT, PLUM)
    ch = round(H * 0.45)
    s.pic(skyline(s, W, ch, seed=5 if L else 9, lit=0.45), a, b, X, H - ch / 2, fade_in=0.5, fade_out=0.5, z=4)
    if not L:
        s.pic(spr("moon"), a, b, W - 7 * SC, 6 * SC, fade_in=0.5, fade_out=0.5, z=3)
    # the verse as a story (user: the key line had stars): two wooden doors shut over the city, the key floats to
    # the lock (left door), the doors slide apart on 'open' onto warm light, a flame of hope grows in each doorway on
    # 'faith' / 'hoping' and pulses on 'deny', the doors slide shut on 'alone', a rain cloud on 'moping'
    va, vb = P["v1"]
    T = BC.door_times(s, va, vb)
    slat = 3 * SC

    def slab_draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=BC.WOOD + (255,))
        for yy in range(slat, H, slat):
            d.line([(0, yy), (W - 1, yy)], fill=BC.WOOD_D + (255,))
        ex = W - 1 if L else 0                                     # the meeting edge
        d.line([(ex, 0), (ex, H - 1)], fill=BC.WOOD_D + (255,))
        if L:
            hx = W - 3 * SC
            d.rectangle([hx, H // 2 - SC, hx + SC - 1, H // 2 + SC], fill=BC.GOLD + (255,))
    slab = s.drawn(f"jb_slab{W}x{H}{SIDE}", W, H, slab_draw)

    def warm(g):
        g = round(g, 2)

        def draw(d, im):
            for yy in range(H):
                d.line([(0, yy), (W - 1, yy)], fill=BC.mix(BC.GLOW_LO, BC.WARM, g * (0.55 + 0.45 * yy / H)) + (255,))
        return s.drawn(f"jb_warm{W}x{H}_{round(g * 100)}", W, H, draw)

    t0, dur = T["key"] - 0.4, 1.0
    out_x = -W / 2 if L else W + W / 2                             # where each door slides to
    s.pic(slab, t0, T["open"], X, H / 2, fade_in=0.3, z=18)
    s.pic(slab, T["open"], T["open"] + dur, X, H / 2, to=(out_x, H / 2), z=18)
    s.pic(slab, T["alone"], T["alone"] + dur, out_x, H / 2, to=(X, H / 2), z=18)
    s.pic(slab, T["alone"] + dur, vb, X, H / 2, fade_out=0.4, z=18)
    for k in range(6):                                             # the light behind, up then full on 'hoping'
        p = T["open"] + k * (T["hope"] + 0.6 - T["open"]) / 6
        q = T["open"] + (k + 1) * (T["hope"] + 0.6 - T["open"]) / 6
        s.pic(warm(0.5 + 0.5 * (k + 1) / 6), p, q, X, H / 2, z=16)
    s.pic(warm(1.0), T["hope"] + 0.6, T["alone"] + dur, X, H / 2, fade_out=0.5, z=16)
    fw, fh = 5 * SC + 2, 7 * SC + 2
    fx_, fy_ = X, H - fh / 2 - 1
    for k in range(6):
        p = T["faith"] + k * (T["hope"] + 0.6 - T["faith"]) / 6
        q = T["faith"] + (k + 1) * (T["hope"] + 0.6 - T["faith"]) / 6
        s.pic(BC.flame_pic(s, fw, fh, 0.35 + 0.65 * (k + 1) / 6), p, q, fx_, fy_, z=17)
    s.pic(BC.flame_pic(s, fw, fh, 1.0), T["hope"] + 0.6, T["alone"] + dur * 0.6, fx_, fy_, fade_out=0.3, z=17)
    for t in (T["deny"], T["deny"] + 0.5):
        s.ring(t, fx_, fy_, BC.WARM, r=W * 0.35, width=1, dur=0.45, z=19)
    if L:                                                          # the key floats in to the lock
        kw, kh = 7 * SC, 3 * SC + 1
        kk = BC.key_pic(s, kw, kh)
        lock = (W - 3 * SC - kw / 2 - 1, H / 2)
        s.pic(kk, T["key"], T["key"] + 0.9, -kw / 2, H * 0.25, to=lock, z=22)
        s.hold(kk, T["key"] + 0.9, T["open"] + 0.35, lock[0], lock[1], fade_out=0.3, z=22)
        s.ring(T["open"], lock[0], lock[1], BC.GOLD, r=8 * SC, width=1, dur=0.4, z=23)
    rw, rh = 16 * SC, 12 * SC                                      # the rain cloud over each door
    ry = rh / 2
    rx0 = -rw / 2 if L else W + rw / 2
    s.pic(BC.rain_pic(s, rw, rh, 0), T["alone"] + dur, T["mope"], rx0, ry, to=(X, ry), z=24)
    t, k = T["mope"], 0
    while t < vb - 0.05:
        t1 = min(vb, t + 0.18)
        s.pic(BC.rain_pic(s, rw, rh, k % 4), t, t1, X, ry, fade_out=0.3 if t1 >= vb else 0, z=24)
        t, k = t1, k + 1
    ha, hb = P["ch2"]
    for j, t in enumerate(times(s, "where", ha, hb)):
        if (j % 2 == 0) == L:
            pn = spr("pin")
            pw, ph = s.size(pn)
            s.pic(pn, t - 0.05, t + 0.4, X, -ph / 2, to=(X, H * 0.45), z=20)
            s.hold(pn, t + 0.4, t + 2.0, X, H * 0.45, fade_out=0.3, z=20)
            s.ring(t + 0.4, X, H * 0.45 + ph / 2, PINK, r=W * 0.5, width=1, dur=0.6, z=21)
    da = 77.0
    rh = round(H * 0.28)
    rolling(s, da, hb, X, H - rh / 2, W, rh, key="gsea", z=8)
    dl = spr("dolphin")
    dw, dh = s.size(dl)
    for j, t in enumerate(c.bars_in(da + 0.2, hb - 2.4)):
        if L:
            s.glide(dl, [(t, -dw / 2, H), (t + 0.6, X, H * 0.3), (t + 1.2, W + dw / 2, H * 0.55)], z=12)
        else:
            s.glide(dl, [(t + 1.25, -dw / 2, H * 0.55), (t + 1.8, X, H * 0.25), (t + 2.4, W + dw / 2, H)], z=12)

    # ---------------- aatw
    a, b = P["br1"]
    bg("gaatw", a, b, (20, 100, 200), (140, 210, 240))
    cl = spr("cloud")
    for j in range(3):
        y = (4 + j * 6) * SC
        t0 = a + j * 1.5
        s.pic(cl, t0, b, -10 * SC + j * 25 * SC % W, y, to=(W + 6 * SC, y), fade_out=0.4, z=3)
    if L:
        d = 19 if SC == 1 else 33
        t, k = a + 0.1, 0
        while t < b - 0.05:
            t1 = min(b, t + 0.2)
            s.pic(globe(s, d, (k % 24) / 24), t, t1, X, H / 2 + 1, fade_in=0.3 if k == 0 else 0,
                  fade_out=0.3 if t1 >= b else 0, z=10)
            t, k = t1, k + 1
    else:
        ba = spr("balloonair")
        bw2, bh2 = s.size(ba)
        s.pic(ba, a + 0.1, b, X + 12 * SC, H + bh2 / 2, to=(X + 12 * SC, bh2 / 2 + 1), fade_out=0.4, z=10)
    pl = spr("plane")
    for j, t in enumerate(times(s, "around", a, b + 0.5)):
        cross(pl, t - 0.1, t + 3.0, H * (0.3 + 0.1 * (j % 3)), z=22)

    # ---------------- bab
    a, b = P["ch3"][0], P["ch3b"][1]
    bg("gbab", a, b, (255, 120, 140), (255, 200, 150))
    ph = round(H * 0.25)
    rolling(s, a, b, X, H - ph / 2, W, ph, deep=(0, 110, 170), light=MINT, key="gpool", z=8)
    if L:
        d = 13 * SC
        hang = H * 0.32
        line = s.drawn(f"jb_gline{H}", 1, round(hang - d / 2), lambda dd, im: dd.line([(0, 0), (0, im.height)],
                                                                                     fill=(150, 150, 170, 255)))
        s.pic(line, a + 1.0, P["ch3"][1], X, (hang - d / 2) / 2, z=9)
        beats = c.beats_in(a, P["ch3"][1])
        for k, t in enumerate(beats):
            t1 = beats[k + 1] if k + 1 < len(beats) else P["ch3"][1]
            s.pic(disco(s, d, (k % 16) / 16), t, t1, X, hang, z=10)
        s.twinkle(a, P["ch3"][1], (WHITE, PINK, CYAN), count=10, z=5)
    else:
        sun = spr("sun")
        sw, sh = s.size(sun)
        s.pic(sun, a, P["ch3"][1], X, sh / 2 + 2 * SC, fade_in=0.4, fade_out=0.4, z=10)
        s.pic(spr("shades"), a + 0.6, P["ch3"][1], X, sh / 2 + 2 * SC + SC, fade_in=0.2, fade_out=0.4, z=11)
    bd = 9 * SC
    bars = c.bars_in(a + 0.5, P["ch3"][1] - 2.0)
    for k, t in enumerate(bars[1::2]):
        bb = beachball(s, bd, (k % 8) / 8)
        if L:
            s.glide(bb, [(t, W * 0.3, H - ph - bd / 2), (t + 0.7, W * 0.75, H * 0.15),
                         (t + 1.2, W + bd / 2, H * 0.35)], z=14)
        else:
            s.glide(bb, [(t + 1.25, -bd / 2, H * 0.35), (t + 1.7, W * 0.3, H * 0.15),
                         (t + 2.4, W * 0.6, H - ph - bd / 2)], z=14)
    for j, t in enumerate(times(s, "go", a, P["ch3"][1])[:: 2]):
        x = (6 + (j * 13) % 36) * SC
        if x < W:
            s.glide(spr("balloon", recolor={"P": "PCOBG"[j % 5]}), [(t, x, H), (t + 3.0, x + 2, -10)], z=16)
    a2 = P["ch3b"][0]
    if L:
        s.show(spr("icecream"), a2 + 0.2, b - 0.3, X - 10 * SC, H * 0.42, enter="bottom", exit="fade", z=12)
        for j, t in enumerate(c.beats_in(a2 + 0.5, b - 2.5)[::4]):
            x = X + (6 + (j * 7) % 14) * SC
            s.glide(spr("balloon", recolor={"P": "PCOBG"[j % 5]}), [(t, x, H), (t + 3.0, x - 2, -10)], z=16)
    else:
        s.show(spr("boombox"), a2 + 0.2, b - 0.3, X, H * 0.45, enter="pop", exit="fade",
               hits=c.beats_in(a2 + 0.5, b - 0.5), amp=SC, z=12)
    for t in (times(s, "beaut", a2, b) + times(s, "beat", a2, b))[:2]:
        s.ring(t, X, H * 0.45, WHITE, r=W * 0.6, width=SC, dur=0.6, z=20)

    # ---------------- bf: the room at Christmas
    a, b = P["v2"]
    bg("gbf", a, b, (50, 12, 30), (24, 6, 14))
    if L:
        keys = [spr("fire1"), spr("fire2")]
        fw, fh = s.size(keys[0])
        ts = [a + 0.3 + 0.25 * k for k in range(int((b - a - 0.6) / 0.25))]
        s.flash(keys, ts, X, H - fh / 2, z=10, end=b - 0.3)
        for t in times(s, "money", a, b):
            for j, dx in enumerate((-12, 12)):
                s.show(spr("bag", recolor={"P": "PO"[j]}), t + 0.15 * j, t + 2.6, X + dx * SC, H * 0.35,
                       enter="bottom", exit="fade", hits=c.beats_in(t + 0.5, t + 2.4)[j::2], amp=SC, z=20)
    else:
        win = s.drawn(f"jb_gwin{W}x{H}", round(W * 0.42), round(H * 0.6), lambda d, im: (
            d.rectangle([0, 0, im.width - 1, im.height - 1], fill=(10, 20, 60, 255), outline=(150, 90, 50, 255)),
            d.line([(im.width // 2, 0), (im.width // 2, im.height - 1)], fill=(150, 90, 50, 255)),
            d.line([(0, im.height // 2), (im.width - 1, im.height // 2)], fill=(150, 90, 50, 255))))
        ww, wh = s.size(win)
        s.pic(win, a + 0.2, b - 0.2, W - ww / 2 - 3 * SC, H * 0.5, fade_in=0.4, fade_out=0.4, z=4)
        fl = s.drawn("jb_gflake", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255)))
        for k in range(int((b - a - 1.5) / 0.3)):
            t = a + 0.4 + k * 0.3
            x = W - ww - 3 * SC + 2 + (k * 7) % (ww - 3)
            s.glide(fl, [(t, x, H * 0.5 - wh / 2 + 1), (t + 1.6, x + 1, H * 0.5 + wh / 2 - 2)], z=5)
        s.show(spr("mistletoe"), a + 0.4, b - 0.3, W * 0.28, 5 * SC, enter="top", exit="fade", z=12)
        for t in times(s, "boyfriend", a, b):
            s.show(spr("ring"), t - 0.1, t + 2.6, W * 0.28, H * 0.55, enter="pop", exit="fade", z=20)
            s.ring(t + 0.3, W * 0.28, H * 0.5, WHITE, r=W * 0.4, width=1, dur=0.6, z=21)
        hr = spr("heart", recolor={"P": "R"})
        for t in times(s, "fire", a, b) + times(s, "know", a, b):
            s.show(hr, t - 0.05, t + 1.6, W * 0.28, H * 0.55, enter="pop", exit="fade", z=19)

    # ---------------- the hook: space
    a, b = P["ch4"]
    s.pic(stars_bg(s, W, H, seed=21 if L else 22), a, b, X, H / 2, fade_in=0.5, fade_out=0.3, z=1)
    s.twinkle(a, b, (WHITE, YELLOW), count=8, z=2)
    if L:
        rk = spr("rocket")
        rw, rh2 = s.size(rk)
        fl = times(s, "fly", a, b)
        if fl:
            s.pic(rk, fl[0] - 0.3, fl[0] + 0.3, X, H - rh2 / 2, fade_in=0.3, z=20)
            s.pic(rk, fl[0] + 0.3, fl[-1] + 1.2, X, H - rh2 / 2, to=(X, -rh2 / 2), z=20)
        for t in times(s, "second", a, b):
            n = 14
            for k in range(n):
                t0 = t + 0.1 + k * 2.0 / n
                s.pic(clock(s, 13 * SC, k / n, 0.0, watch=True), t0, t0 + 2.0 / n, X, H / 2, z=20)
    else:
        for t in times(s, "bigger", a, b):
            bb = [x for x in times(s, "better") if t < x < t + 3][:1]
            ss = [x for x in times(s, "strong") if t < x < t + 4][:1]
            steps = [t] + bb + ss
            for j, t0 in enumerate(steps):
                t1 = steps[j + 1] if j + 1 < len(steps) else t0 + 1.4
                lv = [min(1.0, (0.3 + 0.3 * j) * (0.7 + 0.3 * ((i * 3) % 4) / 3)) for i in range(10)]
                s.pic(eq_bars(s, W, round(H * 0.8), lv, (CYAN, PINK, WHITE), key="gheq"), t0, t1, X,
                      H - round(H * 0.8) / 2, z=10)
            if ss:
                s.show(art(s, "star", SC + 1), ss[0], ss[0] + 1.4, X, H * 0.3, enter="pop", exit="fade", z=20)
                s.ring(ss[0], X, H * 0.3, YELLOW, r=W * 0.6, width=SC, dur=0.7, z=21)
    al = times(s, "alive", a, b)
    for t in [x for j, x in enumerate(al) if j == 0 or x - al[j - 1] > 4]:
        cross(spr("wingheart"), t - 0.2, t + 3.4, H * 0.35, z=22)

    # ---------------- stl
    a, b = P["ch5"][0], end
    bg("gstl", a, b, (70, 0, 40), (20, 0, 20))
    hs = spr("heart", recolor={"P": "PR"[0 if L else 1]})
    for j, t in enumerate(c.beats_in(a + 0.3, a + 6.0)):
        x = (5 + (j * 9) % 38) * SC
        if x < W:
            s.glide(hs, [(t, x, -6 * SC), (t + 1.8, x + 2, H + 6 * SC)], z=12)
    if L:
        for t in times(s, "need", a, b)[:1]:
            s.show(spr("letter"), t - 0.1, t + 2.0, X, H / 2, enter="bottom", exit="fade", z=20)
    lv = times(s, "love", a, b)
    if lv:
        t = lv[0]
        ar = spr("arrow")
        aw, ah = s.size(ar)
        if L:
            s.pic(ar, t - 0.4, t + 0.3, -aw / 2, H / 2, to=(W + aw / 2, H / 2), z=22)
        else:
            s.pic(ar, t + 0.35, t + 0.8, -aw / 2, H / 2, to=(X - 6 * SC, H / 2), z=22)
            s.show(spr("heart", recolor={"P": "R"}), t - 0.1, t + 3.0, X + 4 * SC, H / 2, enter="pop", exit="fade",
                   hits=c.beats_in(t + 0.9, t + 2.8), amp=SC, z=20)
            s.ring(t + 0.8, X, H / 2, PINK, r=W * 0.6, width=SC, dur=0.7, z=21)
    for t in times(s, "somebody", a, b):
        s.show(art(s, "heart", SC + 1, recolor={"P": "P" if L else "R"}), t - 0.05, end, X, H / 2, enter="pop",
               exit="fade", exit_s=1.0, hits=c.beats_in(t + 0.4, end - 1.0), amp=SC, z=24)
    s.windows = [(0.0, c.duration)]
    _ = (BLOND, hourglass)
