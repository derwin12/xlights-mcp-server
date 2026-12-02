"""Ella Langley 'Choosin' Texas' - drawn stories that replace the emoji LyricIcons on the four big matrices (thin
wrappers choosin_1l.py, choosin_2r.py, choosin_garage_left.py, choosin_garage_right.py). Run with --overlay: the
user's own Shader / On / Snowflakes layers stay and play between the scenes; each scene is a short window (the same
24 moments the emoji marked + the ending) with its own background over them. Each matrix tells it differently:

  Matrix - 1L 48x32          THE MAP: the state of Texas on the left, each hook object pops beside it; on 'texas'
                             the map itself pops and its star bursts, TEXAS spelled beside it; boots stomp on 'step'
  Matrix - 2R 48x32          THE DANCE HALL: red/white/blue bunting and a plank floor; a couple line-dances on
                             'step', the objects hop on the beats, neon TEXAS flashes with lone stars
  Matrix Garage Left 48x27   THE ROAD: a sunrise over the prairie, each object rolls past right to left like a
                             roadside sign; on 'texas' the red pickup drives through under the lone star
  Matrix Garage Right 66x44  THE PRAIRIE AT NIGHT: cacti, stars, each object drops in big; on 'texas' a big lone
                             star with red / white / blue rings and TEXAS beneath it; the dancers cross on 'step'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from choosin_common import (BLUE, GOLD, GREEN, NEON, NIGHT, OUTRO, RED, SPRITE, WHITE, art, bunting,  # noqa: E402
                            events, sized, sunrise)

FLAG = (RED, WHITE, BLUE)


def obj(s, kind, kmax, wmax, hmax, flip=False):
    return sized(s, SPRITE[kind], kmax, wmax, hmax, flip)


def finish(s, scenes):
    s.windows = [(0.0, 0.0)]          # keep every one of the user's effects; the scenes sit on top
    for kind, a, b, _ in scenes:
        print(f"  {kind:8s} {a:6.2f} - {b:6.2f}")


def ending(s, a, end, cx, cy, k, word_font=6):
    s.wash(a, end, NIGHT, z=1, fade_in=0.4, fade_out=1.2)
    s.twinkle(a, end, (WHITE, GOLD), count=10, z=3)
    star = sized(s, "lonestar", k, s.W, s.H * 0.7)
    s.show(star, a + 0.2, end, cx, cy, enter="pop", enter_s=0.4, exit="fade", exit_s=1.2, z=24)
    for j, col in enumerate(FLAG):
        s.ring(a + 0.3 + j * 0.2, cx, cy, col, r=max(s.W, s.H) * 0.7, width=2, dur=0.8, z=20)


# ------------------------------------------------------------------------- Matrix - 1L: the map

def m1l(s):
    c = s.cues
    sc = events(s)
    for kind, a, b, t in sc:
        s.wash(a, b, (4, 6, 22), z=1, fade_in=0.25, fade_out=0.3)
        hits = c.beats_in(t + 0.4, b - 0.4)
        if kind == "texas":
            s.show(art(s, "texas", 2), a, b, 16, 16, enter="pop", enter_s=0.35, exit="fade", exit_s=0.3, z=20)
            # the lone star on the map (pixel 8,5 of the 15x13 map, x2)
            s.ring(t, 17, 11, WHITE, r=14, width=2, dur=0.6, z=22)
            s.ring(t + 0.2, 17, 11, RED, r=22, width=2, dur=0.7, z=22)
            s.show(s.word("TEXAS", WHITE, shade=RED), t + 0.2, b, 39, 16, enter="right", enter_s=0.3,
                   exit="fade", exit_s=0.3, z=24)
            continue
        s.show(art(s, "texas"), a, b, 9, 24, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3, z=18)
        if kind == "step":
            boot = art(s, "boot", 2)
            s.show(boot, a, b, 26, 17, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.3, hits=hits[::2],
                   amp=3, z=20)
            s.show(art(s, "boot", 2), a, b, 40, 17, enter="bottom", enter_s=0.3, exit="fade",
                   exit_s=0.3, hits=hits[1::2], amp=3, z=20)
            continue
        s.show(obj(s, kind, 2, 26, 26), a, b, 33, 15, enter="pop", enter_s=0.35, exit="fade", exit_s=0.3,
               hits=hits[::2], amp=1, z=20)
        s.ring(t, 33, 15, (GOLD, RED, BLUE)[int(t) % 3], r=16, width=1, dur=0.6, z=12)
    end = c.duration - 0.2
    ending(s, OUTRO, end, 14, 14, 2)
    s.show(s.word("TEXAS", WHITE, shade=BLUE), OUTRO + 0.5, end, 36, 16, enter="right", enter_s=0.3, exit="fade",
           exit_s=1.2, z=26)
    finish(s, sc)


# ------------------------------------------------------------------------- Matrix - 2R: the dance hall

def hall(s, a, b):
    s.wash(a, b, (26, 4, 10), z=1, fade_in=0.25, fade_out=0.3)
    s.pic(bunting(s, s.W), a, b, s.W // 2, 3, fade_in=0.25, fade_out=0.3, z=8)

    def floor(d, im):
        d.rectangle([0, 0, s.W - 1, 2], fill=(120, 70, 30, 255))
        for x in range(3, s.W, 8):
            d.line([(x, 0), (x, 2)], fill=(70, 40, 15, 255))
    s.pic(s.drawn(f"ct_floor{s.W}", s.W, 3, floor), a, b, s.W // 2, s.H - 2, fade_in=0.25, fade_out=0.3, z=8)


def m2r(s):
    c = s.cues
    sc = events(s)
    cx, fy = s.W // 2, s.H - 4
    for kind, a, b, t in sc:
        hall(s, a, b)
        beats = c.beats_in(t + 0.3, b - 0.3)
        if kind == "step":
            for j, (who, x0) in enumerate((("dancer_m", cx - 7), ("dancer_f", cx + 7))):
                sp = art(s, who, 2)
                pts = [(a, x0, fy - 9)]
                for n, bt in enumerate(beats):
                    pts.append((bt, x0 + (2 if (n // 2) % 2 == 0 else -2), fy - 9 - (1 if (n + j) % 2 else 0)))
                s.glide(sp, pts + [(b, x0, fy - 9)], z=20 + j)
            continue
        if kind == "texas":
            s.show(s.word("TEXAS", NEON, font=6, shade=(90, 0, 50)), t, b, cx, 15, enter="pop", enter_s=0.3,
                   exit="fade", exit_s=0.3, z=24)
            for x, d in ((5, 0.0), (s.W - 6, 0.15)):
                s.show(art(s, "lonestar"), t + d, b, x, 15, enter="pop", enter_s=0.3, exit="fade", exit_s=0.3,
                       hits=beats, amp=1, z=22)
            for n, bt in enumerate(beats[:4]):
                s.ring(bt, cx, 15, FLAG[n % 3], r=26, width=1, dur=0.4, z=12)
            continue
        sp = obj(s, kind, 2, 22, s.H - 10)
        s.show(sp, a, b, cx, s.H // 2 + 1, enter="top", enter_s=0.35, exit="fade", exit_s=0.3, hits=beats,
               amp=2, z=20)
    end = c.duration - 0.2
    hall(s, OUTRO, end)
    for j, (who, x0) in enumerate((("dancer_m", 8), ("dancer_f", s.W - 9))):
        s.show(art(s, who, 2), OUTRO, end, x0, fy - 9, enter="fade", enter_s=0.4, exit="fade", exit_s=1.2,
               hits=c.beats_in(OUTRO + 0.5, end - 1.5)[j::2], amp=1, z=20)
    s.show(s.word("TEXAS", NEON, shade=(90, 0, 50)), OUTRO + 0.3, end, cx, 15, enter="pop", enter_s=0.3,
           exit="fade", exit_s=1.2, z=24)
    finish(s, sc)


# ------------------------------------------------------------------------- Garage Left: the road at sunrise

def garage_left(s):
    c = s.cues
    sc = events(s)
    W, H = s.W, s.H
    road_y = H - 3
    for kind, a, b, t in sc:
        s.pic(sunrise(s, W, H), a, b, W // 2, H // 2, fade_in=0.25, fade_out=0.3, z=2)
        if kind == "texas":
            truck = art(s, "pickup", 2)
            s.glide(truck, [(a, -16, road_y - 4), (b, W + 16, road_y - 4)], z=22)
            s.show(art(s, "lonestar"), t, b, W // 2, 5, enter="top", enter_s=0.3, exit="fade", exit_s=0.3, z=24)
            s.ring(t + 0.2, W // 2, 5, WHITE, r=20, width=1, dur=0.6, z=12)
            continue
        if kind == "step":
            boot = art(s, "boot", 2)
            pts = [(a, W + 8, road_y - 7)]
            beats = c.beats_in(t, b)
            for n, bt in enumerate(beats):
                pts.append((bt, W + 8 - (n + 1) * (W + 16) / (len(beats) + 1), road_y - 7 - (n % 2) * 2))
            s.glide(boot, pts + [(b, -8, road_y - 7)], z=20)
            continue
        sp = obj(s, kind, 2, 26, H - 2)
        # rolls in from the right, holds in the middle on the word, rolls out left
        s.glide(sp, [(a, W + 12, H // 2), (t + 0.2, W // 2, H // 2), (b - 0.5, W // 2, H // 2),
                     (b, -12, H // 2)], z=20)
    end = c.duration - 0.2
    s.pic(sunrise(s, W, H), OUTRO, end, W // 2, H // 2, fade_in=0.4, fade_out=1.2, z=2)
    s.glide(art(s, "pickup", 2), [(OUTRO, -16, road_y - 4), (end - 1.0, W // 2, road_y - 4), (end, W // 2, road_y - 4)],
            z=22)
    s.show(art(s, "lonestar"), OUTRO + 0.5, end, W // 2, 6, enter="top", enter_s=0.4, exit="fade", exit_s=1.2, z=24)
    finish(s, sc)


# ------------------------------------------------------------------------- Garage Right: the prairie at night

def prairie(s, a, b, fo=0.3):
    W, H = s.W, s.H
    s.wash(a, b, (3, 5, 24), z=1, fade_in=0.25, fade_out=fo)
    s.twinkle(a, b, (WHITE, GOLD), count=8, z=3, fade=0.25)

    def ground(d, im):
        d.rectangle([0, 0, W - 1, 3], fill=(60, 35, 12, 255))
    s.pic(s.drawn(f"ct_ground{W}", W, 4, ground), a, b, W // 2, H - 2, fade_in=0.25, fade_out=fo, z=6)
    for x, fl in ((6, False), (W - 7, True)):
        s.pic(art(s, "cactus", 2, flip=fl), a, b, x, H - 9, fade_in=0.25, fade_out=fo, z=8)


def garage_right(s):
    c = s.cues
    sc = events(s)
    W, H = s.W, s.H
    cx = W // 2
    for kind, a, b, t in sc:
        prairie(s, a, b)
        beats = c.beats_in(t + 0.3, b - 0.3)
        if kind == "texas":
            star = art(s, "lonestar", 3)
            s.show(star, t - 0.1, b, cx, 14, enter="pop", enter_s=0.35, exit="fade", exit_s=0.3, z=22)
            for j, col in enumerate(FLAG):
                s.ring(t + j * 0.18, cx, 14, col, r=36, width=2, dur=0.7, z=12)
            s.show(s.word("TEXAS", WHITE, font=6, shade=RED), t + 0.3, b, cx, 33, enter="bottom", enter_s=0.3,
                   exit="fade", exit_s=0.3, z=24)
            continue
        if kind == "step":
            for j, who in enumerate(("dancer_m", "dancer_f")):
                sp = art(s, who, 2)
                y = H - 13
                pts = [(a, -6 - j * 12, y)]
                for n, bt in enumerate(beats):
                    pts.append((bt, -6 - j * 12 + (n + 1) * (W + 20) / (len(beats) + 1), y - (n + j) % 2))
                s.glide(sp, pts + [(b, W + 8 - j * 12, y)], z=20 + j)
            continue
        sp = obj(s, kind, 3, 30, H - 12)
        s.show(sp, a, b, cx, (H - 4) // 2, enter="top", enter_s=0.4, exit="fade", exit_s=0.3, hits=beats[::2],
               amp=2, z=20)
        s.ring(t + 0.1, cx, (H - 4) // 2, GOLD if kind != "santa" else RED, r=24, width=1, dur=0.6, z=12)
    end = c.duration - 0.2
    prairie(s, OUTRO, end, fo=1.2)
    s.show(art(s, "lonestar", 3), OUTRO + 0.2, end, cx, 14, enter="pop", enter_s=0.4, exit="fade", exit_s=1.2,
           z=22)
    for j, col in enumerate(FLAG):
        s.ring(OUTRO + 0.3 + j * 0.2, cx, 14, col, r=40, width=2, dur=0.8, z=12)
    s.show(s.word("TEXAS", WHITE, font=6, shade=BLUE), OUTRO + 0.6, end, cx, 33, enter="bottom", enter_s=0.3,
           exit="fade", exit_s=1.2, z=24)
    finish(s, sc)
