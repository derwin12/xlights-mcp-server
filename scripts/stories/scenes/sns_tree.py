"""Silent Night Shift - moments on the mega trees (--overlay over native layers; cut only inside each scene).
Objects at most half the tree wide (a 360 tree shows ~16 of 32 strings); words are stacked letters.

    python matrix_scenes.py stories/scenes/sns_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/sns_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  bells, FA / LA climbing, J-O-Y, the big candle burning down, the moon, angels on each gloria, the fifth-day gifts as
  sung, HO HO HO, Santa down the chimney, the kings' star, midnight, the king in the snow, a dancing elf and a stack
  of presents in the drops, the Christmas tree for the finale.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sns_common as C  # noqa: E402
from sns_common import EMBER, GOLD, HOLLY, LAMP, LILAC, MAG, P, RASP, TEAL, ULTRA, WHITE, fit, times  # noqa: E402

PREFIX = "sns_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    wins = []

    def big(nm, k=1.0, **kw):
        return fit(s, nm, FW * k, fmax=3.0, fy=FY, **kw)

    def scene(a, b, fn, base=(4, 4, 34)):
        b = min(b, C.END)
        if b - a < 0.6 or any(a < q and b > p for p, q in wins):
            return
        s.wash(a, b, base, z=0, fade_in=0.3, fade_out=0.3)
        fn(a, b)
        wins.append((a, b))

    def steps(a, b):
        ts = [a] + c.beats_in(a + 0.1, b - 0.05) + [b]
        return list(zip(ts, ts[1:]))

    def rings(ts, y, cols):
        for k, t in enumerate(ts):
            s.ring(t, X, H * y, cols[k % len(cols)], r=W * 0.8, width=3, dur=0.9, z=8)

    def bells(a, b):
        s.show(big("j5:bell"), a, b, X, H * 0.42, enter="top", exit="fade", hits=c.beats_in(a + 0.4, b), amp=4, z=20)
        rings(times(s, "bells", a, b), 0.42, (LAMP, WHITE, RASP))
        s.snow(a, b, count=5, z=2)
    for nm in ("jing", "jing2"):
        for t in times(s, "jingle", *P[nm])[:1]:
            scene(t - 0.1, t + 6.6, bells)

    def fala(a, b):
        ts = times(s, ("fa", "la"), a - 0.2, b)
        for k, t in enumerate(ts):
            q = min(ts[k + 1] if k + 1 < len(ts) else b, t + 0.9)
            s.pic(C.vtext(s, "FA" if k == 0 else "LA", (RASP, LAMP, HOLLY, LILAC)[k % 4], WHITE if k % 2 else ULTRA,
                          scale=2), t, q, X, H * (0.8 - 0.07 * k), z=30)
        for k, (p, q) in enumerate(steps(a, b)):
            s.sweep(p, q, (HOLLY, RASP)[k % 2], "bottom", z=5)
    for nm in ("deck", "deck2"):
        for t in times(s, "fa", *P[nm]):
            scene(t - 0.1, t + 4.3, fala, (0, 40, 30))

    def joy(a, b):
        key = C.vtext(s, "JOY", [LILAC, WHITE, LILAC], MAG, scale=2 if H > 60 else 2, gap=1)
        s.show(key, a, b, X, H * 0.5, enter="pop", exit="fade", hits=c.beats_in(a + 0.5, b), z=30)
        rings(c.beats_in(a, b)[::2], 0.5, (LILAC, EMBER, WHITE))
    for t in times(s, "joy", *P["joy"])[:1]:
        scene(t - 0.1, t + 4.4, joy, (50, 0, 60))

    def candle(a, b):
        st = steps(a, b)
        h = round(H * 0.7)
        for k, (p, q) in enumerate(st):
            key = C.candle(s, 9 if W >= 30 else 8, h, k % 2, 1 - 0.35 * k / len(st))
            s.pic(key, p, q, X, H - s.size(key)[1] / 2, z=20)
        s.twinkle(a, b, (EMBER, WHITE), count=5, z=3)
    a = (times(s, "come", *P["rest"]) or [37.4])[-1]
    scene(a - 0.3, 47.2, candle, (50, 14, 10))

    def moon(a, b):
        s.pic(big("j5:moon", 0.9), a, b, X, H * 0.5, to=(X, H * 0.3), fade_in=0.8, fade_out=0.8, z=20)
        s.snow(a, b, count=6, speed=5, z=4)
        s.twinkle(a, b, (WHITE, LILAC), count=8, z=3)
    for nm in ("silent", "silent2"):
        scene(P[nm][0] + 0.2, P[nm][0] + 10.4, moon, (8, 2, 70))

    def angel(a, b):
        s.show(big("angel", 1.0), a, b, X, H * 0.5, enter="top", enter_s=0.8, exit="top", exit_s=0.5,
               hits=c.bars_in(a + 1, b - 0.5), amp=3, z=20)
        for t in times(s, "glor", a, b):
            rings([t, t + 0.4, t + 0.8], 0.4, (GOLD, LILAC, WHITE))
        s.twinkle(a, b, (GOLD, WHITE), count=10, z=3)
    for t in times(s, "hark", 50, 70) + times(s, "gloria", 60, 350) + times(s, "angels", 320, 330):
        scene(t - 0.3, t + 5.6, angel, (40, 0, 70))

    def fivedays(a, b):
        ev = []
        for pre, nm, n in (("rings", "ring", 5), ("birds", "bluebird", 4), ("hens", "hen", 3), ("doves", "dove", 2),
                           ("partridge", "peartree", 1)):
            ts = times(s, pre, a - 1, b)
            if ts:
                ev.append((ts[0] - 0.7, nm, n))
        for k, (t, nm, n) in enumerate(ev):
            q = ev[k + 1][0] if k + 1 < len(ev) else b
            key = fit(s, nm, FW * (0.75 if n > 1 else 1.0), H / n - 1, fmax=3, fy=FY)
            for j in range(n):
                s.show(key, t + 0.08 * j, q, X, H * (j + 0.5) / n, enter="pop", enter_s=0.2, z=20)
    t = (times(s, "gold", 92, 100) or [97.5])[0]
    scene(t - 0.8, P["twelve"][1], fivedays, (0, 44, 44))

    hs = [t for t in times(s, "ho", *P["ho"]) if t < 117]

    def hoho(a, b):
        ts = [t for t in hs if a <= t < b][:3]
        for k, t in enumerate(ts):
            s.pic(C.vtext(s, "HO", (RASP, WHITE, HOLLY)[k], RASP if k == 1 else WHITE, scale=2), t, ts[k + 1] if k + 1 < len(ts) else b,
                  X, H * (0.2, 0.5, 0.8)[k], z=30)
        rings(ts, 0.5, (RASP, WHITE, HOLLY))
    for t in hs[:1] + hs[3:4]:
        scene(t - 0.05, t + 2.4, hoho, (60, 0, 24))

    def santa(a, b):
        key = big("de:santa", 1.0)
        hh = s.size(key)[1]
        dn = (times(s, "down", a, b) or [122.2])[0]
        s.show(key, a, dn, X, H * 0.3, enter="top", hits=times(s, "click", a, b), amp=4, z=20)
        s.pic(key, dn, dn + 3.6, X, H * 0.3, to=(X, H + hh / 2), z=20)
        cw, ch = FW, round(H * 0.45)

        def brick(d, im):
            d.rectangle([0, 0, cw, ch], fill=(150, 46, 50, 255))
            for y in range(4, ch, 5):
                d.line([(0, y), (cw, y)], fill=(90, 26, 36, 255))
            d.rectangle([0, 0, cw, 3], fill=WHITE + (255,))
        s.pic(s.drawn(f"sns_tchim{cw}", cw, ch, brick), a, b, X, H - ch / 2, fade_out=0.4, z=24)
    t = (times(s, "up", 118, 123) or [119.4])[0]
    scene(t - 0.1, t + 8.6, santa, (40, 0, 40))

    def star(a, b):
        k1 = big("j5:star")
        s.pic(k1, a, a + 2, X, H * 0.85, to=(X, H * 0.25), fade_in=0.4, z=20)
        s.hold(k1, a + 2, b, X, H * 0.25, hits=c.bars_in(a + 2.2, b - 0.6), amp=2, fade_out=0.6, z=20)
        for k, t in enumerate(c.beats_in(a + 2, b - 0.5)[::2]):
            s.ring(t, X, H * 0.25, (LAMP, WHITE, LILAC)[k % 3], r=W, width=2, dur=1.1, z=8)
        s.twinkle(a, b, (WHITE, LAMP), count=10, z=3)
    for t in times(s, "star", *P["star"])[:1]:
        scene(t - 0.3, t + 8.4, star, (4, 2, 70))

    def midnight(a, b):
        st = steps(a, b)
        hh = round(FW * FY)
        for k, (p, q) in enumerate(st):
            im = s.images[C.clock(s, FW, 690 + 30 * (k + 1) / len(st))].resize((FW, hh), 0)
            key = s.drawn(f"sns_tclk{W}_{k}", FW, hh, lambda d, cv, im=im: cv.paste(im, (0, 0)))
            s.pic(key, p, q, X, H * 0.45, z=20)
        for k, t in enumerate(c.bars_in(a, b - 1)):
            s.burst(t, t + 1.5, [(LILAC, MAG), (EMBER, GOLD)][k % 2], n=8, z=6)
    scene(252.0, P["auld"][1], midnight, (30, 0, 50))

    def king(a, b):
        s.show(big("king", 0.95), a, b, X, H * 0.62, enter="bottom", enter_s=1.0, exit="fade", exit_s=0.8,
               hits=c.beats_in(a + 1, b - 1)[::2], amp=2, z=20)
        s.snow(a, b, count=8, speed=8, z=24)
    scene(P["wenc"][0] + 0.2, P["wenc"][0] + 8.8, king, (0, 30, 60))

    def elf(a, b):
        ks = [big("elf_up"), big("elf_l"), big("elf_up"), big("elf_l", flip=True)]
        for k, (p, q) in enumerate(steps(a, b)):
            s.pic(ks[k % 4], p, q, X, H * 0.55 - (k % 2) * 3, z=20)
        rings(c.beats_in(a, b)[::2], 0.55, (RASP, LAMP, MAG, TEAL))
    for nm in ("drop1", "drop3", "drop5", "outro"):
        bars = c.bars_in(*P[nm])
        scene(bars[2], bars[4], elf, (30, 0, 60))

    def gifts(a, b):
        ks = [big(g, 0.85) for g in ("j5:gift", "j5:gift2", "j5:gift3")]
        y = H
        for k, t in enumerate(c.beats_in(a, b - 1.2)[::2]):
            kh = s.size(ks[k % 3])[1]
            y -= kh
            if y < 0:
                break
            s.pic(ks[k % 3], t, t + 0.4, X, -kh, to=(X, y + kh / 2), z=20)
            s.pic(ks[k % 3], t + 0.4, b, X, y + kh / 2, fade_out=0.4, z=20)
    for nm in ("drop2", "drop4"):
        bars = c.bars_in(*P[nm])
        scene(bars[0], bars[min(4, len(bars) - 1)], gifts, (30, 0, 30))

    def xmas(phase, reveal, flash):
        """The whole mega tree as ONE Christmas tree, all the way round (user 2026-12-19: more spectacular, go wider):
        six tiers of snow-tipped boughs, a garland of lights winding down, big baubles, a glowing tip, presents."""
        import math
        lights = (GOLD, RASP, WHITE, (40, 90, 255), LAMP, MAG)
        balls = (RASP, GOLD, (40, 90, 255), MAG, WHITE, (255, 110, 30))
        foot, tip, tiers = 8, 5, 6
        th = (H - foot - tip) / tiers

        def draw(d, im):
            top = round(H * (1 - reveal))
            for y in range(max(top, 0), H - foot):
                for x in range(W):
                    yy = y - tip - 2.2 * abs(math.sin(math.pi * x / (W / 4)))      # scalloped bough edges
                    u = (yy % th) / th
                    g = (round(6 + 34 * u), round(62 + 150 * u), round(26 + 34 * u))
                    if u > 1 - 1.2 / th:
                        g = (225, 240, 255)                                       # snow on the tips
                    if y < tip:
                        g = (WHITE, GOLD)[(x + y + phase) % 2]
                    d.point((x, y), fill=g + (255,))
            turns = 4 if H > 60 else 3
            pitch = (H - foot - tip) / turns
            for i in range(W * turns):                                                # the garland winds down four times
                y = round(tip + 2 + i / W * pitch)
                if y < top or y >= H - foot or i % 4 == 3:
                    continue
                d.rectangle([i % W, y, i % W, min(y + 1, H - foot - 1)], fill=lights[((i // 4) - phase) % 6] + (255,))
            for r in range(turns):                                                    # baubles between the garland's turns
                for q in range(4):
                    x = round((q + (0.5 if r % 2 else 0.0)) * W / 4) + 1
                    y = round(tip + 2 + pitch * (r + 0.62 + (x % W) / W))
                    if y < top or y < tip + 4 or y > H - foot - 5:
                        continue
                    col = WHITE if flash else balls[(r * 2 + q + phase // 4) % 6]
                    for dx in range(4):
                        for dy in range(5):
                            if (dx in (0, 3)) and (dy in (0, 4)):
                                continue
                            d.point(((x + dx) % W, y + dy), fill=(WHITE if (dx, dy) == (1, 1) else col) + (255,))
            for n in range(W // 2):                                               # white sparkles, new ones each step
                x, y = (n * 11 + phase * 7) % W, tip + (n * 29 + phase * 17) % (H - foot - tip)
                if y >= top:
                    d.point((x, y), fill=WHITE + (255,))
            gw = W // 4
            for q in range(4):                                                    # presents round the foot
                box, bow = ((RASP, WHITE), ((40, 90, 255), LAMP), (MAG, GOLD), ((255, 110, 30), WHITE))[q]
                d.rectangle([q * gw, H - foot + 1, q * gw + gw - 1, H - 1], fill=box + (255,))
                d.rectangle([q * gw + gw // 2 - 1, H - foot, q * gw + gw // 2, H - 1], fill=bow + (255,))
                d.line([(q * gw, H - 4), (q * gw + gw - 1, H - 4)], fill=bow + (255,))
                d.line([(q * gw + gw - 1, H - foot), (q * gw + gw - 1, H - 1)], fill=(4, 20, 10, 255))
        return s.drawn(f"sns_xmas{W}_{phase % 24}_{round(reveal * 100)}_{int(flash)}", W, H, draw)

    def merry(a, b):
        hits = times(s, ("merry", "christmas"), a, b)
        bt = [a] + c.beats_in(a + 0.1, b - 0.05) + [b]
        ts = sorted({t for p, q in zip(bt, bt[1:]) for t in (p, (p + q) / 2)} | {b})
        phase = 0
        for k, (p, q) in enumerate(zip(ts, ts[1:])):
            rev = min(1.0, 0.16 + 0.12 * k)                                       # it grows from the presents up
            phase += 2 if p > b - 5 else 1                                        # the last bars run double speed
            key = xmas(phase, rev, any(p - 0.05 <= h < q - 0.05 for h in hits))
            s.pic(key, p, q, X, H - s.size(key)[1] / 2, z=20,
                  fade_out=0.4 if q == b else 0)
        rings(c.bars_in(a + 2, b - 1), 0.04, (WHITE, GOLD))
    t = (times(s, "merry", *P["merry"]) or [394.1])[0]
    scene(t - 0.1, 409.9, merry, (20, 0, 30))
    scene(436.2, C.END, moon, (8, 2, 60))
    s.windows = wins
