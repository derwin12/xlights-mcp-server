"""Pentatonix 'Meet Me Next Christmas' - Matrix - 2R (48x32): Scott's drawn face (PTXScott) sings his lines; the
video's New York fills the gaps (--overlay, s.windows = the gaps).

    python matrix_scenes.py stories/scenes/mmnc_2r.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ

  intro      the skyline at night, the theatre marquee lights up - MEET ME in two tones, bulbs chasing on the beats
  verse 1    the yellow cab drives in and pulls up under the marquee
  pre 1      a letter pops up (short gap)
  verse 2    the city's big tree in the square lights up tier by tier
  pre 2      a mug of cocoa steams in the cold
  chorus 2 / breath / groove   the clock counts to midnight - the hand steps on the bars; on 'holiday' the
             calendar's 25th; the marquee again with NEXT XMAS
  tag / end  a gift, then the star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmnc_common import COAT, GOLDB, PINEG, WHITE, art, skyline, sky, snowfield, times  # noqa: E402

PREFIX = "mmnc_2r"
GAPS = [(2.5, 11.15), (15.9, 24.65), (30.0, 33.95), (54.8, 59.55), (61.2, 69.2), (74.5, 82.8), (91.9, 128.9),
        (147.3, 151.9), (164.55, 167.3)]
NIGHT = ((0, 0, 30), (12, 24, 90))


def marquee(s, key, phase, w=46, h=17):
    cols = [(255, 220, 120), (120, 60, 20)]

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(120, 20, 20, 255))
        d.rectangle([2, 2, w - 3, h - 3], fill=(20, 10, 10, 255))
        for k, (x, y) in enumerate([(x, 0) for x in range(0, w, 2)] + [(x, h - 1) for x in range(0, w, 2)]
                                   + [(0, y) for y in range(2, h - 2, 2)] + [(w - 1, y) for y in range(2, h - 2, 2)]):
            d.point((x, y), fill=cols[(k + phase) % 2] + (255,))
    return s.drawn(f"{key}{phase}", w, h, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    G = dict(enumerate(GAPS))

    def city(a, b, snow=True):
        s.pic(sky(s, "mmnc_2rnight", *NIGHT), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
        s.pic(skyline(s, "mmnc_2rsky", h=16, seed=7), a, b, W / 2, H - 8, fade_in=0.4, fade_out=0.4, z=2)
        if snow:
            s.snow(a, b, count=5, speed=6, z=9)

    def sign(a, b, top, bot, tface, tshade, bface, bshade):
        keys = [marquee(s, "mmnc_2rmq", p) for p in range(2)]
        s.flash(keys, [a] + c.beats_in(a + 0.3, b), W / 2, 9.5, z=4, end=b)
        s.show(s.word(top, tface, font=5, shade=tshade, off=(1, 0)), a + 0.3, b, W / 2, 6, enter="fade",
               exit="fade", enter_s=0.4, z=6)
        s.show(s.word(bot, bface, font=5, shade=bshade, off=(1, 0)), a + 0.6, b, W / 2, 13, enter="fade",
               exit="fade", enter_s=0.4, z=6)

    # intro: the marquee lights up
    a, b = G[0]
    city(a, b)
    sign(a + 0.3, b - 0.2, "MEET ME", "NEXT XMAS", WHITE, COAT, GOLDB, COAT)

    # verse 1: the cab pulls up under the marquee
    a, b = G[1]
    city(a, b)
    sign(a, b - 0.2, "MEET ME", "TONIGHT", WHITE, PINEG, WHITE, COAT)
    cab = art(s, "taxi", 1)
    cw, ch = s.size(cab)
    s.glide(cab, [(a + 0.5, -cw, H - 2 - ch / 2), (a + 3.5, W / 2 + 6, H - 2 - ch / 2), (b - 0.3, W / 2 + 6, H - 2 - ch / 2)],
            z=10)
    s.pic(snowfield(s, "mmnc_2rsnow", rows=3), a, b, W / 2, H - 1.5, fade_in=0.4, fade_out=0.4, z=8)

    # pre 1: a letter
    a, b = G[2]
    city(a, b, snow=False)
    s.show(art(s, "envelope", 2), a + 0.1, b - 0.1, W / 2, H / 2 - 2, enter="pop", exit="fade",
           hits=c.beats_in(a + 0.5, b - 0.5), amp=1, z=10)

    # verse 2: the city's big tree lights up tier by tier
    a, b = G[4]
    city(a, b)
    s.pic(snowfield(s, "mmnc_2rsnow", rows=3), a, b, W / 2, H - 1.5, fade_in=0.4, fade_out=0.4, z=8)
    sm = art(s, "snowman", 2)
    _, smh = s.size(sm)
    s.show(sm, a + 0.2, b - 0.2, W / 2, H - 2 - smh / 2, enter="bottom", exit="fade",
           hits=c.bars_in(a + 1, b - 1), amp=1, z=10)
    for a, b in (G[3],):
        city(a, b)
        tr = art(s, "tree", 2)
        tw_, th = s.size(tr)
        s.pic(tr, a, b, W / 2, H - th / 2, fade_in=0.6, fade_out=0.4, z=5)
        for k, t in enumerate(c.beats_in(a + 0.5, b - 0.5)):
            col = ((255, 220, 120), (226, 20, 30), (54, 206, 236), (255, 255, 255))[k % 4]
            dot = s.drawn(f"mmnc_2rd{k % 4}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
            x = W / 2 + ((k * 5) % 13) - 6
            y = H - th + 6 + (k * 7) % (th - 10)
            s.pic(dot, t, b - 0.2, x, y, fade_out=0.3, z=7)

    # pre 2: cocoa steams in the cold
    a, b = G[5]
    city(a, b)
    s.show(art(s, "cocoa", 2), a + 0.2, b - 0.2, W / 2, H - 10, enter="bottom", exit="fade",
           hits=c.bars_in(a + 1, b - 1), amp=1, z=10)

    # chorus 2 .. groove: the clock to midnight; the calendar on 'holiday'; the marquee once more
    a, b = G[6]
    city(a, b)
    hol = [t for t in times(s, "holiday", a, b)]
    clock_end = hol[0] - 0.2 if hol else b - 6
    ck = art(s, "clock", 2, recolor={"k": "W"})
    s.pic(ck, a + 0.2, clock_end, W / 2, H / 2 - 2, fade_in=0.5, fade_out=0.3, z=10)
    hand = [s.drawn(f"mmnc_2rh{k}", 9, 9, lambda d, im, k=k: d.line(
        [(4, 4), (4 + round(4 * __import__("math").sin(k * 0.785)), 4 - round(4 * __import__("math").cos(k * 0.785)))],
        fill=(226, 20, 30, 255), width=1)) for k in range(8)]
    bars = c.bars_in(a + 0.5, clock_end)
    s.flash(hand, bars, W / 2, H / 2 - 2, z=12, end=clock_end)
    for k, t in enumerate(hol):
        s.show(art(s, "calendar", 2), t - 0.1, t + 3.0, W / 2, H / 2 - 2, enter="top", exit="fade", z=12)
    sign(hol[0] + 3.2 if hol else b - 6, b - 0.2, "MEET ME", "NEXT XMAS", GOLDB, COAT, WHITE, PINEG)

    # tag, end
    a, b = G[7]
    city(a, b, snow=False)
    s.show(art(s, "gift3", 2), a + 0.1, b - 0.1, W / 2, H / 2, enter="pop", exit="fade",
           hits=c.beats_in(a + 0.5, b - 0.5), amp=1, z=10)
    a, b = G[8]
    city(a, b, snow=False)
    s.show(art(s, "star", 2), a + 0.1, b - 0.1, W / 2, H / 2, enter="pop", exit="fade", z=10)
    s.windows = GAPS
