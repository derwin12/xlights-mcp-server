"""Pentatonix 'Meet Me Next Christmas' - short lyric moments on the mega trees (--overlay, over the native layers
from replace_shaders.py; every scene 2-5 s so no picture stays up long). Words are vertical two-tone letter stacks,
objects at most ~half the tree wide (360 tree: the street sees ~16 of 32 strings).

    python matrix_scenes.py stories/scenes/mmnc_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/mmnc_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  title     M-E-E-T stacked, white over red
  wish      a shooting star falls across the tree
  checklist the list on the tree, the green tick lands on 'tick'
  snow      a red car climbs out of the snow, a plane crosses the top on 'flight'
  hand      two mittens slide in and meet, a heart pops between them
  title     a gold star tops the tree on 'christmas'
  mistletoe hangs from the top, a heart drops under it on 'kiss'
  radio     the radio pops up and is crossed out; jingle bells swing; snowflakes on 'snow'
  falsetto  music notes climb to the very top
  holiday   the calendar's 25th
  reprise   the yellow cab (the video's) in the snow, the plane the other way; hearts join on 'hand'
  tag       N-E-X-T stacked, gold over red; the final star bursts at the top
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import COAT, GOLDB, PINEG, ROSE, SPOT, WHITE, art, first, fit, snowfield, times, title_lines, DROP  # noqa: E402

PREFIX = "mmnc_tree"


def vword(s, text, t0, t1, ytop, face, shade, z=30, stagger=0.08):
    """Letters stacked top-down, each popping in a little after the one above."""
    font = 6 if s.H >= 60 else 5
    keys = [s.word(ch, face, font=font, shade=shade, off=(1, 0)) for ch in text]
    y = ytop
    for k, key in enumerate(keys):
        w, h = s.size(key)
        s.show(key, t0 + k * stagger, t1, s.W / 2, y + h / 2, enter="pop", exit="fade", enter_s=0.25, exit_s=0.3,
               z=z)
        y += h + 1
    return y


def xmas_tree(s, w, h, phase):
    """A decorated Christmas tree picture w x h: five zig-zag tiers (lit side / shaded side), snow on each hem, a
    gold garland swooping across each tier, ornament lights on every tier (two phases that swap on the beat), a
    trunk and two wrapped gifts."""
    import random
    rnd = random.Random(7)
    lights = [(226, 20, 30), (54, 206, 236), (255, 196, 60), (195, 84, 152), (255, 255, 255)]
    G1, G2, G3 = (40, 170, 50), (24, 120, 36), (14, 84, 26)

    def draw(d, im):
        gift_h = max(4, h // 9)
        trunk_h = max(2, h // 18)
        body = h - gift_h - trunk_h
        tiers = 5
        th = body / (tiers - 0.8)
        for k in range(tiers):
            top = round(k * th * 0.8)
            bot = min(body, round(top + th))
            wmax = (w / 2) * (0.35 + 0.65 * (k + 1) / tiers)
            for y in range(top, bot):
                u = (y - top) / max(1, bot - top - 1)
                hw = max(0.6, wmax * (0.25 + 0.75 * u) if k else wmax * u)
                for x in range(round(w / 2 - hw), round(w / 2 + hw)):
                    side = (x - w / 2) / max(1, hw)
                    col = G1 if side < 0.25 else G2
                    if rnd.random() < 0.12:
                        col = G3
                    d.point((x, y), fill=col + (255,))
            hw = wmax
            for x in range(round(w / 2 - hw), round(w / 2 + hw)):          # snow along the hem
                if (x + k) % 2 == 0:
                    d.point((x, bot - 1), fill=(240, 246, 255, 255))
            for x in range(round(w / 2 - hw * 0.8), round(w / 2 + hw * 0.8)):  # garland, high left -> low right
                v = (x - (w / 2 - hw * 0.8)) / max(1, 1.6 * hw)
                y = round(top + (bot - top) * (0.3 + 0.45 * v))
                d.point((x, y), fill=(255, 196, 60, 255))
            n = 1 + k
            for j in range(n):                                            # ornaments on every tier
                v = (j + 0.5) / n
                y = round(top + (bot - top) * (0.55 + 0.3 * ((j + k) % 2) * 0.5))
                hwy = wmax * (0.25 + 0.75 * (y - top) / max(1, bot - top - 1)) if k else wmax * 0.6
                x = round(w / 2 - hwy * 0.8 + 1.6 * hwy * v)
                col = lights[(j * 2 + k + phase) % len(lights)]
                d.point((x, y), fill=col + (255,))
                if w >= 20:
                    d.point((x, y + 1), fill=col + (255,))
        tw = max(2, w // 7)
        d.rectangle([round(w / 2 - tw / 2), body, round(w / 2 + tw / 2) - 1, body + trunk_h - 1],
                    fill=(130, 76, 34, 255))
        gy = body + trunk_h
        gw = w // 2 - 1
        d.rectangle([0, gy, gw - 1, h - 1], fill=(226, 20, 30, 255))                 # red gift, gold ribbon
        d.line([(gw // 2, gy), (gw // 2, h - 1)], fill=(255, 196, 60, 255))
        d.line([(0, gy + gift_h // 2), (gw - 1, gy + gift_h // 2)], fill=(255, 196, 60, 255))
        d.rectangle([w - gw, gy + 1, w - 1, h - 1], fill=(54, 206, 236, 255))         # blue gift, white ribbon
        d.line([(w - gw // 2 - 1, gy + 1), (w - gw // 2 - 1, h - 1)], fill=(255, 255, 255, 255))
        d.line([(w - gw, gy + 1 + gift_h // 2), (w - 1, gy + 1 + gift_h // 2)], fill=(255, 255, 255, 255))
    return s.drawn(f"mmnc_xtree{w}x{h}p{phase}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731  rows scale with the tree height
    wins = []
    FW = 16 if W >= 30 else 14                            # the tree's street-facing width
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fy=1.4, **kw)   # noqa: E731

    def win(a, b):
        wins.append((a, b))

    # every 'meet me next christmas' line: a decorated Christmas tree rises on 'meet', its lights swap on the
    # beats, the star lands on 'christmas' (user 2026-12-08)
    tw_ = FW if FW % 2 == 0 else FW - 1
    if W < 30:
        tw_ = 16                                          # user 2026-12-08: a little wider on the small tree (was 14)
    th_ = int(H * 0.72)
    frames = [xmas_tree(s, tw_, th_, p) for p in range(2)]
    topstar = fit(s, "star", tw_ * 0.75, fy=1.3)
    titles = []
    for a, t, b in title_lines(s):
        titles.append((a, b))
        ty = H - th_ / 2
        s.glide(frames[0], [(a, X, H + th_ / 2), (a + 0.5, X, ty)], z=15)
        beats = [a + 0.5] + c.beats_in(a + 0.6, b - 0.3) + [b]
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(frames[k % 2], p, q, X, ty, fade_out=0.35 if q == b else 0, z=15)
        # the Mega Star above the tree goes dark at t - DROP (mmnc_star_drop) and its star falls down the tree
        # onto the tip of the picture, landing on 'christmas'
        sh = s.size(topstar)[1]
        tip = H - th_ - sh / 2 + 3
        s.glide(topstar, [(t - DROP, X, -sh / 2 + 1), (t, X, tip)], z=17)
        s.pic(topstar, t, t + 0.12, X, tip, to=(X, tip - 2), z=17)
        s.pic(topstar, t + 0.12, t + 0.3, X, tip - 2, to=(X, tip), z=17)
        s.pic(topstar, t + 0.3, b, X, tip, fade_out=0.35, z=17)
        s.ring(t + 0.05, X, tip, GOLDB, r=W * 0.7, width=2, dur=0.6)
        s.ring(t + 0.25, X, tip, WHITE, r=W * 0.5, width=1, dur=0.5)
        win(a, b)

    def clash(a, b):
        return any(a < y and b > x for x, y in titles)

    # 'wish': a shooting star falls across the tree
    t = first(s, "wish", 10, 13, 11.0)
    star = big("star")
    sw, sh = s.size(star)
    s.glide(star, [(t - 0.3, X + 8, -sh), (t + 1.2, X - 2, Y(0.45)), (t + 2.2, X - 6, Y(0.6))], z=20)
    spark = s.drawn("mmnc_tspark", 1, 1, lambda d, im: d.point((0, 0), fill=GOLDB + (255,)))
    for k in range(6):
        t0 = t - 0.2 + k * 0.2
        s.glide(spark, [(t0, X + 6 - k, Y(0.05 + k * 0.06)), (t0 + 1.0, X + 4 - k, Y(0.5 + k * 0.03))], z=19)
    win(t - 0.3, t + 2.4)

    # checklist + the tick
    a = first(s, "checklist", 23, 26, 24.2) - 0.3
    tick = first(s, "tick", 27, 30, 28.4)
    lst = big("checklist")
    lw, lh = s.size(lst)
    s.show(lst, a, tick + 1.4, X, Y(0.5), enter="top", exit="fade", hits=c.beats_in(a + 0.6, tick - 0.3), amp=1)
    tk = big("tick", 0.6)
    s.show(tk, tick, tick + 1.4, X - 2, Y(0.5) + lh / 2 - 3, enter="pop", exit="fade", z=24)
    win(a, tick + 1.4)

    # snow: the car climbs out of the snow, the plane crosses the top on 'flight'
    def shop(w, h, phase):
        """A two-storey snowy shop front: snow on the roof, a sign bar whose bulbs swap on the beat, upstairs
        windows with a wreath between them, a striped awning, lit shop windows (a little tree in one), a door."""
        def draw(d, im):
            d.rectangle([0, 3, w - 1, h - 1], fill=(120, 60, 40, 255))                   # brick front
            for y in range(6, h, 3):                                                     # mortar lines
                d.line([(0, y), (w - 1, y)], fill=(100, 48, 32, 255))
            d.rectangle([0, 0, w - 1, 2], fill=(240, 246, 255, 255))                     # snow on the roof
            d.rectangle([1, 3, w - 2, 5], fill=(40, 30, 20, 255))                        # sign bar
            for x in range(2, w - 2, 2):
                d.point((x, 4), fill=((220, 175, 15) if (x // 2 + phase) % 2 else (255, 255, 255)) + (255,))
            up0, up1 = 8, round(h * 0.42)                                                # upstairs windows
            uw = (w - 8) // 2
            for x0 in (2, w - 2 - uw):
                d.rectangle([x0, up0, x0 + uw - 1, up1], fill=(255, 210, 120, 255))
                d.line([(x0 + uw // 2, up0), (x0 + uw // 2, up1)], fill=(90, 50, 30, 255))
                d.line([(x0, (up0 + up1) // 2), (x0 + uw - 1, (up0 + up1) // 2)], fill=(90, 50, 30, 255))
            cx, cy = w // 2, (up0 + up1) // 2                                            # wreath
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], outline=(32, 168, 24, 255))
            d.point((cx, cy + 2), fill=(224, 36, 12, 255))
            aw = up1 + 3
            for x in range(0, w):                                                        # striped awning
                col = (224, 36, 12) if (x // 2) % 2 == 0 else (255, 255, 255)
                d.line([(x, aw), (x, aw + 2)], fill=col + (255,))
            ww = (w - 7) // 2
            wy0, wy1 = aw + 4, h - 2
            for x0 in (1, w - 1 - ww):
                d.rectangle([x0, wy0, x0 + ww - 1, wy1], fill=(255, 226, 140, 255))      # shop windows
            tx = 1 + ww // 2                                                              # a tree in the left one
            for k in range(min(wy1 - wy0 - 1, ww)):
                d.line([(tx - k // 2, wy0 + 1 + k), (tx + k // 2, wy0 + 1 + k)], fill=(32, 168, 24, 255))
            d.point((tx, wy0), fill=(220, 175, 15, 255))
            dx = w // 2
            d.rectangle([dx - 2, wy0 + 1, dx + 1, h - 1], fill=(30, 70, 40, 255))        # door
        return s.drawn(f"mmnc_shop{w}x{h}p{phase}", w, h, draw)

    def snow_drive(t_drive, t_snow, t_flight, car_name, flip):
        # user 2026-12-08: the car was too short on the big tree - a taller car on the snowy road at the bottom,
        # driving in on 'driving' to a lit shop front that fills the middle of the tree; the plane on 'flight'
        a, b = t_drive - 0.2, t_flight + 2.0
        g = snowfield(s, "mmnc_tsnow", rows=4)
        s.pic(g, a, b, X, H - 2, fade_in=0.4, fade_out=0.4, z=14)
        sw_, sh_ = FW, int(H * 0.6)
        fronts = [shop(sw_, sh_, p) for p in range(2)]
        sy = H - 4 - sh_ / 2
        s.glide(fronts[0], [(a, X, H + sh_ / 2), (a + 0.8, X, sy)], z=15)
        s.flash(fronts, [a + 0.8] + c.beats_in(a + 1.0, b - 0.3), X, sy, z=15, end=b)
        car = fit(s, car_name, FW, fy=2.0, flip=flip)
        cw, ch = s.size(car)
        cy = H - 3 - ch / 2
        x0, xe = (-cw, X) if not flip else (W + cw, X)
        s.glide(car, [(a + 0.4, x0, cy), (t_snow, xe, cy), (b - 0.6, xe, cy)], z=17)
        s.pic(car, b - 0.6, b, xe, cy, fade_out=0.4, z=17)
        s.snow(a, b, count=8, speed=8, z=13)
        pl = big("plane", 0.8, flip=not flip)
        pw, ph = s.size(pl)
        x0, x1 = (W + pw, -pw) if not flip else (-pw, W + pw)
        s.glide(pl, [(t_flight - 0.2, x0, Y(0.2)), (t_flight + 1.8, x1, Y(0.15))], z=18)
        win(a, b)
    snow_drive(first(s, "driving", 37, 40, 37.95), first(s, "snow", 38, 42, 40.05), first(s, "flight", 40, 43, 40.7), "car", False)

    # hand: the mittens meet, a heart pops between them
    def mittens(t, heart):
        a, b = t - 0.6, t + 2.2
        m = big("mitten", 0.5)
        mf = big("mitten", 0.5, flip=True)
        mw, mh = s.size(m)
        y = Y(0.55)
        s.glide(m, [(a, -mw, y), (t, X - mw / 2 - 1, y), (b - 0.3, X - mw / 2 - 1, y)], z=20)
        s.glide(mf, [(a, W + mw, y), (t, X + mw / 2 + 1, y), (b - 0.3, X + mw / 2 + 1, y)], z=20)
        hk = big(heart, 0.7)
        s.show(hk, t + 0.1, b, X, y - mh / 2 - 5, enter="pop", exit="fade", hits=c.beats_in(t + 0.4, b - 0.4), z=22)
        win(a, b)
    mittens(first(s, "hand", 47, 50, 48.25), "heart")

    # title: a gold star tops the tree on 'christmas'
    def topper(t, b):
        st = big("star")
        s.show(st, t - 0.1, b, X, Y(0.08), enter="pop", exit="fade", hits=c.beats_in(t + 0.3, b - 0.3), z=26)
        win(t - 0.1, b)

    # mistletoe hangs from the top; a heart drops under it on 'kiss'
    a = first(s, "mistletoe", 57, 60, 58.55) - 0.2
    kiss = first(s, "kiss", 62, 65, 63.9)
    ms = big("mistletoe")
    mw, mh = s.size(ms)
    s.glide(ms, [(a, X, -mh), (a + 0.8, X, Y(0.18)), (kiss + 1.6, X, Y(0.18))], z=20)
    s.pic(ms, kiss + 1.6, kiss + 2.0, X, Y(0.18), fade_out=0.4, z=20)
    line = s.drawn(f"mmnc_tline{int(Y(0.18))}", 1, max(1, int(Y(0.18) - mh / 2)),
                   lambda d, im: d.line([(0, 0), (0, im.height - 1)], fill=(40, 176, 40, 255)))
    s.pic(line, a + 0.8, kiss + 2.0, X, (Y(0.18) - mh / 2) / 2, fade_out=0.4, z=19)
    hk = big("heart", 0.7)
    s.glide(hk, [(kiss - 0.2, X, Y(0.18) + mh), (kiss + 0.4, X, Y(0.42)), (kiss + 1.6, X, Y(0.42))], z=21)
    s.pic(hk, kiss + 1.6, kiss + 2.0, X, Y(0.42), fade_out=0.4, z=21)
    win(a, kiss + 2.0)

    # the radio, crossed out; jingle bells swing; flakes on 'snow'
    t = first(s, "radio", 85, 88, 86.8)
    rd = big("radio")
    s.show(rd, t - 0.3, t + 1.8, X, Y(0.45), enter="pop", exit="fade", z=20)
    s.show(big("nogo", 0.9), t + 0.6, t + 1.8, X, Y(0.45) + 1, enter="pop", exit="fade", z=22)
    jb = first(s, "jingle", 88, 90, 88.75)
    bl = big("bells")
    bw, bh = s.size(bl)
    for k, bt in enumerate([jb] + c.beats_in(jb + 0.3, jb + 2.0)):
        dx = (-1, 1)[k % 2]
        s.pic(bl, bt, bt + 0.32, X + dx, Y(0.3), to=(X - dx, Y(0.3)), z=20)
    sn = first(s, "snow", 90, 92, 91.05)
    fl = big("flake", 0.5)
    for k, dx in enumerate((-6, 0, 6)):
        s.glide(fl, [(sn + k * 0.15, X + dx, -4), (sn + 1.8 + k * 0.15, X + dx + 1, Y(0.6))], z=20)
    win(t - 0.3, sn + 2.1)

    # falsetto: notes climb to the very top
    t = first(s, "falsetto", 96, 98.5, 97.35)
    for k, nm in enumerate(("note", "note2", "note", "note2")):
        key = big(nm, 0.45)
        x = X + (-5, 4, -3, 5)[k]
        s.glide(key, [(t - 0.6 + k * 0.3, x, H + 4), (t + 1.4 + k * 0.3, x + (1, -1)[k % 2], Y(0.06))], z=20)
    win(t - 0.6, t + 2.4)

    # holiday: the calendar's 25th
    for t in [first(s, "holiday", 110, 113, 111.05), first(s, "holiday", 123, 127, 125.05)]:
        cal = big("calendar")
        s.show(cal, t - 0.2, t + 2.0, X, Y(0.42), enter="top", exit="fade",
               hits=c.beats_in(t + 0.3, t + 1.6), amp=1, z=20)
        win(t - 0.2, t + 2.0)

    # the reprise: the yellow cab in the snow, the plane the other way; hearts join on 'hand'
    snow_drive(first(s, "driving", 130, 132, 130.55), first(s, "snow", 131, 134, 132.2), first(s, "flight", 132, 135, 133.35), "taxi", True)
    mittens(first(s, "hand", 139, 142, 140.85), "heartP")

    # tag: N-E-X-T, gold over red; the last star bursts at the top
    t = first(s, "christmas", 159, 161, 159.8)
    for k in range(3):
        s.ring(t + 0.2 + k * 0.5, X, Y(0.08), (GOLDB, WHITE, COAT)[k], r=W * 0.9, width=2, dur=0.8)
    _ = (PINEG, ROSE, SPOT)
    s.windows = wins
