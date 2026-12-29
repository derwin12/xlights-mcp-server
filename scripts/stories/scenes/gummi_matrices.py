"""Gummibar 'Ring The Bells' - Matrix - 1L and Matrix - 2R (48x32), each its own story (no singing face: the
singer is the video's mascot, so the gnomes and bulbs sing).

    python matrix_scenes.py stories/scenes/gummi_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --out SEQ
    python matrix_scenes.py stories/scenes/gummi_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  1L  THE BELL TOWER: two gold bells under an arch of candy canes, rocking in turn on the beats in the hooks, rings on
      'ding', RING on 'ring'; verses: the bells at rest, rainbow string lights blinking, lollipops either side;
      pre-choruses: the bells ring faster (every beat, then half beat); bridge: snow on the tower, the bells swaying
      slowly, snowflakes on 'snowflakes'
  2R  THE DANCE FLOOR: the rainbow light-up floor, a row of four gingerbread men jumping on 'jump' and dancing on
      the beats; hooks: confetti + a white flash on each 'hey', presents popping on 'ding'; bridge: they ride sleds
      across on 'slide', step left / right with the song, clap; v2: they stretch up for a star
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gummi_common as C  # noqa: E402
from gummi_common import (CYAN, GOLD, GREEN, ICE, LEMON, NIGHT, ORANGE, PINK, PURPLE, RAINBOW, RED, SNOW, WHITE,
                          bars, beats, bell, cane, dance_floor, dancer, drop_burst, first, frames, gingerbread, jumper,
                          lollipop, part, present, sled, snowflake, star5, string_lights, sway, swing_line,
                          times)  # noqa: E402

M = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
WHICH = "2r" if "2R" in M else "1l"
PREFIX = f"gummi_mx_{WHICH}"


def bell_tower(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    BW = 14
    bx = (X - 9, X + 9)
    by = 15

    def arch(a, b):
        s.pic(cane(s, 6, 26), a, b, 4, H - 13, z=5)
        s.pic(cane(s, 6, 26, flip=True), a, b, W - 5, H - 13, z=5)
        frames(s, lambda k: string_lights(s, W - 8, k, sag=3), a, b, X, 2, step=0.42, z=6)

    def ring_bell(j, t, dur=0.4):
        for i, tl in enumerate((-2, 2, -1, 0)):
            p = t + i * dur / 4
            s.pic(bell(s, BW, tl if j == 0 else -tl), p, p + dur / 4, bx[j], by, z=20)

    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        arch(a, b)
        if kind in ("intro", "verse", "outro"):
            for j in (0, 1):
                s.pic(bell(s, BW), a, b, bx[j], by, z=18)
            hits = times(s, "ring", a, b) + times(s, "bells", a, b)
            for k, t in enumerate(hits):
                ring_bell(k % 2, t)
                s.ring(t, bx[k % 2], by + 7, col[0], r=26, width=2, dur=0.6)
            s.twinkle(a, b, (col[0], col[1], WHITE), count=5, z=1)
            swing_line(s, a, b, (col[0], col[1]), head=2, z=2, hits=bars(s, a, b))
        elif kind == "chorus":
            pts = [a] + [t for t in beats(s, a, b) if t > a + 0.05]
            busy = set()
            for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
                j = k % 2
                ring_bell(j, p, min(0.4, q - p))
                s.pic(bell(s, BW), p, q, bx[1 - j], by, z=18)
                if q - p > 0.42:
                    s.pic(bell(s, BW), p + 0.4, q, bx[j], by, z=18)
            for t in times(s, "ding", a, b):
                for j in (0, 1):
                    s.ring(t, bx[j], by + 7, RAINBOW[(int(t * 10) + j * 3) % 8], r=30, width=2, dur=0.6, z=25)
            for t in times(s, "ring", a, b):
                s.show(s.word("RING", WHITE, font=6, shade=col[0]), t, t + 0.6, X, H - 5, enter="pop", z=30)
            s.twinkle(a, b, RAINBOW[:6], count=10, steps=12, z=1)
        elif kind == "pre":
            from gummi_fx import ramp_marks
            pts = ramp_marks(s, a, b)
            for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
                j = k % 2
                ring_bell(j, p, min(0.4, q - p))
                s.pic(bell(s, BW), p, q, bx[1 - j], by, z=18)
            for k, t in enumerate(beats(s, a, b)):
                rc = RAINBOW[k % 8]
                s.morph(t, t + 0.45, ((0, H - 1), (W - 1, H - 1)), ((0, 0), (W - 1, 0)), [rc, rc], head=2,
                        duration=70, z=2)
        elif kind == "bridge":
            s.snow(a, b, count=8, speed=8, z=2)
            for j in (0, 1):
                sway(s, bell(s, BW), a, b, bx[j], by, amp=1, every=4, z=18)
            t = first(s, "snowflakes", a, b, 112.95)
            for j in range(4):
                s.pic(snowflake(s, 9, (ICE, WHITE)[j % 2]), t + j * 0.15, t + 3, 6 + j * 12, -5,
                      to=(6 + j * 12, H - 6), z=24, fade_out=0.5)
    for t in C.DROPS:
        drop_burst(s, t, X, by)


def dance_party(s):
    W, H = s.W, s.H
    X = W / 2
    end = s.cues.duration - 0.2
    GH = 16
    xs = [8, 20, 32, 44]
    gy = H - 8 - GH / 2
    rnd = random.Random(11)
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = C.KIND[name]
        col = C.COLS[name]
        if kind == "bridge":
            snowk = s.drawn(f"g_snowfloor{W}", W, 6, lambda d, im: d.rectangle([0, 0, W - 1, 5],
                                                                             fill=SNOW + (255,)))
            s.pic(snowk, a, b, X, H - 3, z=3)
            s.snow(a, b, count=8, speed=10, z=2)
            sk = sled(s, 14)
            for k, t in enumerate(times(s, "slide", a, b)[:3] + times(s, "whee", a, b)):
                y = 8 + (k % 3) * 7
                s.pic(sk, t, t + 1.1, -8, y, to=(W + 8, y), z=20)
            t0 = first(s, "snowflakes", a, b, 112.95) + 2.9
            lr = sorted([(t, "left") for t in times(s, "left", a, b)] + [(t, "right") for t in times(s, "right", a, b)]
                        + [(t, "clap") for t in times(s, "clap", a, b)] + [(t, "toes") for t in times(s, "toes", a, b)]
                        + [(t, "wave") for t in times(s, "wiggle", a, b)] + [(t, "up") for t in times(s, "shake", a, b)])
            marks = [(t0, "down")] + lr + [(b, "down")]
            off = 0
            for (p, pz), (q, _) in zip(marks, marks[1:]):
                off = max(-3, min(3, off + (-1 if pz == "left" else 1 if pz == "right" else 0)))
                for x in xs:
                    s.pic(gingerbread(s, GH, pz), p, q, x + off, H - 6 - GH / 2, z=20)
                if pz == "clap":
                    s.wash(p, p + 0.12, WHITE, z=34, fade_out=0.1)
            continue
        frames(s, lambda k: dance_floor(s, W, 8, k, tile=4), a, b, X, H - 4, step=60 / 144, z=3)
        jumps = sorted(times(s, "jump", a, b) + times(s, "up", a, b))
        if name == "v2":
            reach = sorted(times(s, "reach", a, b) + times(s, "stretch", a, b) + times(s, "touch", a, b) +
                           times(s, "sky", a, b))
            st_t = first(s, "star", a, b, 51.46)
            s.pic(star5(s, 9), st_t - 0.8, st_t, X, -5, to=(X, 6), z=26)
            s.pic(star5(s, 9), st_t, b - 0.5, X, 6, z=26, fade_out=0.4)
            s.ring(st_t, X, 6, GOLD, r=30, width=2, dur=0.6)
            jumps = reach
        for j, x in enumerate(xs):
            if jumps:
                jumper(s, GH, a, b, x, gy, jumps, height=4, z=20 + j)
            else:
                dancer(s, GH, a, b, x, gy, every=1, z=20 + j, flip=bool(j % 2))
        if kind == "chorus":
            for t in times(s, "hey", a, b):
                s.wash(t, t + 0.12, WHITE, z=34, fade_out=0.08)
                s.show(s.word("HEY!", WHITE, font=6, shade=col[0]), t, t + 0.35, X, 6, enter="pop", z=30)
            for k, t in enumerate(times(s, "ding", a, b) + times(s, "bells", a, b)):
                x = rnd.choice(xs)
                cc = RAINBOW[(k * 3) % 8]
                for jj, ld in enumerate((0.0, 0.5, 1.0)):
                    s.pic(present(s, 9, 8, cc, WHITE, ld), t + jj * 0.08, t + jj * 0.08 + 0.08, x, 5, z=25)
                s.ring(t + 0.2, x, 4, cc, r=10, width=1, dur=0.4, z=25)
            s.twinkle(a, b, RAINBOW[:6], count=12, steps=10, z=1)
        else:
            s.twinkle(a, b, (col[0], col[1]), count=5, z=1)
    for t in C.DROPS:
        drop_burst(s, t, X, H / 2)


def build(s):
    (dance_party if WHICH == "2r" else bell_tower)(s)
