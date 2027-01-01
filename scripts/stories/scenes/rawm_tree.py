"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - the mega trees (--overlay; cut only inside each scene).

    python matrix_scenes.py stories/scenes/rawm_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/rawm_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

The drops: the WHOLE tree is the video's palm grove - an aqua-to-coral sky all the way round, palms hopping on the beat,
the white sound ring pulsing at the front - and the hook chops stand on it as stacked letters RUN, then AWAY. Quieter
moments: a kite climbing (verse 2), the plane taking off (rise 2), the sunset with fireworks (the last run). Objects and
letters at most half the tree wide. The second tree has its own colours (swapped ring / word colours).
"""

import math
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rawm_common as C  # noqa: E402
from rawm_common import (AQUA, FLAM, LEMON, MANGO, P, PALM, VIO, WHITE,  # noqa: E402
                         firework, kite, palm, plane, runaways, sky, sound_ring, steps, times)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "rawm_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    wins = []
    ringc = (FLAM, LEMON, AQUA, VIO) if not TWO else (AQUA, VIO, FLAM, LEMON)
    wc = ((WHITE, AQUA), (LEMON, FLAM)) if not TWO else ((WHITE, FLAM), (AQUA, VIO))

    def stack(text, cols, shade):
        im = s.images[C.vtext(s, text, cols, shade)]
        h = min(H - 4, round(len(text) * H * 0.2))
        big = im.resize((FW - 2, h), Image.NEAREST)
        return s.drawn(f"rawm_stack{text}{W}_{cols[0][0]}-{cols[0][2]}_{shade[0]}", FW - 2, h, lambda d, cv: cv.paste(big, (0, 0)))

    def grove(a, b, top, bot, dim=0.8):
        """Sky all round, palms round the cone hopping on the beat, the sound ring at the front."""
        s.pic(sky(s, top, bot, dim), a, b, X, H / 2, z=1)
        ph = round(H * 0.42)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            for j in range(4):
                x = (j + 0.5) * W / 4 + (W / 8 if TWO else 0)
                x = x % W
                if abs(x - X) < FW / 2 + 2:
                    continue                                   # the front stays clear for the words
                s.pic(palm(s, ph, (1, -1)[j % 2], 0, j % 2 == 1), p, q, x, H - ph / 2 - (1 if k % 2 == 0 else 0), z=8)
            s.pic(sound_ring(s, FW, k, WHITE, ringc[k // 4 % 4]), p, q, X, FW / 2 + 2, z=10)

    # ------------------------------------------------------------ the drops: the palm grove, RUN / AWAY
    for nm in ("drop1", "drop2", "lastrun"):
        a, b = P[nm]
        if nm == "lastrun":
            grove(a, b, (40, 20, 90), (230, 90, 60), 0.75)
        else:
            grove(a, b, (70, 190, 225), (240, 150, 140), 0.8)
        for k, t in enumerate(runaways(s, a, b)):
            nxt = min([u for u in runaways(s, t + 0.1, b)] + [t + 1.8, b])
            m = t + min(0.6, (nxt - t) / 2.5)
            s.show(stack("RUN", wc[0], (FLAM, VIO)[k % 2]), t, m, X, H * 0.58, enter="pop", enter_s=0.08, exit=None, z=30)
            s.show(stack("AWAY", wc[1], (VIO, AQUA)[k % 2]), m, nxt - 0.05, X, H * 0.58, enter="pop", enter_s=0.08, exit=None, z=30)
        for t in c.bars_in(a, b - 0.5)[::2]:
            s.ring(t, X, H * 0.4, WHITE, r=H * 0.7, width=4, dur=0.6, z=12)
        if nm == "lastrun":
            for k, t in enumerate(c.beats_in(a + 0.2, b - 0.6)[::2]):
                col = (FLAM, LEMON, AQUA, PALM, VIO, MANGO)[k % 6]
                x = (X + (k * 11) % W) % W
                for f in range(4):
                    s.pic(firework(s, FW, col, f), t + f * 0.12, t + f * 0.12 + (0.12 if f < 3 else 0.5), x,
                          H * 0.25 + (k % 3) * 4, z=12, fade_out=0.3 if f == 3 else 0)
        wins.append((a, b))

    # ------------------------------------------------------------ intro (the film sample talks): the getaway city
    # user 2026-12-22 (the song is used with GTA 6): generic crime-game touches on the tree in the intro - the neon
    # beachfront all round the cone, a striped neon sunset behind palms, then the wanted level climbing 1 -> 5 stars
    # under red / blue police flashes as the music builds. No game logos, names or characters.
    a, b = 0.3, P["intro"][1]
    m1, m2 = a + (b - a) * 0.36, a + (b - a) * 0.66
    # 1) our own pixel-art take on a dusk getaway picture the user liked (not the picture itself - it is someone
    #    else's art): the two of them sitting on the car's hood, backs to us, watching the city skyline at dusk
    def dusk(d, im):
        hz = round(H * 0.82)
        for y in range(H):
            u = min(1.0, y / hz)
            top, midc, low = (14, 14, 46), (70, 48, 120), (240, 130, 140)
            col = (tuple(round(top[i] + (midc[i] - top[i]) * u / 0.45) for i in range(3)) if u < 0.45 else
                   tuple(round(midc[i] + (low[i] - midc[i]) * (u - 0.45) / 0.55) for i in range(3))) if y < hz else (40, 26, 60)
            d.line([(0, y), (W - 1, y)], fill=col + (255,))
        for j in range(9):                                         # stars
            d.point(((j * 11 + 3) % W, 2 + (j * 7) % round(H * 0.35)), fill=(220, 210, 255, 255))
        sil = (24, 16, 48)
        x, k = 0, 0
        while x < W:                                               # the skyline all round, the front left clear
            bw, bh = 3 + (k * 5) % 4, round(H * (0.05 + ((k * 37) % 9) / 70))
            if abs(x + bw / 2 - X) > 10:
                d.rectangle([x, hz - bh, x + bw - 1, hz], fill=sil + (255,))
                if k % 3 == 0:
                    d.point((x + 1, hz - bh + 2), fill=(250, 200, 120, 255))
            x += bw + 1
            k += 1
        for px, ph, lean in ((X - 12, round(H * 0.3), 1), (X - 9, round(H * 0.24), -1)):   # palms, back left
            pim = C.palm_im(ph, lean, 0, frond=sil, trunk=sil)
            im.paste(pim, (round(px - pim.width / 2) % W, hz - ph + 1), pim)
        fh = max(7, round(H * 0.12))                               # the two of them, backs to us, on the car's hood
        cw, ch = 12, 3
        cy = hz + 1
        d.rounded_rectangle([X - cw / 2, cy - ch, X + cw / 2 - 1, cy + 1], radius=1, fill=sil + (255,))
        for tx in (X - cw / 2 + 1, X + cw / 2 - 2):
            d.point((tx, cy - 1), fill=(255, 60, 90, 255))          # tail lights
        for fx, tall, hair in ((X - 3, 0, True), (X + 3, 1, False)):   # sky shows between them
            hb = cy - ch
            top_y = hb - fh - tall
            d.ellipse([fx - 1, top_y, fx + 1, top_y + 2], fill=sil + (255,))
            d.rectangle([fx - 1, top_y + 3, fx + 1, hb], fill=sil + (255,))
            if hair:
                d.line([(fx - 2, top_y + 1), (fx - 2, top_y + 5)], fill=sil + (255,))
    s.pic(s.drawn(f"rawm_duskpair{W}x{H}", W, H, dusk), a, m1, X, H / 2, z=1, fade_in=1.5)
    s.twinkle(a, m1, (WHITE,), count=4, z=2)

    def sunset(d, im):
        r = FW / 2 + 1
        cx, cy = X, H * 0.4
        for y in range(round(cy - r), round(cy + r) + 1):
            if y > cy + 1 and (y - round(cy)) % 3 == 0:
                continue                                       # the retro stripes cut through the lower half
            u = (y - (cy - r)) / (2 * r)
            col = tuple(round(LEMON[i] * (1 - u) + FLAM[i] * u) for i in range(3))
            half = (max(0.0, r * r - (y - cy) ** 2)) ** 0.5
            d.line([(cx - half, y), (cx + half, y)], fill=col + (255,))
    sun = s.drawn(f"rawm_vsun{W}x{H}", W, H, sunset)
    s.pic(sky(s, (30, 10, 70), (220, 80, 110), 0.7), m1, m2, X, H / 2, z=1)
    s.pic(sun, m1, m2, X, H / 2, z=4, fade_in=0.8)
    ph = round(H * 0.38)
    for k, (p, q) in enumerate(steps(c, m1, m2, 1) if c.beats_in(m1, m2) else [(m1, m2)]):
        for j, x in enumerate((X - FW / 2 - 3, X + FW / 2 + 3, X + W / 2)):
            s.pic(palm(s, ph, (1, -1, 0)[j], k % 2, j == 1, frond=(50, 30, 80), trunk=(40, 24, 60)), p, q, x % W, H - ph / 2, z=8)
    s.pic(sky(s, (10, 6, 30), (40, 20, 60), 0.8), m2, b, X, H / 2, z=1)
    s.pic(C.deco(s, W, round(H * 0.2), 1), m2, b, X, H - H * 0.1, z=6)
    sz = min(FW - 4, round(H / 9))
    marks = [m2 + (b - 0.4 - m2) * k / 5 for k in range(6)]
    for n in range(5):
        p, q = marks[n], (marks[n + 1] if n < 4 else b)
        s.show(C.wanted(s, n + 1, sz, 5, vertical=True), p, q, X, H * 0.4, enter="pop" if n == 0 else None,
               enter_s=0.15, exit=None, z=30)
        s.ring(p, X, H * 0.4 - (5 * (sz + 1)) / 2 + n * (sz + 1) + sz / 2, WHITE, r=FW, width=2, dur=0.4, z=28)
    for k, (p, q) in enumerate(steps(c, marks[2], b, 2)):
        col = C.POLICE_R if k % 2 == 0 else C.POLICE_B
        for x in ((X - FW / 2 - 4) % W, (X + FW / 2 + 4) % W):
            s.pic(s.drawn(f"rawm_flash{H}_{col[0]}", 3, H, lambda d, cv, col=col: d.rectangle([0, 0, 2, H - 1], fill=col + (255,))),
                  p, q, x if k % 4 < 2 else (x + W / 2) % W, H / 2, z=3, fade_out=min(0.1, (q - p) / 2))
    wins.append((a, b))

    # ------------------------------------------------------------ verse 2: the kite climbs
    up = (times(s, "up", *P["verse2"]) or [131.18])[0]
    a, b = up - 0.2, up + 6.0
    s.pic(sky(s, (70, 190, 225), (240, 170, 150), 0.6), a, b, X, H / 2, z=1, fade_in=0.4, fade_out=0.4)
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        u = (p - a) / (b - a)
        kk = kite(s, FW - 4, k)
        s.pic(kk, p, q, X + (1 if k % 2 else -1), H - s.size(kk)[1] / 2 - u * (H - s.size(kk)[1]), z=20)
    wins.append((a, b))

    # ------------------------------------------------------------ rise 2: the plane takes off
    a, b = P["rise2"]
    s.pic(sky(s, (60, 60, 140), (230, 120, 110), 0.7), a, b, X, H / 2, z=1)
    pk = plane(s, FW)
    s.pic(pk.replace(".png", ".png"), a, b, X, H - 4, to=(X, 4), z=20)
    s.burst(b - 0.5, b + 0.3, (WHITE, LEMON), n=10, z=14)
    wins.append((a, b))
    s.windows = sorted(wins)
