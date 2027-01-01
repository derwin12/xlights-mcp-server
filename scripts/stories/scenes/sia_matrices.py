"""Sia 'Round and Round' - Matrix - 2R (48x32): the wrapping table, echoing the video's still (Sia wrapped in
Christmas paper among the presents). Wrapping paper rolls out in the intro; in the verses presents stack up on the
table, one more on each hook word, a ribbon curl twirling down beside them; in the pre-choruses the window behind
the table shows the night lights and the snow; in the choruses the pile spins - each 'round round round' flips the
presents - and SONG pops above them; the tag ties one big bow over the whole pile and a gift tag swings in.
Matrix - 1L (48x32, the singing face): the intro only (she sings from 3.8 s) - wrapping paper and a bow.

    python matrix_scenes.py stories/scenes/sia_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/sia_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sia_common as C  # noqa: E402
from sia_common import GOLD, GREEN, MINT, NIGHT, PINK, RED, WHITE, art, part, sky, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


ONE_L = "1L" in model_arg()
PREFIX = "sia_mx1l" if ONE_L else "sia_mx2r"


def build(s):
    (one_l if ONE_L else two_r)(s)


def paper(s, a, b, cols=(RED, WHITE), z=2, fi=0.3, fo=0.3):
    t, k = a, 0
    while t < b - 0.02:
        q = min(b, t + 0.15)
        s.pic(C.wrapping(s, s.W, s.H, cols, 3, key="mp", shift=k), t, q, s.W / 2, s.H / 2,
              fade_in=fi if t == a else 0, fade_out=fo if q >= b - 0.02 else 0, z=z)
        t, k = q, k + 1


def one_l(s):
    c = s.cues
    X = s.W / 2
    b = c.words[0][1] - 0.25 if c.words else 3.5
    paper(s, 0.2, b, fo=0.25)
    s.show(art(s, "bow", 2), 0.8, b, X, s.H / 2, enter="pop", exit="fade", exit_s=0.25, z=20)
    s.windows = [(0.0, b)]


def two_r(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    TY = H - 4                                    # table top

    table = s.drawn("sia_m_table", W, 4, lambda d, im: (d.rectangle([0, 0, W - 1, 3], fill=(120, 70, 30, 255)),
                                                        d.line([(0, 0), (W - 1, 0)], fill=(170, 110, 50, 255))))
    s.pic(table, 0.2, end, X, H - 2, fade_in=0.4, fade_out=0.8, z=6)

    # intro: paper rolls out
    a, b = part("intro")
    paper(s, 0.2, b + 0.3)

    # the pile: slots left to right on the table, filled by hook words through the song
    pres = ["present", "present2"]
    slots = [(X - 15, 0), (X + 15, 0), (X - 5, 0), (X + 6, 0), (X - 10, 1), (X + 10, 1)]
    hooks = sorted(times(s, "wheel") + times(s, "ground") + times(s, "heart") + times(s, "found"))
    picks = []
    for t in hooks:
        if not picks or t - picks[-1] > 4.0:
            picks.append(t)
    picks = picks[:len(slots)]
    ph = s.size(art(s, "present", 1))[1]
    hops = sorted(C.triples(s))
    pile = []
    for k, (t, (x, row)) in enumerate(zip(picks, slots)):
        key = art(s, pres[k % 2], 1)
        y = TY - ph / 2 - row * ph
        pile.append((key, x, y, t))

    def draw_pile(t0, t1, flip=False, z=10):
        for k, (key, x, y, t) in enumerate(pile):
            a0 = max(t0, t)
            if a0 >= t1:
                continue
            if t0 < t < t1:                      # it drops onto the table
                s.pic(key, t, t + 0.3, x, -ph, to=(x, y), z=z + k)
                a0 = t + 0.3
            ts = [h for h in hops if a0 + 0.1 < h < t1 - 0.6]
            if flip and ts:                       # flipped on each 'round round round'
                p = a0
                for h in ts:
                    s.pic(key, p, h, x, y, z=z + k)
                    for j in range(3):
                        fk = art(s, pres[(k + j + 1) % 2], 1, flip=True)
                        s.pic(fk, h + 0.45 * j, h + 0.45 * j + 0.22, x, y, z=z + k)
                        s.pic(key, h + 0.45 * j + 0.22, h + 0.45 * (j + 1), x, y, z=z + k)
                    p = h + 1.35
                s.pic(key, p, t1, x, y, z=z + k)
            else:
                s.pic(key, a0, t1, x, y, z=z + k)

    for name, (a, b) in C.PARTS[1:]:
        b = min(b, end)
        kind = C.KIND[name]
        if kind == "verse":
            s.pic(sky(s, f"m_{name}", (40, 8, 20) if name == "v1" else (8, 30, 16),
                      (90, 30, 40) if name == "v1" else (30, 70, 40)), a, b, X, H / 2, fade_in=0.3, fade_out=0.3, z=1)
            C.spinner(s, lambda k: C.ribbon_curl(s, 5, 18, k / 8, PINK if name == "v1" else RED), a + 0.5, b - 0.3,
                      4, 12, step=0.1, steps=8, z=8)
            draw_pile(a, b)
        elif kind == "pre":
            s.pic(sky(s, f"m_{name}", (50, 14, 20), (80, 30, 34)), a, b, X, H / 2, fade_in=0.3, fade_out=0.3, z=1)
            win = s.drawn("sia_m_win", 26, 16, lambda d, im: (
                d.rectangle([0, 0, 25, 15], fill=NIGHT + (255,), outline=(240, 240, 240, 255)),
                d.line([(13, 0), (13, 15)], fill=(240, 240, 240, 255)), d.line([(0, 8), (25, 8)], fill=(240, 240, 240, 255))))
            s.pic(win, a, b, X, 10, fade_in=0.3, fade_out=0.3, z=2)
            t_l = C.first(s, "light", a, b, a + 2.3)
            for k in range(8):
                col = (RED, GREEN, GOLD, PINK)[k % 4]
                bk = s.drawn(f"sia_m_b{col[0]}{col[1]}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
                s.show(bk, t_l + 0.05 * k, b, X - 11 + k * 3, 3 + (k % 2), enter="pop", exit="fade",
                       hits=c.beats_in(t_l + 1, b)[k % 2::2], amp=0, z=3)
            t_sn = C.first(s, "snow", a, b, a + 9.8)
            fl = s.drawn("sia_m_fl", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255)))
            for k in range(int((b - t_sn) / 0.25)):
                t = t_sn + k * 0.25
                x = X - 11 + (k * 7) % 23
                s.glide(fl, [(t, x, 4), (t + 1.2, x + 1, 16)], z=3)
            draw_pile(a, b)
        elif kind == "chorus":
            paper(s, a, b, (RED, (90, 6, 16)) if name == "ch1" else (GREEN, (10, 60, 20)), z=1)
            draw_pile(a, b, flip=True)
            for t in times(s, "song", a, b):
                s.show(s.word("SONG", WHITE, 1, shade=PINK, font=6), t - 0.05, t + 1.6, X, 6, enter="pop",
                       exit="fade", z=30)
            for t in hops:
                if a <= t < b:
                    for j in range(3):
                        s.ring(t + 0.45 * j, X, TY - ph, (PINK, WHITE, GOLD)[j], r=W * 0.55, width=1, dur=0.45, z=25)
        else:                                     # tag: the big bow over the pile, a gift tag
            s.pic(sky(s, "m_tag", (30, 6, 24), (80, 20, 50)), a, b, X, H / 2, fade_in=0.3, fade_out=1.0, z=1)
            draw_pile(a, b - 0.8)
            last = C.first(s, "yeah", a, b, b - 5)
            rib = s.drawn("sia_m_rib", W - 6, 1, lambda d, im: d.line([(0, 0), (W - 7, 0)], fill=GOLD + (255,)))
            s.pic(rib, last, b, X, TY - ph, fade_in=0.2, fade_out=1.0, z=20)
            s.show(art(s, "bow", 1), last + 0.2, b, X, TY - 2 * ph - 4, enter="top", exit="fade", exit_s=1.0, z=22)
            tag = s.drawn("sia_m_tag", 12, 7, lambda d, im: (
                d.polygon([(2, 0), (11, 0), (11, 6), (2, 6), (0, 3)], fill=(250, 240, 220, 255)),
                d.point((2, 3), fill=RED + (255,))))
            s.pic(tag, last + 0.8, last + 1.3, W + 7, 6, to=(W - 8, 6), z=23)
            s.pic(tag, last + 1.3, b, W - 8, 6, fade_out=1.0, z=23)
            C.sparks(s, last + 0.3, X, TY - 2 * ph, n=12, spread=18, dur=1.0, seed=8)
    _ = (GREEN, MINT)
    s.windows = [(0.0, c.duration)]
