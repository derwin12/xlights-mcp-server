"""U2 'New Year's Day' - Matrix Garage Right (66x44): THE COMPLETE STORY (the official video is on Garage Left).

1983: a rider with a white flag gallops through the snow under the northern lights; the Earth turns with midnight on it.
Verse 1: a sleeping village, the world under snow, night and day, the year counter. Chorus 1: two friends write a heart with
sparklers. Verse 2: the red sky, the crowd in black and white, arms linked. Verse 3: the newspaper, the wall of ice breaks,
two halves of the world become one. Chorus 2: the counter stands at 2026 and the last wheel strains. Instrumental: 2027!
Midnight then goes round the world - Sydney, Tokyo, Cairo, Paris, London, New York - every city waits in the dark and then lights up.
Final: 2027 and the party. Dawn: the first sunrise of 2027, the rider goes home.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
from nyd_common import (CORAL, CRIM, END, FADE, FLIP, FROST, GOLD, SNOW, STEEL, TEAL, VIOLET, WHITE, backdrop, beat, every,  # noqa: E402
                        paste, rgba, said, show_fireworks, snowfall, steps, title)

PREFIX = "nyd_garage"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    b_ = lambda t: beat(c, t) if 1 < t < END - 1 else t  # noqa: E731

    def say(text, t0, t1, y, col=WHITE, shade=GOLD, scale=1, x=X, z=40, **kw):
        text = text.replace("0", "O") if text.isdigit() else text       # the font's zero has a slash
        key = title(s, text, col, shade, scale)
        if s.size(key)[0] > W:
            key = title(s, text, col, shade, 1)
        s.show(key, t0, t1, x, y, enter="pop", enter_s=.15, exit="fade", exit_s=.25, z=z, **kw)

    def new_year(t0, t1, y=9, shade=GOLD):
        """The title, one word at a time as it is sung, then all of it stays."""
        ts = {w: said(c, w, t0 - .1, t1) for w in ("new", "years", "day")}
        a = ts["new"][0] if ts["new"] else t0
        d = ts["day"][0] if ts["day"] else a + .8
        say("NEW YEAR'S", a, t1, y, WHITE, shade)
        say("DAY", d, t1, y + 13, WHITE, shade, 2)

    def aurora(a, b, slow=2, **kw):
        for k, (p, q) in enumerate(every(c, a, b, slow)):
            paste(s, f"au{k % 12}", C.aurora_im(W, H, k % 12), p, q, z=1, fade_in=kw.get("fade_in", 0) if k == 0 else 0)

    def hills(a, b, h=14, z=4, seed=0):
        paste(s, f"hl{h}{seed}", C.hills_im(W, h, seed=seed), a, b, at=(0, H - h), z=z)

    def ride(a, b, h=27, secs=3.4, x=None, way=1, year=None, z=14, fir=True):
        """The rider holds the middle of the picture, the forest runs past."""
        w = C.horse_im(h, 0).width
        x = (W - w) // 2 if x is None else x
        gap, i, t = secs / 3, 0, a - secs
        while fir and t < b:
            fh = (20, 28, 16, 24)[i % 4]
            im = C.fir_im(fh)
            xa, xb = W + 1, -im.width - 1
            u0, u1 = max(0, (a - t) / secs), min(1, (b - t) / secs)
            if u1 > u0:
                paste(s, f"fir{fh}", im, max(a, t), min(b, t + secs), at=(xa + (xb - xa) * u0, H - 6 - im.height), to=(xa + (xb - xa) * u1, H - 6 - im.height), z=5)
            t += gap
            i += 1
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            paste(s, f"hs{h}_{k % 4}", C.horse_im(h, k), p, q, at=(x, H - h - 1), z=z)
            if k % 2 == 0 and q + .5 < b:                              # snow thrown up behind the hooves
                pf = s.drawn("puff", 4, 3, lambda d, im: d.ellipse([0, 0, 3, 2], fill=rgba(SNOW)))
                s.pic(pf, p, p + .5, x + 6, H - 3, to=(x - 8, H - 7), z=z - 1, fade_out=.2)

    def counter(a, b, y=11, h=24, col=TEAL):
        for t0, t1, yr in C.year_spans(c, a, b):
            m = min(t1, t0 + .12)
            if yr > 1983 and t0 > a + .05:
                paste(s, f"ct{h}{yr - 1}r", C.counter_im(yr - 1, 61, h, col, .55), t0, m, at=(3, y), z=20)
            else:
                m = t0
            paste(s, f"ct{h}{yr}", C.counter_im(yr, 61, h, col), m, t1, at=(3, y), z=20)

    # ------------------------------------------------------------ 1983: the rider under the northern lights
    t1, t2 = b_(23.06), C.P["riff"][1]
    aurora(.3, t1, 2, fade_in=1.2)
    hills(.3, t1)
    a0 = c.beats[0]
    hw = C.horse_im(27, 0).width
    st = steps(c, a0, b_(8.64), 2)                                     # he rides in from the left on the bass line
    for k, (p, q) in enumerate(st):
        u0, u1 = k / len(st), (k + 1) / len(st)
        xa, xb = -hw, (W - hw) // 2
        paste(s, f"hs27_{k % 4}", C.horse_im(27, k), p, q, at=(xa + (xb - xa) * u0, H - 28), to=(xa + (xb - xa) * u1, H - 28), z=14)
    ride(b_(8.64), t1)
    snowfall(s, 1, t1, 26, z=24)
    # the Earth, midnight walking across it
    backdrop(s, "riff", t1, t2, .5)
    s.twinkle(t1, t2, (WHITE, FROST), count=6, z=2)
    st = every(c, t1, t2, 1)
    for k, (p, q) in enumerate(st):
        lon = round(150 - 300 * k / len(st))
        paste(s, f"gl{k}", C.globe_im(38, lon, False, round(-.55 + 1.1 * k / len(st), 2)), p, q, at=(14, 3), z=8)
    say("1983", b_(30.26), t2, 37, WHITE, TEAL, 1)

    # ------------------------------------------------------------ verse 1
    a, b = C.P["v1"][0], b_(44.65)
    backdrop(s, "v1", a, b, .55)
    for k, (p, q) in enumerate(every(c, a, b, 2)):
        paste(s, f"vil{k % 3}", C.village_im(W, 24, k % 3), p, q, at=(0, H - 24), z=5)
    snowfall(s, a, b, 14, z=24, seed=1)
    q0 = said(c, "quiet", a, b)
    if q0:
        say("QUIET", q0[0], q0[0] + 1.5, 9, SNOW, FROST, 2)
    new_year(q0[0] + 1.55 if q0 else a, b, 5, TEAL)

    a, b = b, b_(51.87)                                                # the world turns white
    backdrop(s, "v1", a, b, .7)
    w0 = (said(c, "white", a, b) or [46.3])[0]
    for k, (p, q) in enumerate(every(c, a, b, 1)):
        paste(s, f"gw{int(p >= w0 - .1)}{k}", C.globe_im(34, 20 - k * 9, p >= w0 - .1), p, q, at=(2, 6), z=8)
    say("WORLD", (said(c, "world", a, b) or [45.5])[0], b, 14, WHITE, FROST, 1, x=51)
    say("WHITE", w0, b, 26, WHITE, SNOW, 1, x=51)
    snowfall(s, w0, b, 26, z=24, seed=3)

    a, b = b, b_(59.09)                                                # night and day
    n0, d0 = (said(c, "night", a, b) or [55.3])[0], (said(c, "day", a, b) or [56.3])[0]
    s.pic(C.sky(s, (8, 12, 70), (40, 50, 140), 1), a, d0, X, H / 2, z=1)
    s.twinkle(a, d0, (WHITE,), count=6, z=2)
    s.pic(C.sky(s, (60, 150, 240), (170, 215, 255), .85), d0, b, X, H / 2, z=1)
    moon = s.drawn("moon", 13, 13, lambda d, im: (d.ellipse([0, 0, 12, 12], fill=rgba((255, 240, 190))), d.ellipse([5, -2, 16, 9], fill=(0, 0, 0, 0))))
    s.pic(moon, a, d0 - .3, 52, 11, z=6)
    s.pic(moon, d0 - .3, d0, 52, 11, to=(75, 20), z=6)
    s.show(s.drawn("sunny", 15, 15, lambda d, im: (d.ellipse([0, 0, 14, 14], fill=rgba(GOLD)), d.ellipse([3, 3, 11, 11], fill=rgba((255, 236, 150))))), d0, b, 13, 10, enter="left", enter_s=.3, z=6)
    hills(a, b, 12)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        for j, (x, coat, hat) in enumerate(((17, CRIM, TEAL), (31, VIOLET, GOLD))):
            pose = "link" if p < n0 else "wave"
            paste(s, f"pp{j}{pose}{k % 2}", C.pal_im(28, pose, coat, hat, k), p, q, at=(x, H - 32), z=10 + j)
    say("NIGHT", n0, d0, 8, WHITE, FROST, 1, x=22)
    say("DAY", d0, b, 8, WHITE, CORAL, 1, x=46)

    a, b = b, C.P["ch1"][0]                                            # nothing changes - but the years run
    aurora(a, b, 2)
    hills(a, b, 9)
    counter(a, b, 13, 24)
    snowfall(s, a, b, 16, z=30, seed=5)
    ts = said(c, "new", a, b)
    for i, t in enumerate(ts):
        e = min(b, t + 3.0)
        say("NEW YEAR'S DAY", t, e, 6, WHITE, GOLD, 1)

    # ------------------------------------------------------------ chorus 1: a heart written with sparklers
    a, b = C.P["ch1"][0], b_(87.93)
    backdrop(s, "ch1", a, b, .6)
    s.twinkle(a, b, (WHITE, GOLD), count=4, z=2)
    hills(a, b, 9)
    st = steps(c, a, b, 1)
    half = beat(c, 80.65)
    for k, (p, q) in enumerate(st):
        x0, x1 = (a, half) if p < half - .05 else (half, b)
        part = min(1, ((q - x0) / (x1 - x0)) * 1.5)
        n = round(part * 12)
        col = GOLD if x0 == a else TEAL
        paste(s, f"ht{n}{int(x0 == a)}", C.heart_line_im(W, H, 17, n / 12, col), p, q, at=(0, -3), z=12)
        for j, (x, coat, hat) in enumerate(((0, CRIM, TEAL), (W - 17, TEAL, CRIM))):
            im = C.pal_im(24, "spark", coat, hat, k)
            if j:
                im = im.transpose(0)
            paste(s, f"sp{j}{k % 2}", im, p, q, at=(x, H - 26 - k % 2), z=14)
        pts = C.heart_pts(80, W / 2, H / 2 - 1, 17)
        i = min(39, round(40 * n / 12))
        if part < 1:
            for px, py in (pts[i], pts[-1 - i]):
                paste(s, f"sk{k % 2}", C.spark_im(9, k % 2), p, q, at=(px - 4, py - 7), z=16)
    for t in said(c, "again", a, b):
        say("AGAIN", t, min(b, t + 2.4), 17, WHITE, GOLD, 1)
        s.ring(t, X, 17, GOLD, r=34, width=3, dur=.8, z=5)

    a, b = b, C.P["v2"][0]                                             # the riff: three riders, the counter small above them
    aurora(a, b, 1)
    hills(a, b, 10)
    for j, (x, h) in enumerate(((26, 24), (-2, 20))):
        ride(a, b, h, 2.6, x, fir=j == 0, z=14 - j)
    for t0, t1_, yr in C.year_spans(c, a, b):
        paste(s, f"cs{yr}", C.counter_im(yr, 41, 13, TEAL), t0, t1_, at=(12, 1), z=20)

    # ------------------------------------------------------------ verse 2: the red sky, the crowd, arms linked
    a, b = b, b_(102.33)
    backdrop(s, "v2", a, b, 1)
    paste(s, "rsun", s.images[s.drawn("rs", 30, 30, lambda d, im: d.ellipse([0, 0, 29, 29], fill=rgba((255, 150, 60))))], a, b, at=(18, 12), z=2)
    r0 = (said(c, "red", a, b) or [97.1])[0]
    for i, x in enumerate((-3, 8, 47, 56)):
        h = (30, 22, 24, 32)[i]
        paste(s, f"rf{h}", C.fir_im(h, (90, 20, 90), False), a, b, at=(x, H - h - 3), z=5)
    paste(s, "rh", C.hills_im(W, 9, (255, 170, 160)), a, b, at=(0, H - 9), z=6)
    say("RED", r0, b, 12, WHITE, (255, 214, 90), 2)
    s.ring(r0, X, 26, GOLD, r=36, width=3, dur=.9, z=4)

    a, b = b, b_(109.55)
    bw = (said(c, "black", a, b) or [105.9])[0]
    backdrop(s, "v2", a, bw, .8)
    s.pic(C.sky(s, (90, 96, 120), (30, 32, 50), 1), bw, b, X, H / 2, z=1)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        gray = p >= bw - .1
        paste(s, f"cr{k % 2}{int(gray)}", C.crowd_im(W, 28, k % 2, (WHITE, STEEL) if gray else (CRIM, VIOLET, TEAL, GOLD), True), p, q, at=(0, H - 28), z=8)
    say("CROWD", (said(c, "crowd", a, b) or [103.1])[0], bw, 8, WHITE, GOLD, 1)
    say("BLACK", bw, bw + .55, 8, (190, 200, 230), STEEL, 1)
    say("WHITE", (said(c, "white", bw, b) or [106.6])[0], b, 8, WHITE, WHITE, 2)

    a, b = b, C.P["v3"][0]
    backdrop(s, "v2", a, b, .75)
    hills(a, b, 10)
    looks = ((TEAL, CRIM), (GOLD, VIOLET), (WHITE, CRIM), (VIOLET, GOLD), (CORAL, TEAL))
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        sway = (0, 1, 0, -1)[k % 4]
        for j, (coat, hat) in enumerate(looks):
            paste(s, f"lk{j}", C.pal_im(27, "link", coat, hat, 0), p, q, at=(-2 + j * 13 + sway, H - 32 - (abs(sway) if j % 2 else 0)), z=10 + j)
    say("TOGETHER", (said(c, "arms", a, b) or [110.4])[0], b, 6, WHITE, GOLD, 1)

    # ------------------------------------------------------------ verse 3: the news, the wall, one world
    a, b = b, b_(126.3)
    backdrop(s, "v3", a, b, .5)
    s.twinkle(a, b, (GOLD, CORAL), count=5, z=2)
    pap = "paper"
    paste(s, pap, C.paper_im(48, 40), a + .5, b, at=(9, 2), z=8)
    s.pic(s.image("paper2", C.paper_im(48, 40)), a, a + .5, X, H / 2, scale=(10, 100), z=8)
    trues = said(c, "true", a, b)
    say("NEW YEAR", a + .6, trues[0] if trues else b, 15, CRIM, VIOLET, 1)
    for i, t in enumerate(trues):
        say("TRUE!", t, trues[i + 1] if i + 1 < len(trues) else b, 15, CRIM, VIOLET, 1 if i == 0 else 2)
        s.ring(t, X, 15, GOLD, r=40, width=3, dur=.7, z=5)

    a, b = b, b_(131.22)
    br = (said(c, "break", a, b) or [128.1])[0]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        n = 0 if q <= br + .05 else min(4, 1 + int((p - br) / .44 + .3))
        paste(s, f"wl{n}", C.wall_im(W, H, (0, .35, .6, .85, 1.15)[n]), p, q, z=6)
    say("BREAK", br, (said(c, "through", br, b) or [128.7])[0], 22, CRIM, VIOLET, 2)
    say("THROUGH", (said(c, "through", br, b) or [128.7])[0], b, 22, CRIM, VIOLET, 1)
    s.burst(br, br + .6, [WHITE, GOLD], n=10, z=20)

    a, b = b, C.P["v3"][1]                                             # torn in two, then one
    backdrop(s, "v3", a, b, .6)
    s.twinkle(a, b, (WHITE,), count=4, z=2)
    one = (said(c, "one", a, b) or [135.4])[0]
    gl = C.globe_im(34, 10)
    L, R = gl.copy(), gl.copy()
    L.paste((0, 0, 0, 0), (17, 0, 34, 34))
    R.paste((0, 0, 0, 0), (0, 0, 17, 34))
    for nm, im, sg in (("hL", L, -1), ("hR", R, 1)):
        paste(s, nm, im, a, one - .5, at=(16, 5), to=(16 + sg * 13, 5), z=8)
        paste(s, nm, im, one - .5, one, at=(16 + sg * 13, 5), to=(16, 5), z=8)
    for k, (p, q) in enumerate(steps(c, one, b, 1)):
        paste(s, f"g1{k}", C.globe_im(34, 10 - k * 12), p, q, at=(16, 5), z=8)
    say("TWO", (said(c, "two", a, b) or [132.1])[0], one - .5, 22, WHITE, CORAL, 1)
    say("ONE", one, b, 22, WHITE, GOLD, 2)
    s.ring(one, X, 22, WHITE, r=40, width=4, dur=.9, z=12)

    # ------------------------------------------------------------ chorus 2: 2026, and the last wheel strains
    a, b = C.P["ch2"]
    backdrop(s, "ch2", a, b, .6)
    s.twinkle(a, b, (GOLD, WHITE), count=6, z=2)
    st = steps(c, a, b, 1)
    for k, (p, q) in enumerate(st):
        left = len(st) - k
        roll = 0 if k % 2 == 0 else .12
        if left <= 8:
            roll = (.18, .3, .22, .4, .35, .55, .6, .75)[8 - left]
        paste(s, f"c6_{round(roll * 100)}", C.counter_im(2026, 61, 26, TEAL if left > 8 else GOLD, roll), p, q, at=(3, 14), z=20)
    for i, t in enumerate(c.bars_in(a - .1, b)):
        s.ring(t, X, 27, (TEAL, GOLD, VIOLET)[i % 3], r=38, width=3, dur=1.0, z=5)
    for t in said(c, "begin", a, b):
        say("BEGIN AGAIN", t, min(b, t + 2.9), 7, WHITE, GOLD, 1)

    # ------------------------------------------------------------ 2027!
    def big_year(a, b, y=22, cols=((WHITE, GOLD), (GOLD, WHITE)), every_n=2, z=30, w=13, h=26):
        for k, (p, q) in enumerate(every(c, a, b, every_n)):
            i = k % len(cols)
            im = C.word_im("2027", w, h, 3, *cols[i])
            key = f"yr{w}x{h}_{i}{cols[i][0][2]}{cols[i][1][0]}{cols[i][1][2]}"
            x = (W - im.width) // 2
            if k == 0:
                s.pic(s.image(key + "p", im), p, p + .18, X, y, scale=(10, 115), z=z)
                p += .18
            paste(s, key, im, p, q, at=(x, y - im.height // 2), z=z)

    a, b = C.P["midnight"]
    backdrop(s, "midnight", a, b, .7)
    big_year(a, b, every_n=1)
    show_fireworks(s, a, b + .3, every_n=1, sizes=(22, 28, 18), top=.1, low=.9, z=12, launch=False)
    for t in c.bars_in(a - .1, b):
        s.ring(t, X, 22, WHITE, r=44, width=5, dur=1.0, z=8)

    # ------------------------------------------------------------ midnight goes round the world
    for i, (nm, a, strike, b) in enumerate(C.strikes(c)):
        tag = "".join(nm.split())[:4]
        backdrop(s, "tour", a, strike, .8)
        s.pic(C.sky(s, *(((10, 16, 90), (120, 30, 110)), ((60, 10, 80), (200, 60, 60)), ((40, 14, 90), (190, 90, 30)))[i % 3], .75), strike, b, X, H / 2, z=1)
        s.twinkle(a, b, (WHITE, GOLD), count=5, z=2)
        for k, (p, q) in enumerate(every(c, a, b, 1)):
            im = C.city_im(nm, W, 30, k % 4)
            if q <= strike + .05:                                       # before midnight the city is only half lit
                im = im.copy()
                px = im.load()
                for yy in range(im.height):
                    for xx in range(im.width):
                        r, g, bl, al = px[xx, yy]
                        if al and max(r, g, bl) > 0:
                            px[xx, yy] = (int(r * .5), int(g * .5), int(min(255, bl * .6 + 24)), al)
                paste(s, f"{tag}d{k % 4}", im, p, q, at=(0, H - 30), z=9)
            else:
                paste(s, f"{tag}{k % 4}", im, p, q, at=(0, H - 30), z=9)
        say(nm, a + .1, strike, 7, WHITE, FROST, 1)
        s.sweep(max(a, strike - .9), strike + .1, [GOLD, WHITE, VIOLET], "right", z=14)       # the midnight line crosses
        for k, (p, q) in enumerate(every(c, strike, b, 2)):
            im = C.word_im("2027", 9, 11, 2, *((WHITE, GOLD), (GOLD, WHITE))[k % 2])
            paste(s, f"yc{k % 2}", im, p, q, at=((W - im.width) // 2, 1), z=30)
        s.ring(strike, X, 8, WHITE, r=44, width=4, dur=.9, z=8)
        if a >= C.P["solo"][0] - .1:                                        # the guitar solo: a small guitarist in front of every city
            pk = [t for t, _, _ in C.picks(a, b - .15, .15)]
            for k, t in enumerate([a] + pk):
                im = C.player_im(17, k % 2, CRIM, GOLD, C.TEAL)
                paste(s, f"gpl{k % 2}", im, t, pk[k] if k < len(pk) else b, at=((3, W - im.width - 2)[i % 2], H - im.height), z=26)
        show_fireworks(s, strike, b, every_n=2 if i < 2 else 1, sizes=(18, 22, 14), top=.12, low=.45, z=7, launch=False, seed=i * 2)

    # ------------------------------------------------------------ the party: four lines, four pictures
    q = [C.P["final"][0], b_(223.14), b_(230.34), b_(237.5), C.P["final"][1]]
    a, b = q[0], q[1]
    backdrop(s, "final", a, b, .6)
    big_year(a, b)
    show_fireworks(s, a, b, every_n=1, sizes=(24, 28, 18), top=.1, low=.9, z=12, launch=False, seed=1)

    a, b = q[1], q[2]
    backdrop(s, "final", a, b, .7)
    show_fireworks(s, a, b, every_n=1, sizes=(20, 24, 16), top=.1, low=.35, z=6, seed=3)
    for k, (p, e) in enumerate(steps(c, a, b, 1)):
        paste(s, f"pc{k % 2}", C.crowd_im(W, 27, k % 2, (CRIM, VIOLET, TEAL, GOLD, CORAL), True), p, e, at=(0, H - 27), z=10)
    for k, (p, e) in enumerate(every(c, a, b, 2)):
        say(("HAPPY", "NEW YEAR", "2027")[k % 3], p, e, 9, WHITE, (GOLD, TEAL, CORAL)[k % 3], 1 if k % 3 == 1 else 2)

    a, b = q[2], q[3]
    backdrop(s, "final", a, b, .5)
    show_fireworks(s, a, b, every_n=1, sizes=(16, 20, 14), top=.1, low=.9, z=6, launch=False, seed=2, xs=(6, W - 6, 10, W - 10))
    for k, (p, e) in enumerate(steps(c, a, b, 1)):
        paste(s, f"gf{k}", C.globe_im(36, 150 - k * 20), p, e, at=(15, 4), z=14)
    for i, t in enumerate(c.bars_in(a - .1, b)):
        s.ring(t, X, 22, (GOLD, TEAL, CORAL, WHITE)[i % 4], r=44, width=4, dur=1.2, z=10)
    for t in said(c, "again", a, b):
        say("AGAIN", t, min(b, t + 1.8), 22, WHITE, GOLD, 2)

    a, b = q[3], q[4]
    backdrop(s, "final", a, b, .6)
    big_year(a, b, 14, ((WHITE, GOLD), (GOLD, CORAL), (WHITE, TEAL), (GOLD, WHITE)), 1, w=13, h=20)
    hills(a, b, 9)
    looks = ((TEAL, CRIM), (GOLD, VIOLET), (CRIM, TEAL), (VIOLET, GOLD), (CORAL, TEAL))
    for k, (p, e) in enumerate(steps(c, a, b, 1)):
        for j, (coat, hat) in enumerate(looks):
            up = (j + k) % 2
            pose = "up" if up else "wave"
            paste(s, f"pt{j}{pose}{k % 2}", C.pal_im(18, pose, coat, hat, k), p, e, at=(1 + j * 13, H - 20 - 2 * up), z=34)
    show_fireworks(s, a, b, every_n=1, sizes=(18, 22, 14), top=.05, low=.5, z=6, launch=False, seed=4)

    # ------------------------------------------------------------ the first sunrise of 2027
    a, b = C.P["dawn"]
    backdrop(s, "dawn", a, b, 1, fade_in=.5, fade_out=FADE)
    st = every(c, a, b, 1)
    for k, (p, e) in enumerate(st):
        r = min(13, 5 + k)
        paste(s, f"sun{r}{k % 4}", C.sun_im(W, H - 9, r, k % 4), p, e, at=(0, 0), z=3, fade_out=FADE if e >= b else 0)
    paste(s, "hd", C.hills_im(W, 11, (255, 206, 200)), a, b, at=(0, H - 11), z=8, fade_out=FADE)
    st = steps(c, a, b, 2)
    for k, (p, e) in enumerate(st):
        u0, u1 = k / len(st), (k + 1) / len(st)
        paste(s, f"hs14_{k % 4}", C.horse_im(14, k), p, e, at=(2 + 34 * u0, H - 18), to=(2 + 34 * u1, H - 18), z=14, fade_out=FADE if e >= b else 0)
    paste(s, "yd", C.word_im("2027", 9, 11, 2, WHITE, GOLD), a + .4, b, at=(12, 3), z=20, fade_in=.6, fade_out=FADE)
    _ = FLIP
    s.windows = [(0.0, c.duration)]
