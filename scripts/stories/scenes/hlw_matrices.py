"""'This Is Halloween' - Matrix - 1L / Matrix - 2R (48x32) while their face is quiet.

    python matrix_scenes.py stories/scenes/hlw_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/hlw_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

The faces take turns (set_faces --spans): the skeleton (HalloweenSkull) sings the verses + the outro on 1L, the
jack-o'-lantern (HalloweenPumpkin) the hook runs on 2R; both sing the Pumpkin King part. These scenes fill each
matrix while its face is quiet:
  1L intro             Halloween Town hall under the yellow moon, bats crossing
  1L hook runs         the pumpkin patch: three dark pumpkins light up one by one on the 'halloween's, a ghost drifts
                       behind; toxic-green flash rings on 'scream' (odd runs: the iron gate with ghosts swirling)
  2R intro / verse 1   the graveyard: a coffin under the moon - its lid flies off on 'scream'
  2R verse 2           a giant cobweb fills the window, spiders drop in on the beats from 'spiders'
  2R pre               the moon with Oogie Boogie's shadow in it ('moon')
  2R verse 3           the hanging tree; the witch flies across on 'shadow', the black cat hops on 'fright'
  2R outro             Jack's spiral hill curling up under the moon
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import (GHOST, MOONY, ORANGE, PURPLE, TOXIC, WHITE, art, fit, sky, times)  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix - 2R"


MODEL = model_arg()
PREFIX = "hlw_mx_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
SPANS = {"Matrix - 1L": [(0.3, 14.0), (32.3, 43.0), (62.0, 81.1), (90.4, 95.5), (121.4, 150.0)],
         "Matrix - 2R": [(0.3, 32.3), (43.0, 62.0), (81.1, 90.4), (95.5, 121.4), (170.1, 190.1)]}
NIGHT = ((10, 4, 34), (50, 20, 90))


def grass(s, W):
    def draw(d, im):
        for x in range(W):
            d.line([(x, 1 - (x % 3 == 1)), (x, 3)], fill=((40, 130, 20) if x % 2 else TOXIC) + (255,))
    return s.drawn(f"hlw_xgrass{W}", W, 4, draw)


def cobweb(s, W, H):
    def draw(d, im):
        col = (150, 150, 175, 255)
        cx, cy = W // 2, H // 2
        for k in range(8):
            a = math.pi * k / 4
            d.line([(cx, cy), (cx + round(30 * math.cos(a)), cy + round(30 * math.sin(a)))], fill=col)
        for r in (4, 8, 12, 16):
            pts = [(cx + round(r * 1.4 * math.cos(math.pi * k / 4)), cy + round(r * math.sin(math.pi * k / 4)))
                   for k in range(9)]
            d.line(pts, fill=col)
    return s.drawn(f"hlw_cobweb{W}x{H}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    spans = SPANS[MODEL]

    def back(a, b):
        s.pic(sky(s, "hlw_xnight", *NIGHT), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=10)
        s.twinkle(a, b, (GHOST, MOONY), count=6, steps=30, z=11)

    if MODEL == "Matrix - 1L":
        # intro: town hall under the moon, bats crossing
        a, b = spans[0]
        back(a, b)
        s.show(art(s, "moon", 1), a + 0.3, b, 36, 9, enter="fade", exit="fade", z=12)
        th = fit(s, "townhall", 22)
        tw, thh = s.size(th)
        s.show(th, a + 1.0, b, 16, H - 3 - thh / 2, enter="bottom", exit="fade", z=13)
        s.pic(grass(s, W), a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=14)
        bt = art(s, "bat", 1)
        bw, _ = s.size(bt)
        for j in range(4):
            t0 = a + 3 + j * 2.2
            s.glide(bt, [(t0, W + bw, 6 + 3 * (j % 2)), (t0 + 2.6, -bw, 4 + 3 * (j % 3))], z=15)
        wins.append((a, b))
        # hook runs: the pumpkin patch / the gate with swirling ghosts
        for n, (a, b) in enumerate(spans[1:]):
            back(a, b)
            s.pic(grass(s, W), a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=14)
            hal = times(s, "halloween", a, b)
            if n % 2 == 0:
                gh = art(s, "ghost", 1)
                s.glide(gh, [(a, -8, 10), (b, W + 8, 8)], z=12)
                xs = (10, 24, 38)
                for k, x in enumerate(xs):
                    dark, lit = art(s, "pumpkinD", 1), art(s, "pumpkin", 1)
                    _, ph = s.size(dark)
                    on = hal[k] if k < len(hal) else b
                    s.pic(dark, a + 0.2 + 0.3 * k, on, x, H - 3 - ph / 2, fade_in=0.3, z=15)
                    if on < b:
                        s.pic(lit, on, b, x, H - 3 - ph / 2, fade_out=0.4, z=15)
                        s.ring(on, x, H - 3 - ph / 2, ORANGE, r=10, width=1, dur=0.6, z=16)
                extra = hal[3:]
                for t in extra:
                    s.ring(t, W / 2, H / 2, MOONY, r=26, width=2, dur=0.7, z=16)
            else:
                gate = art(s, "gate", 2)
                gw_, gh_ = s.size(gate)
                s.pic(gate, a, b, W / 2, H - 4 - gh_ / 2, fade_in=0.4, fade_out=0.4, z=13)
                gh = art(s, "ghost", 1)
                pts = []
                for j in range(17):
                    f = j / 16
                    ang = 2 * math.pi * f * max(1.0, (b - a) / 4)
                    pts.append((a + f * (b - a), W / 2 + 16 * math.cos(ang), 11 + 5 * math.sin(ang)))
                s.glide(gh, pts, z=15)
                for t in hal:
                    s.ring(t, W / 2, 11, PURPLE, r=20, width=2, dur=0.6, z=16)
            for t in times(s, "scream", a, b):
                s.ring(t, W / 2, H / 2, TOXIC, r=30, width=3, dur=0.7, z=17)
            wins.append((a, b))
    else:
        # intro / verse 1: the coffin under the moon; the lid flies off on 'scream'
        a, b = spans[0]
        back(a, b)
        s.show(art(s, "moon", 1), a + 0.3, b, 38, 8, enter="fade", exit="fade", z=12)
        s.pic(grass(s, W), a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=14)
        cf = fit(s, "coffin", 12)
        cw, ch = s.size(cf)
        sc = (times(s, "scream", a, b) or [b - 3])[0]
        s.show(cf, a + 0.8, sc, 18, H - 3 - ch / 2, enter="bottom", exit=None, z=13)
        lid = cf
        s.glide(lid, [(sc, 18, H - 3 - ch / 2), (sc + 0.8, 40, -ch)], z=16)
        gh = art(s, "ghost", 1)
        s.glide(gh, [(sc + 0.2, 18, H - 6), (sc + 1.8, 18, 8)], z=15)
        s.pic(gh, sc + 1.8, b, 18, 8, fade_out=0.4, z=15)
        s.ring(sc, 18, H - 8, TOXIC, r=24, width=2, dur=0.7, z=17)
        tb = art(s, "tomb", 1)
        _, tbh = s.size(tb)
        s.show(tb, a + 2.0, b, 34, H - 3 - tbh / 2, enter="bottom", exit="fade", z=13)
        wins.append((a, b))
        # verse 2: the cobweb and dropping spiders
        a, b = spans[1]
        back(a, b)
        s.pic(cobweb(s, W, H), a + 0.3, b, W / 2, H / 2, fade_in=0.8, fade_out=0.4, z=12)
        sp0 = (times(s, "spider", a, b) or [a + 8])[0] - 0.2
        for k, t in enumerate(c.beats_in(sp0, b - 1.5)[:5]):
            spd = art(s, "spider", 1)
            _, sh = s.size(spd)
            x = (10, 38, 24, 16, 32)[k]
            y = (10, 12, 16, 22, 20)[k]
            s.glide(spd, [(t, x, -sh), (t + 0.4, x, y)], z=14 + k)
            s.pic(spd, t + 0.4, b - 0.2, x, y, fade_out=0.4, z=14 + k)
        wins.append((a, b))
        # pre: Oogie's moon
        a, b = spans[2]
        back(a, b)
        mo = (times(s, "moon", a, b) or [a + 4])[0]
        s.show(fit(s, "oogie", 22), a + 0.3, b, W / 2, H / 2, enter="fade", exit="fade", z=13)
        s.ring(mo, W / 2, H / 2, MOONY, r=30, width=2, dur=0.8, z=14)
        wins.append((a, b))
        # verse 3: the hanging tree, the witch on 'shadow', the cat on 'fright'
        a, b = spans[3]
        back(a, b)
        s.pic(grass(s, W), a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=14)
        tr = fit(s, "tree", 22)
        trw, trh = s.size(tr)
        s.show(tr, a + 0.3, b, 14, H - 3 - trh / 2, enter="fade", exit="fade", z=12)
        s.show(art(s, "moon", 1), a + 0.3, b, 38, 8, enter="fade", exit="fade", z=11)
        fr = (times(s, "fright", a, b) or [b - 4])[0]
        ct = art(s, "cat", 1)
        _, cth = s.size(ct)
        s.show(ct, a + 1.0, b, 36, H - 3 - cth / 2, enter="right", exit="fade", hits=[fr], amp=5, z=15)
        for t in times(s, "shadow", a, b)[:1]:
            wt = art(s, "witch", 1)
            ww, _ = s.size(wt)
            s.glide(wt, [(t - 0.3, W + ww, 6), (t + 2.5, -ww, 10)], z=16)
        wins.append((a, b))
        # outro: the spiral hill under the moon
        a, b = spans[4]
        b = min(b, c.duration - 0.1)
        back(a, b)
        hl = fit(s, "hill", 44)
        hw, hh = s.size(hl)
        s.show(hl, a + 0.5, b, W / 2, H - hh / 2, enter="bottom", exit="fade", exit_s=1.2, z=13)
        s.show(art(s, "moon", 1), a + 1.5, b, 10, 8, enter="fade", exit="fade", exit_s=1.2, z=12)
        wins.append((a, b))
    _ = WHITE
    s.windows = wins
