"""Chicken Techno - Matrix - 2R and Matrix - 1L (48x32 each; one file, the story picks by model).

    python matrix_scenes.py stories/scenes/chicken_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ
    python matrix_scenes.py stories/scenes/chicken_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --out SEQ

2R - the hen house: a coop with three round windows; on every cluck a head pops out of one of them (hen, chick or
  rooster's comb), never the same window twice running; the drops add rave beams sweeping the coop roof, the breaks
  turn the lights off (a moon, the windows glow); the outro hangs a wreath on the coop door, snow.
1L - the laying hen: she sits on a straw basket; every cluck in the drops lays an egg that rolls into the row at
  the front - the row fills up, then the eggs turn disco colours on the last drop; the breaks: she sleeps (Zz);
  the outro: a basket of Christmas eggs (red / green / gold) and her Santa hat.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import (BREAKS, BUILDS, CHICK, CYAN, DEEP, DROPS, GOLD, GREEN, MAGENTA, NIGHT,  # noqa: E402
                            OUTRO, RED, STRAW, WHITE, art, clucks, rnd)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "chicken_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())
W, H, CX = 48, 32, 24


def coop(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0)

    def draw_coop(d, im):
        d.polygon([(0, 9), (20, 0), (40, 9)], fill=(120, 20, 15, 255))           # roof
        d.rectangle([2, 9, 38, 26], fill=(170, 110, 55, 255))                   # wooden walls
        for y in range(11, 26, 3):
            d.line([(2, y), (38, y)], fill=(130, 80, 35, 255))
        for x in (9, 20, 31):                                                    # three round windows
            d.ellipse([x - 4, 12, x + 4, 20], fill=(25, 15, 8, 255), outline=(240, 240, 240, 255))
        d.rectangle([16, 22, 24, 26], fill=(60, 35, 15, 255))                   # little ramp door
        d.line([(24, 26), (30, 30)], fill=(150, 100, 50, 255), width=2)         # ramp
    ck = s.drawn("ck_coop", 41, 31, draw_coop)
    cy = H - 16
    s.pic(ck, 0.3, end, CX, cy, fade_in=1.0, fade_out=1.0, z=10)
    wins = [(CX - 20 + 9, cy - 15 + 16), (CX - 20 + 20, cy - 15 + 16), (CX - 20 + 31, cy - 15 + 16)]
    heads = ("henhead", "chickhead", "henhead")
    last = -1
    for n, t in enumerate(clucks(s, 0, OUTRO[0])):
        w = int(rnd(t, 4) * 3)
        if w == last:
            w = (w + 1) % 3
        last = w
        x, y = wins[w]
        key = art(s, heads[(n + w) % 3], flip=w == 0)
        s.pic(key, t, t + 0.08, x, y + 2, to=(x, y), z=20)
        s.pic(key, t + 0.08, t + 0.35, x, y, z=20)
        s.pic(key, t + 0.35, t + 0.45, x, y, to=(x, y + 3), z=20)
    for a, b in DROPS:
        for j, t in enumerate(c.bars_in(a, b)):
            s.sweep(t, t + 0.8, (MAGENTA, CYAN)[j % 2], side=("left", "right")[j % 2], band=(0.0, 0.3), z=5)
    for a, b in BREAKS:
        s.wash(a, b, (6, 8, 40), z=1, fade_in=0.3, fade_out=0.3)
        moon = s.drawn("ck_moon2r", 5, 5, lambda d, im: d.ellipse([0, 0, 4, 4], fill=(250, 245, 210, 255)))
        s.pic(moon, a, b, W - 4, 4, fade_in=0.3, fade_out=0.3, z=4)
        glow = s.drawn("ck_winglow", 7, 7, lambda d, im: d.ellipse([0, 0, 6, 6], fill=(255, 200, 80, 255)))
        for x, y in wins:
            s.pic(glow, a, b, x, y, fade_in=0.3, fade_out=0.3, z=12)
    a = OUTRO[0]

    def draw_wreath(d, im):
        d.ellipse([0, 0, 8, 8], outline=(20, 160, 50, 255), width=2)
        d.point((4, 8), fill=(230, 20, 20, 255))
        d.point((1, 2), fill=(230, 20, 20, 255))
        d.point((7, 2), fill=(230, 20, 20, 255))
    s.show(s.drawn("ck_wreath", 9, 9, draw_wreath), a, end, CX, cy - 15 + 6, enter="pop", exit="fade", exit_s=1.0,
           z=22)
    s.snow(a, end, count=6, speed=10, z=30)
    s.windows = [(0.0, end)]


def layer(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0)
    basket = s.drawn("ck_basket", 20, 6, lambda d, im: [
        d.rectangle([0, 0, 19, 5], fill=(170, 120, 50, 255)),
        [d.line([(x, 0), (x, 5)], fill=(120, 80, 30, 255)) for x in range(1, 20, 3)],
        d.line([(0, 0), (19, 0)], fill=STRAW + (255,))])
    by = H - 4                       # basket centre; she sits IN it (basket drawn over her feet)
    s.pic(basket, 0.3, end, CX, by, fade_in=1.0, fade_out=1.0, z=21)
    henb = art(s, "hen", 2)
    hy = by - 3 - 14 + 5
    sleeping = [(a, b) for a, b in BREAKS]
    marks = sorted([0.3, end] + [t for ab in sleeping for t in ab])
    for p, q in zip(marks, marks[1:]):
        asleep = any(abs(p - a) < 0.01 for a, _ in sleeping)
        hits = [] if asleep else clucks(s, p + 0.1, q)
        s.hold(henb, p, q, CX, hy, hits=hits, amp=2, fade_in=1.0 if p == 0.3 else 0,
               fade_out=1.0 if q == end else 0, z=20)
        if asleep:
            for i, t in enumerate(c.beats_in(p, q)[::2]):
                s.pic(s.word("Z", WHITE), t, t + 0.8, CX + 13 + i, 9, to=(CX + 17 + i, 3), z=24)
    # the egg row along the front: each cluck in a drop lays one, it rolls out to its slot
    slots = [3, 8, 45, 40, 13, 35]   # beside the basket, outside in
    all_clucks = [t for a, b in DROPS for t in clucks(s, a, b - 0.3)]
    rows = [all_clucks[i:i + len(slots)] for i in range(0, len(all_clucks), len(slots))]
    disco = [art(s, "egg", recolor={"C": col, "c": col}) for col in (MAGENTA, CYAN, CHICK, WHITE)]
    egg = art(s, "egg")
    for r, row in enumerate(rows):
        clear = rows[r + 1][0] if r + 1 < len(rows) else OUTRO[0]   # the row is collected when the next one starts
        for i, t in enumerate(row):
            x = slots[i]
            land = t + 0.7
            s.glide(egg, [(t, CX, by - 2), (t + 0.3, CX + (-6 if x < CX else 6), H - 3), (land, x, H - 3)], z=22)
            if t >= DROPS[-1][0]:            # last drop: the eggs flash rave colours, one step per 0.3 s
                u, j = land, i
                while u < clear - 0.05:
                    s.pic(disco[j % 4], u, min(u + 0.3, clear), x, H - 3, z=22)
                    u += 0.3
                    j += 1
            else:
                s.pic(egg, land, clear, x, H - 3, fade_out=0.3, z=22)
    for a, b in DROPS:
        s.ring(a, CX, hy, WHITE, r=30, width=2, dur=0.5)
    a = OUTRO[0]
    for i, col in enumerate((RED, GREEN, GOLD, RED, GREEN)):
        s.show(art(s, "egg", recolor={"C": col, "c": tuple(v // 2 for v in col)}), a + 0.3 + i * 0.25, end,
               (3, 8, 13, 40, 45)[i], H - 3, enter="top", exit="fade", exit_s=1.0, z=21)
    s.show(art(s, "santa"), a + 0.3, end, CX + 4, 3, enter="top", exit="fade", exit_s=1.0, z=23)
    s.twinkle(a, end, (RED, GREEN, GOLD), count=8, z=4)
    s.windows = [(0.0, end)]


def build(s):
    if "1L" in model_arg():
        layer(s)
    else:
        coop(s)
