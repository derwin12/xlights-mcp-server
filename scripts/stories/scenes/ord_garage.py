"""Alex Warren 'Ordinary' - Matrix Garage Right (66x44): THE COMPLETE STORY (the music video plays on the left door).

    python matrix_scenes.py stories/scenes/ord_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

intro: an angel plays the harp, note for note as recorded. verse 1: a faded little town in the rain ('holy' = drops), an hourglass on 'time', then a brush paints the town
back into colour on 'masterpiece'. pre: the two of them walk towards each other. choruses: a cathedral window lights pane
by pane behind them; the vine, the jealous angels on their clouds, the shattering glass and gold dust on single hook
words. verse 2: heaven's gates, a breath of wind, the candle altar, the sculptor's marble. bridge: the gates swing open.
hush: two candles and the dark window. final: every pane blazes and they float up; outro: small against the sunset.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
from ord_common import (COLS, CREAM, GLASS, GOLD, LEAD, P, PERI, ROSE, TEAL, WHITE, WINE, angel_im, backdrop, block_im,  # noqa: E402
                        candle_im, cloud, couple_im, dust, gates_im, glass_im, heart, hourglass_im, paste, put, rgba, shards,
                        steps, times, title, town_im, vine_im)

PREFIX = "ord_garage"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    mid = W / 2

    def say(text, t0, t1, c1=WHITE, c2=GOLD, y=7, x=mid, hop=True):
        key = title(s, text, c1, c2, 2 if len(text) <= 5 else 1)
        if s.size(key)[0] > W - 2:
            key = title(s, text, c1, c2, 1)
        s.show(key, t0, t1, x, y, enter="pop", enter_s=.15, exit="fade", exit_s=.25, z=40,
               hits=c.beats_in(t0 + .3, t1 - .4)[::2] if hop else (), amp=1)

    def pair(a, b, h, x, foot, pose="hands", z=22, every=2, to_foot=None):
        """The couple swaying, a step every `every` beats; to_foot lifts them over the span."""
        st = steps(c, a, b, 1)[::every]
        st = [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]
        for k, (p, q) in enumerate(st):
            im = couple_im(h, k, pose)
            f0 = foot if to_foot is None else foot + (to_foot - foot) * (p - a) / (b - a)
            f1 = foot if to_foot is None else foot + (to_foot - foot) * (q - a) / (b - a)
            x0 = x - im.width / 2
            paste(s, f"pair{h}{pose}{k % 2}", im, p, q, at=(x0, f0 - im.height), to=(x0, f1 - im.height) if to_foot is not None else None, z=z)

    def floor(a, b, col, h=4, z=6):
        put(s, f"floor{W}_{col[0]}{col[1]}{h}", lambda d, im: (d.rectangle([0, H - h, W - 1, H - 1], fill=rgba(col)),
            d.line([(0, H - h), (W - 1, H - h)], fill=rgba(C.dim(CREAM, .7)))), a, b, z=z)

    # ------------------------------------------------------------ intro + verse 1: the faded town, then painted
    a, b = P["intro"][0], P["intro"][1] + .3                          # an angel plays the harp of the record
    backdrop(s, "pre1", a, b, .45, fade_out=.3)
    floor(a, b, (60, 44, 110), 3)
    C.harp(s, 36, 41, 3, 1, a, b, z=20)
    for k in range(0, len(C.RIFF), 3):                                   # her wings beat with every group of three
        t = C.NOTE0 + k * C.NOTE_GAP if k else a
        q = C.NOTE0 + (k + 3) * C.NOTE_GAP if k + 3 < len(C.RIFF) else b
        paste(s, f"harpist{k // 3 % 2}", angel_im(29, k // 3), t, q, at=(35, H - 33 + k // 3 % 2), z=16)
    s.twinkle(a + .6, b - .3, (CREAM, PERI), count=3, z=4)
    a, b = P["intro"][1], P["verse1"][1]
    paint = (times(s, "masterpiece", 8, 30) or [23.6])[0]
    clock = (times(s, "time", 8, 30) or [18.0])[0]
    backdrop(s, "verse1", a, b, .6, fade_in=.6)
    ty = H - 26
    paste(s, "town0", town_im(W, 26, 0), a, paint, at=(0, ty), z=6, fade_in=.6)
    rain = s.drawn("ord_drop", 1, 3, lambda d, im: d.line([(0, 0), (0, 2)], fill=rgba((120, 200, 215))))
    n = int((paint - a - 1) / .3)
    for j in range(n):
        t = a + 1 + j * .3
        x = (j * 23 + 5) % W
        s.pic(rain, t, min(paint, t + 1.1), x, -2, to=(x - 3, H + 1), z=12)
    for t in times(s, "colors", 8, 30)[:1] + times(s, "colours", 8, 30)[:1]:       # the colours run out of it
        dust(s, t, t + 3, 4, W - 4, H - 22, H, n=14, cols=(ROSE, TEAL, GOLD), seed=3)
    seg = (paint - .4 - clock) / 5
    for k in range(5):
        im = hourglass_im(15, 26, k / 5)
        paste(s, f"glass{k}", im, clock + k * seg, clock + (k + 1) * seg, at=(mid - 7, 4), z=26,
              fade_in=.4 if k == 0 else 0, fade_out=.3 if k == 4 else 0)
    n = 8                                                            # a brush sweeps left to right, colour behind it
    full = town_im(W, 26, 1)
    dt = 1.6 / n
    for k in range(1, n + 1):
        im = full.crop((0, 0, round(W * k / n), 26))
        p = paint + (k - 1) * dt
        paste(s, f"townp{k}", im, p, p + dt if k < n else b, at=(0, ty), z=7)
        if k < n:
            paste(s, "town0", town_im(W, 26, 0), p, p + dt, at=(0, ty), z=6)

    def brush(d, im):
        d.line([(10, 0), (5, 9)], fill=rgba((190, 120, 70)), width=2)
        d.rectangle([3, 9, 6, 11], fill=rgba((210, 214, 226)))
        d.polygon([(2, 12), (7, 12), (3, 17)], fill=rgba(ROSE))
    bk = s.drawn("ord_brush", 12, 18, brush)
    s.pic(bk, paint, paint + 1.6, 2, ty + 4, to=(W, ty + 10), z=30)
    s.ring(paint + 1.6, mid, H - 12, GOLD, r=44, width=4, dur=.9, z=14)
    s.twinkle(paint + 1.6, b, (GOLD, WHITE, ROSE), count=6, z=9)

    # ------------------------------------------------------------ pre-chorus: they see each other
    a, b = P["pre1"]
    backdrop(s, "pre1", a, b, .7)
    paste(s, "town1", town_im(W, 26, 1), a, b, at=(0, ty), z=6)
    st = steps(c, a, b, 1)[::2]
    st = [(p, st[i + 1][0] if i + 1 < len(st) else b) for i, (p, _) in enumerate(st)]
    for k, (p, q) in enumerate(st):
        for who, x0, x1 in ((0, 4, mid - 8), (1, W - 5, mid + 8)):
            im = couple_im(24, k, "hands")
            half = im.crop((0, 0, im.width // 2, im.height)) if who == 0 else im.crop((im.width // 2, 0, im.width, im.height))
            u0, u1 = (p - a) / (b - a), (q - a) / (b - a)
            paste(s, f"walk{who}{k % 2}", half, p, q, at=(x0 + (x1 - x0) * u0 - half.width / 2, H - 28), to=(x0 + (x1 - x0) * u1 - half.width / 2, H - 28), z=20)
    look = (times(s, "look", a, b) or [32.8])[0]
    s.show(heart(s, 11, ROSE, WHITE), look, b, mid, 10, enter="pop", exit=None, z=30, hits=c.beats_in(look + .3, b - .3), amp=1)

    # ------------------------------------------------------------ the choruses: the cathedral window
    def cathedral(nm, cols, seed, first=False):
        a, b = P[nm]
        backdrop(s, nm, a, b, .42)
        gw, gh = 40, 42
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            lit = min(1.0, .15 + (p - a) / 5.0) if first else 1.0
            step = min(20, round(lit * 20))
            paste(s, f"win{seed}_{step}_{k % 3}", glass_im(gw, gh, step / 20, k % 3, 6, seed, cols=cols), p, q, at=(mid - gw / 2, 1), z=4)
        floor(a, b, C.dim(COLS[nm][1], .45))
        for sx in (4, W - 9):
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                paste(s, f"cnd{k % 4}", candle_im(16, k), p, q, at=(sx - 1, H - 20), z=12)
        pair(a, b, 24, mid, H - 1, "hands" if first else "close")

    cathedral("ch1a", GLASS, 3, True)
    cathedral("ch1b", (ROSE, PERI, GOLD, CREAM, WINE, TEAL), 5)
    cathedral("ch2a", (PERI, GOLD, TEAL, CREAM, ROSE, GOLD), 7, True)
    cathedral("ch2b", (TEAL, ROSE, CREAM, GOLD, PERI, ROSE), 9)

    def moments(a, b, seed):
        """Hook-word moments over a chorus."""
        for t in times(s, "ordinary", a, b):
            say("ORDINARY", t - .05, t + 1.7, WHITE, GOLD)
        for k, t in enumerate(times(s, "vine", a, b)):
            for g in range(1, 7):
                p = t - 1.2 + g * .3
                paste(s, f"vine{g}", vine_im(W, 18, g / 6, g > 4, .8), p, p + .3 if g < 6 else t + 2.4, at=(0, H - 21), z=26,
                      fade_out=.4 if g == 6 else 0)
        for k, t in enumerate(times(s, "angels", a, b)):
            for j, x in enumerate((9, W - 10)):
                ck = cloud(s, 18)
                s.show(ck, t - .3, t + 3.7, x, 17, enter=("left", "right")[j], exit="fade", enter_s=.5, z=30)
                for i, (p, q) in enumerate(steps(c, t + .2, t + 3.7, 1)):
                    im = angel_im(15, i, (CREAM, ROSE)[j], (GOLD, (150, 84, 50))[j], j == 1)
                    paste(s, f"ang{j}{i % 2}", im, p, q, at=(x - im.width / 2, 1), z=32)
        for t in times(s, "jealous", a, b):
            say("JEALOUS", t, t + 1.5, WHITE, TEAL, y=H * .52)
        for t in times(s, "shatter", a, b):
            shards(s, t, mid, H * .42, 34, seed=seed)
            s.ring(t, mid, H * .42, WHITE, r=40, width=4, dur=.7, z=28)
        for t in times(s, "touch", a, b):
            say("TOUCH", t, t + 1.0, WHITE, ROSE)
        for t in times(s, "dust", a, b):
            dust(s, t - .1, t + 2.6, 4, W - 4, 0, H, n=34, seed=seed, z=34, size=2)
        for t in times(s, "sanctuary", a, b):
            say("SANCTUARY", t, t + 1.7, CREAM, PERI)
    for nm in ("ch1a", "ch1b", "ch2a", "ch2b"):
        moments(*P[nm], seed=len(nm) + ord(nm[2]))

    # ------------------------------------------------------------ verse 2: gates, breath, altar, sculptor
    a, b = P["verse2"]
    brth = (times(s, "breathe", a, b) or [83.0])[0]
    altar = (times(s, "altar", a, b) or [88.0])[0] - .4
    sculpt = (times(s, "sculptor", a, b) or [90.5])[0] - .3
    backdrop(s, "verse2", a, altar, .7)
    for k in range(3):
        s.pic(cloud(s, 22), a, altar, 8 + k * 25, H - 5, to=(14 + k * 25, H - 5), z=12)
    paste(s, "gates0", gates_im(38, 38, 0), a, brth, at=(mid - 19, 3), z=8, fade_in=.6)
    s.twinkle(a, altar, (CREAM, PERI), count=6, z=3)
    for g in range(3):                                               # the gates open a crack on the breath
        p = brth + g * .3
        paste(s, f"gatesb{g}", gates_im(38, 38, .1 + .1 * g), p, p + .3 if g < 2 else altar, at=(mid - 19, 3), z=8)
    wind = s.drawn("ord_wind", 16, 5, lambda d, im: (d.line([(0, 2), (12, 2)], fill=rgba(CREAM)), d.arc([10, 0, 14, 3], 270, 90, fill=rgba(CREAM)),
                                                     d.line([(4, 4), (15, 4)], fill=rgba(PERI))))
    for j in range(6):
        t = brth + j * .7
        if t < altar - .3:
            s.pic(wind, t, min(altar, t + 1.5), -9, 10 + (j * 11) % 24, to=(W + 9, 8 + (j * 11) % 24), z=20)
    backdrop(s, "hush", altar, sculpt, .8)
    floor(altar, sculpt, C.dim(WINE, .8), 8)
    for k, (p, q) in enumerate(steps(c, altar, sculpt, 2)):
        for j in range(7):
            ch = (12, 17, 22, 27, 22, 17, 12)[j]
            paste(s, f"alt{ch}_{(k + j) % 4}", candle_im(ch, k + j, w=5), p, q, at=(3 + j * 9 - 2, H - 7 - ch), z=12)
    backdrop(s, "verse2", sculpt, b, .55)
    floor(sculpt, b, (70, 60, 100), 5)
    seg = (b - sculpt) / 6
    for k in range(6):
        p = sculpt + k * seg
        paste(s, f"stone{k}", block_im(30, 32, k), p, p + seg, at=(mid - 15, H - 37), z=14)
        if k:
            s.burst(p, p + .4, (WHITE, CREAM), n=6, at=(mid, H - 20), z=20)

        def chisel(d, im):
            d.line([(0, 0), (8, 8)], fill=rgba((210, 214, 226)), width=2)
            d.rectangle([0, 0, 3, 3], fill=rgba((190, 120, 70)))
        if k < 5:
            s.pic(s.drawn("ord_chisel", 10, 10, chisel), p, p + seg, mid - 24, 7, to=(mid - 18, 12), z=22)

    # ------------------------------------------------------------ bridge: the gates swing open onto the light
    a, b = P["bridge"]
    backdrop(s, "bridge", a, b, .75)
    st = steps(c, a, b, 1)
    for k, (p, q) in enumerate(st):
        o = min(1.0, .15 + .85 * k / max(1, len(st) * .55))
        g = round(o * 8)
        paste(s, f"gate{g}", gates_im(46, 42, g / 8), p, q, at=(mid - 23, 1), z=8)
        for j, x in enumerate((9, W - 10)):
            y = 6 + (1 if (k // 2 + j) % 2 else 0)
            im = angel_im(17, k // 2 + j, (CREAM, ROSE)[j], (GOLD, (150, 84, 50))[j], j == 1)
            paste(s, f"bang{j}{(k // 2 + j) % 2}", im, p, q, at=(x - im.width / 2, y), z=24)
    for x in (9, W - 10, mid - 14, mid + 14):
        s.pic(cloud(s, 22), a, b, x, H - 4, z=26)
    for x in (9, W - 10):
        s.pic(cloud(s, 18), a, b, x, 26, z=23)
    m = a + (b - a) * .5
    pair(m, b, 22, mid, H - 3, "hands", z=22)
    for t in c.bars_in(a, b - 1)[::2]:
        s.ring(t, mid, 22, (255, 244, 200), r=46, width=4, dur=1.0, z=6)
    for t in times(s, "heaven", a, b)[:2]:
        say("HEAVEN", t, t + 1.8, WHITE, GOLD, y=6)

    # ------------------------------------------------------------ hush: two candles, the window dark behind
    a, b = P["hush"]
    backdrop(s, "hush", a, b, .55)
    bars = [a] + c.bars_in(a + .5, b - .5) + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        lit = round(8 * k / max(1, len(bars) - 2))
        paste(s, f"hwin{lit}_{k % 3}", glass_im(40, 42, lit / 10, k, 6, 11, base=.16), p, q, at=(mid - 20, 1), z=4)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        for j, x in enumerate((3, W - 13)):
            paste(s, f"hcnd{(k + 2 * j) % 4}", candle_im(28, k + 2 * j, w=8), p, q, at=(x, H - 32), z=12)
    floor(a, b, C.dim(WINE, .6))
    pair(a, b, 24, mid, H - 1, "close", every=4)
    for t in times(s, "ordinary", a, b):
        say("ORDINARY", t - .05, t + 1.9, CREAM, ROSE, hop=False)
    for t in times(s, "angels", a, b):
        for j, x in enumerate((13, W - 14)):
            im = angel_im(13, j, (C.dim(CREAM, .8), C.dim(ROSE, .9))[j], flip=j == 1)
            paste(s, f"hang{j}", im, t, t + 3.5, at=(x - im.width / 2, 1), z=30, fade_in=.5, fade_out=.6)

    # ------------------------------------------------------------ final: all the glass blazes, they float up
    a, b = P["final"]
    backdrop(s, "final", a, b, .8)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"fwin{k % 6}", glass_im(W, H, 1, k % 6, 7, 13, arch=False), p, q, z=4)
    halo = s.drawn("ord_halo", 38, 38, lambda d, im: (d.ellipse([0, 0, 37, 37], fill=rgba(LEAD)), d.ellipse([1, 1, 36, 36], fill=rgba((200, 90, 80))),
                                                    d.ellipse([5, 5, 32, 32], fill=rgba((240, 140, 80))), d.ellipse([10, 10, 27, 27], fill=rgba((255, 200, 110)))))
    s.pic(halo, a, b, mid, H - 16, to=(mid, 20), z=8)
    pair(a, b, 26, mid, H - 1, "close", to_foot=H - 9)
    moments(a, b, 21)
    for k, t in enumerate(c.bars_in(a, b - .8)):
        s.ring(t, mid, 22, (WHITE, GOLD, ROSE, PERI)[k % 4], r=52, width=4, dur=.8, z=10)

    # ------------------------------------------------------------ outro: tiny in the sunset sky
    a, b = P["outro"]
    s.pic(C.sky(s, *C.SKIES["outro"], .9, sun=(round(mid), H - 10, 9, GOLD)), a, b, mid, H / 2, z=1, fade_out=1.2)
    im = couple_im(14, 0, "hands")
    paste(s, "tiny", im, a, b, at=(mid - im.width / 2, 14), to=(mid - im.width / 2, 6), z=20, fade_out=1.0)
    s.windows = [(0.0, c.duration)]
