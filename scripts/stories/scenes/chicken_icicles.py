"""Chicken Techno (2026) - an egg rolls along the eaves (--overlay on Eaves - Icicles, 172x16; user 2026-12-16:
"can we have an egg rolling across the icicles").

    python matrix_scenes.py stories/scenes/chicken_icicles.py SEQ --model "Eaves - Icicles" --size 172x16 --overlay --out SEQ

  drops 1-3   on each drop's first downbeat a white egg rolls the length of the house (left to right, then back),
              a gold band turning round it as it rolls, the icicles dipped to night under it so it reads
  last drop   it rolls in from the right, stops at the middle, wobbles on the clucks, cracks and a yellow
              chick pops out of the shell
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import CHICK, DROPS, GOLD, WHITE, clucks  # noqa: E402

PREFIX = "chicken_icicles"
EW, EH = 5, 13          # drops x rows (the icicles are 16 rows, one drop per column)
NIGHT_ICE = (8, 6, 24)
SHADE = (200, 200, 210)


def _egg_mask():
    """Which pixels of the EW x EH box are egg (a tall oval, a little fuller at the bottom)."""
    rows = []
    for y in range(EH):
        v = (y + 0.5) / EH
        half = (EW / 2) * (1 - ((v - 0.56) / 0.56) ** 2) ** 0.5 if abs(v - 0.56) < 0.56 else 0
        rows.append([abs(x + 0.5 - EW / 2) <= half + 0.35 for x in range(EW)])
    return rows


MASK = _egg_mask()


def egg(s, band, crack=False):
    """The egg with the gold band at column `band` (-1 = none); crack = a dark zigzag across the middle."""
    def draw(d, im):
        for y, row in enumerate(MASK):
            for x, on in enumerate(row):
                if not on:
                    continue
                c = WHITE if x != band else GOLD
                if x == EW - 1 or y >= EH - 2:
                    c = SHADE if x != band else GOLD
                if crack and y == 6 + (x % 2):
                    c = (40, 30, 20)
                d.point((x, y), fill=c + (255,))
    return s.drawn(f"{PREFIX}_egg{band}{'c' if crack else ''}", EW, EH, draw)


def half(s, top):
    """One half of the cracked shell."""
    def draw(d, im):
        ys = range(0, 7) if top else range(7, EH)
        for y in ys:
            for x, on in enumerate(MASK[y]):
                if on:
                    d.point((x, y - (0 if top else 7)), fill=(WHITE if x < EW - 1 else SHADE) + (255,))
    return s.drawn(f"{PREFIX}_half{'T' if top else 'B'}", EW, 7 if top else EH - 7, draw)


def chick(s):
    """A tiny chick: yellow body, orange beak, a dark eye."""
    def draw(d, im):
        d.rectangle([1, 0, 4, 3], fill=CHICK + (255,))          # head
        d.rectangle([0, 3, 5, 8], fill=CHICK + (255,))          # body
        d.point((3, 1), fill=(20, 10, 0, 255))
        d.point((5, 2), fill=(255, 130, 10, 255))
        d.point((6, 2), fill=(255, 130, 10, 255))
    return s.drawn(f"{PREFIX}_chick", 7, 9, draw)


def roll(s, t0, t1, xa, xb, y, z=50, frame=0.07):
    """Roll from xa to xb (centres): the egg slides, its band stepping round once per EW frames."""
    step = -1 if xb >= xa else 1                                  # the band turns the way it rolls
    n = max(1, round((t1 - t0) / frame))
    for i in range(n):
        ta, tb = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n
        x0, x1 = xa + (xb - xa) * i / n, xa + (xb - xa) * (i + 1) / n
        band = (i * step) % (EW + 2) - 1                          # a frame with no band = the back of the egg
        s.pic(egg(s, band if band < EW else -1), ta, tb, x0, y, to=(x1, y), z=z)


def build(s):
    W, H = s.W, s.H
    y = H / 2
    for k, (a, b) in enumerate(DROPS[:3]):
        dur = 3.0
        right = k % 2 == 0
        xa, xb = (-EW, W + EW) if right else (W + EW, -EW)
        s.wash(a - 0.1, a + dur + 0.1, NIGHT_ICE, z=40, fade_in=0.1, fade_out=0.2)
        roll(s, a, a + dur, xa, xb, y)
        print(f"  roll {a:6.2f} {'->' if right else '<-'}")

    # the last drop: roll in to the middle, wobble on the clucks, crack, the chick pops out
    a, b = DROPS[3]
    mid = W / 2
    t_in, t_stop = a, a + 1.6
    s.wash(a - 0.1, b + 0.3, NIGHT_ICE, z=40, fade_in=0.1, fade_out=0.3)
    roll(s, t_in, t_stop, W + EW, mid, y)
    hits = [t for t in clucks(s, t_stop + 0.1, b - 1.6)]
    t_crack = hits[-1] if hits else b - 1.6
    wob = [t_stop] + [t for t in hits if t < t_crack]
    for i, t in enumerate(wob):
        nxt = wob[i + 1] if i + 1 < len(wob) else t_crack
        dx = (1, -1)[i % 2] if i else 0
        s.pic(egg(s, -1), t, min(nxt, t + 0.12), mid + dx, y, z=50)
        if nxt > t + 0.12:
            s.pic(egg(s, -1), t + 0.12, nxt, mid, y, z=50)
    s.pic(egg(s, -1, crack=True), t_crack, t_crack + 0.5, mid, y, z=50)
    tp = t_crack + 0.5
    ty, by = y - EH / 2 + 3.5, y + EH / 2 - 3
    s.glide(half(s, True), [(tp, mid, ty), (tp + 0.5, mid - 5, ty - 6), (tp + 0.9, mid - 9, ty - 14)], z=52)
    s.pic(half(s, False), tp, b + 0.3, mid, by, z=52, fade_out=0.3)
    s.glide(chick(s), [(tp, mid, by), (tp + 0.25, mid, by - 6), (tp + 0.5, mid, by - 4)], z=51)
    s.pic(chick(s), tp + 0.5, b + 0.3, mid, by - 4, z=51, fade_out=0.3)
    print(f"  last roll {a:6.2f}, stops {t_stop:.2f}, {len(wob) - 1} wobbles, crack {t_crack:.2f}")
    s.windows = [(0.0, 0.0)]
