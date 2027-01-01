"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - the smaller matrices (the story is picked by --model).

  "Matrix - 2R" 48x32              a BOOMBOX on the beach: speakers pump on the beat, the tape turns, notes fly out;
                                   the video's sound ring as its display; the hook word on the chops
  "Matrix - 1L" 48x32 --overlay    the singing face; where she does not sing (>= 3 s) the sound ring bouncing over palms
  "Window Frame-Upper-1 Matrix" 13x27   one palm, all song, under a sky that runs night -> dawn -> day -> sunset
  "Window Frame-Upper-3 Matrix" 17x27   a hot-air balloon drifting up through the clouds, a new colourway per part
  "Matrix Seeds" 28x41             a flamingo pool float bobbing on the beat; sunglasses and splashes in the drops
  "Matrix-mini-left,Matrix-mini-right"  the getaway seen from above: one coast road over both minis, the convertible
                                   crossing the wall, police cruisers chasing it in the rises / drops
  "Matrix - ColL,Matrix - ColR"    the hook stacked: RUN / AWAY on the chops; bubbles rising in the verses
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rawm_common as C  # noqa: E402
from rawm_common import (AQUA, COLS, FLAM, LEMON, LOUD, MANGO, PALM, PARTS, PEACH, SEA, VIO, WHITE,  # noqa: E402
                         ball, cloud, note, palm, runaways, sea, sky, sound_ring, steps, times, vtext)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "rawm_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
SKIES = {"intro": ((14, 10, 50), (60, 30, 90)), "build": ((14, 10, 50), (70, 34, 100)), "verse1": ((20, 14, 60), (80, 40, 110)),
         "rise1": ((60, 60, 140), (230, 120, 110)), "drop1": ((70, 190, 225), (240, 150, 140)), "break": ((90, 50, 150), (240, 110, 70)),
         "verse2": ((70, 190, 225), (240, 170, 150)), "pre": ((20, 14, 60), (70, 40, 110)), "rise2": ((60, 60, 140), (230, 120, 110)),
         "drop2": ((70, 190, 225), (240, 150, 140)), "lastrun": ((40, 20, 90), (230, 90, 60)), "outro": ((30, 14, 70), (200, 80, 60))}


def hot(nm):
    return nm in LOUD


def each_part(s, fn):
    for nm, (a, b) in PARTS:
        fn(nm, max(a, 0.25), b)


# ----------------------------------------------------------------------------- 2R: the boombox
def boombox(s):
    c = s.cues
    W, H = s.W, s.H

    def box(k, pump, col, disp):
        def draw(d, im):
            bw, bh = 44, 22
            x0, y0 = (W - bw) // 2, H - bh - 1
            d.line([(x0 + 10, y0), (x0 + 14, y0 - 4), (x0 + bw - 14, y0 - 4), (x0 + bw - 10, y0)], fill=(200, 200, 215, 255))
            d.rounded_rectangle([x0, y0, x0 + bw - 1, y0 + bh - 1], radius=3, fill=col + (255,))
            for cx in (x0 + 9, x0 + bw - 10):
                r = 7 if pump else 6
                d.ellipse([cx - r, y0 + 11 - r, cx + r, y0 + 11 + r], fill=(60, 52, 90, 255))
                d.ellipse([cx - r + 2, y0 + 13 - r, cx + r - 2, y0 + 9 + r], fill=(PEACH if pump else (130, 120, 160)) + (255,))
                d.ellipse([cx - 1, y0 + 10, cx + 1, y0 + 12], fill=WHITE + (255,))
            d.rectangle([x0 + 18, y0 + 4, x0 + bw - 19, y0 + 12], fill=(30, 26, 60, 255))           # the tape
            for j, tx in enumerate((x0 + 20, x0 + bw - 21)):
                a = math.radians(k * 60 + j * 30)
                d.line([(tx, y0 + 8), (tx + 1.5 * math.cos(a), y0 + 8 + 1.5 * math.sin(a))], fill=WHITE + (255,))
            for j in range(5):                                                                     # buttons
                d.rectangle([x0 + 18 + j * 2, y0 + 15, x0 + 18 + j * 2, y0 + 16], fill=(disp if j == k % 5 else WHITE) + (255,))
        return s.drawn(f"rawm_bbox{k % 6}_{int(pump)}_{col[0]}{col[2]}_{disp[0]}", W, H, draw)

    def part(nm, a, b):
        s.pic(sky(s, *SKIES[nm], 0.45 if not hot(nm) else 0.6), a, b, W / 2, H / 2, z=1,
              fade_in=1.0 if nm == "intro" else 0, fade_out=1.5 if nm == "outro" else 0)
        col = COLS[nm][0]
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            pump = k % 2 == 0 and (hot(nm) or k % 4 == 0)
            s.pic(box(k, pump, col, COLS[nm][1]), p, q, W / 2, H / 2, z=10)
        for k, t in enumerate(c.beats_in(a + 0.2, b - 1.2)[:: (1 if hot(nm) else 2)]):
            nk = note(s, 5, (FLAM, LEMON, AQUA, PALM, VIO)[k % 5])
            x0 = W / 2 + (-14 if k % 2 else 14)
            s.pic(nk, t, t + 1.2, x0, H - 14, to=(x0 + (-8 if k % 2 else 8), 2), fade_out=0.3, z=14)
        if hot(nm):
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(sound_ring(s, 14, k, WHITE, COLS[nm][1]), p, q, W / 2, 7, z=12)
    each_part(s, part)
    for t in runaways(s):
        for w_, p, q, c2 in (("RUN", t, t + 0.5, AQUA), ("AWAY", t + 0.5, t + 1.3, FLAM)):
            s.show(C.title(s, w_, WHITE, c2), p, q, W / 2, 6, enter="pop", enter_s=0.1, exit=None, z=30)
    s.windows = [(0.0, c.duration)]


# ----------------------------------------------------------------------------- 1L: ring over palms while she rests
def sung_gaps(c, min_gap=3.0):
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.1
    for a, b in ts + [(C.END, C.END)]:
        if a - last >= min_gap:
            out.append((last + 0.3, a - 0.3))
        last = max(last, b)
    return out


def gaps_1l(s):
    c = s.cues
    W, H = s.W, s.H
    gaps = sung_gaps(c)
    for k, (a, b) in enumerate(gaps):
        nm = C.part_of((a + b) / 2)
        s.pic(sky(s, *SKIES[nm], 0.55), a, b, W / 2, H / 2, z=1, fade_in=0.3, fade_out=0.3)
        for j, x in enumerate((6, W - 6)):
            s.pic(palm(s, 26, (1, -1)[j], 0, j == 1), a, b, x, H - 13, z=6, fade_in=0.3, fade_out=0.3)
        st = steps(c, a, b, 1)
        for i, (p, q) in enumerate(st):
            sz = 22 if i % 2 == 0 else 18
            s.pic(sound_ring(s, sz, i, WHITE, COLS[nm][i // 4 % 2]), p, q, W / 2, H * 0.45, z=8,
                  fade_in=0.3 if i == 0 else 0, fade_out=0.3 if i == len(st) - 1 else 0)
    s.windows = gaps


# ----------------------------------------------------------------------------- Upper-1: one palm, the day goes round
def palm_window(s):
    c = s.cues
    W, H = s.W, s.H

    def part(nm, a, b):
        s.pic(sky(s, *SKIES[nm], 0.5), a, b, W / 2, H / 2, z=1, fade_in=1.5 if nm == "intro" else 0,
              fade_out=1.5 if nm == "outro" else 0)
        sw = 2 if hot(nm) else 4
        for k, (p, q) in enumerate(zip([a] + c.beats_in(a + 0.1, b - 0.1)[::sw], c.beats_in(a + 0.1, b - 0.1)[::sw] + [b])):
            s.pic(palm(s, 24, 1, (k % 2) * (1 if k % 4 < 2 else -1), frond=PALM if nm not in ("intro", "build", "verse1", "pre") else (60, 120, 90)),
                  p, q, W / 2, H - 12, z=8)
        s.pic(sea(s, W, 4, 0, SEA, AQUA), a, b, W / 2, H - 2, z=6)
        if nm in ("intro", "build", "verse1", "pre"):
            s.twinkle(a, b, (WHITE, LEMON), count=3, z=2)
    each_part(s, part)
    s.windows = [(0.0, c.duration)]


# ----------------------------------------------------------------------------- Upper-3: a hot-air balloon
def balloon_window(s):
    c = s.cues
    W, H = s.W, s.H

    def hab(cols):
        def draw(d, im):
            d.ellipse([0, 0, 14, 15], fill=cols[0] + (255,))
            for j, x0 in enumerate((3, 7, 11)):
                d.rectangle([x0 - 1, 1, x0, 13], fill=cols[1 + j % 2] + (255,))
            d.line([(4, 14), (6, 19)], fill=PEACH + (255,))
            d.line([(10, 14), (8, 19)], fill=PEACH + (255,))
            d.rectangle([5, 19, 9, 21], fill=(150, 100, 60, 255))
        return s.drawn(f"rawm_hab_{cols[0][0]}{cols[1][0]}{cols[2][0]}", 15, 22, draw)

    ways = [(FLAM, LEMON, AQUA), (VIO, MANGO, LEMON), (AQUA, FLAM, WHITE), (MANGO, VIO, PALM), (PALM, FLAM, LEMON)]
    cl = cloud(s, 9)

    def part(nm, a, b):
        i = [n for n, _ in PARTS].index(nm)
        s.pic(sky(s, *SKIES[nm], 0.5), a, b, W / 2, H / 2, z=1, fade_in=1.5 if nm == "intro" else 0,
              fade_out=1.5 if nm == "outro" else 0)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            y = H / 2 + (1 if k % 2 else -1) * (1 if hot(nm) else 0.5)
            s.pic(hab(ways[i % len(ways)]), p, q, W / 2, y, z=10)
        speed = 6 if hot(nm) else 2
        t = a
        k = 0
        while t < b:                                   # clouds sliding down past it = it rises
            x = (3, W - 4, W / 2)[k % 3]
            q = min(b, t + (H + 8) / speed)
            s.pic(cl, t, q, x, -3, to=(x, -3 + speed * (q - t)), z=6)
            t += 9 / speed
            k += 1
    each_part(s, part)
    s.windows = [(0.0, c.duration)]


# ----------------------------------------------------------------------------- Seeds: the flamingo pool float
def flamingo(s):
    c = s.cues
    W, H = s.W, s.H

    def bird(tilt, shades):
        def draw(d, im):
            pink, dk = (250, 110, 170), (200, 60, 120)
            d.ellipse([2, 14, 22, 22], fill=pink + (255,))                     # the ring float body
            d.ellipse([7, 16, 17, 20], fill=(0, 0, 0, 0))
            d.ellipse([12, 9 + tilt, 20, 16], fill=pink + (255,))              # wing / back
            d.line([(5, 15), (4, 4 + tilt)], fill=pink + (255,), width=2)      # neck
            d.ellipse([2, 1 + tilt, 7, 5 + tilt], fill=pink + (255,))          # head
            d.polygon([(2, 3 + tilt), (0, 5 + tilt), (1, 6 + tilt)], fill=(60, 50, 80, 255))   # beak tip
            d.point((5, 2 + tilt), fill=WHITE + (255,))
            if shades:
                d.rectangle([3, 2 + tilt, 7, 3 + tilt], fill=(40, 40, 70, 255))
                d.point((4, 2 + tilt), fill=AQUA + (255,))
            d.line([(13, 10 + tilt), (19, 12 + tilt)], fill=dk + (255,))
        return s.drawn(f"rawm_flam{tilt}_{int(shades)}", 24, 23, draw)

    def part(nm, a, b):
        dim = 0.5 if nm not in ("intro", "build", "verse1", "pre") else 0.35
        s.pic(sky(s, *SKIES[nm], dim, w=W, h=16), a, b, W / 2, 8, z=1, fade_in=1.5 if nm == "intro" else 0,
              fade_out=1.5 if nm == "outro" else 0)
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            s.pic(sea(s, W, H - 16, k, (40, 150, 200) if dim > 0.4 else (20, 50, 110), AQUA), p, q, W / 2, 16 + (H - 16) / 2, z=4)
            bob = (k % 2) * (2 if hot(nm) else 1)
            s.pic(bird(bob % 2, hot(nm)), p, q, W / 2 + (1 if k % 4 < 2 else -1) * hot(nm), H - 15 + bob, z=10)
        if hot(nm):
            for t in c.bars_in(a, b - 0.6):
                s.ring(t, W / 2, H - 6, WHITE, r=16, width=2, dur=0.6, z=8)
                s.burst(t, t + 0.6, (AQUA, WHITE), n=6, at=(W / 2, H - 6), z=12)
    each_part(s, part)
    s.windows = [(0.0, c.duration)]


# ----------------------------------------------------------------------------- minis: the getaway seen from above
def minis(s):
    """Both minis are one strip of coast road seen from above (user 2026-12-22: "something original" - not the
    figures-passing-a-ball scene again; GTA 6 touch: a top-down chase like an old crime game, no logos or names).
    Ocean and sand along the top, palm tops along the bottom. Verses: the pink convertible cruises across, a
    destination marker blinks. Rises and drops: police cruisers chase it over the wall, light bars flashing red / blue.
    Drop 2 and the last run: the minis turn to open sea - the couple on a jet ski with its wake, a police boat chasing
    (user: "water jetskiing"); in the last run the boats stall and they get away."""
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    xl, xr = s.center(L)[0], s.center(R)[0]
    yc = s.center(L)[1]
    y0 = yc - H / 2
    lane = (yc - 2, yc + 2)                                   # two lanes, top lane drives right, bottom lane left
    x_in, x_out = xl - W / 2 - 6, xr + W / 2 + 6

    def water(st, k):
        """Open sea from above (drop 2, the last run): rolling wave marks, a strip of beach along the bottom."""
        def draw(d, im):
            d.rectangle([0, 0, W - 1, H - 1], fill=(40, 140, 200, 255))
            for row, y in enumerate(range(1, H - 4, 3)):
                for x in range(W):
                    if (x + k * (1 if row % 2 else -1) + row * 4) % 9 < 2:
                        d.point((x, y), fill=AQUA + (255,))
            d.rectangle([0, H - 3, W - 1, H - 1], fill=(235, 200, 150, 255))
            for x in range(W):
                if (x + k) % 5 < 2:
                    d.point((x, H - 4), fill=WHITE + (255,))
        return st.drawn(f"rawm_sea{W}x{H}_{k % 4}", W, H, draw)

    def ground(st, k, night):
        def draw(d, im):
            sea = (20, 50, 110) if night else (40, 140, 200)
            d.rectangle([0, 0, W - 1, 4], fill=sea + (255,))
            for x in range(W):
                if (x + k) % 6 < 2:
                    d.point((x, 4), fill=WHITE + (255,))                       # surf
            d.rectangle([0, 5, W - 1, H // 2 - 5], fill=((150, 120, 90) if night else (235, 200, 150)) + (255,))
            d.rectangle([0, H // 2 - 4, W - 1, H // 2 + 4], fill=((50, 46, 70) if night else (90, 86, 110)) + (255,))
            for x in range(0, W, 4):
                if (x // 4 + k) % 2 == 0:
                    d.line([(x, H // 2), (x + 1, H // 2)], fill=LEMON + (255,))  # centre dashes
            d.rectangle([0, H // 2 + 5, W - 1, H - 1], fill=((30, 70, 50) if night else (80, 170, 90)) + (255,))
            for j, x in enumerate(range(3, W, 8)):                              # palm tops from above
                cy = H - 4 - (j % 2) * 3
                for a in range(0, 360, 60):
                    ex = x + 3 * math.cos(math.radians(a + 15 * j))
                    ey = cy + 3 * math.sin(math.radians(a + 15 * j))
                    d.line([(x, cy), (ex, ey)], fill=((60, 120, 70) if night else PALM) + (255,))
                d.point((x, cy), fill=MANGO + (255,))
        return st.drawn(f"rawm_map{W}x{H}_{k % 2}_{int(night)}", W, H, draw)

    def top_car(kind, frame=0, flip=False):
        def draw(d, im):
            if kind == "car":
                d.rounded_rectangle([0, 0, 8, 4], radius=1, fill=FLAM + (255,))
                d.line([(6, 1), (6, 3)], fill=AQUA + (255,))                    # windscreen
                d.point((4, 1), fill=(120, 78, 48, 255))                       # two riders' heads
                d.point((4, 3), fill=(70, 50, 40, 255))
                d.point((2, 1), fill=(120, 78, 48, 255))                       # her hair streaming back
                d.point((8, 0), fill=LEMON + (255,))
                d.point((8, 4), fill=LEMON + (255,))
            elif kind == "ski":                                                # jet ski: white hull, pink seat, rider, wake
                d.polygon([(2, 1), (7, 1), (8, 2), (7, 3), (2, 3)], fill=WHITE + (255,))
                d.line([(3, 2), (5, 2)], fill=FLAM + (255,))
                d.point((4, 1), fill=(120, 78, 48, 255))
                d.point((5, 3), fill=(70, 50, 40, 255))
                for j in range(2):
                    d.point((1 - j, 1 + 2 * ((j + frame) % 2)), fill=(220, 240, 255, 255))
            elif kind == "pboat":                                              # police boat, light bar flashing
                d.polygon([(0, 0), (6, 0), (8, 2), (6, 4), (0, 4)], fill=(60, 60, 84, 255))
                d.rectangle([2, 1, 4, 3], fill=WHITE + (255,))
                a, b = (C.POLICE_R, C.POLICE_B) if frame % 2 == 0 else (C.POLICE_B, C.POLICE_R)
                d.point((3, 1), fill=a + (255,))
                d.point((3, 3), fill=b + (255,))
            else:
                d.rounded_rectangle([0, 0, 8, 4], radius=1, fill=(60, 60, 84, 255))
                d.rectangle([2, 0, 6, 4], fill=WHITE + (255,))
                a, b = (C.POLICE_R, C.POLICE_B) if frame % 2 == 0 else (C.POLICE_B, C.POLICE_R)
                d.point((4, 1), fill=a + (255,))
                d.point((4, 3), fill=b + (255,))
                d.point((4, 2), fill=(a if frame % 2 else b) + (255,))
        key = sl.drawn(f"rawm_top{kind}{frame % 2}", 9, 5, draw)
        if flip:
            im = sl.images[key].transpose(0)                                   # FLIP_LEFT_RIGHT
            key = sl.drawn(f"rawm_top{kind}{frame % 2}f", 9, 5, lambda d, cv: cv.paste(im, (0, 0)))
        return key

    def drive(kind, t0, t1, xa, xb, y, flash=True):
        """Across the stage from xa to xb, a new light-bar frame every half beat."""
        flip = xb < xa
        cuts = [t0] + [t for t in steps(c, t0, t1, 2)][1:] if False else [p for p, _ in steps(c, t0, t1, 2)] + [t1]
        cuts = sorted(set(round(t, 3) for t in cuts if t0 <= t <= t1))
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            u0, u1 = (p - t0) / (t1 - t0), (q - t0) / (t1 - t0)
            s.pic(top_car(kind, k if flash else 0, flip), p, q, xa + (xb - xa) * u0, y, to=(xa + (xb - xa) * u1, y), z=20)

    for nm, (a, b) in PARTS:
        a = max(a, 0.25)
        night = nm in ("intro", "build", "verse1", "pre", "outro")
        wet = nm in ("drop2", "lastrun")                                      # the jet-ski getaway (user)
        for st in (sl, sr):
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                st.pic(water(st, k) if wet else ground(st, k, night), p, q, W / 2, H / 2, z=1, fade_in=1.5 if nm == "intro" and k == 0 else 0,
                       fade_out=1.5 if nm == "outro" and q == b else 0)
        if nm == "intro":
            continue
        bars = [a] + c.bars_in(a + 0.5, b - 0.5) + [b]
        chase = nm in LOUD or nm.startswith("rise")
        if nm == "outro":
            drive("car", a, b, xl, x_out, lane[0], False)
            continue
        if not chase:                                                        # cruising; the marker blinks on the right
            for k, (p, q) in enumerate(zip(bars[::4], bars[4::4] + [b])):
                right = k % 2 == 0
                drive("car", p, min(q, p + 4.0), x_in if right else x_out, x_out if right else x_in, lane[0 if right else 1], False)
            for k, t in enumerate(c.beats_in(a, b - 0.2)[::2]):
                sr.pic(sr.drawn("rawm_pin", 3, 4, lambda d, im: (d.rectangle([0, 0, 2, 2], fill=LEMON + (255,)),
                                                                  d.point((1, 3), fill=LEMON + (255,)))),
                       t, t + C.BEAT, W - 4, 7, z=12)
            continue
        step = 1 if nm in LOUD else 2                                          # one crossing per bar in the drops
        cuts = bars[::step]
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            right = k % 2 == 0
            xa, xb = (x_in, x_out) if right else (x_out, x_in)
            y = (y0 + H * (0.3, 0.55, 0.42, 0.65)[k % 4]) if wet else lane[0 if right else 1]
            hero_k, cop_k = ("ski", "pboat") if wet else ("car", "cop")
            drive(hero_k, p, q, xa, xb, y, wet)
            n = 1 if nm.startswith("rise") else 2
            give_up = nm == "lastrun" and k >= len(cuts) // 3
            for j in range(n):
                lag = 0.35 + 0.3 * j
                if give_up:                                                   # the cruisers stop dead: they got away
                    xm = xa + (xb - xa) * 0.3 * (1 + j)
                    drive(cop_k, p + lag, p + lag + 0.6, xa, xm, y + 3 * j * wet, True)
                    s.pic(top_car(cop_k, 0, xb < xa), p + lag + 0.6, q, xm, y + 3 * j * wet, z=19)
                else:
                    drive(cop_k, p + lag, q + lag, xa, xb, y + 3 * j * wet, True)
        if nm in LOUD:
            for t in c.bars_in(a, b - 0.5)[::2]:
                (sl, sr)[round(t) % 2].ring(t, W / 2, H / 2, WHITE, r=14, width=2, dur=0.5, z=10)
    s.windows = [(0.0, c.duration)]
    _ = y0


# ----------------------------------------------------------------------------- columns: the hook stacked
def columns(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    sm, tall = (cl, cr) if cl.H < cr.H else (cr, cl)
    busy = []
    for t in runaways(s):                                            # GO on the short column on every chop
        if busy and t < busy[-1] + 0.3:
            continue
        key = vtext(sm, "GO", (WHITE, AQUA), VIO)
        sm.show(key, t, t + 1.1, sm.W / 2, sm.H / 2, enter="pop", enter_s=0.1, exit="fade", exit_s=0.15, z=30)
        busy.append(t + 1.1)
    # the tall column is the wanted level (GTA 6 touch, user 2026-12-22): a star more as the chase heats up,
    # blinking out in the last run - they got away
    sz = min(tall.W - 1, (tall.H - 4) // 5)
    levels = [(C.P["rise1"][0], 1), ((C.P["rise1"][0] + C.P["rise1"][1]) / 2, 2), (C.P["drop1"][0], 3), (C.P["pre"][0], 4),
              (C.P["drop2"][0], 5), (C.P["lastrun"][0], 5)]
    for k, ((t0, n), (t1, _)) in enumerate(zip(levels, levels[1:])):
        tall.show(C.wanted(tall, n, sz, 5, vertical=True), t0, t1, tall.W / 2, tall.H / 2, enter="pop" if k == 0 else None,
                  exit=None, z=30)
    a = C.P["lastrun"][0]
    for k, (p, q) in enumerate(steps(c, a, a + 16 * C.BEAT, 2)):
        if k % 2 == 0:
            tall.pic(C.wanted(tall, max(0, 5 - k // 4), sz, 5, vertical=True), p, q, tall.W / 2, tall.H / 2, z=30)
    hud = (levels[0][0], a + 16 * C.BEAT)
    for nm, (a, b) in PARTS:
        a = max(a, 0.25)
        for j, st in enumerate((cl, cr)):
            st.pic(sky(st, *SKIES[nm], 0.45 if hot(nm) else 0.3), a, b, st.W / 2, st.H / 2, z=1,
                   fade_in=1.5 if nm == "intro" else 0, fade_out=1.5 if nm == "outro" else 0)
            gap = 1 if hot(nm) else 2
            for k, t in enumerate(c.beats_in(a + 0.1, b - 0.8)[::gap]):
                x = st.W * (0.3 + 0.4 * ((k * 3 + j) % 3) / 2)
                bk = ball(st, 5, k) if hot(nm) else note(st, 4, (AQUA, FLAM, LEMON, PALM)[(k + j) % 4])
                if (st is sm and any(u - 1.2 < t < u + 0.3 for u in busy)) or (st is tall and hud[0] - 1.4 < t < hud[1]):
                    continue
                st.pic(bk, t, t + 1.4, x, st.H + 3, to=(x, -3), z=10)
    s.windows = [(0.0, c.duration)]
    _ = (MANGO,)


def build(s):
    m = MODEL.lower()
    (boombox if "2r" in m else gaps_1l if "1l" in m else palm_window if "upper-1" in m else balloon_window if "upper-3" in m
     else flamingo if "seeds" in m else columns if "col" in m else minis)(s)
