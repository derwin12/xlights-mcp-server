"""Flo Rida 'My House' - Matrix-mini-left / -right (25x24 each) as one stage: two guests next door to each other.

    python matrix_scenes.py stories/scenes/flo_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro   dark, a champagne glass in each window, they clink across the wall on 'pop'
  verses  a guest in each window swaying on the bars (mirrored), a silver balloon drifts over the wall per 2 bars
  builds  a speaker in each window pumping faster and faster, rings between them
  hooks   both guests sway on the beats, hands up on each 'welcome' and the drops, confetti, a white flash + rings
          on the drops
  post    the guests swap windows (they walk over the wall) and keep swaying
  rap     a basketball passed between the windows on the beats (over the wall), a football on 'touchdown'
  outro   Santa hats wave, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flo_common as C  # noqa: E402
from flo_common import (CYAN, GOLD, ICE, NIGHT, RED, SILVER, WHITE, ball, balloon, bars, beats, first, glass, part,
                        person, speaker, times, welcomes)  # noqa: E402

PREFIX = "flo_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.15), min(b, end)
        col = C.COLS[name][0]
        fr = sl.drawn(f"flo_mf{col[0]}{col[2]}", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1],
                                                                                  outline=col + (255,)))
        for st in both:
            st.pic(fr, a, b, W / 2, H / 2, z=30, fade_in=0.3, fade_out=0.3)

    def guest(st, k, a, b, x, y, every=1, raise_at=(), flip=False):
        bts = beats(s, a, b)[::every]
        marks = sorted(set([a, b] + [t for t in bts] + [t for r in raise_at for t in (r, r + 0.6)]))
        marks = [t for t in marks if a <= t <= b]
        for t0, t1 in zip(marks, marks[1:]):
            if t1 - t0 < 0.02:
                continue
            up = any(r <= t0 < r + 0.6 for r in raise_at)
            nb = sum(1 for bt in bts if bt <= t0 + 0.01)
            side = (nb + int(flip)) % 2
            pose = "up" if up else ("left", "right")[side]
            big = C.guest_big(st, k, pose)                       # drawn at full size (user: redraw)
            st.pic(big, t0, t1, x + (-1 if side == 0 else 1), st.H - 11.5, z=20)

    gy = H - 12
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.15), min(b, end)
        kind = C.KIND[name]
        if kind == "intro":
            pop = first(s, "pop", a, b, 6.7)
            g = sl.drawn  # noqa: F841
            gk = glass(s, 8, 16, 0.7)                             # bigger (user)
            s.glide(gk, [(a + 1.0, xl, y0 + 12), (pop - 0.3, xl, y0 + 12), (pop, xl + W / 2 + 2, y0 + 12),
                         (b, xl, y0 + 12)], z=22)
            s.glide(gk, [(a + 1.0, xr, y0 + 12), (pop - 0.3, xr, y0 + 12), (pop, xr - W / 2 - 2, y0 + 12),
                         (b, xr, y0 + 12)], z=22)
            for st in both:
                st.ring(pop, W / 2, 12, GOLD, r=14, width=1, dur=0.5)
            continue
        if kind in ("verse", "outro"):
            guest(sl, 0, a, b, W / 2, gy, every=4)
            guest(sr, 1, a, b, W / 2, gy, every=4, flip=True)
            bk = balloon(s, 5, SILVER)
            for j, t in enumerate(bars(s, a, b)[::2]):
                x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
                s.glide(bk, [(t, x0, y0 + 6), (min(b, t + 2.4), x1, y0 + 4)], z=24)
            for st in both:
                st.twinkle(a, b, (ICE, WHITE), count=3, z=1)
        elif kind in ("pre", "build"):
            from flo_fx import ramp_marks
            pts = [a] + ramp_marks(s, a, b) + [b]
            for i, (p, q) in enumerate(zip(pts, pts[1:])):
                m = min(q, p + 0.12)
                for st in both:
                    st.pic(speaker(st, 13, 20, 1.0, C.COLS[name][0]), p, m, W / 2, H / 2 + 1, z=20)
                    st.pic(speaker(st, 13, 20, 0.0, C.COLS[name][0]), m, q, W / 2, H / 2 + 1, z=20)
        elif kind in ("chorus", "post"):
            raise_at = [t for t in C.DROPS if a - 0.05 <= t < b] + welcomes(s, a - 1.2, b)
            ks = (0, 1) if kind == "chorus" else (1, 0)
            guest(sl, ks[0], a, b, W / 2, gy, every=1, raise_at=raise_at)
            guest(sr, ks[1], a, b, W / 2, gy, every=1, raise_at=raise_at, flip=True)
            for st in both:
                st.twinkle(a, b, (RED, GOLD, CYAN, WHITE), count=8, z=2)
        elif kind == "rap":
            td = first(s, "touch", a, b, 144.4)
            pts = beats(s, a + 0.3, td - 0.2)
            for i, (p, q) in enumerate(zip(pts, pts[1:])):
                x0, x1 = (xl, xr) if i % 2 == 0 else (xr, xl)
                mid = (p + q) / 2
                s.glide(ball(s, 6, "basket", i / 8), [(p, x0, y0 + 16), (mid, (x0 + x1) / 2, y0 + 3),
                                                      (q, x1, y0 + 16)], z=22)
            s.glide(ball(s, 7, "foot"), [(td, xl, y0 + H + 3), (td + 0.8, xr, y0 - 4)], z=22)
            for st in both:
                st.twinkle(a, b, (C.COLS[name][0], GOLD), count=4, z=1)
    for t in C.DROPS:
        for st in both:
            st.wash(t - 0.025, t + 0.15, WHITE, z=45, fade_out=0.1)
            st.ring(t + 0.1, W / 2, H / 2, GOLD, r=18, width=2, dur=0.6, z=44)
