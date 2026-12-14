"""KISS 'Rock And Roll All Nite' - Matrix-mini-left / -right (25x24 each) as one stage: the band crossing over.

    python matrix_scenes.py stories/scenes/kiss_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro  an amp in each window, a lightning bolt jumps between them on the bars
  verse  one member at a time struts from window to window on the bars (v1 Snow then Rudy, v2 Candy then Holly)
  pre    a disco ball in the left window, the right one flashes on the beats
  chorus a member in each window (Snow + Candy, then Rudy + Holly, then all of them in turn), hopping on the beats,
         guitar picks tossed across on 'night', a heart on 'party'
  outro  a Santa hat on each window's member, a star, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, ICE, NIGHT, RED, WHITE, art, part, sky, times  # noqa: E402

PREFIX = "kiss_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACK = {"intro": (NIGHT, (20, 6, 30)), "verse": ((4, 6, 24), (24, 24, 60)), "pre": (NIGHT, (50, 30, 10)),
        "chorus": ((30, 2, 10), (80, 10, 20)), "outro": (NIGHT, (60, 20, 10))}


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    frame = sl.drawn("kiss_mframe", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=(150, 20, 40, 255)))
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.15), min(b, end)
        top, bot = BACK[C.KIND[name]]
        for st in both:
            st.pic(sky(st, f"m{C.KIND[name]}", top, bot), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=30)
    fy = y0 + H - 2 - 10            # figure centre: feet on the window sill

    # intro: amps, a bolt jumping across on the bars
    a, b = part("intro")
    for st in both:
        st.show(art(st, "amp", 1), a + 1.0, b, W / 2, H - 6, enter="bottom", exit="fade", z=20)
    bolt = art(s, "bolt", 1)
    for j, t in enumerate(c.bars_in(a + 1.5, b - 0.5)):
        x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
        s.glide(bolt, [(t, x0, y0 + 8), (t + 0.4, x1, y0 + 8)], z=24)

    def strut(key, t0, t1, from_left):
        """Walk from one window's centre to the other's, a hop per beat on the way."""
        xa, xb = (xl, xr) if from_left else (xr, xl)
        bt = [t for t in c.beats_in(t0, t1)]
        pts, n = [(t0, xa, fy)], max(1, len(bt))
        for k, t in enumerate(bt):
            x = xa + (xb - xa) * (k + 1) / n
            pts.append((t, x - (xb - xa) / n / 2, fy - 1))
            pts.append((min(t1, t + 0.15), x, fy))
        pts.append((t1, xb, fy))
        s.glide(key, pts, z=20)

    # verses: one member at a time struts across
    for name, who in (("v1", ("snow", "deer")), ("v2", ("candy", "holly"))):
        a, b = part(name)
        bars = c.bars_in(a + 0.2, b)
        half = bars[len(bars) // 2] if bars else (a + b) / 2
        for k, (p, q) in enumerate(((a + 0.3, half), (half, b - 0.2))):
            m = who[k]
            key = art(s, C.POSES[m][0], 1, flip=(k == 1))
            dur = min(2.5, (q - p) * 0.4)
            # stand in the first window, strut over, stand in the other
            st0, st1 = (sl, sr) if k == 0 else (sr, sl)
            st0.show(key, p, p + 2.0, W / 2, fy - y0, enter="bottom", exit=None, hits=c.beats_in(p + 0.3, p + 1.8),
                     amp=1, z=20)
            strut(key, p + 2.0, p + 2.0 + dur, k == 0)
            st1.show(key, p + 2.0 + dur, q, W / 2, fy - y0, enter=None, exit="fade",
                     hits=c.beats_in(p + 2.3 + dur, q - 0.3), amp=1, z=20)
        for st in both:
            if name == "v1":
                st.snow(a, b, count=3, speed=8, z=6)
            else:
                st.twinkle(a, b, (GOLD, WHITE), count=4, z=6)

    # pre-choruses: disco ball left, flashes right
    for name in ("pre1", "pre2"):
        a, b = part(name)
        C.spinner(sl, lambda j: C.disco(sl, 11, j), a + 0.3, b, W / 2, H * 0.45, step=0.12, steps=8, fade_out=0.3)
        sl.twinkle(a, b, (WHITE, ICE), count=6, z=6)
        for j, t in enumerate(c.beats_in(a, b)):
            if j % 2 == 0:
                sr.wash(t, t + 0.12, (GOLD, ICE, RED)[(j // 2) % 3], z=4)
        sr.show(art(sr, "guitar", 2), a + 0.3, b, W / 2, H / 2, enter="right", exit="fade",
                hits=c.beats_in(a + 0.8, b - 0.3), amp=1, z=20)

    # choruses: a member in each window, picks across on 'night', a heart on 'party'
    pairs = {"ch1": ("snow", "candy"), "ch2": ("deer", "holly"), "ch3": None}
    order = ("snow", "candy", "deer", "holly")
    pick = art(s, "pick", 1)
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        if pairs[name]:
            spans = [(a, b, pairs[name])]
        else:
            hk = C.hooks(s, a, b) or [a]
            bounds = [a] + hk[1:] + [b]
            spans = [(p, q, (order[(2 * k) % 4], order[(2 * k + 1) % 4])) for k, (p, q) in
                     enumerate(zip(bounds, bounds[1:]))]
        for p, q, (ml, mr) in spans:          # each strikes their rock poses (C.POSES) on the beat
            for st, m, t0, flip in ((sl, ml, p + 0.1, False), (sr, mr, p + 0.2, True)):
                base, ev = C.pose_events(s, m, t0, q)
                bh = st.size(art(st, base, 1, flip=flip))[1]
                C.perform(st, base, t0, q, W / 2, fy - y0 - (bh - 20) / 2, ev,
                          lambda n, st=st, flip=flip: art(st, n, 1, flip=flip), -1 if flip else 1,
                          hits=c.beats_in(t0 + 0.3, q - 0.3)[(1 if flip else 0)::2], amp=1)
        for j, t in enumerate(times(s, "night", a, b)):
            x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
            s.glide(pick, [(t, x0, y0 + 9), (t + 0.4, (x0 + x1) / 2, y0 + 2), (t + 0.8, x1, y0 + 9)], z=24)
        for j, t in enumerate(times(s, "party", a, b)):
            st = both[j % 2]
            st.show(art(st, "heart", 1), t, t + 1.4, W / 2, 5, enter="pop", exit="fade", z=24)
        for st in both:
            st.stripes(a, b, C.COLS[name], n=3, side="left", z=2)

    # outro: Santa hats, a star
    a, b = part("outro")
    for k, (st, m) in enumerate(((sl, "snow"), (sr, "deer"))):
        st.show(art(st, m, 1, flip=k == 1), a + 0.2, end, W / 2, fy - y0, enter="bottom", exit="fade", exit_s=0.8,
                hits=c.bars_in(a + 0.5, end - 1), amp=1, z=20)
        st.show(art(st, "hat", 1), a + 1.0 + 0.3 * k, end, W / 2 - 1, fy - y0 - 9 - (2 if m == "deer" else 0),
                enter="top", exit="fade", exit_s=0.8, z=22)
        st.show(art(st, "star", 1), end - 3.0, end, W / 2, 4, enter="pop", exit="fade", exit_s=0.8, z=24)
    s.windows = [(0.0, c.duration)]
