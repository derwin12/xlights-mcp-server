"""Flo Rida 'My House' - moments on the mega trees (--overlay, over the shaders; the shader layers are cut only in
the windows that need a dark backdrop). Words as stacked letters, objects at most ~half the tree wide.

    python matrix_scenes.py stories/scenes/flo_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/flo_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro  dark: a champagne bottle rises up the tree, the cork pops on 'pop' and the spray climbs to the star
  DROPS  every drop: white flash, rings bursting out from the base and a fountain of lines up the tree; the big ones
         (choruses, verse 2) add a white wipe up the whole tree
  verses the sway over the shader: a vertical line swinging across the tree per bar (user: "lots of swaying");
         verse 1: the front door - knocks on 'knock', a gold key turns on 'door', it swings open on the party
         inside, warm light pours up the tree on 'come'; the sun rises up the tree, a champagne flute sways
         (verse 2); the rap: a basketball bounces up the tree on the beats, a football flies up on 'touchdown'
  builds arrows climb the tree faster and faster right up to the drop (no countdown digits - user), dark through
         the silence at 75 s
  hooks  MY + H-O-U-S-E stacked on each 'welcome' (dark backdrop), lines swinging per beat between them, rings on 'loud',
         the crown drops to the top on 'control'
  brk2   the BIG build: the tree fills with light from the bottom, a level per bar, the arrows
  ch3    fireworks bursting at random heights on the beats
  post   a fat swing per beat, a gold crown swaying at the top
  outro  the gold star slides up to the top
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flo_common as C  # noqa: E402
from flo_common import (CYAN, EBLUE, GOLD, GREEN, ICE, ORANGE, PURPLE, RED, WHITE, ball, bars, beats, bottle,
                        chevrons, crown, up_arrows, first, glass, keyhole, part, spray, sun, sway, swing_line, times,
                        welcomes)  # noqa: E402

PREFIX = "flo_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    end = c.duration - 0.2
    big = W >= 30
    wins = []                                             # dark-backdrop windows (shader cut)

    def frames(fn, a, b, x, y, step=0.1, z=20):
        t, k = a, 0
        while t < b - 0.02:
            q = min(b, t + step)
            s.pic(fn(k), t, q, x, y, z=z)
            t, k = q, k + 1

    def stack(word, cols):
        """A word as one picture of stacked letters (font 6), centred."""
        keys = [s.word(ch, cols[0], font=6, shade=cols[1]) for ch in word]
        ws = [s.size(k) for k in keys]
        gap = 1
        hh = sum(h for _, h in ws) + gap * (len(ws) - 1)
        ww = max(w for w, _ in ws)

        def draw(d, im):
            y = 0
            for k, (w, h) in zip(keys, ws):
                im.alpha_composite(s.images[k], (round((ww - w) / 2), y))
                y += h + gap
        return s.drawn(f"flo_stk_{word}_{cols[0][0]}{cols[1][2]}", ww, hh, draw)

    def my_house(cols):
        """MY across the top (it fits the tree's front), H-O-U-S-E stacked under it (user: "add MY in front of
        the HOUSE text")."""
        my = s.word("MY", GOLD, font=6, shade=cols[1])
        hs = stack("HOUSE", cols)
        (mw, mh), (hw, hh) = s.size(my), s.size(hs)
        ww, gap = max(mw, hw), 3

        def draw(d, im):
            im.alpha_composite(s.images[my], (round((ww - mw) / 2), 0))
            im.alpha_composite(s.images[hs], (round((ww - hw) / 2), mh + gap))
        return s.drawn(f"flo_myhouse_{cols[0][0]}{cols[1][0]}{cols[1][2]}", ww, mh + gap + hh, draw)

    def drop_hit(t, wipe):
        s.wash(t - 0.025, t + 0.12, WHITE, z=45, fade_out=0.08)
        for j, col in enumerate((WHITE, GOLD, CYAN)):
            s.ring(t + j * 0.12, X, H - 2, col, r=H * 0.9, width=2, dur=0.7, z=40 - j)
        s.burst(t, t + 0.7, [WHITE, GOLD], n=8, at=(X, H - 1), out=True, z=38)
        if wipe:
            s.morph(t + 0.1, t + 0.9, ((0, H - 1), (W - 1, H - 1)), ((0, 0), (W - 1, 0)), [WHITE, WHITE, CYAN],
                    head=6, duration=50, z=37)

    # ---------------- intro: champagne up the tree, cork pops, the spray climbs
    a, b = part("intro")
    pop = first(s, "pop", a, b, 6.7)
    bw, bh = (12, 32) if big else (10, 24)   # bigger (user)
    bk = bottle(s, bw, bh, cork=True)
    s.pic(bk, 0.4, pop - 1.0, X, H + bh / 2, to=(X, H - bh / 2 - 1), z=20)
    sway(s, bk, pop - 1.0, pop, X, H - bh / 2 - 1, amp=1, every=1, z=20)
    s.pic(bottle(s, bw, bh, cork=False), pop, b, X, H - bh / 2 - 1, z=20)
    cork = s.drawn("flo_cork", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=(210, 170, 110, 255)))
    s.pic(cork, pop, pop + 0.6, X, H - bh - 1, to=(X, -2), z=22)
    sw, sh = (16, 40) if big else (14, 28)
    frames(lambda k: spray(s, sw, sh, k), pop + 0.05, b, X, H - bh - sh / 2, step=0.08, z=19)
    s.twinkle(pop, b, (GOLD, WHITE), count=20, z=18)
    wins.append((0.0, b))

    # ---------------- drops
    for t in C.DROPS:
        drop_hit(t, t in C.BIG_DROPS)

    # ---------------- verses: the sway + a picture each
    for name in ("v1", "v2", "v3"):
        a, b = part(name)
        swing_line(s, a + 0.8, b, (C.COLS[name][0], WHITE), head=3, z=12, hits=bars(s, a, b))
    # verse 1: the front door - knocked on, unlocked with a gold key, swung open on the party inside, light
    # pouring out up the tree on 'come (on in)' (user: a plain keyhole was out of context)
    a, b = part("v1")
    kn = first(s, "knock", a, b, 10.93)
    dr = first(s, "door", a, b, 11.55)
    cm = first(s, "come", a, b, 17.26)
    dw, dh = (14, 24) if big else (12, 20)
    dy = Y(0.62)
    t_open, t_end = dr + 0.6, min(b - 4.0, 24.0)
    s.pic(C.front_door(s, dw, dh), a, kn, X, dy, z=24, fade_in=0.2)
    for j, t in enumerate((kn, kn + 0.3)):                    # two knocks: the door jolts, a ring
        s.pic(C.front_door(s, dw, dh), t, t + 0.1, X + (1 if j % 2 == 0 else -1), dy, z=24)
        s.pic(C.front_door(s, dw, dh), t + 0.1, (kn + 0.3) if j == 0 else dr, X, dy, z=24)
        s.ring(t, X, dy, WHITE, r=dw, width=1, dur=0.35, z=23)
    kx = X + dw / 2 - 3                                       # the keyhole sits by the handle
    s.pic(C.front_door(s, dw, dh), dr, t_open, X, dy, z=24)
    s.pic(C.door_key(s), dr, dr + 0.35, W + 4, dy + dh * 0.08, to=(kx + 3, dy + dh * 0.08), z=26)
    s.pic(C.door_key(s, turned=True), dr + 0.35, t_open, kx, dy + dh * 0.08, z=26)
    s.ring(dr + 0.35, kx, dy + dh * 0.08, GOLD, r=6, width=1, dur=0.4, z=25)
    steps = 6
    for i in range(steps):                                    # the door swings open
        p = t_open + i * 0.12
        s.pic(C.front_door(s, dw, dh, (i + 1) / steps, guests=min(2, i // 2)), p, p + 0.12, X, dy, z=24)
    s.pic(C.front_door(s, dw, dh, 1.0, guests=2), t_open + steps * 0.12, t_end, X, dy, z=24, fade_out=0.8)
    s.twinkle(t_open, t_end, (GOLD, WHITE, RED), count=8, z=13)
    for k in range(4):                                        # 'come on in': warm light pours up the tree
        t = cm + k * 0.15
        s.morph(t, t + 0.9, ((X - dw / 2, dy - dh / 2), (X + dw / 2, dy - dh / 2)), ((0, 0), (W - 1, 0)),
                [(255, 200, 90), (255, 140, 30)], head=2, duration=40, z=22)
    s.ring(cm, X, dy, GOLD, r=H * 0.7, width=2, dur=0.8, z=23)

    a, b = part("v2")
    sk = sun(s, 14 if big else 12)
    s.pic(sk, a + 0.6, a + 4.0, X, H + 8, to=(X, Y(0.25)), z=22)
    gk = glass(s, 11, 22, fill=0.75) if big else glass(s, 10, 18, fill=0.75)
    sway(s, gk, a + 4.0, b - 0.3, X, Y(0.5), amp=2, every=2, z=22)
    a, b = part("v3")
    bb = ball(s, 8 if big else 7, "basket")
    pts = beats(s, a + 0.5, first(s, "touch", a, b, 144.4) - 0.3)
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        lo, hi = H - 5, H - 5 - (i % 8 + 1) * (H - 14) / 8
        s.pic(ball(s, 8 if big else 7, "basket", i / 8), p, (p + q) / 2, X, lo, to=(X, hi), z=22)
        s.pic(bb, (p + q) / 2, q, X, hi, to=(X, lo), z=22)
    td = first(s, "touch", a, b, 144.4)
    s.pic(ball(s, 9 if big else 8, "foot"), td, td + 0.8, X, H + 5, to=(X, -5), z=24)
    s.ring(td + 0.8, X, 4, GOLD, r=W, width=2, dur=0.6)

    # ---------------- builds
    def climb(a, b):
        """Up-arrows climbing the tree a step per beat, 1 -> 2 -> 3 chevrons as the build goes on."""
        cw = 14 if big else 12
        pts = beats(s, a, b)
        for i, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
            n = 1 + (i * 3) // max(1, len(pts))
            key = up_arrows(s, cw, n, CYAN if i % 2 else WHITE)
            ah = s.size(key)[1]
            y = H - ah / 2 - (i % 5) * (H - ah) / 5
            s.pic(key, p, q, X, y, z=26)

    def count(a, b):
        """Into the drop: no digits on the tree (user 2026-12-15: a lone '1' read as a misheard lyric) - the arrows
        keep climbing to the drop and the tree goes dark for the last half beat before it."""
        climb(a, b - 0.3)
        wins.append((b - 0.3, b))

    a, b = part("pre1")
    w0 = first(s, "welcome", b - 1.5, b + 1, b)
    climb(b - 7.0, w0 - 2.0)
    count(w0 - 2.0, w0)
    a, b = part("brk1")
    climb(a, C.SILENCE[0] - 2.0)
    count(C.SILENCE[0] - 2.0, C.SILENCE[0])
    wins.append(C.SILENCE)
    a, b = part("pre2")
    w0 = first(s, "welcome", b - 1.5, b + 1, b)
    climb(b - 7.0, w0 - 2.0)
    count(w0 - 2.0, w0)
    a, b = part("brk2")
    bb2 = bars(s, a, b)
    pts = [a] + bb2 + [b - 2.0]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        lvl = (i + 1) / len(pts)
        y_top = H - 1 - lvl * (H - 1)
        s.morph(p, q, ((0, H - 1), (W - 1, H - 1)), ((0, y_top), (W - 1, y_top)),
                [EBLUE, ICE, EBLUE, ICE][:3], head=1, head_end=1, duration=100, z=14)
    climb(b - 5.0, b - 2.0)
    count(b - 2.0, b)
    wins.append((a, b))
    s.twinkle(a, b, (ICE, WHITE), count=10, z=13)

    # ---------------- hooks
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        wa = a - 1.2
        ws = welcomes(s, wa, b)
        hk = my_house((WHITE, C.COLS[name][0]))
        for t in ws:
            q = min(b, t + 1.8)
            s.show(hk, t, q, X, Y(0.5), enter="bottom", enter_s=0.25, exit="top", exit_s=0.25, z=32)
            wins.append((t, q))
        free = [(p, q) for p, q in zip([a] + [t + 1.8 for t in ws], [t for t in ws if t > a] + [b]) if q - p > 1]
        for p, q in free:
            swing_line(s, p, q, (WHITE, C.COLS[name][1]), head=4, z=12)
        for t in times(s, "loud", a, b):
            s.ring(t, X, Y(0.6), ORANGE, r=H, width=2, dur=0.6)
        ctl = first(s, "control", a, b)
        if ctl:
            cr = crown(s, 12 if big else 10)
            s.pic(cr, ctl, ctl + 0.5, X, H + 6, to=(X, 4), z=30)
            s.pic(cr, ctl + 0.5, ctl + 3.0, X, 4, z=30)
    a, b = part("ch3")
    rnd = random.Random(7)
    for t in beats(s, a + 0.8, b)[::2]:
        y = rnd.uniform(6, H * 0.6)
        s.ring(t, X + rnd.uniform(-4, 4), y, rnd.choice([RED, GREEN, GOLD, WHITE, CYAN]), r=W * 0.6, width=1,
               dur=0.8, z=28)
        s.morph(t - 0.5, t, ((X, H - 1), (X, H - 1)), ((X, y), (X, y)), [WHITE, GOLD], head=2, duration=60, z=27)

    # ---------------- post-choruses: fat swing per beat, the crown swaying at the top
    for name in ("post1", "post2", "post3"):
        a, b = part(name)
        b = min(b, end)
        swing_line(s, a, b, (C.COLS[name][0], WHITE, C.COLS[name][1]), head=8, z=12)
        cr = crown(s, 12 if big else 10)
        sway(s, cr, a, b, X, 4, amp=2, every=2, z=30)
        from flo_sketch import tree_house
        tree_house(s, a, b, draw_s=0.65 * (b - a))                  # our neon house sketched up the tree
        wins.append((a, b))

    # ---------------- outro: the star
    a, b = part("outro")
    st = s.drawn("flo_star9", 9, 9, lambda d, im: d.polygon(
        [(4, 0), (5, 3), (8, 3), (6, 5), (7, 8), (4, 6), (1, 8), (2, 5), (0, 3), (3, 3)], fill=GOLD + (255,)))
    s.pic(st, a, a + 1.5, X, H, to=(X, 5), z=30)
    s.pic(st, a + 1.5, end, X, 5, z=30, fade_out=1.5)
    s.twinkle(a, end, (GOLD, WHITE), count=10, z=13)

    s.windows = sorted(wins)
