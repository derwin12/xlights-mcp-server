"""I Gotta Feeling (2026) - the two upper windows and Matrix Seeds (one file, the story picks by model).

    python matrix_scenes.py stories/scenes/igf_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/igf_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/igf_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

Upper-1  THE BOTTLE: a party bottle in a bucket; it fizzes in the chants, the cork pops (flies up, a ring) on every
         toast word and the first 'night' of each hook; streamers in the hooks
Upper-3  THE DANCE FLOOR: light-up floor tiles changing on the beats - Christmas red / green in the hooks, blacklight
         in the chants and rap, a calendar-red row per sung day in the bridge, gold at the end
Seeds    THE PARTY HOUSE: a little house under the moon; its windows light one by one in the intro, flash in turn on
         the beats in the hooks, glow UV in the chants; in the bridge the house hops on every day; at the end it
         wears Christmas lights on the roof and the windows go out one by one
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_art import moon  # noqa: E402
from igf_common import (BEAT, CHANT1, CHANT2, CYAN, DAYS, END, GOLD, GREEN, HOOKS, INTRO, MAGENTA, NEON,  # noqa: E402
                        RAP, RED, SILVER, UV, VERSE1, VERSE2, WHITE, cups, days, nights, part, rnd)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "igf_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def _c(col, a=255):
    return tuple(col[:3]) + (a,)


# ------------------------------------------------------------------ Upper-1: the bottle
def bottle_key(s, w, h, cork=True, fizz=0):
    def draw(d, im):
        cx = w // 2
        glass_c, label = (20, 120, 60), GOLD
        d.rectangle([cx - 3, h - 12, cx + 2, h - 1], fill=_c(glass_c))               # body
        d.polygon([(cx - 3, h - 12), (cx - 1, h - 16), (cx, h - 16), (cx + 2, h - 12)], fill=_c(glass_c))
        d.rectangle([cx - 1, h - 20, cx, h - 16], fill=_c(glass_c))                   # neck
        d.rectangle([cx - 1, h - 21, cx, h - 20], fill=_c(GOLD))                      # foil
        d.rectangle([cx - 3, h - 9, cx + 2, h - 5], fill=_c(label))                   # label
        d.point((cx - 2, h - 11), fill=_c((120, 220, 150)))                            # shine
        if cork:
            d.rectangle([cx - 1, h - 23, cx, h - 22], fill=_c((200, 150, 90)))
        for i in range(fizz):
            d.point((cx - 1 + (i % 2), h - 23 - i * 2), fill=_c(WHITE))
    return s.drawn(f"igf_bottle{w}x{h}_{int(cork)}_{fizz}", w, h, draw)


def bucket_key(s, w):
    def draw(d, im):
        d.polygon([(0, 0), (w - 1, 0), (w - 2, 5), (1, 5)], fill=_c(SILVER))
        d.line([(0, 0), (w - 1, 0)], fill=_c(WHITE))
        for x in range(2, w - 2, 3):
            d.point((x, 0), fill=_c(CYAN))                                              # ice
    return s.drawn(f"igf_bucket{w}", w, 6, draw)


def bottle(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    s.wash(0, end, (6, 4, 18), z=0, fade_in=1.5, fade_out=1.5)
    bh = 24
    by = H - bh / 2 - 1
    pops = sorted(set([t for t in cups(s)] + [nights(s, a, b)[0] for a, b in HOOKS if nights(s, a, b)]))
    marks = [0.5] + pops + [end]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        # after a pop the cork is gone for 2 bars, then a fresh bottle
        if k > 0:
            s.pic(bottle_key(s, W, bh, cork=False), p, min(q, p + 8 * BEAT), cx, by, z=20)
            p = min(q, p + 8 * BEAT)
        chant = part((p + q) / 2) in ("chant", "rap")
        beats = [p] + c.beats_in(p + 0.05, q - 0.05) + [q]
        for j, (u, v) in enumerate(zip(beats, beats[1:])):
            fz = (j % 3) + 1 if part(u) in ("chant", "rap") else 0
            s.pic(bottle_key(s, W, bh, True, fz), u, v, cx, by, fade_in=0.5 if u == 0.5 else 0,
                  fade_out=1.0 if v == end else 0, z=20)
        del chant
    cork = s.drawn("igf_cork", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=_c((200, 150, 90))))
    for t in pops:
        top = H - bh - 1
        s.glide(cork, [(t, cx, top), (t + 0.5, cx + 3, -2)], z=25)
        s.ring(t, cx, top, WHITE, r=12, width=2, dur=0.5, z=22)
        s.twinkle(t, t + 1.2, (WHITE, GOLD, (200, 255, 220)), count=40, steps=8, z=15)
    s.pic(bucket_key(s, W), 0.5, end, cx, H - 3, fade_in=0.5, fade_out=1.0, z=22)
    for hi, (a, b) in enumerate(HOOKS):
        for k, t in enumerate(c.bars_in(a, b)):
            s.morph(t, t + 1.6, ((0, 0), (0, 0)), ((W - 1, H * 0.5), (W - 1, H * 0.5)),
                    [(RED, GREEN, GOLD)[(k + hi) % 3], WHITE], head=2, duration=60, z=8)
    for a, b in (CHANT1, (CHANT2[0], RAP[1])):
        s.wash(a, b, (20, 4, 50), z=1, fade_in=0.3, fade_out=0.3)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ Upper-3: the dance floor
def floor_key(s, w, h, cols, seed):
    def draw(d, im):
        tw = 4
        for ty in range(0, h, tw):
            for tx in range(0, w, tw):
                v = rnd(seed + tx * 0.37 + ty * 1.3, 9)
                col = cols[int(v * len(cols)) % len(cols)]
                bright = 0.35 + 0.65 * (rnd(seed + tx + ty * 3, 4) > 0.45)
                col = tuple(int(x * bright) for x in col)
                d.rectangle([tx, ty, min(w - 1, tx + tw - 2), min(h - 1, ty + tw - 2)], fill=_c(col))
    return s.drawn(f"igf_floor{w}x{h}_{seed % 997}_{len(cols)}_{'%02x%02x%02x' % cols[0]}", w, h, draw)


def dance_floor(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    day_t = [t for t, _ in days(s)]
    beats = [0.5] + c.beats_in(0.6, end - 0.1) + [end]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        pt = part(p)
        if pt == "intro":
            if p < INTRO[1] - 8 * BEAT:
                continue
            cols = (UV, (40, 40, 80))
        elif pt == "hook":
            cols = (RED, GREEN, WHITE, GOLD) if p < HOOKS[-1][0] else (GOLD, RED, GREEN, WHITE, NEON)
        elif pt in ("chant", "rap"):
            cols = (NEON, CYAN, MAGENTA, UV)
        elif pt == "verse":
            cols = (GOLD, (120, 60, 20), MAGENTA) if p >= VERSE2[0] else (CYAN, UV, (30, 60, 140))
        elif pt == "days":
            cols = (RED, (255, 244, 224), NEON)
        else:
            cols = (GOLD, WHITE)
        step = 1 if pt in ("hook", "chant", "rap", "days") else 2
        if k % step:
            continue
        q2 = beats[min(k + step, len(beats) - 1)]
        s.pic(floor_key(s, W, H, cols, k), p, q2, W / 2, H / 2, fade_out=1.5 if q2 >= end else 0, z=4)
    row = s.drawn(f"igf_dayrow{W}", W, 1, lambda d, im: d.line([(0, 0), (W - 1, 0)], fill=_c(WHITE)))
    for n, t in enumerate(day_t):      # a white tally line climbs per sung day, over the tiles
        s.pic(row, t, DAYS[1], W / 2, H - 2 - n * 3 + 0.5, fade_out=0.3, z=20)
    for t in nights(s):
        s.ring(t, W / 2, H / 2, WHITE, r=18, width=2, dur=0.5, z=22)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ Seeds: the party house
def house_key(s, w, h, lit, cols, xmas=False):
    """A house front: roof, door, 2 x 2 windows; lit = 4 flags, cols = window colours."""
    def draw(d, im):
        cx = w // 2
        wall, roof = (70, 50, 90), (120, 30, 40)
        top = h // 3
        d.polygon([(0, top), (cx, 0), (w - 1, top)], fill=_c(roof))
        d.rectangle([2, top, w - 3, h - 1], fill=_c(wall))
        d.rectangle([w - 7, 2, w - 5, top - 2], fill=_c((90, 60, 60)))                 # chimney
        d.rectangle([cx - 2, h - 7, cx + 1, h - 1], fill=_c((90, 50, 20)))              # door
        d.point((cx + 1, h - 4), fill=_c(GOLD))
        ww = max(3, (w - 12) // 3)
        spots = [(4, top + 3), (w - 5 - ww, top + 3), (4, top + 3 + ww + 2), (w - 5 - ww, top + 3 + ww + 2)]
        for i, (x, y) in enumerate(spots):
            col = cols[i % len(cols)] if lit[i] else (20, 16, 30)
            d.rectangle([x, y, x + ww, y + ww - 1], fill=_c(col))
        if xmas:
            for x in range(0, w, 2):
                y = round(top - abs(x - cx) * top / cx)
                d.point((x, max(0, y)), fill=_c((RED, GREEN, GOLD, CYAN)[(x // 2) % 4]))
    key = "".join("1" if v else "0" for v in lit)
    return s.drawn(f"igf_house{w}x{h}_{key}_{'%02x%02x%02x' % cols[0]}{len(cols)}{'x' if xmas else ''}", w, h, draw)


def party_house(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    hw, hh = 24, 24
    hx, hy = W / 2, H - hh / 2 - 1
    warm = ((255, 210, 110),)
    s.wash(0, end, (4, 6, 28), z=0, fade_in=1.5, fade_out=1.5)
    s.twinkle(0.5, end, (WHITE, (255, 230, 160)), count=4, z=1)
    s.pic(moon(s, 4), 0.5, end, W - 6, 6, fade_in=1.5, fade_out=1.0, z=2)
    ground = s.drawn(f"igf_snow{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=_c((220, 230, 245))))
    s.pic(ground, 0.5, end, W / 2, H - 1, fade_in=1.5, fade_out=1.0, z=3)
    marks = sorted(set([0.5] + c.bars_in(0.6, end - 0.2) + [end]))
    day_t = [t for t, _ in days(s)]
    lastn = (nights(s) or [END[0]])[-1]
    n_bar = 0
    for p, q in zip(marks, marks[1:]):
        pt = part(p)
        if pt == "intro":
            lit = [n_bar > i * 2 for i in range(4)]
            s.pic(house_key(s, hw, hh, lit, warm), p, q, hx, hy, fade_in=1.0 if p == 0.5 else 0, z=20)
        elif pt == "hook" and p < lastn:
            beats = [p] + c.beats_in(p + 0.05, q - 0.05) + [q]
            for j, (u, v) in enumerate(zip(beats, beats[1:])):
                lit = [i == j % 4 or i == (j + 2) % 4 for i in range(4)]
                cols = (RED, GREEN, GOLD, CYAN) if p < HOOKS[-1][0] else (GOLD, WHITE, RED, GREEN)
                s.hold(house_key(s, hw, hh, lit, cols, xmas=p >= HOOKS[-1][0]), u, v, hx, hy,
                       hits=[u + 0.01], amp=1, z=20)
        elif pt in ("chant", "rap"):
            beats = [p] + c.beats_in(p + 0.05, q - 0.05) + [q]
            for j, (u, v) in enumerate(zip(beats, beats[1:])):
                s.pic(house_key(s, hw, hh, [True] * 4, ((NEON, CYAN, MAGENTA, UV)[j % 4],)), u, v, hx, hy, z=20)
        elif pt == "days":
            hits = [t for t in day_t if p <= t < q]
            s.hold(house_key(s, hw, hh, [True] * 4, (RED, NEON, GOLD, CYAN)), p, q, hx, hy, hits=hits, amp=3, z=20)
        elif p >= lastn:                 # the end: Christmas lights, windows going out one by one
            k = sum(1 for t in marks if lastn <= t <= p)
            lit = [i >= k for i in range(4)]
            s.pic(house_key(s, hw, hh, lit, warm, xmas=True), p, q, hx, hy, fade_out=1.0 if q >= end else 0, z=20)
        else:                            # verses: warm windows, the party glow in one of them
            lit = [True] * 4
            s.pic(house_key(s, hw, hh, lit, warm + ((MAGENTA,) if p < VERSE2[0] else (GOLD,))), p, q, hx, hy, z=20)
        n_bar += 1
    for a, b in (CHANT1, (CHANT2[0], RAP[1])):
        for t in c.bars_in(a, b):
            s.ring(t, hx, hy, (NEON, MAGENTA, CYAN)[int(t) % 3], r=20, width=2, dur=0.6, z=10)
    for t in nights(s):
        s.ring(t + 0.1, W / 2, 10, GOLD, r=16, width=2, dur=0.7, z=10)
    s.snow(END[0] - 4, end, count=3, speed=6, z=5)
    s.windows = [(0.0, c.duration)]


def build(s):
    m = model_arg()
    if "Upper-1" in m:
        bottle(s)
    elif "Upper-3" in m:
        dance_floor(s)
    else:
        party_house(s)
