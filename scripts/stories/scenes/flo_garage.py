"""Flo Rida 'My House' - Matrix Garage Right (66x44), the story door (the video plays on Garage Left).

    python matrix_scenes.py stories/scenes/flo_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  intro  the HUD eye scanner (the video's "access" screen): the ring turns, the eye opens, ACCESS ... GRANTED on
         'house', the build arrows close in -> DROP 0: white burst, the house at night appears
  v1     the house: snow, its lights blink on the beats; 'knock' shakes the door, 'door' swings it open, the windows
         light up on 'home', two glasses clink on 'cheers'
  pre1   inside: speaker stacks pump on the beats, the HUD arrows fill up faster and faster, 3-2-1 -> DROP 1
  ch1    the party: WELCOME / TO MY / HOUSE on each 'welcome' (letters swaying), the guests sway on the beats with
         hands up on the drops, a disco ball, the speakers blast rings on 'loud'
  post1  the HUD ring readout MY HOUSE, hands up on each 'welcome'
  brk1   the lights go down, 3-2-1, dark through the silence -> DROP 2
  v2     morning: the sun comes up behind the window, the blinds close on 'blinds', the clock spins back on 'time',
         'champagne' pops a bottle with a spray, fireworks on 'celebrate'
  pre2   the eye scanner again, arrows fill, 3-2-1 -> DROP 3
  ch2    the gold throne: the crown drops onto it on 'control', the guests sway, glasses up on 'cheers'-like moments
         (each 'welcome'), WELCOME text
  post2  silver balloons rise, the HUD readout
  v3     the rap's sports run: 'home' run (bat + ball across), 'slam' dunk (ball into the hoop), 'touchdown' (ball
         through the posts), 'shot' (a glass fills), 'relax' (the throne)
  brk2   the BIG build: the house in the dark lights up window by window, the arrows, 3-2-1 -> DROP 4
  ch3    fireworks over the house, the guests with hands up, WELCOME text, confetti
  post3  the house with every light on and a gold star, the HUD readout
  outro  fade
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flo_common as C  # noqa: E402
from flo_common import (CYAN, EBLUE, GOLD, GREEN, ICE, NIGHT, PURPLE, RED, SILVER, WHITE, ORANGE, balloon, ball, bars,
                        bat, beats, blinds, bottle, chevrons, clock, countdown, crowd, crown, drop_burst, eye_scan,
                        first, glass, goalpost, hoop, house, hud_ring, part, speaker, spray, sun, sway, swing_line,
                        throne, times, welcomes)  # noqa: E402

PREFIX = "flo_garage"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, Y = W / 2, H / 2
    end = c.duration - 0.2

    def frames(fn, a, b, x, y, step=0.1, z=20, fade_in=0.0, fade_out=0.0):
        """An animation: fn(k) -> picture key, one frame per `step`."""
        t, k = a, 0
        while t < b - 0.02:
            q = min(b, t + step)
            s.pic(fn(k), t, q, x, y, z=z, fade_in=fade_in if t == a else 0,
                  fade_out=fade_out if q >= b - 0.001 else 0)
            t, k = q, k + 1

    def hud_scan(a, b, granted_at=None):
        d = min(30, H - 12)
        frames(lambda k: eye_scan(s, d, k / 24, open_=min(1.0, k / 8)), a, b, X, Y - 4, step=0.1)
        s.show(s.word("ACCESS", CYAN, font=6), a + 0.6, b, X, H - 5, enter="fade", enter_s=0.4)
        if granted_at:
            s.show(s.word("GRANTED", GREEN, font=6, shade=(0, 80, 30)), granted_at, b, X, H - 5, enter="pop", z=22)
        s.ring(a + 0.3, X, Y - 4, CYAN, r=d / 2 + 6, width=1, dur=1.0)

    def arrows(a, b):
        """Two sets of HUD arrows closing in from the edges, lighting up faster into the drop."""
        cw, ch = 16, 9
        pts = C.beats(s, a, b)
        n = len(pts)
        for i, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
            lit = min(4, 1 + i * 4 // max(1, n))
            s.pic(chevrons(s, cw, ch, lit, CYAN, "right"), p, q, 3 + cw / 2 + i * 6 / max(1, n), Y, z=24)
            s.pic(chevrons(s, cw, ch, lit, CYAN, "left"), p, q, W - 3 - cw / 2 - i * 6 / max(1, n), Y, z=24)

    def welcome_text(a, b, colors=(WHITE, CYAN), y0=6):
        """WELCOME on the title word, TO MY / HOUSE following, the letters swaying."""
        for t in welcomes(s, a, b):
            q = min(b, t + 2.4)
            s.letters("WELCOME", t, q, X, y0, color=colors[0], shade=colors[1], motion="alternate",
                      hits=beats(s, t, q), enter="drop", stagger=0.05, z=34)
            s.show(s.word("TO MY", GOLD, font=6), t + 0.7, q, X, y0 + 9, enter="fade", z=33)
            s.show(s.word("HOUSE", WHITE, font=6, shade=RED), t + 1.1, q, X, y0 + 17, enter="pop", z=33)

    def drops_in(a, b):
        for t in C.DROPS:
            if a - 0.05 <= t < b:
                drop_burst(s, t, X, Y)

    # ---------------- intro: eye scanner
    a, b = part("intro")
    hud_scan(0.4, b, granted_at=first(s, "house", 7, 10, 8.4))
    arrows(b - 2.6, b)
    drops_in(a, b + 0.1)

    # ---------------- v1: the house at night
    a, b = part("v1")
    hw, hh = 52, 34
    hx, hy = X, H - hh / 2
    knock = first(s, "knock", a, b, a + 0.4)
    door = first(s, "door", a, b, a + 1.6)
    home = first(s, "home", a, b, 21.5)
    cheers = first(s, "cheers", a, b, 28.0)
    pts = [a] + beats(s, a + 0.1, b) + [b]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        lit = 0.0 if p < home else 1.0
        dk = 0.0 if p < door else min(1.0, (p - door) / 1.0)
        key = house(s, hw, hh, lit=lit, door=dk, lights=i)
        yy = hy - (1 if knock <= p < knock + 0.6 and i % 2 else 0)
        s.pic(key, p, q, hx, yy, z=10)
    s.snow(a, b, count=8, speed=8, z=2)
    s.twinkle(a, b, (WHITE, ICE), count=6, z=1)
    for j, side in enumerate((-1, 1)):                        # two glasses clink on 'cheers'
        g = glass(s, 9, 18, fill=0.7, bubbles=j)                # bigger (user)
        s.pic(g, cheers, cheers + 0.35, X + side * 20, 10, to=(X + side * 5, 10), z=26)
        s.pic(g, cheers + 0.35, b - 0.2, X + side * 5, 10, z=26)
    s.ring(cheers + 0.35, X, 4, GOLD, r=18, width=1, dur=0.6)

    # ---------------- pre1 + pre2: speakers pump, arrows, countdown
    for name in ("pre1", "pre2"):
        a, b = part(name)
        b2 = first(s, "welcome", b - 1.5, b + 1.0, b)          # count down into the first sung 'welcome'
        if name == "pre2":
            hud_scan(a, a + 4.5, granted_at=a + 3.0)
        st0 = a + (4.5 if name == "pre2" else 0)
        pts = [st0] + beats(s, st0 + 0.1, b2) + [b2]
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            for side in (-1, 1):
                m = min(q, p + 0.15)
                s.pic(speaker(s, 13, 22, 1.0, C.COLS[name][0]), p, m, X + side * 25, H - 12, z=14)
                s.pic(speaker(s, 13, 22, 0.0, C.COLS[name][0]), m, q, X + side * 25, H - 12, z=14)
        arrows(max(st0, b2 - 6.0), b2 - 0.1)                  # no 3-2-1 (user): the arrows run to the hit
        swing_line(s, st0, b2 - 0.1, (C.COLS[name][0], WHITE), every=1, head=3, z=5)
    drops_in(*part("ch1"))

    # ---------------- choruses
    def party(name, extra):
        a, b = part(name)
        crowd(s, a, b, 6, H - 7, raise_at=[t for t in C.DROPS if a - 0.1 <= t < b] + welcomes(s, a, b), hold=0.6,
              z=12)
        wa = a - 1.2                                            # the first 'welcome' comes just before the drop
        welcome_text(wa, b, (WHITE, C.COLS[name][0]))
        free = [(p, q) for p, q in zip([a] + [t + 2.4 for t in welcomes(s, wa, b)], welcomes(s, wa, b) + [b])
                if q - p > 1.5]
        for p, q in free:
            extra(p, q)
            s.morph_beats(p, q, list(C.COLS[name]) + [WHITE], every=2, box=(0, 0, W - 1, H - 15), z=3)
        for t in times(s, "loud", a, b):
            s.ring(t, X, H - 10, ORANGE, r=40, width=2, dur=0.6)
        drops_in(a, b)

    def disco_at(p, q):
        from bieber_common import disco
        frames(lambda k: disco(s, 14, (k % 8) / 8), p, q, X, 10, step=0.12, z=20)
        s.twinkle(p, q, (WHITE, CYAN, GOLD), count=10, z=2)

    def throne_at(p, q):
        s.pic(throne(s, 22, 26), p, q, X, H - 20, z=9, fade_in=0.3)
        ctl = first(s, "control", p, q)
        if ctl:
            cr = crown(s, 12)
            s.pic(cr, ctl, ctl + 0.5, X, -4, to=(X, H - 34), z=24)
            sway(s, cr, ctl + 0.5, q, X, H - 34, amp=1, every=2, z=24)
        s.twinkle(p, q, (GOLD, WHITE), count=8, z=2)

    def fireworks_at(p, q):
        import random
        rnd = random.Random(int(p * 10))
        for t in beats(s, p, q)[::2]:
            x, y = rnd.uniform(10, W - 10), rnd.uniform(6, 18)
            s.ring(t, x, y, rnd.choice([RED, GREEN, GOLD, CYAN, WHITE]), r=12, width=1, dur=0.8)
        s.pic(house(s, 34, 20, lit=1.0, door=1.0), p, q, X, H - 24, z=8, fade_in=0.3)

    party("ch1", disco_at)
    party("ch2", throne_at)
    party("ch3", fireworks_at)
    s.twinkle(*part("ch3"), (RED, GREEN, GOLD, WHITE), count=20, z=1)

    # ---------------- post-choruses: our neon MY HOUSE sign flickers on, the HUD ring turning behind it
    for name in ("post1", "post2", "post3"):
        a, b = part(name)
        if name == "post3":
            b = min(b, end)
        from flo_sketch import neon_logo
        neon_logo(s, a, end if name == "post3" else b, draw_s=0.65 * (b - a),   # post3 holds through the outro (user)
                  fade_out=1.5 if name == "post3" else 0.3)   # traced slowly over most of the section (user: too fast)
        for t in welcomes(s, a, b):
            s.ring(t, X, Y, WHITE, r=36, width=2, dur=0.6)
        swing_line(s, a, b, (C.COLS[name][1], WHITE), head=3, z=5)
        if name == "post2":
            for j, t in enumerate(bars(s, a, b)):
                col = (SILVER, (220, 190, 120), ICE)[j % 3]
                x = (5, W - 5, 9, W - 9)[j % 4]
                s.pic(balloon(s, 6, col), t, min(b, t + 3.0), x, H + 6, to=(x + (2 if j % 2 else -2), -8), z=22)

    # ---------------- brk1: lights down, countdown, dark through the silence
    a, b = part("brk1")
    s.pic(house(s, 52, 34, lit=0.5, door=0.0), a, C.SILENCE[0], X, H - 17, z=10, fade_out=1.5)
    drops_in(*part("v2"))

    # ---------------- v2: morning
    a, b = part("v2")
    win = (X - 14, 4, X + 14, 26)
    bl = first(s, "blinds", a, b, a + 0.4)
    tm = first(s, "time", a, b, a + 3.0)
    ch = first(s, "champagne", a, b, a + 5.5)
    cel = first(s, "celebrate", a, b, a + 10.4)
    sun_k = sun(s, 14, 0)
    s.pic(sun_k, a, bl + 0.6, X, 26, to=(X, 12), z=8)
    frames(lambda k: blinds(s, 30, 24, min(1.0, k / 6)), bl, bl + 0.9, X, 15, step=0.15, z=12)
    s.pic(blinds(s, 30, 24, 1.0), bl + 0.9, tm, X, 15, z=12)
    frames(lambda k: clock(s, 18, -k / 12), tm, ch - 0.1, X, 15, step=0.08, z=16)
    btl = bottle(s, 12, 28, cork=True)                        # bigger (user)
    sway(s, btl, ch - 0.1, ch + 0.3, X, H - 15, amp=1, every=1, z=18)
    s.pic(bottle(s, 12, 28, cork=False), ch + 0.3, cel, X, H - 15, z=18)
    top = round(H - 15 - 14)                                  # the bottle neck
    frames(lambda k: spray(s, 34, top, k), ch + 0.3, ch + 2.5, X, top / 2, step=0.08, z=17)
    cork = s.drawn("flo_cork", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=(210, 170, 110, 255)))
    s.pic(cork, ch + 0.3, ch + 1.0, X, H - 30, to=(X + 20, -2), z=19)
    for j, t in enumerate([cel] + beats(s, cel + 0.1, b)[:5]):
        s.ring(t, (X - 18, X + 18, X, X - 10, X + 10, X)[j % 6], (10, 8, 6, 12, 7, 9)[j % 6],
               (RED, GOLD, GREEN, CYAN, WHITE, GOLD)[j % 6], r=14, width=1, dur=0.8)
    s.twinkle(a, b, (GOLD, WHITE), count=5, z=1)

    # ---------------- v3: the sports run
    a, b = part("v3")
    s.twinkle(a, b, (PURPLE, GOLD), count=6, z=1)
    hr = first(s, "home", a, b, 143.0)
    sl = first(s, "slam", a, b, 143.9)
    td = first(s, "touch", a, b, 144.5)
    sh = first(s, "shot", a, b, 148.0)
    rx = first(s, "relax", a, b, 151.5)
    s.show(s.word("HOME", GOLD, font=6, shade=EBLUE), a, hr, X, 6, enter="top", z=30)
    s.pic(s.word("MY HOUSE", WHITE, font=6, shade=PURPLE), a, hr, X, Y + 6, z=30, fade_in=0.4)
    sway(s, s.word("MY HOUSE", WHITE, font=6, shade=PURPLE), a + 0.5, hr - 0.1, X, Y + 6, amp=2, every=2, z=29)
    b1 = bat(s, 16)
    s.pic(b1, hr - 0.3, sl - 0.05, 14, H - 10, z=20)
    s.pic(ball(s, 4, "base"), hr, sl - 0.05, 20, H - 10, to=(W + 4, 2), z=21)
    s.pic(hoop(s, 14, 14), sl - 0.3, td - 0.05, W - 12, 12, z=18)
    s.pic(ball(s, 7, "basket", 0), sl - 0.3, sl + 0.25, 10, H - 6, to=(W - 12, 6), z=21)
    s.pic(ball(s, 7, "basket", 0.3), sl + 0.25, td - 0.05, W - 12, 6, to=(W - 12, 22), z=19)
    s.ring(sl + 0.25, W - 12, 10, ORANGE, r=12, width=1, dur=0.5)
    s.pic(goalpost(s, 16, 22), td - 0.3, sh, X, 14, z=18)
    s.pic(ball(s, 8, "foot"), td - 0.2, td + 0.4, X, H + 4, to=(X, 2), z=21)
    s.show(s.word("TOUCHDOWN", GOLD, font=6), td + 0.4, sh, X, H - 6, enter="pop", z=30)
    for t in beats(s, td + 0.4, sh)[:6]:
        s.ring(t, X, 10, GOLD, r=20, width=1, dur=0.5)
    frames(lambda k: glass(s, 9, 18, fill=min(0.9, k / 10), bubbles=k), sh, rx, X, Y, step=0.1, z=20)
    s.pic(throne(s, 22, 26), rx, b, X, H - 14, z=10, fade_in=0.3)
    swing_line(s, a, hr - 0.2, (PURPLE, GOLD), every=2, head=3, z=4)

    # ---------------- brk2: the BIG build - the house lights up window by window
    a, b = part("brk2")
    bb = bars(s, a, b)
    pts = [a] + bb + [b]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        s.pic(house(s, 52, 34, lit=min(1.0, i / max(1, len(pts) - 2)), door=0.0, lights=i), p, q, X, H - 17, z=10)
    arrows(b - 5.0, b - 0.1)
    swing_line(s, a, b - 2.0, (EBLUE, ICE), head=3, z=4, hits=C.beats(s, a, b)[::2])

    # ---------------- outro
    a, b = part("outro")
    from flo_sketch import neon_logo
    st = s.drawn("flo_star9", 9, 9, lambda d, im: d.polygon(
        [(4, 0), (5, 3), (8, 3), (6, 5), (7, 8), (4, 6), (1, 8), (2, 5), (0, 3), (3, 3)], fill=GOLD + (255,)))
    s.pic(st, a, end, X, 4, z=26, fade_out=2.5)
