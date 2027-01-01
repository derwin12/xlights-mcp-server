"""*NSYNC 'Merry Christmas, Happy Holidays' - Matrix - 1L / Matrix - 2R (48x32) while their singer is quiet.

    python matrix_scenes.py stories/scenes/nsy_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/nsy_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

The faces follow the singers (set_faces --spans): JC (NSYNCJC) on 1L, Justin (NSYNCJustin) on 2R, both in the group
parts. These scenes fill each matrix while its singer is quiet:
  1L intro (Justin alone)              a wreath on a red front door in the snow
  1L verse 2 / pre 2 (Justin)          the living room: bells swing on the beats, then the presents appear under the
                                       tree one per beat from 'gifts', a heart on 'family'
  2R verse 1 / pre 1 (JC)              a frosty window over the fireplace: snow falls outside, the stocking drops onto
                                       the mantel on 'stocking', the sleigh passes the window on 'santa', a gift lands
                                       on the hearth on 'gifts'
  2R bridge (JC)                       a starry night: a big heart on 'love', fireworks on 'celebrate'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nsy_common import AMBER, LIME, SCARLET, SNOW, WHITE, XGREEN, art, fit, sky, snowfield, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix - 2R"


MODEL = model_arg()
PREFIX = "nsy_mx_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
SPANS = {"Matrix - 1L": [(0.3, 9.9), (92.2, 127.6)], "Matrix - 2R": [(23.6, 59.4), (166.0, 183.8)]}


def door(s, W, H):
    def draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(240, 236, 226, 255))                     # snowy siding
        for y in range(2, H, 3):
            d.line([(0, y), (W - 1, y)], fill=(210, 205, 195, 255))
        d.rectangle([W // 2 - 9, 2, W // 2 + 8, H - 1], fill=(200, 20, 30, 255))          # red door
        d.rectangle([W // 2 - 10, 1, W // 2 + 9, 2], fill=(120, 76, 44, 255))
        for y0 in (5, 17):
            d.rectangle([W // 2 - 7, y0, W // 2 - 1, y0 + 8], outline=(150, 10, 20, 255))
            d.rectangle([W // 2 + 1, y0, W // 2 + 6, y0 + 8], outline=(150, 10, 20, 255))
        d.point((W // 2 + 6, 18), fill=AMBER + (255,))                                    # knob
    return s.drawn(f"nsy_door{W}x{H}", W, H, draw)


def room(s, W, H):
    def draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(120, 20, 24, 255))                       # red wallpaper
        for x in range(2, W, 6):
            d.line([(x, 0), (x, H - 6)], fill=(140, 30, 34, 255))
        d.rectangle([0, H - 5, W - 1, H - 1], fill=(110, 70, 40, 255))                   # floor
    return s.drawn(f"nsy_room{W}x{H}", W, H, draw)


def hearth(s, W, H):
    def draw(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(30, 80, 50, 255))                        # green wall
        d.rectangle([W // 2 - 9, 2, W // 2 + 8, 12], fill=(30, 50, 110, 255))           # the window
        d.rectangle([W // 2 - 9, 2, W // 2 + 8, 12], outline=SNOW + (255,))
        d.line([(W // 2, 2), (W // 2, 12)], fill=SNOW + (255,))
        d.line([(W // 2 - 9, 7), (W // 2 + 8, 7)], fill=SNOW + (255,))
        d.rectangle([4, 16, W - 5, 17], fill=(130, 84, 48, 255))                         # mantel
        d.rectangle([8, 18, W - 9, H - 1], fill=(120, 40, 30, 255))                      # brick
        d.rectangle([W // 2 - 7, 21, W // 2 + 6, H - 1], fill=(20, 8, 6, 255))
        for x in range(W // 2 - 6, W // 2 + 6):
            top = H - 2 - (3 + (x * 7) % 4)
            d.line([(x, top), (x, H - 2)], fill=(250, 150, 30, 255))
            d.point((x, H - 2), fill=(255, 230, 120, 255))
    return s.drawn(f"nsy_hearth{W}x{H}", W, H, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    if MODEL == "Matrix - 1L":
        a, b = SPANS[MODEL][0]
        s.pic(door(s, W, H), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.3, z=10)
        s.show(fit(s, "wreath", 14), a + 0.8, b, W / 2, 11, enter="pop", exit="fade", z=12)
        s.pic(snowfield(s, "nsy_xsnow", rows=4), a, b, W / 2, H - 2, fade_in=0.5, fade_out=0.3, z=13)
        s.snow(a, b, count=6, speed=8, z=14)
        wins.append((a, b))

        a, b = SPANS[MODEL][1]
        s.pic(room(s, W, H), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=10)
        tree = fit(s, "tree", 22)
        tw, th = s.size(tree)
        s.pic(tree, a, b, 15, H - 5 - th / 2, fade_in=0.3, fade_out=0.3, z=11)
        g0 = (times(s, "gift", a, b) or [b - 7])[0]
        fam = (times(s, "family", a, b) or [b - 2])[0]
        bl = art(s, "bells", 1)
        beats = [a + 0.3] + c.beats_in(a + 0.5, g0 - 1.0) + [g0 - 0.8]
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(bl, p, q, 36 + (1 if j % 2 else -1), 9, fade_in=0.3 if j == 0 else 0,
                  fade_out=0.3 if q == beats[-1] else 0, z=12)
        xs = [6, 26, 12, 32, 20, 38]
        for k, t in enumerate(c.beats_in(g0 - 0.1, fam - 0.2)[:6]):
            g = art(s, ("gift", "gift2", "gift3")[k % 3], 1)
            gw, gh = s.size(g)
            s.show(g, t, b - 0.3, xs[k], H - 5 - gh / 2, enter="pop", exit="fade", z=13 + k)
        s.show(art(s, "heart", 1), fam, b - 0.2, 36, 9, enter="pop", exit="fade", z=20)
        wins.append((a, b))
    else:
        a, b = SPANS[MODEL][0]
        s.pic(hearth(s, W, H), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=10)
        for k in range(int((b - a) / 1.5)):                                              # snow outside the window
            t0 = a + k * 1.5
            x = W // 2 - 7 + (k * 5) % 15
            s.glide(s.drawn("nsy_xdot", 1, 1, lambda d, im: d.point((0, 0), fill=SNOW + (255,))),
                    [(t0, x, 3), (t0 + 1.4, x + 1, 11)], z=11)
        for t in times(s, "stocking", a, b)[:1]:
            sk = art(s, "stocking", 1)
            _, sh = s.size(sk)
            s.glide(sk, [(t - 0.1, 10, -sh), (t + 0.3, 10, 18 + sh / 2)], z=13)
            s.pic(sk, t + 0.3, b - 0.4, 10, 18 + sh / 2, fade_out=0.3, z=13)
        for t in times(s, "santa", a, b)[:1]:
            sm = s.drawn("nsy_xsleigh", 6, 2, lambda d, im: (d.rectangle([0, 0, 2, 1], fill=SCARLET + (255,)),
                                                            d.line([(3, 0), (5, 0)], fill=(140, 90, 50, 255))))
            s.glide(sm, [(t - 0.2, W // 2 - 10, 5), (t + 1.6, W // 2 + 10, 3)], z=12)
        for t in times(s, "gift", a, b)[:1]:
            g = art(s, "gift", 1)
            gw, gh = s.size(g)
            s.glide(g, [(t - 0.1, W - 9, -gh), (t + 0.35, W - 9, 15 - gh / 2)], z=14)
            s.pic(g, t + 0.35, b - 0.4, W - 9, 15 - gh / 2, fade_out=0.3, z=14)
        wins.append((a, b))

        a, b = SPANS[MODEL][1]
        s.pic(sky(s, "nsy_xnight", (8, 12, 50), (30, 50, 120)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4,
              z=10)
        s.twinkle(a, b, (WHITE, AMBER), count=10, steps=30, z=11)
        for t in times(s, "love", a, b)[:1]:
            s.show(fit(s, "heart", 16), t, min(b - 0.2, t + 3.0), W / 2, H / 2, enter="pop", exit="fade", z=14)
        for t in times(s, "celebrat", a, b):
            for j, (col, x, y) in enumerate(((SCARLET, 12, 10), (XGREEN, 34, 8), (AMBER, 24, 14), (LIME, 38, 18))):
                s.ring(t + 0.4 * j, x, y, col, r=10, width=1, dur=0.7, z=15)
        wins.append((a, b))
    s.windows = wins
