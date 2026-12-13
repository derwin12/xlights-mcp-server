"""Sia 'Round and Round' - Matrix-mini-left / -right (25x24 each) as one stage: two windows playing catch.

    python matrix_scenes.py stories/scenes/sia_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro  a bow in each window
  verse  a peppermint rolled from window to window on the bars (bouncing over the wall), a heart thrown across on
         'love' / 'hearts'; verse 2 a snowball instead, presents on 'found'
  pre    the moon in the left window, a twirling bauble in the right; snow on 'snow'
  chorus a note bounced across on the beats, a heart in each window on 'strong', the three 'found' presents
         popping left-right-left
  tag    hearts in both, a bow on top, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, NIGHT, PINK, RED, WHITE, art, sky, times  # noqa: E402

PREFIX = "sia_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACK = {"intro": (NIGHT, (40, 10, 30)), "v1": ((10, 14, 40), (40, 30, 70)), "pre1": (NIGHT, (24, 20, 60)),
        "ch1": ((30, 4, 20), (70, 10, 40)), "v2": ((6, 24, 14), (30, 60, 40)), "pre2": (NIGHT, (24, 20, 60)),
        "ch2": ((30, 4, 20), (70, 10, 40)), "tag": ((30, 6, 24), (80, 20, 50))}


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    frame = sl.drawn("sia_mframe", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=(150, 20, 40, 255)))
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.15), min(b, end)
        top, bot = BACK[name]
        for st in both:
            st.pic(sky(st, f"m{name}", top, bot), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=30)

    def toss(key, ts, b, ylo=0.72, yhi=0.15):
        for j, t in enumerate(ts):
            t1 = ts[j + 1] if j + 1 < len(ts) else b
            x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
            s.glide(key, [(t, x0, y0 + H * ylo), (t + (t1 - t) * 0.5, (x0 + x1) / 2, y0 + H * yhi),
                          (t1, x1, y0 + H * ylo)], z=20)

    a, b = C.part("intro")
    sl.show(art(sl, "bow", 1), 0.4, b, W / 2, H / 2, enter="pop", exit="fade", z=20)
    sr.show(art(sr, "bow", 1), 0.8, b, W / 2, H / 2, enter="pop", exit="fade", z=20)

    hrt = art(s, "heart", 1)
    for name in ("v1", "v2"):
        a, b = C.part(name)
        t_spin = C.first(s, "spinn", a, b, b - 5)
        if name == "v1":
            key = C.peppermint(s, 7, 0)
        else:
            key = s.drawn("sia_msnowball", 6, 6, lambda d, im: d.ellipse([0, 0, 5, 5], fill=(235, 245, 255, 255)))
        toss(key, c.bars_in(a + 0.3, t_spin), t_spin)
        for j, t in enumerate(times(s, "love", a, b) + times(s, "heart", a, b)):
            x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
            s.glide(hrt, [(t, x0, y0 + H * 0.4), (t + 0.5, (x0 + x1) / 2, y0 + 2), (t + 1.0, x1, y0 + H * 0.4),
                          (t + 1.6, x1, y0 + H * 0.4)], z=22)
        fd = C.first(s, "found", t_spin, b, b - 2.5)
        pr = art(s, "present" if name == "v1" else "present2", 1)
        for k, st in enumerate(both):
            C.spinner(st, lambda j: C.peppermint(st, 13, j * 30 * (1 if k else -1), (RED, WHITE) if k else
                                                 (GREEN, WHITE)), t_spin, fd - 0.1, W / 2, H / 2, step=0.07, steps=12)
            st.show(pr, fd + 0.15 * k, b, W / 2, H - 6, enter="bottom", exit="fade", hits=c.beats_in(fd + 0.6, b),
                    amp=1, z=20)

    for name in ("pre1", "pre2"):
        a, b = C.part(name)
        moon = sl.drawn("sia_mmoon", 9, 9, lambda d, im: (d.ellipse([0, 0, 8, 8], fill=(250, 245, 215, 255)),
                                                          d.ellipse([3, -1, 10, 7], fill=(0, 0, 0, 0))))
        sl.show(moon, a + 0.2, b, W / 2, H * 0.4, enter="bottom", exit="fade", z=10)
        C.spinner(sr, lambda j: C.bauble(sr, 11, j * 30, PINK if name == "pre1" else GREEN, WHITE), a + 0.4,
                  b - 0.2, W / 2, H * 0.45, step=0.1, steps=12, fade_out=0.3)
        t_snow = C.first(s, "snow", a, b, a + 9.8)
        for st in both:
            st.snow(t_snow - 0.2, b, count=4, speed=8, z=12)
        for t in times(s, "light", a, b):
            for st in both:
                st.twinkle(t, b, (RED, GREEN, GOLD, PINK), count=6, z=6)

    nt = art(s, "note", 1)
    for name in ("ch1", "ch2"):
        a, b = C.part(name)
        toss(nt, c.beats_in(a, b - 3.5)[::2], b - 3.5, 0.6, 0.1)
        for t in times(s, "strong", a, b):
            for k, st in enumerate(both):
                st.show(art(st, "heart", 2), t + 0.1 * k, t + 2.4, W / 2, H / 2, enter="pop", exit="fade", z=24)
        fd = times(s, "found", a, b)[:3]
        pr = art(s, "present2", 1)
        for j, t in enumerate(fd):
            st = both[j % 2]
            st.show(pr, t, b, W * (0.3 if j < 2 else 0.7), H - 6, enter="pop", exit="fade", z=20)
        for st in both:
            st.stripes(a, b, C.COLS[name], n=3, side="left", z=2)

    a, b = C.part("tag")
    b = end
    for j, t in enumerate(times(s, "find", a, b)):
        toss(nt, [t, t + 1.8], t + 1.8, 0.6, 0.1)
    last = C.first(s, "yeah", a, b, b - 5)
    for k, st in enumerate(both):
        st.show(art(st, "heart", 2), last + 0.15 * k, b, W / 2, H / 2 + 2, enter="pop", exit="fade", exit_s=1.0,
                hits=c.beats_in(last + 0.5, b - 1.2)[k::2], amp=1, z=20)
        st.show(art(st, "bow", 1), last + 0.6 + 0.15 * k, b, W / 2, 5, enter="top", exit="fade", exit_s=1.0, z=22)
        st.twinkle(a, b, (PINK, GOLD, WHITE), count=4, z=4)
    _ = (MINT,)
    s.windows = [(0.0, c.duration)]
