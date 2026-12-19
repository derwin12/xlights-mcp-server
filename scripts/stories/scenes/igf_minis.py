"""I Gotta Feeling (2026) - Matrix-mini-left / right (25x24 each, one stage): THE BALLOONS.

    python matrix_scenes.py stories/scenes/igf_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Party balloons on strings, one bunch per window (user 2026-12-18: not the same thing for too long at the start):
the intro starts with one balloon per window inflating, then the bunch fills in one balloon every 2 bars; verse 1
sways side to side on the beats, then party bunting is strung across both windows with confetti; verse 2 sways
under bunting in other colours. Hooks: the bunches bob on the beats; on each 'night' one balloon floats off its
bunch and drifts across the wall to the other window. Chants and rap: blacklight - the balloons glow neon and a beach
ball bounces back and forth across the wall on the bars. Bridge: one balloon per sung day rises out of the left bunch.
Toasts: both bunches jump. End: every balloon lets go and floats up out of the windows.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_art import dance  # noqa: E402
from igf_common import (CHANT1, CHANT2, CYAN, DAYS, END, GOLD, GREEN, HOOKS, INTRO, MAGENTA, NEON, RAP, RED,  # noqa: E402
                        UV, VERSE1A, VERSE1B, VERSE2, WHITE, cups, days, nights, part)

PREFIX = "igf_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
NORMAL = (RED, GREEN, GOLD, WHITE, MAGENTA)
GLOW = (NEON, CYAN, MAGENTA, UV, NEON)


def _c(col, a=255):
    return tuple(col[:3]) + (a,)


def balloon(s, col, string=8):
    def draw(d, im):
        d.ellipse([0, 0, 4, 5], fill=_c(col))
        d.point((1, 1), fill=_c(WHITE))
        d.point((2, 6), fill=_c(col))
        for y in range(7, 7 + string):
            d.point((2 + (y // 3) % 2 - 1 + 1, y), fill=_c((150, 150, 160)))
    return s.drawn(f"igf_balloon_{'%02x%02x%02x' % col}_{string}", 5, 7 + string, draw)


def ball(s):
    def draw(d, im):
        d.ellipse([0, 0, 5, 5], fill=_c(WHITE))
        d.pieslice([0, 0, 5, 5], 0, 120, fill=_c(RED))
        d.pieslice([0, 0, 5, 5], 120, 240, fill=_c(CYAN))
    return s.drawn("igf_beachball", 6, 6, draw)


def big_balloon(s, col, r):
    """A balloon being blown up: radius r (1..4), a knot, no string yet."""
    def draw(d, im):
        d.ellipse([0, 0, 2 * r, round(2.3 * r)], fill=_c(col))
        d.point((max(0, r - 1), max(0, r - 1)), fill=_c(WHITE))
        d.point((r, round(2.3 * r) + 1), fill=_c(col))
    return s.drawn(f"igf_blow_{'%02x%02x%02x' % col}_{r}", 2 * r + 1, round(2.3 * r) + 2, draw)


def bunting(s, w, cols):
    """A string of pennant flags w wide (4 rows): a cord with a triangle every 4 px."""
    def draw(d, im):
        for x in range(w):
            d.point((x, 0), fill=_c((150, 150, 160)))
        for k, x in enumerate(range(1, w - 2, 4)):
            col = cols[k % len(cols)]
            d.polygon([(x, 1), (x + 2, 1), (x + 1, 3)], fill=_c(col))
    return s.drawn(f"igf_bunting{w}_{len(cols)}_{'%02x%02x%02x' % cols[0]}", w, 4, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    st_l, st_r = s.on(L), s.on(R)
    for st in (st_l, st_r):
        st.wash(0, end, (6, 4, 20), z=0, fade_in=1.5, fade_out=1.5)
    bunch = [(-6, -4, 10), (-2, -7, 13), (2, -5, 11), (6, -3, 9), (0, -1, 7)]     # dx, dy, string length
    jumps = [t for t in cups(s)]
    letgo = END[0] - 0.5
    marks = sorted(set([0.6] + c.bars_in(0.7, letgo - 0.1) + [letgo]))
    ib = c.bars_in(INTRO[0] + 0.6, INTRO[1])
    blow_end = ib[6] if len(ib) > 8 else INTRO[1] - 8
    # intro: one balloon per window blown up (a size per bar), then the bunch fills in from blow_end
    for side, (x0, y0) in ((0, (lx, ly)), (1, (rx, ry))):
        steps = [0.6] + [t for t in ib if t < blow_end] + [blow_end]
        for k, (p, q) in enumerate(zip(steps, steps[1:])):
            key = big_balloon(s, (RED, GOLD)[side], min(4, 1 + k // 2))
            s.pic(key, p, q, x0, y0 + 2, fade_in=0.8 if k == 0 else 0, z=20)
    # dancers (user 2026-12-18: more activity on the minis, ~2:00 and ~2:50): one per window facing each other,
    # shuffle in the chants and the rap, party moves in hook 2, the floss through the weekdays; the balloon bunches
    # step aside while they dance
    DANCE = [((CHANT1[0], CHANT1[1]), "shuffle", ((NEON, MAGENTA), (CYAN, UV))),
             ((CHANT2[0], RAP[1]), "shuffle", ((MAGENTA, CYAN), (NEON, UV))),
             ((HOOKS[1][0] + 0.2, HOOKS[1][1]), "party", ((GOLD, RED), (WHITE, GREEN))),
             ((DAYS[0], DAYS[1]), "floss", ((CYAN, MAGENTA), (NEON, UV)))]
    for p, q in zip(marks, marks[1:]):
        if p < blow_end - 0.05:
            continue
        if any(a - 0.3 <= (p + q) / 2 < b for (a, b), _, _ in DANCE):
            continue
        pt = part(p)
        glow = pt in ("chant", "rap")
        cols = GLOW if glow else NORMAL
        hits = c.beats_in(p + 0.05, q - 0.05)[::2] + [t for t in jumps if p <= t < q]
        shown = len(bunch)
        if p < INTRO[1]:
            shown = min(len(bunch), 1 + sum(1 for t in ib if blow_end <= t <= p) // 2 + 1)
        sway = VERSE1A[0] <= p < VERSE1A[1] or VERSE2[0] <= p < VERSE2[1]
        for side, (x0, y0) in ((0, (lx, ly)), (1, (rx, ry))):
            for i, (dx, dy, ln) in enumerate(bunch[:shown]):
                col = cols[(i + side * 2) % len(cols)]
                key = balloon(s, col, ln)
                h = s.size(key)[1]
                y = y0 + 12 - h / 2 - 1 + dy + 4
                if sway:
                    bt = [p] + c.beats_in(p + 0.05, q - 0.05) + [q]
                    for j, (u, v) in enumerate(zip(bt, bt[1:])):
                        x = x0 + dx + (1 if j % 2 == 0 else -1) * (1 if side == 0 else -1)
                        s.pic(key, u, v, x, y, z=20 + i)
                else:
                    s.hold(key, p, q, x0 + dx, y, hits=hits[i % 2::2] if i % 2 else hits,
                           amp=1 if not (p <= (jumps or [-9])[0] < q) else 3, z=20 + i)
    # bunting across both windows: verse 1's second half and verse 2
    left_edge, right_edge = lx - 13, rx + 13
    bw = int(right_edge - left_edge)
    for (a, b), cols in ((VERSE1B, (RED, GREEN, GOLD, WHITE)), (VERSE2, (MAGENTA, CYAN, NEON, GOLD))):
        ytop = min(ly, ry) - 10
        s.pic(bunting(s, bw, cols), a, a + 0.6, (left_edge + right_edge) / 2, ytop - 6,
              to=((left_edge + right_edge) / 2, ytop), z=30)
        s.pic(bunting(s, bw, cols), a + 0.6, b, (left_edge + right_edge) / 2, ytop, fade_out=0.4, z=30)
        for st in (st_l, st_r):
            st.twinkle(a, b, cols, count=5, steps=20, z=3)

    # a balloon drifts across on every 'night'
    for n, t in enumerate(nights(s)):
        col = NORMAL[n % len(NORMAL)]
        key = balloon(s, col, 6)
        a, b = ((lx, rx) if n % 2 == 0 else (rx, lx))
        top = min(ly, ry) - 9
        s.glide(key, [(t, a, top + 2), (t + 1.2, (a + b) / 2, top - 4), (t + 2.4, b, top - 12)], z=30)
    # the beach ball in the chants and the rap
    for a, b in (CHANT1, (CHANT2[0], RAP[1])):
        bs = c.bars_in(a, b)
        for k, t in enumerate(bs):
            x0, x1 = (lx, rx) if k % 2 == 0 else (rx, lx)
            yb = max(ly, ry) + 8
            s.glide(ball(s), [(t, x0, yb), (t + 0.45, (x0 + x1) / 2, yb - 14), (t + 0.9, x1, yb)], z=32)
    # the bridge: one balloon per sung day rises out of the left bunch
    for n, (t, d) in enumerate(days(s)):
        s.glide(balloon(s, (RED, GOLD, NEON, CYAN, MAGENTA, GREEN, WHITE, GOLD)[n % 8], 5),
                [(t, lx + (n % 3 - 1) * 4, ly + 2), (t + 2.5, lx + (n % 3 - 1) * 6, ly - 20)], z=31)
    for (a, b), rt, outs in DANCE:
        dance(s, a, b, [lx, rx], ly + 11, rt, outs, z=24)      # feet on each window's bottom row

    # the end: they all let go
    for side, (x0, y0) in ((0, (lx, ly)), (1, (rx, ry))):
        for i, (dx, dy, ln) in enumerate(bunch):
            key = balloon(s, (GOLD, WHITE, RED, GREEN, MAGENTA)[(i + side) % 5], ln)
            h = s.size(key)[1]
            y = y0 + 12 - h / 2 - 1 + dy + 4
            t = letgo + i * 0.25
            s.pic(key, letgo, t, x0 + dx, y, z=20 + i)
            s.pic(key, t, end, x0 + dx, y, to=(x0 + dx + (i - 2), y - 34), z=20 + i)
    for st in (st_l, st_r):
        st.twinkle(HOOKS[-1][0], END[0], (GOLD, WHITE, RED, GREEN), count=4, z=3)
        st.wash(DAYS[0], DAYS[1], (20, 6, 30), z=1, fade_in=0.3, fade_out=0.3)
    s.windows = [(0.0, end)]
