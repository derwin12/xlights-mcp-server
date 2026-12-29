"""Justin Bieber 'Baby' - picture moments on the mega trees (--overlay over the shaders; layers are cut only inside
each scene). Objects at most ~half the tree wide (a 360 tree shows the street ~16 of 32 strings); only moving
things (the car, the bowling ball) and backgrounds go round.

    python matrix_scenes.py stories/scenes/baby_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/baby_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro  the video's bowling alley: the ball rolls up the tree into the pins at the top - a STRIKE on each 'oh' run
  v1     a present at the foot of the tree, its bow hopping on the beats, opens and lets hearts out; a heart on
         'love', a second on 'heart', the two halves meet on 'apart'
  pre1   the ring sparkling on 'item'; the heart cracks in two on 'broke'
  ch     a vertical B-A-B-Y on the first 'baby' of each chorus; the pixel boy and girl walk together on every 'mine'
  v2     shopping bags drop on 'anything', the ring on 'ring', a snowflake on 'cool'
  pre2   the heart falls apart in pieces on 'pieces', the moon + zz on 'dream', an arrow slides down on each 'down'
  rap    13-candle cake on 'thirteen', a star bursting on 'starstruck', the coffee cup crossed out on its brand
         word, the heart beating on 'pound' / 'beat', the swing on 'playground', the calendar on 'weekend', a
         sparkle burst on 'amazin', the heart breaking on 'breakin'
  outro  a car drives off round the tree on each 'gone'; a lit Christmas tree with its star glows to the end
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baby_common as B  # noqa: E402
from baby_common import (GOLD, ICE, LAV, PINK, RED, SILVER, WHITE, art, calendar, fit, half_heart,  # noqa: E402
                         part, swing, times)

PREFIX = "bb_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 17 if W >= 30 else 15                            # the strings seen from the street
    FY = round(0.7 * H / W, 2)                            # rows sit closer than strings: draw pictures taller
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    end = c.duration - 0.25
    wins = []

    def tall(key):
        im = s.images[key]
        w, h = im.size
        h2 = max(1, round(h * FY))
        return s.drawn(f"{key}_t{round(FY * 100)}", w, h2,
                       lambda d, canvas: canvas.paste(im.resize((w, h2), Image.NEAREST), (0, 0)))

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)

    def scene(a, b, fn):
        b = min(b, end)
        clash = [q for p, q in wins if p < b and q > a]
        if clash and max(clash) - a < 0.7:          # the scene before runs a moment long: start just after it
            a = max(clash) + 0.02
        if b - a < 0.6 or not free(a, b):
            return False
        fn(a, b)
        wins.append((a, b))
        return True

    def burst(t, y, cols=(WHITE, GOLD)):
        """A star burst (comets flying out from the point) + a short sparkle (user 2026-12-17: too many Shockwave
        rings on the trees - "try some star bursts or sparkles")."""
        box = (max(0, X - W * 0.4), max(0, y - H * 0.18), min(W - 1, X + W * 0.4), min(H - 1, y + H * 0.18))
        s.burst(t, t + 0.6, cols, n=8, at=(X, y), out=True, box=box, z=24)
        s.twinkle(t + 0.1, t + 1.1, tuple(cols) + (WHITE,), count=12, steps=10, z=24)

    def pop(name, a, b, y=0.45, k=1.0, hits=(), **kw):
        s.show(big(name, k, **kw), a, b, X, Y(y), enter="pop", exit="fade", exit_s=0.25, hits=hits, amp=2, z=20)

    def word_at(prefix, a, b, n=1):
        return times(s, prefix, a, b)[:n]

    # ---------------- intro: a bowling lane up the tree, the ball rolls into the pins - a strike (user 2026-12-17: the
    # first version's pins and ball didn't read; now a wooden lane with gutters, finger-hole ball, real pin shapes)
    def lane_pic(top_y):
        lw_b, lw_t = FW - 5, FW * 0.45                       # gutters included, within the front of the tree
        h = H - top_y

        def draw(d, im):
            for y in range(h):
                f = y / max(1, h - 1)                       # 0 at the pins, 1 at the bottom
                half = (lw_t + (lw_b - lw_t) * f) / 2
                x0, x1 = W / 2 - half, W / 2 + half
                d.line([(x0 - 2, y), (x0 - 1, y)], fill=(40, 40, 50, 255))           # gutters
                d.line([(x1 + 1, y), (x1 + 2, y)], fill=(40, 40, 50, 255))
                d.line([(x0, y), (x1, y)], fill=(170, 110, 50, 255))                 # maple boards
                for k in (1, 2, 3):
                    xb = x0 + (x1 - x0) * k / 4
                    d.point((round(xb), y), fill=(120, 72, 30, 255))
            for k, fy in enumerate((0.55, 0.62, 0.55)):    # the aiming arrows
                yy = round(h * fy)
                half = (lw_t + (lw_b - lw_t) * fy) / 2
                xx = W / 2 - half + 2 * half * (k + 1) / 4
                d.polygon([(xx, yy - 2), (xx - 1, yy + 1), (xx + 1, yy + 1)], fill=(224, 16, 42, 255))
        return s.drawn(f"bb_lane{W}x{H}_{top_y}", W, h, draw), h

    def strike(a, b):
        pin = big("bb_pin2", 0.4)
        pw, ph = s.size(pin)
        py = Y(0.2)
        lane, lh = lane_pic(round(py + ph / 2 - 2))
        s.pic(lane, a, b, X, H - lh / 2, fade_in=0.4, fade_out=0.4, z=19)
        hit = a + (b - a) * 0.55
        rack = [(X - pw * 0.8, py - 3, 20), (X + pw * 0.8, py - 3, 20), (X, py + 3, 21)]   # back pair, head pin
        for j, (x, y, z) in enumerate(rack):
            s.pic(pin, a + 0.2, hit, x, y, fade_in=0.3, z=z)
            dx = (-1, 1, 0.3)[j] * W * 0.35
            s.pic(pin, hit, hit + 0.55, x, y, to=(x + dx, y - Y(0.12)), z=z)
        ball = big("bb_ball2", 0.6)
        s.pic(ball, a + 0.2, hit, X, H + 8, to=(X, py + 3), scale=(100, 55), z=22)
        s.pic(ball, hit, hit + 0.3, X, py + 3, scale=(55, 40), fade_out=0.3, z=22)
        burst(hit, py)
        # a strike: a gold star pops as the pins scatter (user 2026-12-17: the scoresheet X didn't read)
        s.show(big("bb_star", 0.6), hit + 0.15, min(b, hit + 1.6), X, Y(0.42), enter="pop", exit="fade", z=23)
        burst(hit + 0.3, Y(0.42), (GOLD, WHITE))
        s.twinkle(hit + 0.2, min(b, hit + 1.6), (GOLD, WHITE), count=8, z=23)
    ia, ib = part("intro")
    ohs = times(s, "oh", ia, ib)
    for t0, t1 in ((1.0, ohs[0] + 1.5 if ohs else 6.5), (ohs[0] + 1.6 if ohs else 7.0, ib - 0.1)):
        scene(t0, t1, strike)

    # ---------------- v1: present -> hearts
    va, vb = part("v1")
    love = (times(s, "love", va, vb)[1:2] or [22.5])[0]          # the second: "you are my ..."

    def present(a, b):
        g = big("bb_gift", 0.6)
        gw, gh = s.size(g)
        open_t = b - 0.6
        s.show(g, a, open_t, X, Y(0.82), enter="bottom", exit=None, hits=c.beats_in(a + 0.4, open_t - 0.3), amp=3, z=20)
        s.pic(g, open_t, b, X, Y(0.82), scale=(100, 140), fade_out=0.5, z=20)
        burst(open_t, Y(0.8), (PINK, WHITE))
    scene(va + 0.1, love - 0.3, present)

    def hearts(a, b):
        hrt = big("bb_heart", 0.55)
        hh = s.size(hrt)[1]
        t2 = (word_at("heart", a, b) or [a + 2])[0]
        ap = (word_at("apart", a, b + 1) or [b - 1])[0]
        s.show(hrt, a, ap, X, Y(0.3), enter="bottom", exit=None, hits=c.beats_in(a + 0.4, ap - 0.3), z=20)
        s.show(hrt, t2, ap, X, Y(0.3) + hh + 2, enter="pop", exit=None, z=20)
        # 'apart': the two hearts' halves come together into one big heart
        L, R = half_heart(s, "l", FW * 0.9 / 11, FY), half_heart(s, "r", FW * 0.9 / 11, FY)
        lw, rw = s.size(L)[0], s.size(R)[0]
        s.pic(L, ap, ap + 0.5, -lw, Y(0.45), to=(X - lw / 2, Y(0.45)), z=21)
        s.pic(R, ap, ap + 0.5, W + rw, Y(0.45), to=(X + rw / 2, Y(0.45)), z=21)
        s.pic(L, ap + 0.5, b, X - lw / 2, Y(0.45), fade_out=0.3, z=21)
        s.pic(R, ap + 0.5, b, X + rw / 2, Y(0.45), fade_out=0.3, z=21)
        burst(ap + 0.5, Y(0.45), (PINK, RED))
    scene(love - 0.1, vb, hearts)

    # ---------------- pre1: ring on 'item', the heart breaks on 'broke'
    pa, pb = part("pre1")
    for t in word_at("item", pa, pb):
        scene(t - 0.2, t + 2.6, lambda a, b: (pop("ring", a, b, 0.42, 0.55),
                                             s.twinkle(a, b, (WHITE, ICE), count=6, z=22)))

    def breaks(a, b, t=None):
        t = t or a + 0.6
        k = FW * 0.9 / 11
        L, R = half_heart(s, "l", k, FY), half_heart(s, "r", k, FY)
        lw, rw = s.size(L)[0], s.size(R)[0]
        y = Y(0.45)
        s.pic(L, a, t, X - lw / 2, y, fade_in=0.2, z=20)
        s.pic(R, a, t, X + rw / 2, y, fade_in=0.2, z=20)
        s.pic(L, t, b, X - lw / 2, y, to=(X - lw / 2 - 3, y + 8), fade_out=0.4, z=20)
        s.pic(R, t, b, X + rw / 2, y, to=(X + rw / 2 + 3, y + 10), fade_out=0.4, z=20)
    for t in word_at("broke", pa, pb + 1):
        scene(t - 0.7, t + 1.8, lambda a, b, t=t: breaks(a, b, t))

    # ---------------- choruses: B-A-B-Y down the tree, the boy and girl on 'mine'
    for a, b in B.SPANS:
        bb = times(s, "baby", a, b)
        if bb:
            run = [bb[0]]                                  # the chorus's first 'baby' run (words < 1.6 s apart)
            for t in bb[1:]:
                if t - run[-1] >= 1.6:
                    break
                run.append(t)

            def stack(p, q, run=run):
                """B-A-B-Y as a vertical stack of letters (a word across the cone can't be read), flashing on
                every sung 'baby' (user 2026-12-17): a new colour per word, a short dark blink between words."""
                cols = ((PINK, WHITE), (RED, WHITE), (B.GREEN, WHITE), (WHITE, PINK))
                sc = 2 if W >= 30 else 1
                for k, t in enumerate(run):
                    t1 = run[k + 1] - 0.08 if k + 1 < len(run) else q
                    face, shade = cols[k % len(cols)]
                    for j, ch in enumerate("BABY"):
                        t0 = t + (0.1 * j if k == 0 else 0)          # first word: the letters drop in one by one
                        s.pic(s.word(ch, face, sc, shade=shade, font=6), t0, t1, X, Y(0.12) + j * Y(0.2),
                              fade_in=0.1 if k == 0 else 0, fade_out=0.3 if t1 >= q else 0, z=24)
            scene(run[0] - 0.1, run[-1] + 1.2, stack)
        for t in times(s, "mine", a, b):
            def couple(p, q, t=t):
                """The pixel boy and girl walk in from either side of the cone, a step per half beat, and meet on
                'mine'; a heart pops above them and they hop on the beats (user 2026-12-17; replaces the padlock)."""
                kw = FW * 0.5
                keys = {n: fit(s, n, kw, fmax=1.6, fy=FY) for n in ("bb_boy", "bb_boy_w", "bb_girl", "bb_girl_w")}
                bw, bh = s.size(keys["bb_boy"])
                gy = round(Y(0.84)) - bh / 2
                meet = min(t, q - 0.6)
                steps = max(2, round((meet - p) / 0.25))
                for side, who in ((-1, "bb_boy"), (1, "bb_girl")):
                    x0, x1 = X + side * W * 0.42, X + side * (bw / 2 + 0.5)
                    for k in range(steps):
                        t0, t1 = p + (meet - p) * k / steps, p + (meet - p) * (k + 1) / steps
                        xa, xb = x0 + (x1 - x0) * k / steps, x0 + (x1 - x0) * (k + 1) / steps
                        s.pic(keys[who + ("_w" if k % 2 == 0 else "")], t0, t1, xa, gy, to=(xb, gy),
                              fade_in=0.3 if k == 0 else 0, z=20)
                    s.hold(keys[who], meet, q, x1, gy, hits=c.beats_in(meet + 0.3, q - 0.2), amp=1, fade_out=0.3, z=20)
                s.show(big("bb_heart", 0.4), meet, q, X, gy - bh / 2 - Y(0.12), enter="pop", exit="fade", z=21)
                burst(meet, gy - bh / 2 - Y(0.12), (PINK, RED))
            scene(t - 2.4, t + 2.0, couple)

    # ---------------- chorus 2 (~2:00): the dance-off from the garage door (user 2026-12-17) - young Justin in
    # front, his friends (green / pink) either side on the cone, a pose per beat, in the gaps between the moments
    friends = ({"V": "G", "v": "g", "D": "k", "d": "k"}, {"V": "P", "v": "p", "D": "Y", "d": "b"})
    G = round(Y(0.86))

    def dance_off(p, q):
        fin = max(p + 1.0, q - 1.2)                     # the finish: all three hit the same pose (user 2026-12-17)
        beats = [t for t in c.beats_in(p, fin)] or [p]
        for who, (x, wf, recolor, off) in enumerate(((X, 0.7, None, 0), (X - W * 0.34, 0.5, friends[0], 2),
                                                      (X + W * 0.34, 0.5, friends[1], 4))):
            for k, t in enumerate(beats):
                t1 = beats[k + 1] if k + 1 < len(beats) else fin
                name, flip = B.KID_ROUTINE[(k + off) % len(B.KID_ROUTINE)]
                key = fit(s, name, FW * wf, fmax=1.6, fy=FY, flip=flip, recolor=recolor)
                h = s.size(key)[1]
                s.pic(key, max(p, t), t1, x, G - h / 2 + (1 if k % 2 else 0), fade_in=0.3 if k == 0 else 0,
                      z=21 if who == 0 else 20)
            key = fit(s, "bb_hype", FW * wf, fmax=1.6, fy=FY, recolor=recolor)
            h = s.size(key)[1]
            s.pic(key, fin, q, x, G - h / 2 - 1, fade_out=0.35, z=21 if who == 0 else 20)
        burst(fin, G - Y(0.12), (GOLD, PINK))
        s.twinkle(fin, q, (GOLD, WHITE, PINK), count=10, z=22)

    ca, cb = part("ch2")
    busy = sorted((p, q) for p, q in wins if p < cb and q > ca)
    edges = [ca + 0.2] + [t for p, q in busy for t in (p - 0.05, q + 0.05)] + [cb - 0.2]
    for p, q in zip(edges[::2], edges[1::2]):
        if q - p >= 4.0:
            scene(p, q, dance_off)

    # ---------------- v2: bags, ring, snowflake
    va, vb = part("v2")
    for t in word_at("cool", va, vb):
        scene(t - 0.2, t + 2.0, lambda a, b: pop("bb_flake", a, b, 0.42, 0.6))
    for t in word_at("together", va, vb):
        def together(a, b, t=t):
            hs = big("bb_heart", 0.3)
            hw = s.size(hs)[0]
            s.pic(hs, a, t + 0.5, -hw, Y(0.4), to=(X - hw / 2 - 1, Y(0.4)), z=20)
            s.pic(hs, a, t + 0.5, W + hw, Y(0.4), to=(X + hw / 2 + 1, Y(0.4)), z=20)
            s.pic(hs, t + 0.5, b, X - hw / 2 - 1, Y(0.4), fade_out=0.3, z=20)
            s.pic(hs, t + 0.5, b, X + hw / 2 + 1, Y(0.4), fade_out=0.3, z=20)
        scene(t - 0.4, t + 1.8, together)
    for t in word_at("anything", va, vb + 2):
        def bags(a, b):
            bg = big("bb_bag", 0.4)
            bw = s.size(bg)[0]
            for j, x in enumerate((X - bw * 0.6, X + bw * 0.6)):
                s.pic(bg, a + 0.25 * j, a + 0.25 * j + 0.5, x, -10, to=(x, Y(0.7)), z=20)
                s.pic(bg, a + 0.25 * j + 0.5, b, x, Y(0.7), fade_out=0.3, z=20)
        scene(t - 0.1, t + 2.2, bags)
    for t in word_at("ring", va, vb + 3):
        scene(t - 0.1, t + 2.4, lambda a, b: (pop("ring", a, b, 0.42, 0.55),
                                             s.twinkle(a, b, (WHITE, GOLD), count=6, z=22)))

    # ---------------- pre2: pieces, the bad dream, going down
    pa, pb = part("pre2")
    for t in word_at("pieces", pa, pb):
        scene(t - 0.5, t + 1.6, lambda a, b, t=t: breaks(a, b, t))
    for t in word_at("dream", pa, pb):
        def dream(a, b):
            s.show(big("bb_moon", 0.4), a, b, X - 2, Y(0.3), enter="fade", exit="fade", z=20)
            zz = big("bb_zz", 0.35)
            s.pic(zz, a + 0.3, b, X + 3, Y(0.6), to=(X + 4, Y(0.42)), fade_in=0.2, fade_out=0.3, z=21)
        scene(t - 0.4, t + 1.6, dream)
    downs = word_at("down", pa, pb, 6)
    if downs:
        def going_down(a, b):
            ar = big("bb_down", 0.4)
            ah = s.size(ar)[1]
            for j, t in enumerate(downs):
                t1 = downs[j + 1] if j + 1 < len(downs) else b
                s.pic(ar, t - 0.05, t1, X, Y(0.1) + j * H * 0.2, to=(X, Y(0.1) + (j + 1) * H * 0.2), z=20)
            s.sweep(downs[-1], b, ICE, "top", z=18)
            _ = ah
        scene(downs[0] - 0.1, downs[-1] + 0.9, going_down)

    # ---------------- rap: the picture-book of the verse
    def steam_heart(a, b):
        """The cup's steam puffs up into a little heart (user 2026-12-17: the red X beside the cup didn't read)."""
        pop("bb_cup", a, b, 0.5, 0.55)
        cup_top = Y(0.5) - s.size(big("bb_cup", 0.55))[1] / 2
        hrt = big("bb_heart", 0.3)
        s.pic(hrt, a + 0.5, a + 1.2, X, cup_top - 2, to=(X, Y(0.22)), scale=(40, 100), fade_in=0.3, z=22)
        s.hold(hrt, a + 1.2, b, X, Y(0.22), hits=c.beats_in(a + 1.3, b - 0.2), amp=1, fade_out=0.3, z=22)
        s.twinkle(a + 0.4, b, (WHITE, PINK), count=5, z=21)

    ra, rb = part("rap")
    rap = [("thirteen", lambda a, b: (pop("bb_cake", a, b, 0.55, 0.8),
                                      s.pic(s.word("13", GOLD, 1, shade=RED, font=6), a + 0.3, b,
                                            X, Y(0.25), fade_in=0.2, fade_out=0.3, z=22)), 2.6),
           ("starst", lambda a, b: (pop("bb_star", a, b, 0.42, 0.75), burst(a + 0.35, Y(0.42), (GOLD, WHITE)),
                                    s.twinkle(a, b, (GOLD, WHITE), count=10, z=22)), 2.2),
           ("starb", lambda a, b: steam_heart(a, b), 2.0),
           ("pound", lambda a, b: s.show(big("bb_heart", 0.6), a, b, X, Y(0.42), enter="pop", exit="fade",
                                         hits=[a + 0.35 + 0.47 * k for k in range(4)], amp=3, z=20), 2.2),
           ("playground", lambda a, b: frames(a, b, lambda k: tall(swing(s, FW, round(H * 0.32 / FY), [-.8, 0, .8, 0][k % 4])),
                                              X, Y(0.6)), 2.4),
           ("weekend", lambda a, b: frames(a, b, lambda k: tall(calendar(s, FW - 2, 16, min(6, k * 2))), X, Y(0.45),
                                           step=0.3), 2.2),
           ("amazin", lambda a, b: (s.burst(a, b, (GOLD, PINK, ICE, WHITE), n=10, at=(X, Y(0.45)), z=20),
                                    s.twinkle(a, b, (WHITE, GOLD, PINK), count=14, z=22)), 2.0),
           ("breakin", lambda a, b: breaks(a, b, a + 0.7), 2.4)]

    def frames(a, b, make, x, y, step=0.25):
        t, k = a, 0
        while t < b - 0.03:
            t1 = min(b, t + step)
            s.pic(make(k), t, t1, x, y, fade_in=0.2 if k == 0 else 0, fade_out=0.25 if t1 >= b else 0, z=20)
            t, k = t1, k + 1
    for w, fn, dur in rap:
        for t in word_at(w, ra, rb + 0.5):
            scene(t - 0.15, min(t + dur, rb - 0.05), fn)

    # ---------------- outro: the car drives off on each 'gone', the Christmas tree glows to the end
    oa, ob = part("outro")
    gones = times(s, "gone", oa, ob)
    car = tall(art(s, "bb_car", 1))
    cw = s.size(car)[0]
    for j, t in enumerate(gones[:-2]):
        y = Y(0.75 - 0.12 * (j % 4))
        scene(t - 0.1, t + 1.8, lambda a, b, y=y: s.pic(car, a, b, -cw / 2, y, to=(W + cw / 2, y), z=20))
    if gones:
        def finale(a, b):
            tr = big("bb_tree", 0.9)
            s.show(tr, a, b, X, Y(0.55), enter="bottom", exit="fade", exit_s=0.6, z=20)
            s.twinkle(a, b, (RED, GREEN_, WHITE, GOLD), count=16, z=21)
        GREEN_ = B.GREEN
        scene(gones[-2] - 0.3 if len(gones) > 1 else gones[-1] - 0.3, end, finale)

    # behind every picture scene (the shaders are cut there, user 2026-12-17: not just black): falling snow in the
    # intro / verses / pre-choruses / outro, a twinkle in the song's colours in the choruses and the rap
    for a, b in sorted(wins):
        kind = B.KIND[B.part_of((a + b) / 2)]
        if kind in ("chorus", "rap"):
            cols = (WHITE, RED, B.GREEN) if kind == "chorus" else (GOLD, PINK, WHITE)
            s.twinkle(a, b, cols, count=max(8, W // 2), z=2, fade=min(0.5, (b - a) / 4))
        else:
            s.snow(a, b, count=max(6, W // 4), speed=10, z=2, fade=min(0.5, (b - a) / 4))
    s.windows = sorted(wins)
    _ = (LAV, SILVER)
