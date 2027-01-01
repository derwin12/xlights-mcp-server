"""Silent Night Shift - both garage doors (no music video): THE NIGHT SHIFT AT THE NORTH POLE (left door x 0-47, the
wall gap 48-61, right door x 62-127 of one stage).

    python matrix_scenes.py stories/scenes/sns_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/sns_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

THE RIGHT DOOR IS THE SHOW (user 2026-12-19: someone may own only one matrix): every word, the full counts and all the
characters of each scene are on the right door, so it makes sense alone. The left door has no words; it adds the
neighbouring view (more workbench, the reindeer, the village, the stable road), and only the presents cross.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sns_common as C  # noqa: E402
from sns_common import (EMBER, GOLD, HOLLY, LAMP, LILAC, MAG, P, RASP, SNOW, TEAL, ULTRA, WHITE,  # noqa: E402
                        art, fit, times, word)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Garage Left"
LEFT = "Left" in MODEL
PREFIX = "sns_garage_l" if LEFT else "sns_garage_r"
OFF = 0 if LEFT else 62
TOTAL = 128
GIFTS = ["j5:gift", "j5:gift2", "j5:gift3"]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = min(c.duration - 0.2, C.END)
    K = 1.0 if LEFT else 1.5                       # sprite size on this door
    mid = W / 2

    def cross(key, t0, t1, y, g0=-12, g1=TOTAL + 12, z=20, stop=None):
        """Slide across both doors at constant speed; only this door's stretch is drawn."""
        w = s.size(key)[0]
        v = (g1 - g0) / (t1 - t0)
        lo, hi = OFF - w / 2 - 1, OFF + W + w / 2 + 1
        a = max(t0, t0 + (lo - g0) / v)
        b = min(t1, t0 + (hi - g0) / v, stop or 1e9)
        if b > a:
            s.pic(key, a, b, g0 + v * (a - t0) - OFF, y, to=(g0 + v * (b - t0) - OFF, y), z=z)

    def bg(a, b, bot=(22, 10, 78), seed=1, stars=None):
        s.pic(C.night_sky(s, W, H, seed if LEFT else seed + 1, bot=bot, stars=stars), a, b, mid, H / 2,
              fade_in=0.4, fade_out=0.4, z=1)

    def snowy(a, b, h=None, seed=1):
        h = h or round(H * 0.28)
        s.pic(C.hills(s, W, h, seed, OFF), a, b, mid, H - h / 2, fade_in=0.4, fade_out=0.4, z=6)
        return H - h

    def pines(a, b, g, at, f=1.0):
        key = art(s, "pine", f * (0.9 if LEFT else 1.4))
        for k, fx in enumerate(at):
            s.pic(key, a, b, W * fx, g + 3 + (k % 2) - s.size(key)[1] / 2, fade_in=0.4, fade_out=0.4, z=3)

    def say(lines, t0, t1, y, col=WHITE, shade=RASP, big=False, enter="pop", **kw):
        """Words: right door only. `lines` = text or a list of lines stacked under each other from y."""
        if LEFT:
            return
        for ln in [lines] if isinstance(lines, str) else lines:
            key = word(s, ln, col, shade, 2 if big else 1)
            if s.size(key)[0] > W - 2:
                key = word(s, ln, col, shade, 1)
            s.show(key, t0, t1, mid, y, enter=enter, exit="fade", z=30, **kw)
            y += s.size(key)[1] + 2

    def own(key, t0, t1, y, z=15, flip=False, stop=None):
        """Walk across THIS door only, edge to edge."""
        w = s.size(key)[0] / 2
        x0, x1 = (W + w, -w) if flip else (-w, W + w)
        q = min(t1, stop or t1)
        s.pic(key, t0, q, x0, y, to=(x0 + (x1 - x0) * (q - t0) / (t1 - t0), y), z=z)

    def steps(a, b):
        ts = [a] + [t for t in c.beats_in(a + 0.1, b - 0.05)] + [b]
        return list(zip(ts, ts[1:]))

    # ------------------------------------------------------------ the conveyor (drops + outro)
    def conveyor(a, b, n, cheer=False, hide=()):
        bg(a, b, bot=((60, 8, 70), (0, 60, 80), (70, 16, 40))[n % 3], seed=4 + n, stars=0)
        bh = 4
        st = steps(a, b)
        for k, (p, q) in enumerate(st):
            s.pic(C.belt(s, W, k, bh), p, q, mid, H - bh / 2, z=10)
            s.pic(C.garland(s, W, k // 2, 3), p, q, mid, 4, z=9)
        gk = [art(s, g, K) for g in GIFTS]
        for k, t in enumerate(c.bars_in(a - 0.1, b - 1.0)):
            key = gk[(k + n) % 3]
            cross(key, t, t + 6.6, H - bh - s.size(key)[1] / 2 - 0.5, z=14, stop=b)
        e1, e2, e3 = art(s, "elf", K), art(s, "elf_up", K), art(s, "elf_l", K)
        spots = [0.25, 0.75] if LEFT else [0.18, 0.5, 0.82]
        eh = s.size(e1)[1]
        poses = (e2, e1, e2, e3) if cheer or n % 2 else (e3, e1, e3, e2)
        for k, (p, q) in enumerate(st):
            if not LEFT and any(u - 0.1 <= p < v for u, v in hide):              # the elves wait while a title is up
                continue
            for j, fx in enumerate(spots):
                s.pic(poses[(k + j) % 4], p, q, W * fx, H - bh - eh / 2 - (0 if LEFT else 3), z=12)

    for n, k in enumerate(["drop1", "drop2", "drop3", "drop4", "drop5", "drop6"]):
        a, b = P[k]
        if k != "drop5":
            conveyor(a, b, n, hide=[(a, a + 4.5)] if n == 0 else ())
            continue
        m1, m2 = (c.bars_in(276, 280) or [277.6])[0], (c.bars_in(288, 292) or [289.0])[0]   # a dance break
        conveyor(a, m1, n)
        bg(m1, m2, bot=(60, 0, 90), seed=9, stars=6)
        f = K * 1.3
        ks = [art(s, "elf_up", f), art(s, "elf_l", f), art(s, "elf_up", f), art(s, "elf_l", f, flip=True)]
        for i, (p, q) in enumerate(steps(m1, m2)):
            for j, fx in enumerate((0.18, 0.5, 0.82)):
                s.pic(ks[(i + j) % 4], p, q, W * fx, H - s.size(ks[0])[1] / 2 - (2 if (i + j) % 2 else 0), z=14)
        for i, t in enumerate(c.bars_in(m1, m2 - 0.5)):
            s.ring(t, mid, H / 2, (RASP, LAMP, MAG)[i % 3], r=W * 0.7, width=3, dur=0.9, z=8)
        conveyor(m2, b, n + 1, cheer=True)
    t = (c.bars_in(*P["drop1"]) or [76.0])[0]
    say(["NIGHT", "SHIFT"], t, t + 4.2, 14, LAMP, MAG, big=True, enter="top")

    # ------------------------------------------------------------ jingle bells (twice)
    for nm in ("jing", "jing2"):
        a, b = P[nm]
        a = max(a, 0.3)
        bg(a, b, seed=2)
        g = snowy(a, b, seed=2)
        pines(a, b, g, (0.1, 0.3, 0.88) if LEFT else (0.12, 0.7, 0.9))
        if LEFT:                                                   # the snowmen on the hill wave it past
            for j, fx in enumerate((0.24, 0.62)):
                sm = fit(s, "j5:snowman", 13, 18)
                s.show(sm, a + 0.1, b, W * fx, H - s.size(sm)[1] / 2 - 1, enter="bottom", exit="fade",
                       hits=c.beats_in(a + 1, b - 0.5)[j::2], amp=2, z=16)
        else:
            sl = art(s, "j5:santasleigh", 1.3)
            t, i = a + 0.1, 0
            while t < b - 1.5:
                own(sl, t, t + 4.6, g - 4 - (i % 2) * 5, z=16, stop=b)
                t, i = t + 4.4, i + 1
        bl = art(s, "j5:bell", 0.8 if LEFT else 1.4)
        last = -9
        for t in times(s, "bells", a, b):
            if t - last < 1.2:
                continue
            last = t
            for fx in (0.15, 0.85):
                s.show(bl, t - 0.1, t + 1.0, W * fx, 5 if LEFT else 9, enter="top", enter_s=0.2, exit="fade",
                       hits=[t + 0.35], amp=2, z=20)
        for t in times(s, "fun", a, b):
            say("WHAT FUN!", t - 0.4, t + 2.4, 8, LAMP, RASP)
        s.snow(a, b, count=4, z=3)

    # ------------------------------------------------------------ deck the halls (twice)
    for nm in ("deck", "deck2"):
        a, b = P[nm]
        bg(a, b, bot=(8, 46, 60), seed=3, stars=10)
        for k, (p, q) in enumerate(steps(a, b)):
            s.pic(C.garland(s, W, k, 4 if LEFT else 6), p, q, mid, 5 if LEFT else 6.5, z=10)
        tr = fit(s, "j5:tree", W * 0.5, H * 0.62)
        s.show(tr, a + 0.1, b, mid, H - s.size(tr)[1] / 2, enter="bottom", exit="fade", z=12)
        fa = times(s, ("fa", "la"), a, b)
        for k, t in enumerate([] if LEFT else fa):
            q = min(fa[k + 1] if k + 1 < len(fa) else t + 0.8, t + 0.8)
            side = k % 2
            s.pic(word(s, "FA" if k % 9 == 0 else "LA", (RASP, LAMP, LILAC, EMBER)[k % 4], ULTRA), t, q,
                  W * (0.14 if side else 0.86), H * (0.5 + 0.12 * (k % 3)), z=30)
        s.twinkle(a, b, (HOLLY, RASP, WHITE), count=5, z=3)

    # ------------------------------------------------------------ joy to the world
    a, b = P["joy"]
    bg(a, b, bot=(120, 30, 90), seed=5)
    js, we = times(s, "joy", a, b), times(s, "world", a, b)
    t0 = js[0] if js else a
    st = fit(s, "j5:star", W * 0.34, H * 0.45)
    s.show(st, a, b, mid, H * 0.3, enter="top", exit="fade", hits=c.beats_in(a + 0.5, b), amp=1, z=18)
    for k, t in enumerate(c.bars_in(a, b - 0.4)):
        s.ring(t, mid, H * 0.3, (LILAC, GOLD, EMBER)[k % 3], r=W * 0.8, width=3, dur=1.4, z=8)
    w0 = we[0] if we else t0 + 1.5
    say("JOY", t0, w0, H * 0.76, WHITE, MAG, big=True)
    say("WORLD", w0, b, H * 0.76, WHITE, MAG, big=True)
    if LEFT:
        for fx in (0.16, 0.84):
            s.show(art(s, "j5:bell", 0.9), a + 0.2, b, W * fx, H * 0.62, enter="pop", hits=c.beats_in(a + 1, b), amp=2, z=18)
    snowy(a, b, round(H * 0.16), 5)

    # ------------------------------------------------------------ God rest ye / adore: candles lit one by one
    a, b = P["rest"]
    bg(a, b, bot=(40, 14, 40), seed=6, stars=12)
    n, ch, cw = (5, 13, 5) if LEFT else (6, 22, 7)
    for i in range(n):
        lit = a + 0.3 + i * (b - a - 5) / n + (1.2 if LEFT else 0)      # each door fills up by itself
        h = ch - (i % 2) * round(H * 0.12)
        x = W * (i + 0.5) / n
        unlit = C.candle(s, cw, h, None)
        s.pic(unlit, a, lit, x, H - s.size(unlit)[1] / 2, z=12)
        for k, (p, q) in enumerate(steps(lit, b)):
            key = C.candle(s, cw, h, (k + i) % 2)
            s.pic(key, p, q, x, H - s.size(key)[1] / 2, z=12)
        s.ring(lit, x, H - h, GOLD, r=8 if LEFT else 12, width=2, dur=0.6, z=9)
    for t in times(s, "adore", a, b):
        s.wash(t, t + 1.6, (120, 60, 46), z=4, fade_in=0.3, fade_out=1.0)

    # ------------------------------------------------------------ silent night (twice): the sleeping village
    vh = round(H * 0.5)
    vseed = 3 if LEFT else 8
    for nm, lits in (("silent", (0.9, 0.6, 0.35, 0.15)), ("silent2", (0.3, 0.2, 0.12, 0.0))):
        a, b = P[nm]
        bg(a, b, seed=7)
        for i, li in enumerate(lits):
            s.pic(C.village(s, W, vh, li, vseed), a + (b - a) * i / 4, a + (b - a) * (i + 1) / 4, mid, H - vh / 2, z=8)
        s.pic(art(s, "j5:moon", 0.8 if LEFT else 1.3), a, b, W * 0.2, H * 0.24, to=(W * 0.8, H * 0.18),
              fade_in=0.6, fade_out=0.6, z=7)
        s.snow(a, b, count=6, speed=5, z=12)
        for t in times(s, "silent", a, b):
            say("SILENT", t - 0.2, t + 1.1, H * 0.24, LILAC, ULTRA, big=True, enter="fade", enter_s=0.3, exit_s=0.2)
            say("NIGHT", t + 1.1, t + 4.2, H * 0.24, LILAC, ULTRA, big=True, enter="fade", enter_s=0.3, exit_s=0.8)

    # ------------------------------------------------------------ hark + angels we have heard
    for nm in ("hark", "angels"):
        a, b = P[nm]
        bg(a, b, bot=(70, 16, 100) if nm == "hark" else (20, 40, 110), seed=8)
        an = art(s, "angel", 1.0 if LEFT else 1.7)
        bb = c.beats_in(a + 0.8, b - 0.6)
        s.show(an, a + 0.1, b, mid, H - s.size(an)[1] / 2 - 1, enter="top", enter_s=0.8, exit="top", exit_s=0.6,
               hits=bb[::4], amp=2, z=16)
        tp = art(s, "trumpet", 1.0 if LEFT else 1.4, flip=LEFT)
        tw = s.size(tp)[0]
        for t in bb[::8]:
            s.show(tp, t, t + 2.6, tw / 2 + 1 if LEFT else W - tw / 2 - 1, H * 0.42, enter="left" if LEFT else "right",
                   exit="fade", hits=[t + 0.8, t + 1.35], amp=1, z=18)
        for t in times(s, ("gloria", "glory"), a, b):
            q = min(b, t + 3.6)
            if not LEFT:
                s.letters("GLORIA", t, q, mid, 8, shade=MAG, color=GOLD, motion="wave",
                          hits=c.beats_in(t + 1.2, q - 0.2), enter="drop", stagger=0.14, z=30)
            s.ring(t, mid, H / 2, GOLD, r=W * 0.7, width=3, dur=1.2, z=9)
        s.twinkle(a, b, (WHITE, LAMP), count=6, z=3)

    # ------------------------------------------------------------ the fifth day
    a, b = P["twelve"]
    bg(a, b, bot=(0, 60, 70), seed=10, stars=16)
    seq = []
    for pre, nm, cnt in (("rings", "ring", 5), ("birds", "bluebird", 4), ("hens", "hen", 3), ("doves", "dove", 2),
                         ("partridge", "partridge", 1)):
        ts = times(s, pre, a - 2, b + 1)
        if ts:
            seq.append((ts[0] - 0.8, nm, cnt))
    day = times(s, "fifth", a, b)
    if day and seq:
        say(["DAY", "FIVE"], day[0], seq[0][0], 14, LAMP, RASP, big=True)
        if LEFT:
            s.show(fit(s, "j5:gift", W * 0.5, H * 0.8, fmax=2.4), day[0], seq[0][0], mid, H / 2, enter="pop", exit="fade",
                   hits=c.beats_in(day[0] + 0.5, seq[0][0] - 0.3), amp=2, z=14)
    for k, (p, nm, cnt) in enumerate(seq):
        q = seq[k + 1][0] if k + 1 < len(seq) else b
        if nm == "partridge":
            tr = fit(s, "peartree", W * 0.6, H * 0.95)
            s.show(tr, p, q, mid, H - s.size(tr)[1] / 2, enter="bottom", exit="fade", z=14)
            s.show(art(s, nm, 0.9 if LEFT else 1.4), p + 0.5, q, mid, H * 0.4, enter="right", exit="fade", z=18)
            continue
        rows = [1] if LEFT else {5: [3, 2], 4: [2, 2], 3: [3], 2: [2]}[cnt]      # all of them on the right door
        key = fit(s, nm, W / max(max(rows), 2) * 0.88, H / len(rows) * 0.86, fmax=1.8 if LEFT else 2.4)
        n_ = 0
        for ri, m in enumerate(rows):
            for j in range(m):
                s.show(key, p + 0.08 * n_, q, W * (j + 0.5) / m, H * (ri + 0.5) / len(rows), enter="pop",
                       enter_s=0.2, hits=c.beats_in(p + 0.6, q - 0.1), amp=2, z=14)
                n_ += 1

    # ------------------------------------------------------------ up on the housetop
    a, b = P["ho"]
    bg(a, b, bot=(60, 10, 60), seed=11)
    up = (times(s, "up", a, b) or [119.4])[0]
    dn = (times(s, "down", a, b) or [122.2])[0]
    hos = [t for t in times(s, "ho", a, b) if t < up - 1]
    hos = [t for t in hos if not any(abs(t - u) < 0.01 for u in times(s, "house", a, b))]
    for k, t in enumerate([] if LEFT else hos):
        q = min(t + 0.5, hos[k + 1] if k + 1 < len(hos) else t + 0.5)
        s.pic(word(s, "HO", (WHITE, LAMP, HOLLY)[k % 3], RASP, 1 if LEFT else 2), t, q, W * (0.2, 0.5, 0.8)[k % 3],
              5 if LEFT else 9, z=30)
    sa = fit(s, "de:santa", W * 0.4, H * 0.6, fmax=2.6)
    sah = s.size(sa)[1]
    if not LEFT:
        s.show(sa, a, up - 0.1, mid, H - sah / 2 - 1, enter="bottom", exit="top", hits=hos, amp=2, z=16)
    rh = round(H * 0.3)
    rf = s.drawn(f"sns_roof{W}", W, rh, lambda d, im: (d.rectangle([0, 0, W, rh], fill=(120, 44, 66, 255)),
                                                       d.rectangle([0, 0, W, 2], fill=SNOW + (255,))))
    s.pic(rf, a if LEFT else up - 0.1, b, mid, H - rh / 2, fade_in=0.2, fade_out=0.4, z=12)
    ck = art(s, "boot", 1.0 if LEFT else 1.6)
    for k, t in enumerate([] if LEFT else times(s, "click", a, b)):
        s.show(ck, t, t + 0.9, W * (0.2 + 0.2 * k), H - rh - s.size(ck)[1] / 2, enter="top", enter_s=0.08, exit="fade", z=20)
        s.pic(word(s, "CLICK", (LAMP, WHITE)[k % 2], RASP), t, t + 0.25, mid, 5 + (k % 2) * 4, z=30)
    if LEFT:
        rd = art(s, "j5:reindeer", 1.0)
        for j in range(2):
            s.show(rd, a + 0.2, b, W * (0.28 + 0.42 * j), H - rh - s.size(rd)[1] / 2, enter="left", exit="fade",
                   hits=sorted(hos + times(s, "click", a, b) + c.beats_in(dn + 0.5, b - 0.5))[j::2], amp=2, z=16)
    else:
        cw2, chh = 22, 20

        def chim(d, im):
            d.rectangle([0, 0, cw2, chh], fill=(176, 66, 60, 255))
            for y in range(3, chh, 3):
                d.line([(0, y), (cw2, y)], fill=(120, 40, 44, 255))
            d.rectangle([0, 0, cw2, 2], fill=WHITE + (255,))
        ctop = H - rh - chh + 6
        s.pic(s.drawn("sns_chim", cw2 + 1, chh, chim), dn - 0.4, b, mid, ctop + chh / 2, fade_in=0.2, fade_out=0.4, z=18)
        s.pic(sa, dn - 0.2, dn + 0.4, mid, -sah / 2, to=(mid, ctop - sah / 2 + 10), z=15)
        s.pic(sa, dn + 0.4, dn + 3.0, mid, ctop - sah / 2 + 10, to=(mid, ctop + sah / 2 + 2), z=15)
        for k, t in enumerate(c.beats_in(dn + 3.0, b - 0.5)[:5]):
            s.pic(art(s, GIFTS[k % 3], 1), t, t + 0.5, mid, ctop, to=(mid + (-18, 18, -8, 8, 0)[k], 4), fade_out=0.2, z=14)

    # ------------------------------------------------------------ jolly old St Nicholas: the secret (both on the right)
    a, b = P["jolly"]
    bg(a, b, bot=(66, 26, 22), seed=12, stars=8)
    hk, nk = art(s, "j5:heart", 0.9), art(s, "j5:note", 1.0)
    if LEFT:                                                       # a friend by the presents, humming along
        ki = fit(s, "ga:kid2", W * 0.4, H * 0.7, fmax=2.0)
        s.show(ki, a + 0.2, b, W * 0.3, H - s.size(ki)[1] / 2, enter="left", exit="fade",
               hits=c.beats_in(a + 1, b - 0.5)[::4], amp=2, z=14)
        gg = fit(s, "j5:gift2", W * 0.3, H * 0.45)
        s.show(gg, a + 0.4, b, W * 0.74, H - s.size(gg)[1] / 2 - 1, enter="bottom", exit="fade", z=14)
        for k, t in enumerate(c.bars_in(a + 2, b - 2.5)[::2]):
            s.pic(nk, t, t + 2.2, W * 0.4, H * 0.4, to=(W * (0.5 + 0.2 * (k % 2)), 2), fade_out=0.5, z=18)
    else:
        ki = fit(s, "ga:kid1", W * 0.32, H * 0.6, fmax=2.0)
        sn = fit(s, "de:santa", W * 0.46, H * 0.78, fmax=2.6)
        kx, sx = s.size(ki)[0] / 2 + 2, W - s.size(sn)[0] / 2 - 1
        s.show(ki, a + 0.2, b, kx, H - s.size(ki)[1] / 2, enter="left", exit="fade",
               hits=times(s, ("lean", "don", "tell", "what"), a, b), amp=2, z=14)
        s.show(sn, a + 0.2, b, sx, H - s.size(sn)[1] / 2, enter="right", exit="fade",
               hits=times(s, ("saint", "ear", "say"), a, b), amp=2, z=14)
        for k, t in enumerate(c.bars_in(a + 3, b - 3)):            # the secret goes from the kid to Santa's ear
            s.glide((hk, nk)[k % 2], [(t, kx + 4, H * 0.42), (t + 0.8, (kx + sx) / 2, H * 0.2), (t + 1.6, sx - 8, H * 0.36)], z=18)
        for t in times(s, "soul", a, b):
            say("SHHH", t - 0.6, t + 1.6, 7, LILAC, RASP)
        for t in times(s, "say", a, b):
            gg = fit(s, "j5:gift", W * 0.26, H * 0.34)
            s.show(gg, t + 0.5, b, (kx + sx) / 2 - 3, H - s.size(gg)[1] / 2 - 1, enter="pop", exit="fade",
                   hits=c.beats_in(t + 1, b)[::2], z=16)

    # ------------------------------------------------------------ star of wonder: three kings (the whole walk on the right)
    a, b = P["star"]
    bg(a, b, bot=(16, 10, 100), seed=13)
    g = snowy(a, b, round(H * 0.2), 9)
    st = art(s, "j5:star", 0.8 if LEFT else 1.3)
    if LEFT:                                                       # the road behind them: one last king hurries after
        pines(a, b, g, (0.15, 0.5, 0.85))
        s.hold(st, a + 0.3, b, W * 0.78, H * 0.22, hits=c.bars_in(a + 1, b - 1), amp=1, fade_out=0.5, z=18)
        kg = art(s, "king2", 1.0)
        own(kg, a + 0.4, b - 1, g + 3 - s.size(kg)[1] / 2, z=15)
        sxy = lambda t: (W * 0.78, H * 0.22)                       # noqa: E731
    else:                                                          # the star leads, they reach the little town
        s.pic(C.village(s, 30, 18, 0.8, 5), a, b, W - 16, g + 2 - 9, fade_in=0.4, fade_out=0.4, z=4)
        s.pic(st, a + 0.1, b, 10, H * 0.2, to=(W - 14, H * 0.2), fade_in=0.4, fade_out=0.5, z=18)
        sxy = lambda t: (10 + (W - 24) * (t - a) / (b - a), H * 0.2)   # noqa: E731
        for j, nm in enumerate(("king", "king2", "king")):
            kg = art(s, nm, 1.4)
            x1 = W - 30 - 15 * j + 4
            s.pic(kg, a + 0.2, b, x1 - 34, g + 3 - s.size(kg)[1] / 2, to=(x1, g + 3 - s.size(kg)[1] / 2), fade_in=0.4, fade_out=0.4, z=17 - j)
    for t in times(s, "star", a, b):
        s.ring(t, *sxy(t), GOLD, r=14, width=2, dur=1.0, z=10)

    # ------------------------------------------------------------ auld lang syne
    a, b = P["auld"]
    bg(a, b, bot=(50, 8, 70), seed=14)
    kd = (times(s, "kindness", a, b) or [237.2])[0]
    if LEFT:                                                       # the village stays up for midnight
        vh2 = round(H * 0.45)
        s.pic(C.village(s, W, vh2, 1.0, 3), a, b, mid, H - vh2 / 2, fade_in=0.5, fade_out=0.3, z=10)
        s.snow(a, 247.0, count=5, speed=5, z=12)
        for t in (kd, kd + 0.5):
            s.ring(t, mid, H * 0.25, GOLD, r=W * 0.5, width=2, dur=1.2, z=9)
    else:
        mg, mg2 = art(s, "j5:cocoa", 1.6), art(s, "j5:cocoa", 1.6, flip=True)
        im2 = s.images[mg2].convert("RGBA")                        # the second mug in teal, so the two read apart
        px = im2.load()
        for y in range(im2.height):
            for x in range(im2.width):
                r_, g_, b_, a_ = px[x, y]
                if r_ > 150 and g_ < 110 and b_ < 130:
                    px[x, y] = TEAL + (a_,)
        mg2 = s.drawn("sns_mug2", im2.width, im2.height, lambda d, im: im.paste(im2, (0, 0)))
        mw = s.size(mg)[0] / 2
        for key, x0, x1 in ((mg2, mw + 1, mid - mw), (mg, W - mw - 1, mid + mw)):      # two mugs, one clink
            s.show(key, a + 0.4, kd - 0.5, x0, H * 0.68, enter="bottom", hits=c.bars_in(a + 1.5, kd - 1), amp=1, z=16)
            s.pic(key, kd - 0.5, kd, x0, H * 0.68, to=(x1, H * 0.62), z=16)
            s.hold(key, kd, 247.5, x1, H * 0.62, hits=[kd + 1.2, 240.8, 243.2], amp=2, fade_out=0.5, z=16)
        s.ring(kd, mid, H * 0.5, GOLD, r=W * 0.7, width=3, dur=1.3, z=12)
        for t in times(s, "auld", a, b):
            say(["AULD", "LANG SYNE"], t, t + 3.2, 5, LILAC, MAG, enter="fade", enter_s=0.4, exit_s=0.6)
        st = steps(247.6, b - 3.7)
        for k, (p, q) in enumerate(st):
            s.pic(C.clock(s, 33, 690 + 30 * (k + 1) / len(st)), p, q, mid, H / 2, fade_in=0.4 if k == 0 else 0, z=16)
    for k, t in enumerate(c.bars_in(251, b - 0.8)):
        s.burst(t, t + 1.4, [(GOLD, RASP), (LILAC, MAG), (LAMP, TEAL)][k % 3], n=10, box=(0, 0, W, round(H * 0.7)), z=9)
    cd = c.beats_in(b - 3.6, b - 0.1)[-6:]
    for k, t in enumerate([] if LEFT else cd):                     # the whole countdown into the big drop
        s.show(word(s, str(len(cd) - k), WHITE, RASP, 4), t, t + BEAT2(c, t), mid, H / 2, enter="pop", enter_s=0.15, z=32)
        s.ring(t, mid, H / 2, (RASP, LAMP, MAG)[k % 3], r=W * 0.6, width=3, dur=0.5, z=20)

    # ------------------------------------------------------------ Good King Wenceslas
    a, b = P["wenc"]
    bg(a, b, bot=(10, 46, 90), seed=15)
    g = snowy(a, b, round(H * 0.36), 12)
    pines(a, b, g, (0.2, 0.55, 0.9) if LEFT else (0.1, 0.45, 0.85))
    kg, pg = art(s, "king", 1.1 if LEFT else 1.8), art(s, "page", 1.1 if LEFT else 1.8)
    if LEFT:                                                       # the poor man gathering wood, the other way
        own(pg, a + 0.5, b - 0.5, g + 5 - s.size(pg)[1] / 2, z=5, flip=True)
    else:                                                          # king and page, behind the snow line: deep snow
        ky, py = g + 4 - s.size(kg)[1] / 2, g + 5 - s.size(pg)[1] / 2
        s.pic(kg, a, b, 22, ky, to=(W - 10, ky), fade_in=0.4, fade_out=0.4, z=5)
        s.pic(pg, a + 0.2, b, 6, py, to=(W - 28, py), fade_in=0.4, fade_out=0.4, z=5)
    s.snow(a, b, count=7, speed=6, z=12)
    for w_, dur in (("deep", 0.9), ("crisp", 0.9), ("even", 2.2)):
        for t in times(s, w_, a, b):
            say(w_.upper(), t, t + dur, 9, WHITE, TEAL, big=True)

    # ------------------------------------------------------------ merry christmas: a big decorated tree
    a, b = P["merry"]
    bg(a, b, bot=(90, 0, 50), seed=16)
    th_ = H - 1 if LEFT else H - 10
    sts = steps(a, b)
    for k, (p, q) in enumerate(sts):
        key = door_tree(s, round(th_ * 0.95), th_, k, min(1.0, 0.3 + 0.12 * k))
        s.pic(key, p, q, mid, H - s.size(key)[1] / 2, fade_out=0.4 if q == b else 0, z=14)
    for t in times(s, ("merry", "christmas"), a, b):
        s.ring(t, mid, H - th_, GOLD, r=W * 0.5, width=2, dur=0.9, z=9)
    ws = sorted([(t, "MERRY") for t in times(s, "merry", a, b)] + [(t, "CHRISTMAS") for t in times(s, "christmas", a, b)])
    for k, (t, w_) in enumerate(ws):
        say(w_, t, min(b, (ws[k + 1][0] if k + 1 < len(ws) else b), t + 3.0), 5, (WHITE, LAMP)[w_ == "CHRISTMAS"], RASP)
    for k, t in enumerate(c.bars_in(a, b - 1)):
        s.burst(t, t + 1.2, [(RASP, WHITE), (GOLD, LAMP)][k % 2], n=8, z=7)
    for t in times(s, "christmas", 73, 75.7):
        say("MERRY", 73.2, t, 9, WHITE, RASP, big=True)
        say("XMAS", t, min(t + 1.2, 75.8), 9, LAMP, RASP, big=True)

    # ------------------------------------------------------------ the end of the shift
    a = P["outro"][0]
    z0 = (c.bars_in(434, 438) or [436.0])[0]
    conveyor(a, z0, 2, cheer=True, hide=[(a + 8.9, a + 13.3)])
    say(["GOOD", "JOB!"], a + 8.9, a + 13.3, 14, LAMP, MAG, big=True, enter="top")
    bg(z0, end, seed=7)
    for i, li in enumerate((0.8, 0.4, 0.15, 0.0)):
        p = z0 + i * 1.8
        s.pic(C.village(s, W, vh, li, vseed), p, end if i == 3 else p + 1.8, mid, H - vh / 2, fade_out=1.5 if i == 3 else 0, z=8)
    s.pic(art(s, "j5:moon", 0.8 if LEFT else 1.3), z0, end, W * 0.25, H * 0.2, fade_in=1, fade_out=1.5, z=7)
    for k in range(3):
        s.pic(art(s, "j5:zzz", 1 if LEFT else 1.6), z0 + 2.0 + 2.2 * k, z0 + 4.2 + 2.2 * k, W * 0.6, H * 0.5,
              to=(W * 0.75, H * 0.12), fade_in=0.3, fade_out=0.6, z=16)
    s.windows = [(0.0, c.duration)]


def BEAT2(c, t):
    return C.BEAT - 0.02


def door_tree(s, w, h, phase, reveal):
    """A full decorated tree (like the mega trees' at the finale): boughs, chasing lights, star, growing from the foot."""
    lights = (RASP, GOLD, (60, 110, 255), WHITE, MAG, LAMP)
    tiers, star, trunk = 4, 6, 3
    bh = (h - star - trunk) / tiers
    c = (w - 1) / 2

    def draw(d, im):
        top = h * (1 - reveal)
        d.rectangle([c - 2, h - trunk, c + 2, h - 1], fill=(130, 78, 40, 255))
        for y in range(star - 1, h - trunk):
            if y < top:
                continue
            u = ((y - star) % bh) / bh if y >= star else 0
            half = (0.16 + 0.84 * (y - star) / (h - star - trunk)) * (w / 2) * (0.62 + 0.38 * u)
            g = (14, round(92 + 100 * u), 44) if u < 1 - 1.1 / bh else (225, 240, 255)
            d.line([(c - half, y), (c + half, y)], fill=g + (255,))
            if (y - star) % 3 == 1 and half > 2:                  # a string of lights on every third row
                for i, x in enumerate(range(round(c - half) + 1, round(c + half), 3)):
                    d.point((x + (y // 3) % 2, y), fill=lights[(i + y + phase) % 6] + (255,))
        if reveal >= 1:
            on = GOLD if phase % 2 else WHITE
            d.line([(c, 0), (c, star)], fill=on + (255,))
            d.line([(c - 3, 2), (c + 3, 2)], fill=on + (255,))
            d.rectangle([c - 1, 1, c + 1, star - 2], fill=GOLD + (255,))
            d.point((c - 2, star - 1), fill=on + (255,))
            d.point((c + 2, star - 1), fill=on + (255,))
    return s.drawn(f"sns_dtree{w}x{h}_{phase % 12}_{round(reveal * 100)}", w, h, draw)
