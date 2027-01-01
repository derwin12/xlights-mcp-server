"""One More Time - the whole skit on Matrix Garage Right (66x44). Matrix Garage Left stays EMPTY (user 2026-12-18).

    python matrix_scenes.py stories/scenes/omt_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

A construction worker (hard hat, hi-vis vest; omt_worker.py) dances on a little stage. On the hook he rips off his
vest and throws it onto a pile at the left of the door - there is always one more underneath; the last one is gold
sequins.  ONE / MORE / TIME stack up top-left on each sung 'one more time'.
  intro      dark stage, a spotlight comes up, he jogs in from the right and waves to the crowd
  groove     bounce, then arm pumps; the stage lamps come on
  hooks      a different move every 2 bars (pump, disco point, running man, kicks, hands up, hips, star jumps);
             vest throws (omt_common.throws); lamps flash on the beats
  breakdown  purple night, snow; he jogs over to the vest pile and sits on it with a steaming coffee, nodding on
             the beats (the words move to the empty spotlight meanwhile)
  filtered   he hops up and jogs back; a slow wave / disco point; one throw
  build      running man, the lamps strobe faster; a FLURRY - a vest a bar over the last 4 bars, the pile shoots up
  final      the GOLD sequin vest: every move, confetti; on the last 'one more time' he rips off the gold too -
             a red Christmas sweater underneath (red / green rings, twinkle)
  end        a bow in the sweater
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from omt_common import (BEAT, BUILD, RIDE, BREAKDOWN, END, FILTERED, GOLD, GROOVE, HIVIS, HOOKS, INTRO, ORANGE,  # noqa: E402
                        PINK, PURPLE, RED, GREEN, STAGE, WHITE, BLUE, omt, rnd, throw_plan)
from omt_common import vest_at as _vest_at  # noqa: E402
from omt_worker import MOVES, VESTS, coffee, pin, sprite_size, vest_icon, worker  # noqa: E402

PREFIX = "omt_garage"
HOOK_MOVES = ["pump", "disco", "running", "kicks", "hands_up", "hips", "star", "pump", "disco", "kicks"]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    k = H / 44                               # 1.0 on the 66x44 door
    floor = round(H - 4 * k)                 # feet line
    fh = round(34 * k)                       # worker height
    wx = round(W * 0.66)                     # worker centre x
    wy = floor - fh / 2
    pile_x, pile_y = round(W * 0.17), floor + 1
    beats = c.beats

    def img(pose, vest, frame=0):
        fr = frame % 3 if vest == "gold" else 0
        key = f"omt_w{fh}_{pose}_{vest}_{fr}"
        if s._key(key) not in s.images:
            s.image(key, worker(pose, fh, vest, frame=fr))
        return s._key(key)

    def vimg(vest, h, frame=0):
        key = f"omt_v{h}_{vest}_{frame % 3 if vest == 'gold' else 0}"
        if s._key(key) not in s.images:
            s.image(key, vest_icon(h, vest, frame))
        return s._key(key)

    # ---- the beat grid of half beats
    def half_beats(t0, t1):
        out = []
        for b in beats:
            for t in (b, b + BEAT / 2):
                if t0 - 1e-3 <= t < t1:
                    out.append(t)
        if not out or out[0] > t0 + 0.01:
            out.insert(0, t0)
        return out

    # ---- which vest when: omt_common.throw_plan (hooks, filtered, build, the flurry, gold, the sweater)
    tp = throw_plan(s)
    th = [x for x, _, _ in tp]
    order = [tp[0][1]] if tp else ["lime"]

    def vest_at(t):
        return _vest_at(s, t)

    # ---- the coffee break (breakdown): jog to the vest pile, sit on it with a coffee, nod on the beats;
    # hop up when the filtered vocal comes in and jog back to the spotlight
    fbars = c.bars_in(FILTERED[0] - 0.1, FILTERED[1])
    back_t = fbars[1] if len(fbars) > 1 else FILTERED[0] + 4 * BEAT
    walk_t = (c.bars_in(*BREAKDOWN)[2:3] or [BREAKDOWN[0] + 8 * BEAT])[0]

    # ---- the dance plan: (t0, t1, move, half-beats per pose)
    plan = []
    a0 = INTRO[0] + 6.5
    plan.append((a0, INTRO[1], "wave", 2))
    plan.append((GROOVE[0], GROOVE[0] + (GROOVE[1] - GROOVE[0]) / 2, "bounce", 1))
    plan.append((GROOVE[0] + (GROOVE[1] - GROOVE[0]) / 2, GROOVE[1], "pump", 1))
    for hi, (a, b) in enumerate(HOOKS[:2] + [RIDE] + HOOKS[2:]):
        bars = c.bars_in(a, b) + [b]
        for j in range(0, len(bars) - 1, 2):
            mv = HOOK_MOVES[(j // 2 + hi * 3) % len(HOOK_MOVES)]
            plan.append((bars[j], bars[min(j + 2, len(bars) - 1)], mv, 1))
    plan.append((BREAKDOWN[0], walk_t, "hips", 2))
    plan.append((walk_t, back_t, "BREAK", 1))
    fb = [back_t] + c.bars_in(back_t + 0.1, FILTERED[1]) + [FILTERED[1]]
    for j in range(0, len(fb) - 1, 4):
        plan.append((fb[j], fb[min(j + 4, len(fb) - 1)], ("wave", "disco", "hips", "bounce")[(j // 4) % 4], 2))
    bb = c.bars_in(*BUILD) + [BUILD[1]]
    plan.append((BUILD[0], bb[max(0, len(bb) - 3)], "running", 1))
    plan.append((bb[max(0, len(bb) - 3)], BUILD[1], "star", 1))
    if HOOKS[-1][1] < END[0]:
        pass
    # gaps between the parts (e.g. hook 2 -> breakdown) fill with a bounce
    plan.sort()
    filled, t = [], a0
    for p in plan:
        if p[0] > t + 0.05:
            filled.append((t, p[0], "bounce", 1))
        filled.append(p)
        t = max(t, p[1])
    if t < END[0]:
        filled.append((t, END[0], "bounce", 1))

    # throws interrupt the dance: rip for one beat, throw for one beat
    busy = [(t, t + 2 * BEAT) for t in th]

    def free(t):
        return not any(a - 1e-3 <= t < b for a, b in busy)

    # ---- intro: the spotlight comes up, he jogs in from the right
    s.wash(0, end, STAGE, z=0, fade_in=1.0, fade_out=1.0)
    spot = s.drawn(f"omt_spot{W}x{H}", W, H, lambda d, im: d.polygon(
        [(wx - 4 * k, 0), (wx + 4 * k, 0), (wx + 16 * k, floor + 1), (wx - 16 * k, floor + 1)], fill=(34, 34, 52, 255))
        or pin(im))
    s.pic(spot, 2.0, end, W / 2, H / 2, fade_in=1.5, fade_out=1.0, z=2)
    floor_key = s.drawn(f"omt_floor{W}x{H}", W, H - floor, lambda d, im: [
        d.rectangle([0, 0, W - 1, H - floor - 1], fill=(20, 24, 70, 255)),
        d.line([0, 0, W - 1, 0], fill=(90, 110, 220, 255))])
    s.pic(floor_key, 0.5, end, W / 2, floor + (H - floor) / 2, fade_in=1.0, fade_out=1.0, z=3)
    t_in0, t_in1 = 3.0, a0
    steps = half_beats(t_in0, t_in1)
    for i, t in enumerate(steps):
        t2 = steps[i + 1] if i + 1 < len(steps) else t_in1
        f0 = (t - t_in0) / (t_in1 - t_in0)
        f1 = (t2 - t_in0) / (t_in1 - t_in0)
        x0 = W + 10 * k + (wx - W - 10 * k) * f0
        x1 = W + 10 * k + (wx - W - 10 * k) * f1
        s.pic(img(("run1", "run2")[i % 2], order[0]), t, t2, x0, wy, to=(x1, wy), z=20)

    # ---- the dance
    frame = 0
    for a, b, mv, per in filled:
        if mv == "BREAK":
            continue
        poses = MOVES[mv]
        hb = half_beats(a, b)
        steps_ = hb[::per]
        for i, t in enumerate(steps_):
            t2 = steps_[i + 1] if i + 1 < len(steps_) else b
            if not free(t):
                continue
            # cut a pose short where a throw starts
            nxt = min([x for x, _ in busy if t < x < t2] or [t2])
            s.pic(img(poses[i % len(poses)], vest_at(t), frame), t, nxt, wx, wy, z=20)
            frame += 1
    # the bow at the end
    s.pic(img("bow", vest_at(END[0]), frame), END[0], end, wx, wy, fade_out=1.0, z=20)

    # ---- throws: rip (old vest), throw (new vest), the vest flies onto the pile (3 columns, rising)
    vh = max(4, round(5 * k))

    def pile_pos(i):
        col, row = i % 3, i // 3
        return pile_x + (col - 1) * 6 * k + (row % 2) * k, pile_y - vh / 2 - row * 2.5 * k

    for i, (t, old, new) in enumerate(tp):
        s.pic(img("rip", old, i), t, t + BEAT, wx, wy, z=20)
        s.pic(img("throw", new, i), t + BEAT, t + 2 * BEAT, wx, wy, z=20)
        px, py = pile_pos(i)
        hand = (wx + 5 * k, wy - 14 * k)
        top = min(hand[1], py) - 10 * k
        ta = t + BEAT
        s.glide(vimg(old, vh), [(ta, *hand), (ta + 0.35, (hand[0] + px) / 2, top), (ta + 0.75, px, py)], z=26)
        s.pic(vimg(old, vh), ta + 0.75, end, px, py, fade_out=1.0, z=10 + i)
        s.ring(ta + 0.75, px, py, WHITE, r=8 * k, width=1, dur=0.4)
        if new == "sweater":        # the Christmas reveal
            s.wash(ta, ta + 0.25, WHITE, z=30, fade_out=0.2)
            s.ring(ta, wx, wy, RED, r=40 * k, width=2, dur=0.6)
            s.ring(ta + 0.3, wx, wy, GREEN, r=40 * k, width=2, dur=0.6)
            s.twinkle(ta, end, (RED, GREEN, WHITE), count=10, z=5)

    # ---- the coffee break
    n_before = sum(1 for x in th if x + BEAT + 0.75 < walk_t)
    rows = max(1, (n_before + 2) // 3)
    seat_y = pile_y - vh - (rows - 1) * 2.5 * k
    sx = pile_x
    sy = seat_y - (18.5 + 0.5) * fh / 24 + fh / 2 + 1          # hips (unit 18.5 when sitting) on the pile top
    jog_to = (c.bars_in(walk_t + 0.1, back_t) or [walk_t + 4 * BEAT])[0]
    v_b = vest_at(walk_t)
    steps = half_beats(walk_t, jog_to)
    for i, u in enumerate(steps):
        u2 = steps[i + 1] if i + 1 < len(steps) else jog_to
        f0, f1 = (u - walk_t) / (jog_to - walk_t), (u2 - walk_t) / (jog_to - walk_t)
        s.pic(img(("run1", "run2")[i % 2], v_b), u, u2, wx + (sx - wx) * f0, wy, to=(wx + (sx - wx) * f1, wy), z=20)
    up_t = FILTERED[0]
    bts = [jog_to] + c.beats_in(jog_to + 0.05, up_t) + [up_t]
    cupk = {}
    for f in (0, 1):
        name = f"omt_cup{fh}_{f}"
        cupk[f] = s._key(name) if s._key(name) in s.images else s.image(name, coffee(fh, f))
    cw, chh = s.size(cupk[0])
    for i, (u, u2) in enumerate(zip(bts, bts[1:])):
        s.pic(img(("sit", "sit2")[i % 2], v_b), u, u2, sx, sy, z=20)
        s.pic(cupk[i % 2], u, u2, sx + 4.8 * fh / 34, sy + 3.5 * fh / 34 - chh / 2 + 1, z=21)
    # hop up, jog back
    s.pic(img("star", v_b), up_t, up_t + BEAT, sx, wy, z=20)
    steps = half_beats(up_t + BEAT, back_t)
    for i, u in enumerate(steps):
        u2 = steps[i + 1] if i + 1 < len(steps) else back_t
        f0 = (u - up_t - BEAT) / (back_t - up_t - BEAT)
        f1 = (u2 - up_t - BEAT) / (back_t - up_t - BEAT)
        s.pic(img(("run1", "run2")[i % 2], v_b), u, u2, sx + (wx - sx) * f0, wy, to=(sx + (wx - sx) * f1, wy), z=20)

    # ---- stage lamps: a row along the top, lit from the groove; flashing on hook beats
    lamp_cols = [HIVIS, ORANGE, PINK, BLUE, GREEN, RED, PURPLE, GOLD]
    n_l = 8
    xs = [round((i + 0.5) * W / n_l) for i in range(n_l)]

    def lamps(name, cols):
        return s.drawn(f"omt_lamps{name}{W}", W, 2, lambda d, im: [
            d.rectangle([x - 1, 0, x + 1, 1], fill=cols[i % len(cols)] + (255,)) for i, x in enumerate(xs)] + [pin(im)])

    lit = lamps("a", lamp_cols)
    lit2 = lamps("b", lamp_cols[4:] + lamp_cols[:4])
    s.pic(lit, GROOVE[0], HOOKS[0][0], W / 2, 1, fade_in=0.5, z=5)
    for a, b in HOOKS + [BUILD]:
        bt = c.beats_in(a, b)
        for i, t in enumerate(bt):
            t2 = bt[i + 1] if i + 1 < len(bt) else b
            s.pic(lit if i % 2 == 0 else lit2, t, t2, W / 2, 1, z=5)
    for a, b in (HOOKS[0][1], HOOKS[1][0]), (HOOKS[1][1], BREAKDOWN[0]), (FILTERED[0], BUILD[0]):
        if b > a:
            s.pic(lit, a, b, W / 2, 1, z=5)
    # build: lamps strobe faster through the last 8 bars
    bb = c.bars_in(*BUILD)
    for t in bb[-8:]:
        s.wash(t, t + 0.1, (60, 60, 90), z=1, fade_out=0.08)

    # ---- breakdown: purple night, snow
    s.wash(BREAKDOWN[0], BREAKDOWN[1], (24, 6, 50), z=1, fade_in=0.6, fade_out=0.6)
    s.snow(BREAKDOWN[0] + 0.5, FILTERED[1], count=6, speed=8, z=6)

    # ---- words: ONE / MORE / TIME on each sung 'one more time' (hooks every other one; final + build all)
    wx0 = round(W * 0.2)
    ws = c.words
    shown = 0
    for t in omt(s):
        in_hook = any(a <= t < b for a, b in HOOKS[:-1])
        if in_hook and shown % 2:
            shown += 1
            continue
        shown += 1
        i = next(j for j, (w, st, _) in enumerate(ws) if abs(st - t) < 1e-6)
        trio = ws[i:i + 3]
        t_end = trio[-1][2] + 0.4
        cols = (HIVIS, ORANGE, PINK) if vest_at(t) != "gold" else (GOLD, WHITE, GOLD)
        for j, (w, st, _) in enumerate(trio):
            word = ("ONE", "MORE", "TIME")[j]
            # on the coffee break he sits under the words' corner: put them in the empty spotlight instead
            xw = wx if walk_t <= t < back_t else wx0
            s.show(s.word(word, cols[j], font=6, shade=(40, 20, 60)), st, max(t_end, st + 0.3), xw,
                   5 * k + j * 8 * k, enter="pop", exit="fade", exit_s=0.2, z=40)

    # ---- final: confetti
    fa, fb_ = HOOKS[-1]
    s.twinkle(fa, END[1] - 0.3, (GOLD, WHITE, PINK, HIVIS), count=10, z=4)
    for t in c.bars_in(fa, fb_)[::2]:
        s.ring(t, wx, wy, GOLD, r=40 * k, width=2, dur=0.6)
    s.windows = [(0.0, end)]
