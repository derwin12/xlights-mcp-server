"""Justin Bieber 'Baby' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: two windows that play
catch - a game per part of the song (things fly from one window into the other).

    python matrix_scenes.py stories/scenes/baby_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro   the bowling ball rolls out of the left window into the pins in the right one - strike (each 'oh' run)
  verse 1 a heart passed back and forth on the bars; the two windows' hearts meet on 'apart'
  pre     notes passed back and forth (left = him, right = her); on 'broke' / 'pieces' the heart splits across both
  chorus  a heart in each window, beating on every 'baby'; the boy and girl drop in on 'mine'
  verse 2 shopping bags tossed across; the ring flies over on 'ring'
  rap     the 13-candle cake (left) and the star (right), then coffee / swing / calendar as the verse goes
  outro   the car drives out of the left window and away through the right on each 'gone'; snow
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baby_common as B  # noqa: E402
from baby_common import (GOLD, ICE, LANE, LAV, NAVY, NIGHT, PINK, RED, WHITE, art, calendar, half_heart,  # noqa: E402
                         sky, swing, times)

PREFIX = "bb_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACK = {"intro": (NIGHT, (10, 30, 90)), "verse": (NIGHT, (40, 20, 80)), "pre": ((20, 6, 40), (70, 20, 90)),
        "chorus": ((40, 0, 10), (10, 30, 20)), "rap": ((30, 20, 0), (60, 20, 60)), "outro": (NIGHT, NAVY)}


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    frame = None
    for name, (a, b) in B.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.3:
            continue
        kind = B.KIND[name]
        top, bot = BACK[kind]
        for st in both:
            st.pic(sky(st, f"bbm{kind}", top, bot), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            if frame is None:
                frame = st.drawn("bb_mframe", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1],
                                                                              outline=LAV + (255,)))
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=30)

        if kind == "intro":
            pin = art(sr, "bb_pin", 1)
            ball = art(s, "bb_ball", 1)
            ohs = times(s, "oh", a, b)
            hits = [ohs[0], ohs[-1]] if ohs else [a + 4, b - 2]
            t0 = a + 0.3
            for hit in hits:
                for j, x in enumerate((W / 2 - 6, W / 2, W / 2 + 6)):
                    sr.pic(pin, t0, hit, x, H / 2 + 2, fade_in=0.3, z=10)
                    sr.pic(pin, hit, hit + 0.5, x, H / 2 + 2, to=(x + (j - 1) * 9, -6), z=10)
                s.pic(ball, max(t0, hit - 1.6), hit, xl - W / 2 + 4, y0 + H / 2 + 5, to=(xr, y0 + H / 2 + 5), z=12)
                sr.ring(hit, W / 2, H / 2, WHITE, r=14, width=2, dur=0.6, z=14)
                t0 = hit + 0.6
        elif name == "v1":
            hs = art(s, "bb_heart", 1)
            ap = (times(s, "apart", a, b + 1) or [b - 1.5])[0]
            for k, t in enumerate(c.bars_in(a + 0.4, ap - 1.4)):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(hs, [(t, x0, y0 + 14), (t + 0.6, (x0 + x1) / 2, y0 + 4), (t + 1.2, x1, y0 + 14)], z=12)
            Lh, Rh = half_heart(s, "l", 1.6), half_heart(s, "r", 1.6)
            lw = s.size(Lh)[0]
            mid = (xl + xr) / 2
            s.pic(Lh, ap - 0.6, ap, xl, y0 + H / 2, to=(mid - lw / 2, y0 + H / 2), z=12)
            s.pic(Rh, ap - 0.6, ap, xr, y0 + H / 2, to=(mid + lw / 2, y0 + H / 2), z=12)
            s.pic(Lh, ap, b, mid - lw / 2, y0 + H / 2, fade_out=0.4, z=12)
            s.pic(Rh, ap, b, mid + lw / 2, y0 + H / 2, fade_out=0.4, z=12)
        elif kind == "pre":
            nt = art(s, "bb_note", 1)
            brk = (times(s, "broke", a, b + 1) + times(s, "pieces", a, b))[:1]
            stop = brk[0] - 1.2 if brk else b - 1.4
            for k, t in enumerate(c.bars_in(a + 0.3, stop)):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(nt, [(t, x0, y0 + 13), (t + 0.7, (x0 + x1) / 2, y0 + 4), (t + 1.4, x1, y0 + 13)], z=12)
            for t in brk:
                Lh, Rh = half_heart(s, "l", 1.6), half_heart(s, "r", 1.6)
                lw = s.size(Lh)[0]
                mid = (xl + xr) / 2
                s.pic(Lh, t - 0.6, t, mid - lw / 2, y0 + H / 2, fade_in=0.3, z=12)
                s.pic(Rh, t - 0.6, t, mid + lw / 2, y0 + H / 2, fade_in=0.3, z=12)
                s.pic(Lh, t, t + 1.5, mid - lw / 2, y0 + H / 2, to=(xl, y0 + H - 4), fade_out=0.4, z=12)
                s.pic(Rh, t, t + 1.5, mid + lw / 2, y0 + H / 2, to=(xr, y0 + H - 4), fade_out=0.4, z=12)
            for t in times(s, "dream", a, b):
                sl.show(art(sl, "bb_moon", 2), t - 0.3, t + 2.2, W / 2, H / 2, enter="fade", exit="fade", z=10)
                sr.show(art(sr, "bb_zz", 2), t - 0.1, t + 2.2, W / 2, H / 2, enter="bottom", exit="fade", z=10)
            for k, t in enumerate(times(s, "down", a, b)):
                st = both[k % 2]
                st.pic(art(st, "bb_down", 2), t, t + 0.6, W / 2, -8, to=(W / 2, H + 8), z=12)
        elif kind == "chorus":
            hs = art(sl, "bb_heart", 2)
            bb = times(s, "baby", a, b)
            mines = times(s, "mine", a, b)
            for st in both:
                st.hold(hs, a + 0.3, b - 0.3, W / 2, H / 2 + 1, hits=bb, amp=2, fade_in=0.4, fade_out=0.4, z=10)
                st.twinkle(a, b, (WHITE, RED, B.GREEN), count=5, z=3)
            for t in mines:
                for st in both:                           # the boy and girl in each window, before the heart
                    st.show(art(st, "bb_couple", 1), t - 0.1, t + 1.6, W / 2, H / 2 + 3, enter="top", exit="fade",
                            z=16)
        elif name == "v2":
            bg = art(s, "bb_bag", 1)
            rings = times(s, "ring", a, b + 2)
            stop = rings[0] - 1.4 if rings else b - 1.4
            for k, t in enumerate(c.bars_in(a + 0.4, stop)):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(bg, [(t, x0, y0 + 14), (t + 0.6, (x0 + x1) / 2, y0 + 3), (t + 1.2, x1, y0 + 14)], z=12)
            for t in rings:
                rg = art(s, "ring", 1)
                s.glide(rg, [(t - 0.5, xl, y0 + 14), (t, (xl + xr) / 2, y0 + 3), (t + 0.5, xr, y0 + 12)], z=14)
                sr.show(rg, t + 0.5, t + 2.0, W / 2, 12, enter=None, exit="fade", z=14)
                sr.twinkle(t, t + 2.0, (WHITE, GOLD), count=6, z=15)
        elif kind == "rap":
            sl.show(art(sl, "bb_cake", 1), a + 0.4, a + 9.5, W / 2, H / 2 + 3, enter="bottom", exit="fade", z=10)
            sl.show(sl.word("13", GOLD, 1, shade=RED, font=6), a + 0.8, a + 9.5, W / 2, 5, enter="pop", exit="fade", z=11)
            ss = times(s, "starst", a, b)
            t_star = ss[0] if ss else a + 10
            sr.show(art(sr, "bb_star", 1), a + 0.6, t_star + 2.0, W / 2, H / 2, enter="pop", exit="fade",
                    hits=[t_star], amp=3, z=10)
            sr.twinkle(t_star, t_star + 2.0, (GOLD, WHITE), count=8, z=11)
            sb = (times(s, "starb", a, b) or [a + 14])[0]
            sl.show(art(sl, "bb_cup", 1), sb - 0.2, sb + 1.8, W / 2, H / 2, enter="pop", exit="fade", z=10)
            sl.pic(art(sl, "bb_cross", 2), sb + 0.4, sb + 1.8, W / 2, H / 2, fade_out=0.3, z=11)
            pg = (times(s, "playground", a, b) or [a + 19])[0]
            for k in range(8):
                t = pg - 0.2 + k * 0.25
                sr.pic(swing(sr, 17, 16, [-.8, 0, .8, 0][k % 4]), t, t + 0.25, W / 2, H / 2 + 2,
                       fade_in=0.2 if k == 0 else 0, fade_out=0.25 if k == 7 else 0, z=10)
            wk = (times(s, "weekend", a, b) or [a + 21])[0]
            for k in range(7):
                t = wk - 0.3 + k * 0.3
                sl.pic(calendar(sl, 17, 14, min(6, k * 2)), t, t + 0.3, W / 2, H / 2,
                       fade_in=0.2 if k == 0 else 0, fade_out=0.25 if k == 6 else 0, z=10)
            for t in times(s, "breakin", a, b):
                Lh, Rh = half_heart(s, "l", 1.6), half_heart(s, "r", 1.6)
                lw = s.size(Lh)[0]
                mid = (xl + xr) / 2
                s.pic(Lh, t - 0.6, t, mid - lw / 2, y0 + H / 2, fade_in=0.3, z=12)
                s.pic(Rh, t - 0.6, t, mid + lw / 2, y0 + H / 2, fade_in=0.3, z=12)
                s.pic(Lh, t, min(b, t + 1.6), mid - lw / 2, y0 + H / 2, to=(xl, y0 + H - 4), fade_out=0.4, z=12)
                s.pic(Rh, t, min(b, t + 1.6), mid + lw / 2, y0 + H / 2, to=(xr, y0 + H - 4), fade_out=0.4, z=12)
        elif kind == "outro":
            car = art(s, "bb_car", 1)
            cw = s.size(car)[0]
            for k, t in enumerate(times(s, "gone", a, b)):
                y = y0 + H - 6 - (k % 3) * 3
                s.pic(car, t - 0.2, t + 1.6, -cw / 2, y, to=(SW + cw / 2, y), z=12)
            for st in both:
                st.snow(a, b, count=5, speed=8, z=4)
    s.windows = [(0.0, c.duration)]
    _ = (ICE, LANE, PINK)
