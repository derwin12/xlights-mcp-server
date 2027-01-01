"""I Gotta Feeling (2026) - the two garage doors tell ONE NIGHT OUT (no video: the short version is a still cover).

    python matrix_scenes.py stories/scenes/igf_garage_left.py  SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/igf_garage_right.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

Each door is its own story on one virtual stage (left door x 0-47, right door x 48-113; y counted up from each door's
bottom row), so things cross from one door to the other:
  intro       dusk: the city skyline rises on both doors, its windows lighting bar by bar; the moon comes up (right)
  hooks       GOOD (left) / NIGHT (right) on every 'good night', a firework over the skyline on each 'night',
              stars twinkling; the final hook adds gold confetti and a huge white-gold burst on the last 'night'
  verse 1     the party limo drives in from the left, across the gap, and parks on the right door, its underglow
              changing colour on the bars
  chants      THE BLACKLIGHT DANCE ROOM (long video): UV dark, equalizer bars bouncing on both doors, a mirror ball on
              the right, glow sticks tossed across the gap on the 'let's', LET'S / DO IT flashing per bar, and a line
              of glow-stick dancers doing a shuffle (user 2026-12-18), one pose per beat, every other one mirrored -
              3 on the left door, 4 on the right
  'feeling'   I GOTTA (left) / FEELING (right)
  verse 2     the toast: a bottle pours into a glass on each door (topped up on 'fill up'), both slide to the gap and clink on each toast word
              (a white ring + sparkle at the gap)
  rap         the dance room again, speakers pumping on the beats on both doors, neon lasers crossing
  bridge      the weekday countdown: a tear-off calendar on the left flips MON..SUN on each sung day; PARTY EVERY DAY
              on the right
  end         the skyline's windows go out and the moon sets as the house fades
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_art import (bars, dancer, disco, eq_heights, glass, glowstick, limo, moon, page, pour, pour_plan,  # noqa: E402
                     skyline, speaker)  # noqa: E402
from igf_common import (BEAT, CHANT1, CHANT2, CYAN, DAYS, DEEP, END, GOLD, HOOKS, INTRO, MAGENTA, NAVY, NEON,
                        VERSE1A, VERSE1B,  # noqa: E402
                        NIGHT, RAP, RED, UV, VERSE1, VERSE2, WHITE, cups, days, doits, nights, rnd, times)

DOOR = 48                     # the left door's width on the virtual stage
SIZES = {"left": (48, 27), "right": (66, 44)}


def build_side(s, side):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    off = 0 if side == "left" else DOOR
    left = side == "left"

    def X(gx):                          # stage x -> this door's x
        return gx - off

    def Y(yb):                          # height above this door's bottom row -> y
        return H - 1 - yb

    def mine(gx):
        return off - 20 <= gx < off + W + 20

    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)

    # ---------------------------------------------------------------- the skyline (intro, hooks, verse 1, end)
    sh = max(10, round(H * 0.42))
    seed = 3 if left else 11
    city_spans = [(INTRO[0] + 1.0, VERSE1A[1])] + [(a, b) for a, b in HOOKS[1:]]
    for a, b in city_spans:
        bb = [a] + c.bars_in(a + 0.5, b - 0.5) + [b]
        for k, (p, q) in enumerate(zip(bb, bb[1:])):
            lit = min(1.0, 0.15 + 0.12 * k) if a < 1.5 else 0.9
            neon = (CYAN, MAGENTA, NEON)[k % 3] if a > 1.5 or k > 6 else None
            key = skyline(s, W, sh, lit, seed, neon)
            if a < 1.5 and k == 0:      # rises from below at dusk
                s.pic(key, p, q, W / 2, H + sh / 2, to=(W / 2, H - sh / 2), z=4)
            else:
                s.pic(key, p, q, W / 2, H - sh / 2, fade_out=0.6 if q == b else 0, z=4)
    # the last hook into the end: windows go out one bar at a time after the last 'night'
    a, b = HOOKS[-1][0], end
    lastn = (nights(s, *HOOKS[-1]) or [HOOKS[-1][1]])[-1]
    pts = [a] + [t for t in c.bars_in(a + 0.5, lastn)] + [lastn + 1.0, lastn + 2.0, END[0] + 1.0, end]
    for k, (p, q) in enumerate(zip(pts, pts[1:])):
        lit = 0.95 if p < lastn else max(0.0, 0.6 - 0.25 * (k - (len(pts) - 5)))
        s.pic(skyline(s, W, sh, lit, seed, GOLD if p < lastn else None), p, q, W / 2, H - sh / 2,
              fade_out=1.5 if q == end else 0, z=4)

    # the moon: rises on the right door at dusk, stays through the hooks, sets at the end
    if not left:
        m = moon(s, 6)
        mx = W - 12
        s.pic(m, INTRO[0] + 9, HOOKS[0][0], mx, H + 7, to=(mx, 9), z=3)
        s.pic(m, HOOKS[0][0], VERSE1A[1], mx, 9, fade_out=0.5, z=3)
        for a, b in HOOKS[1:]:
            s.pic(m, a, b, mx, 9, fade_in=0.6, z=3)
        s.pic(m, HOOKS[-1][1], end, mx, 9, to=(mx + 4, H + 7), z=3)
    else:
        s.pic(moon(s, 3), HOOKS[0][0], VERSE1A[1], 7, 5, fade_in=1.0, fade_out=0.5, z=3)   # a far moon reflection

    # ---------------------------------------------------------------- hooks: GOOD / NIGHT + fireworks
    for hi, (a, b) in enumerate(HOOKS):
        s.twinkle(a, b, (WHITE, (255, 230, 160)) + ((GOLD, RED, NEON) if hi == 2 else ()), count=6 if hi < 2 else 10,
                  z=2)
        for n, t in enumerate(nights(s, a, b)):
            g = [u for u in times(s, "good", t - 2.0, t)]
            t0 = (g[-1] if g else t - 0.6)
            if left:
                s.show(s.word("GOOD", (WHITE, GOLD, WHITE, GOLD)[n % 4], font=6, shade=RED), t0, t + 1.3, W / 2, 6,
                       enter="left", enter_s=0.25, exit="fade", exit_s=0.3, z=30)
            else:
                s.show(s.word("NIGHT", (GOLD, WHITE)[n % 2], font=6, shade=NAVY), t - 0.05, t + 1.3, W / 2, 8,
                       enter="pop", enter_s=0.25, exit="fade", exit_s=0.3, z=30)
            # a firework over this door's skyline: alternating doors, both on the last hook
            if hi == 2 or (n % 2 == 0) == left:
                fx = W * (0.3 + 0.4 * rnd(t, 1 + left))
                fy = H * 0.3
                cols = ((GOLD, RED), (NEON, CYAN), (MAGENTA, WHITE), (RED, GOLD))[(n + hi) % 4]
                s.ring(t + 0.15, fx, fy, cols[0], r=min(W, H) * 0.5, width=2, dur=0.7, z=12)
                s.ring(t + 0.3, fx, fy, cols[1], r=min(W, H) * 0.3, width=1.5, dur=0.6, z=12)
                s.burst(t + 0.15, t + 0.9, cols, n=8, at=(fx, fy), box=(fx - 12, fy - 10, fx + 12, fy + 10), z=11)
        if hi == 2:
            ns = nights(s, a, b)
            if ns:
                t = ns[-1]
                s.wash(t, t + 0.25, WHITE, z=40, fade_out=0.2)
                for k, col in enumerate((GOLD, WHITE, RED, NEON)):
                    s.ring(t + 0.1 + k * 0.15, W / 2, H / 2, col, r=max(W, H), width=3, dur=0.8, z=35)
                s.twinkle(t, end, (GOLD, WHITE), count=20, steps=14, z=36, fade=0.8)

    # ---------------------------------------------------------------- verse 1 (first half): the party limo
    a, b = VERSE1A
    car = limo(s)
    cw = 30
    gy = Y(sh * 0.15 + 4)
    if left:
        s.pic(car, a + 0.5, a + 5.0, -cw / 2, gy, to=(W + cw / 2, gy), z=22)
    else:
        park = W * 0.42
        s.pic(car, a + 0.5 + 5.0 * (DOOR + cw / 2) / (DOOR + cw), a + 5.0 + 1.2, -cw / 2, gy, to=(park, gy), z=22)
        bb = [a + 6.2] + c.bars_in(a + 6.5, b - 0.3) + [b]
        for k, (p, q) in enumerate(zip(bb, bb[1:])):
            s.hold(limo(s, (MAGENTA, CYAN, NEON, GOLD)[k % 4]), p, q, park, gy, hits=c.beats_in(p, q)[::2], amp=1,
                   fade_out=0.4 if q == b else 0, z=22)

    # ---------------------------------------------------------------- the blacklight dance room (chants + rap)
    for ri, (a, b) in enumerate((CHANT1, (CHANT2[0], RAP[1]))):
        if ri == 0:
            b = min(b, (times(s, "feel", a, b) or [b + 1])[0] - 0.6)      # 'I gotta feeling' gets its own words
        s.wash(a, b, (16, 4, 46), z=1, fade_in=0.3, fade_out=0.3)
        n_eq = W // 2
        eh = round(H * 0.25)               # short: the shuffle dancers stand in front
        beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
        for k, (p, q) in enumerate(zip(beats, beats[1:])):
            hs = eq_heights(p, n_eq, 7 if left else 13)
            s.pic(bars(s, W, eh, hs), p, q, W / 2, H - eh / 2, z=6)
        if not left:                    # the mirror ball, turning
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                s.pic(disco(s, 6, k), p, q, W / 2, 9, z=20)
            for t in c.bars_in(a, b):
                s.burst(t, t + 1.4, (CYAN, MAGENTA, NEON, WHITE), n=10, at=(W / 2, 11), z=8)
        else:
            for k, t in enumerate(c.bars_in(a, b)):
                s.sweep(t, t + 0.6, (CYAN, MAGENTA, NEON, UV)[k % 4], ("left", "right")[k % 2], z=8)
        # the shuffle line (the chants only - the rap has the speakers)
        from xlights_mcp.sprites import dancers as dz
        da, db_ = (a, b) if ri == 0 else (CHANT2[0], CHANT2[1])
        dbeats = [da] + c.beats_in(da + 0.1, db_ - 0.1) + [db_]
        seq = dz.timeline("shuffle", len(dbeats))
        n = 3 if left else 4
        cols = [(NEON, MAGENTA), (CYAN, NEON), (MAGENTA, CYAN), ((255, 200, 60), UV)]
        for i in range(n):
            x = W * (i + 0.5) / n
            glow, shirt = cols[(i + (0 if left else 1)) % len(cols)]
            for k, (u, v) in enumerate(zip(dbeats, dbeats[1:])):
                s.pic(dancer(s, seq[k], glow, shirt, mirror=i % 2 == 1, female=(i + (0 if left else 1)) % 2 == 0),
                      u, v, x, H - 9.5, fade_in=0.3 if k == 0 else 0, fade_out=0.3 if v == db_ else 0, z=26)
        # glow sticks tossed across the gap on 'let's' (one per 2 beats at most)
        last = -9
        for n, t in enumerate(doits(s, a, b)):
            if t - last < 2 * BEAT:
                continue
            last = t
            col = (NEON, CYAN, MAGENTA)[n % 3]
            x0, x1 = (DOOR - 18, DOOR + 22) if n % 2 == 0 else (DOOR + 22, DOOR - 18)
            stick = glowstick(s, 5, col, (0, 45, 90, 135)[n % 4])
            if mine(x0) or mine(x1):
                pts = [(t, x0, 14), (t + 0.35, (x0 + x1) / 2, 22), (t + 0.7, x1, 10)]
                s.glide(stick, [(u, X(x), Y(yb)) for u, x, yb in pts], z=28)
        # LET'S / DO IT per bar (chants), speakers pumping (rap)
        for k, t in enumerate(c.bars_in(a, b)):
            in_rap = t >= RAP[0]
            if in_rap:
                spk = 12 if left else 16
                for side_x in ((3 + spk / 2 * 0.75, W - 3 - spk / 2 * 0.75)):
                    for u in c.beats_in(t, t + 4 * BEAT - 0.05):
                        s.pic(speaker(s, round(spk * 0.75), spk, 1), u, u + 0.12, side_x, H - spk / 2 - 1, z=24)
                        s.pic(speaker(s, round(spk * 0.75), spk, 0), u + 0.12, min(u + BEAT, b), side_x,
                              H - spk / 2 - 1, z=24)
                if k % 2 == 0:
                    s.morph(t, t + 1.6, ((0, 0), (W - 1, H * 0.6)), ((0, H * 0.6), (W - 1, 0)), (CYAN, MAGENTA, NEON)[k % 3],
                            head=1, duration=100, z=9)
            elif k % 2 == 0:
                word = s.word("LET'S", NEON, font=6, shade=UV) if left else s.word("DO IT", MAGENTA, font=6, shade=UV)
                u = t + (0 if left else 0.45)
                s.pic(word, u, u + 0.8, W / 2, 6 if left else 20, fade_out=0.25, z=30)

    # 'I gotta feeling'
    for t in times(s, "feel", CHANT1[0], HOOKS[1][0]):
        if left:
            s.show(s.word("I GOTTA", WHITE, font=6, shade=MAGENTA), t - 0.8, HOOKS[1][0], W / 2, H / 2, enter="left",
                   exit="fade", z=30)
        else:
            s.show(s.word("FEELING", NEON, font=6, shade=UV), t, HOOKS[1][0], W / 2, H / 2, enter="pop", exit="fade",
                   z=30)
            s.ring(t, W / 2, H / 2, MAGENTA, r=W * 0.6, width=2, dur=0.7)
        break

    # ---------------------------------------------------------------- the toasts: verse 1's second half, verse 2
    for a, b in (VERSE1B, VERSE2):
        gw, gh = (9, 14) if left else (11, 18)
        home = W / 2
        gap = W - gw / 2 - 1 if left else gw / 2 + 1
        gy = H - gh / 2 - 2
        s.wash(a, b, (30, 10, 20), z=1, fade_in=0.5, fade_out=0.5)
        s.twinkle(a, b, (GOLD, (255, 230, 160)), count=5, z=2)
        toasts = [t for t in cups(s) if a <= t < b]
        bb = [a + 0.3] + c.bars_in(a + 0.5, b - 0.5) + [b - 0.3]
        drink = GOLD if left else RED
        pours, level = pour_plan(s, a, b)
        top = round(gy - gh / 2)
        pour(s, pours, level, round(home), top - (4 if left else 7), top, gh, (14, 9) if left else (20, 14), drink)
        for k, (p, q) in enumerate(zip(bb, bb[1:])):
            g = glass(s, gw, gh, level(q), drink, k % 3 + 1)
            mid = [t for t in toasts if p <= t < q]
            if mid:
                t = mid[0]
                steps = [p] + [u for u in c.beats_in(p + 0.1, t - 0.4)] + [t - 0.35]
                for u, v in zip(steps, steps[1:]):
                    s.pic(glass(s, gw, gh, level(v), drink, k % 3 + 1), u, v, home, gy, z=22)
                s.pic(g, t - 0.35, t, home, gy, to=(gap, gy - 2), z=22)
                s.pic(g, t, t + 0.6, gap, gy - 2, z=22)
                s.pic(g, t + 0.6, q, gap, gy - 2, to=(home, gy), z=22)
                gx = W - 1 if left else 0
                s.ring(t, gx, gy - gh / 2, WHITE, r=14, width=2, dur=0.5, z=26)
                s.twinkle(t, t + 1.0, (WHITE, GOLD), count=30, steps=8, z=25)
                if left:
                    s.pic(s.word("CHEERS", GOLD, font=6, shade=RED), t, t + 1.6, W / 2 - 6, 6, fade_out=0.4, z=30)
                else:
                    s.pic(s.word("CHEERS!", WHITE, font=6, shade=RED), t + 0.2, t + 1.6, W / 2 + 6, 7, fade_out=0.4, z=30)
            else:
                steps = [p] + c.beats_in(p + 0.1, q - 0.1) + [q]
                for u, v in zip(steps, steps[1:]):
                    s.pic(glass(s, gw, gh, level(v), drink, k % 3 + 1), u, v, home, gy,
                          fade_in=0.4 if u == bb[0] else 0, fade_out=0.3 if v == bb[-1] else 0, z=22)


    # ---------------------------------------------------------------- the weekday bridge
    a, b = DAYS
    s.wash(a, b, DEEP, z=1, fade_in=0.3, fade_out=0.3)
    ds = days(s)
    if left:
        pw, ph = 22, 22
        px, py = W / 2, H / 2 + 1
        for n, (t, d) in enumerate(ds):
            t1 = ds[n + 1][0] if n + 1 < len(ds) else b
            s.pic(page(s, pw, ph), t, t1, px, py, z=20)
            s.pic(s.word(d, (RED, NAVY)[d in ("SAT", "SUN")] if d != "FRI" else NEON, font=6), t, t1, px, py + 3,
                  z=21)
            if n + 1 < len(ds):         # the old page tears off and falls
                s.pic(page(s, pw, ph), t1, t1 + 0.6, px, py, to=(px + 10, H + ph), z=19)
        for t in c.bars_in(ds[-1][0] + 0.5 if ds else a, b):
            s.ring(t, px, py, NEON, r=26, width=2, dur=0.6)
    else:
        party = (times(s, "party", a, b + 0.5) or [a + 9.0])[0]
        s.pic(s.word("SEVEN", WHITE, font=6, shade=UV), a + 0.2, party - 0.1, W / 2, 10, fade_in=0.3, z=30)
        s.pic(s.word("DAYS", NEON, font=6, shade=UV), a + 0.9, party - 0.1, W / 2, 20, fade_in=0.3, z=30)
        for k, t in enumerate(c.beats_in(a, party)):
            s.pic(bars(s, W, 10, eq_heights(t, W // 2, 21)), t, t + BEAT, W / 2, H - 5, z=6)
        s.letters("PARTY", party, b, W / 2, 14, color=(NEON, MAGENTA, CYAN, GOLD, RED), shade=UV,
                  hits=c.beats_in(party, b), enter="top", exit=None, z=30)
        s.show(s.word("EVERY DAY", WHITE, font=6, shade=MAGENTA), party + 0.5, b, W / 2, 28, enter="bottom",
               exit="fade", z=30)
        for t in c.beats_in(party, b):
            s.ring(t, W / 2, 14, (NEON, MAGENTA, CYAN)[int(t * 2) % 3], r=W * 0.6, width=2, dur=0.45)

    # ---------------------------------------------------------------- end: the house goes dark with the windows
    s.windows = [(0.0, c.duration)]
