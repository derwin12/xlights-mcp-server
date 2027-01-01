"""Justin Bieber 'Baby' - Matrix - 2R (48x32): the DANCE-OFF from the end of the video - a little pixel Justin (the
2010 look: brown swoop, lavender shirt) dancing a pose per beat through the video's places, a set per part:
  intro  the bowling lanes, a 'BOWL' neon sign flickering        verse  the mall at night, 'PLAY' neon, hearts
  pre    the grey diamond backdrop, he stands and sways          chorus the diamonds pulsing, he dances; 'BABY' on
         each 'baby', the boy and girl on 'mine'                    rap    a spotlight, the verse's pictures popping
  outro  snowy street, he waves; the car drives off on 'gone'
Matrix - 1L (48x32, the singing face): small scenes in the gaps where nobody sings (>= 3 s).

    python matrix_scenes.py stories/scenes/baby_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/baby_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baby_common as B  # noqa: E402
import bieber_common as BC  # noqa: E402
from baby_common import (GOLD, GREEN, ICE, LANE, LAV, NAVY, NIGHT, PINK, RED, WHITE, art, diamonds, lanes,  # noqa: E402
                         neon, sky, stars_bg, times)
from bieber_common import skyline  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


ONE_L = "1L" in model_arg()
PREFIX = "bb_mx1l" if ONE_L else "bb_mx2r"
KID = {"C": "V", "c": "v", "B": "D", "b": "d"}            # the megamix dancer redressed as 2010 Justin
RAP_PICS = [("thirteen", "bb_cake"), ("starst", "bb_star"), ("starb", "bb_cup"), ("pound", "bb_heart"),
            ("playground", "bb_note"), ("weekend", "bb_gift"), ("amazin", "bb_star"), ("breakin", "bb_heart")]


def sung_gaps(c, min_gap=3.0):
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.3
    for a, b in ts:
        if a - last >= min_gap:
            out.append((last + 0.2, a - 0.3))
        last = max(last, b)
    if c.duration - 0.2 - last >= min_gap:
        out.append((last + 0.3, c.duration - 0.2))
    return out


def dance(s, a, b, x, y, still=False):
    beats = s.cues.beats_in(a, b) or [a]
    for k, t in enumerate(beats):
        t1 = beats[k + 1] if k + 1 < len(beats) else b
        name, flip = (("bb_stand", k % 2 == 1) if still else B.KID_ROUTINE[k % len(B.KID_ROUTINE)])
        key = art(s, name, 1, flip=flip)
        h = s.size(key)[1]
        s.pic(key, max(a, t), t1, x, y - h / 2 + (1 if k % 2 else 0), fade_in=0.3 if k == 0 else 0,
              fade_out=0.3 if t1 >= b else 0, z=12)


def deck(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    G = H - 2                                               # the floor line
    for name, (a, b) in B.PARTS:
        a, b = max(a, 0.3), min(b, end)
        kind = B.KIND[name]
        if kind == "intro":
            s.pic(lanes(s, W, H, n=5), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.3, z=2)
            sign = neon(s, "BOWL", PINK, (90, 10, 60))
            s.pic(sign, a + 0.5, b, W / 2, 4, fade_in=0.3, fade_out=0.3, z=8)
            for t in c.beats_in(a + 1, b)[::3]:
                s.pic(neon(s, "BOWL", WHITE, PINK), t, t + 0.12, W / 2, 4, z=9)
            ball = art(s, "bb_ball", 1)
            for t in c.bars_in(a + 0.5, b - 2.0)[::2]:
                s.pic(ball, t, t + 1.6, W / 2 + 10, H + 5, to=(W / 2, 10), z=6)
                s.ring(t + 1.6, W / 2, 10, WHITE, r=10, width=1, dur=0.4, z=7)
        elif kind == "verse":
            s.pic(sky(s, "bbm_v", NIGHT, (40, 20, 80)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            s.pic(skyline(s, W, 18, seed=7 if name == "v1" else 9, lit=0.45), a, b, W / 2, H - 9, fade_in=0.4,
                  fade_out=0.4, z=2)
            s.pic(neon(s, "PLAY", ICE, LANE), a + 0.4, b, 9, 4, fade_in=0.3, fade_out=0.3, z=8)
            dance(s, a + 0.3, b - 0.2, W - 10, G)
            for w in ("love", "heart", "together", "ring", "cool"):
                for t in times(s, w, a, b):
                    pic = {"ring": "ring", "cool": "bb_flake"}.get(w, "bb_heart")
                    s.show(art(s, pic, 1), t - 0.05, t + 1.4, 18, 15, enter="pop", exit="fade", exit_s=0.2, z=14)
        elif kind == "pre":
            pts = [a] + c.beats_in(a + 0.1, b)
            for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
                s.pic(diamonds(s, W, H, k / 4), p, q, W / 2, H / 2, fade_in=0.3 if k == 0 else 0, z=2)
            dance(s, a + 0.3, b - 0.2, W / 2, G, still=True)
            for w in ("broke", "pieces"):
                for t in times(s, w, a, b + 1):
                    s.show(art(s, "bb_heart", 1), t - 0.4, t + 1.6, W / 2 + 12, 9, enter="pop", exit="fade", z=14)
            for t in times(s, "down", a, b):
                s.pic(art(s, "bb_down", 1), t, t + 0.6, W / 2 - 12, -5, to=(W / 2 - 12, H + 5), z=14)
        elif kind == "chorus":
            pts = [a] + c.beats_in(a + 0.1, b)
            for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
                s.pic(diamonds(s, W, H, k / 4, key="diac"), p, q, W / 2, H / 2, fade_in=0.3 if k == 0 else 0, z=2)
            dance(s, a + 0.2, b - 0.2, W / 2, G)
            bb = times(s, "baby", a, b)
            w1 = s.word("BABY", PINK, 1, shade=WHITE, off=(1, 1), font=6)
            w2 = s.word("BABY", RED, 1, shade=GOLD, off=(1, 1), font=6)
            for j, t in enumerate(bb):
                t1 = bb[j + 1] if j + 1 < len(bb) and bb[j + 1] - t < 1.5 else t + 0.6
                s.pic((w1, w2)[j % 2], t, t1, 12 if (j // 3) % 2 == 0 else W - 12, 5, z=14)
            for t in times(s, "mine", a, b):
                s.show(art(s, "bb_couple", 1), t - 0.1, t + 1.6, W - 8, H - 11, enter="right", exit="fade", z=15)
                s.ring(t + 0.3, W - 8, H - 25, PINK, r=10, width=1, dur=0.5, z=16)
        elif kind == "rap":
            s.pic(sky(s, "bbm_r", (30, 20, 0), (60, 20, 60)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            spot = s.drawn("bb_spot", 22, H, lambda d, im: d.polygon([(8, 0), (13, 0), (21, H - 1), (0, H - 1)],
                                                                     fill=(255, 240, 200, 60)))
            s.pic(spot, a, b, 12, H / 2, fade_in=0.4, fade_out=0.4, z=3)
            dance(s, a + 0.3, b - 0.2, 12, G)
            for w, pic in RAP_PICS:
                for t in times(s, w, a, b + 0.5)[:1]:
                    s.show(art(s, pic, 1), t - 0.1, min(b, t + 1.8), 33, H / 2, enter="pop", exit="fade",
                           exit_s=0.2, z=14)
                    if w == "thirteen":
                        s.pic(s.word("13", GOLD, 1, shade=RED, font=6), t + 0.2, t + 1.7, 33, 5, fade_out=0.2, z=15)
                    if w == "starb":
                        s.pic(art(s, "bb_cross", 2), t + 0.5, t + 1.7, 33, H / 2, fade_out=0.2, z=15)
        elif kind == "outro":
            s.pic(stars_bg(s, W, H, seed=12, base=NAVY), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            s.snow(a, b, count=6, speed=8, z=3)
            dance(s, a + 0.3, b - 0.2, 10, G, still=True)
            car = art(s, "bb_car", 1)
            cw = s.size(car)[0]
            for t in times(s, "gone", a, b):
                s.pic(car, t - 0.2, t + 1.4, -cw / 2, G - 4, to=(W + cw / 2, G - 4), z=14)
            s.show(art(s, "bb_tree", 1), b - 4.0, b, W - 8, G - 6, enter="bottom", exit="fade", z=10)
    s.windows = [(0.0, c.duration)]


def gaps_1l(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    for j, (a, b) in enumerate(sung_gaps(c)):
        if b - a < 1.5:
            continue
        s.pic(stars_bg(s, W, H, seed=40 + j, base=(10, 4, 28)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=2)
        if a < 10:                                  # intro: a strike
            pins = art(s, "bb_pin", 1)
            hit = a + (b - a) * 0.6
            for k, x in enumerate((W / 2 - 6, W / 2, W / 2 + 6)):
                s.pic(pins, a, hit, x, 10, fade_in=0.3, z=8)
                s.pic(pins, hit, b, x, 10, to=(x + (k - 1) * 14, -8), z=8)
            s.pic(art(s, "bb_ball", 1), a, hit, W / 2 + 14, H + 5, to=(W / 2, 14), z=9)
            s.ring(hit, W / 2, 10, WHITE, r=18, width=1, dur=0.5, z=10)
        else:
            s.show(art(s, "bb_star", 2), a, b, W / 2, H / 2, enter="pop", exit="fade",
                   hits=c.beats_in(a + 0.4, b - 0.3), amp=2, z=8)
            s.twinkle(a, b, (LAV, ICE, WHITE), count=8, z=4)
        wins.append((a, b))
    s.windows = wins


def build(s):
    if ONE_L:
        gaps_1l(s)
    else:
        deck(s)
    _ = (GREEN, LAV)
