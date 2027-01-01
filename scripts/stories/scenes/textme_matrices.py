"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - Matrix - 1L / Matrix - 2R (48x32) between the faces.

    python matrix_scenes.py stories/scenes/textme_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/textme_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

The faces hop with the duet (set_faces --spans: her KristenDoll on 1L, his SNCGuy on 2R); these scenes fill each
matrix while its singer is quiet, echoing the video's two rooms:
  2R (before he sings, 0-44 s): her corner - the green armchair by the snowy window and the lit tree, candles on the
      side table, she curls up with her phone; bubbles rise from it on her lines; a heart on 'merry'
  2R (her 'tweet' line): his phone on the sofa arm, buzzing
  1L (his verse, 44-69 s): his side - the white sofa under three gold records, he texts back, green bubbles rise,
      stars / gifts / hearts pop up for the 'right picture'
  1L (his 'snap' line): her phone lighting up on the chair
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from textme_common import (GOLD, RED, ROOM_BOT, ROOM_TOP, WHITE, WIN_BOT, WIN_TOP, art, flicker, sky,  # noqa: E402
                           snowfall, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix - 2R"


MODEL = model_arg()
PREFIX = "textme_mx_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
SPANS = {"Matrix - 2R": [(0.4, 44.0), (102.45, 105.85)], "Matrix - 1L": [(44.4, 69.0), (105.85, 108.9)]}


def phrase_starts(s, a, b, gap=1.2):
    out = []
    for w, t, _ in s.cues.words:
        if a <= t < b and (not out or t - out[-1] > gap):
            out.append(t)
    return out


def her_corner(s, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "tm_mx2r", ROOM_TOP, ROOM_BOT), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.25, z=1)
    win = sky(s, "tm_mxwin", WIN_TOP, WIN_BOT, 12, 12)
    s.pic(win, a, b, 9, 9, fade_in=1.0, fade_out=0.25, z=3)
    snowfall(s, a + 1, b - 0.5, 4, 14, n=3, top=3, bottom=15, seed=31, z=4)
    frame = s.drawn("tm_mxframe", 14, 14, lambda d, im: (d.rectangle([0, 0, 13, 13], outline=(120, 70, 30, 255)),
                                                       d.line([(7, 0), (7, 13)], fill=(120, 70, 30, 255)),
                                                       d.line([(0, 7), (13, 7)], fill=(120, 70, 30, 255))))
    s.pic(frame, a, b, 9, 9, fade_in=1.0, fade_out=0.25, z=5)

    def chair(d, im):
        g, gd = (40, 120, 50, 255), (20, 80, 30, 255)
        d.rectangle([2, 0, 17, 8], fill=g)              # back
        d.rectangle([0, 6, 3, 15], fill=gd)             # arms
        d.rectangle([16, 6, 19, 15], fill=gd)
        d.rectangle([3, 9, 16, 13], fill=g)             # seat
        d.line([(2, 15), (2, 16)], fill=(60, 30, 10, 255))
        d.line([(17, 15), (17, 16)], fill=(60, 30, 10, 255))
    s.pic(s.drawn("tm_chair", 20, 17, chair), a, b, 24, H - 8.5, fade_in=1.0, fade_out=0.25, z=6)
    girl = art(s, "girl")
    s.show(girl, a + 1.0, b, 24, H - 13, enter="fade", enter_s=0.6, exit="fade", exit_s=0.25,
           hits=s.cues.bars_in(a + 2, b - 0.5)[::2], amp=1, z=8)
    xt = art(s, "xtree", 2)
    s.pic(xt, a, b, W - 6, H - 9, fade_in=1.0, fade_out=0.25, z=4)
    s.twinkle(a + 1, b, (RED, GOLD, WHITE, (40, 120, 255)), count=4, z=7)
    c1, c2 = art(s, "candle"), art(s, "candle2")
    flicker(s, [c1, c2], a + 0.8, b, 4, H - 6, z=9, every=0.3)
    for k, t in enumerate(phrase_starts(s, a, b)):
        s.glide(art(s, "bub_l"), [(t, 30, H - 14), (t + 2.2, 30 + (k % 3) * 2, -3)], z=20)
    for t in times(s, "merry", a, b):
        s.show(art(s, "heart", 2), t, t + 1.2, 36, 8, enter="pop", enter_s=0.15, exit="fade", exit_s=0.3, z=24)


def his_sofa(s, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "tm_mx1l", (30, 26, 40), (90, 80, 100)), a, b, W / 2, H / 2, fade_in=0.25, fade_out=0.25, z=1)
    rec = s.drawn("tm_mxrec", 7, 9, lambda d, im: (d.rectangle([0, 0, 6, 8], fill=(20, 18, 24, 255)),
                                                   d.ellipse([1, 2, 5, 6], fill=(255, 200, 40, 255)),
                                                   d.point((3, 4), fill=(60, 40, 10, 255))))
    for x in (12, 24, 36):
        s.pic(rec, a, b, x, 6, fade_in=0.25, fade_out=0.25, z=3)

    def sofa(d, im):
        w, wd = (240, 240, 245, 255), (200, 200, 210, 255)
        d.rectangle([3, 0, 30, 6], fill=w)
        d.rectangle([0, 4, 4, 12], fill=wd)
        d.rectangle([29, 4, 33, 12], fill=wd)
        d.rectangle([4, 7, 29, 11], fill=w)
        d.point((15, 3), fill=(230, 20, 30, 255))                # a red cushion
        d.rectangle([14, 2, 17, 5], fill=(230, 20, 30, 255))
    s.pic(s.drawn("tm_sofa", 34, 13, sofa), a, b, W / 2, H - 6.5, fade_in=0.25, fade_out=0.25, z=5)
    guy = art(s, "guy")
    s.show(guy, a + 0.3, b, W / 2 + 6, H - 12, enter="fade", enter_s=0.4, exit="fade", exit_s=0.25,
           hits=s.cues.bars_in(a + 1, b - 0.5)[::2], amp=1, z=8)
    for k, t in enumerate(phrase_starts(s, a, b)):
        s.glide(art(s, "bub_r"), [(t, W / 2 - 4, H - 14), (t + 2.2, W / 2 - 6 - (k % 3) * 2, -3)], z=20)
    icons = ["star", "box", "heart", "box_g"]
    for k, t in enumerate(times(s, "emoji", a, b) + times(s, "lol", a, b) + times(s, "naughty", a, b)):
        s.show(art(s, icons[k % 4]), t, t + 1.2, 8, 16, enter="pop", enter_s=0.15, exit="fade", exit_s=0.3, z=24)


def buzzing_phone(s, a, b, x, y):
    s.wash(a, b, (20, 12, 30), z=0, fade_in=0.2, fade_out=0.2)
    s.show(art(s, "phone_msg", 2), a, b, x, y, enter="pop", enter_s=0.1, exit="fade", exit_s=0.2,
           hits=s.cues.beats_in(a + 0.1, b - 0.2), amp=1, z=10)


def build(s):
    spans = SPANS.get(MODEL, SPANS["Matrix - 2R"])
    if MODEL == "Matrix - 1L":
        his_sofa(s, *spans[0])
        buzzing_phone(s, *spans[1], s.W / 2, s.H / 2)
    else:
        her_corner(s, *spans[0])
        buzzing_phone(s, *spans[1], s.W / 2, s.H / 2)
    s.windows = spans
