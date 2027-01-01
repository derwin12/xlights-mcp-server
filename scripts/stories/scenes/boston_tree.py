"""Stella Lefty 'Boston' - the mega trees (--overlay; native layers show in the verses).

intro + final: small trains circling the cone under the stars. ch1 / ch2: the big tree has layered blue spirals, the smaller one has BOSTON stacked. post1 / post2: strings
of big party bulbs round the cone. v2 second half: a lighthouse as tall as the tree. bridge: the whole cone is the Christmas tree.
The second tree has swapped colours and its trains run the other way.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
import spiral_looks as LOOK  # noqa: E402
from boston_common import BLUE, GOLD, GREEN, ICE, P, RED, SNOW, WHITE, every, paste, sky, steps  # noqa: E402
from chx_fx import SHAPE  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "bos_tree"


def spirals(s, look, a, b, way=1):
    """One of the layered spiral designs the user likes (spiral_looks.py), deep blue with icy lines, from a to b."""
    fx = dict(LOOK.designs(*LOOK.SCHEMES["ice"]))[look]
    d = b - a
    for i, (name, st, cols, sparkle) in enumerate(fx):
        st = {q: str(v) for q, v in st.items()}
        if name == "Spirals":                                         # the designs were tuned on 6 s
            st["E_TEXTCTRL_Spirals_Movement"] = f"{float(st['E_TEXTCTRL_Spirals_Movement']) * d / 6 * way:.2f}"
            st["E_SLIDER_Spirals_Rotation"] = str(int(st["E_SLIDER_Spirals_Rotation"]) * way)
        if name == "Color Wash":
            st["E_TEXTCTRL_ColorWash_Cycles"] = f"{max(1, d / 5):.1f}"
        R.add(s, name, a, b, ",".join(f"{q}={v}" for q, v in st.items()), tuple(tuple(bytes.fromhex(c[1:])) for c in cols), 20 - i, "", (.3, .3))
        if sparkle:
            s.fx[-1].palette += f",C_COLOURPICKERCTRL_SparklesColour=#FFFFFF,C_SLIDER_SparkleFrequency={sparkle}"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    wins = []
    pop = (RED, GOLD, GREEN) if not TWO else (ICE, WHITE, GOLD)

    def accents(a, b, every_n=2):
        for k, t in enumerate(c.bars_in(a, b - 1)[::every_n]):
            obj = ("Star", "Circle", "Hexagon", "Present")[k % 4]
            R.add(s, "Shape", t, t + .9, SHAPE.format(obj=obj, cy=50, g=50, life=40, size=2, th=3, n=1), (pop[k % 3], WHITE), 30, "")

    def circling(a, b, secs, **f):
        s.pic(sky(s, (4, 10, 60), (30, 70, 150), .9), a, b, X, H / 2, z=1, **f)
        s.twinkle(a, b, (WHITE, GOLD, ICE), count=5, z=2)
        h = 11 if H > 60 else 9
        lanes = 4 if H > 60 else 3
        for r in range(lanes):
            y = H - 3 - (r + 1) * H / (lanes + .4) + H * .1
            d = 1 if (r + TWO) % 2 else -1
            s.pic(s.drawn("track", W, 2, lambda dr, im: (dr.line([(0, 0), (W, 0)], fill=C.rgba(C.STEEL)), dr.line([(0, 1), (W, 1)], fill=C.rgba(SNOW)))), a, b, X, y + h, z=4, **f)
            im_w = C.train_im(h, 0, 0).width
            path = W + im_w
            for k, (p, q) in enumerate(steps(c, a, b, 1)):
                u0, u1 = ((p - a) / secs + r * .37) % 1, ((q - a) / secs + r * .37) % 1
                if u1 < u0:
                    continue
                im = C.train_im(h, 0, k % 8)
                xa, xb = (-im_w + path * u0, -im_w + path * u1)
                if d < 0:
                    im = im.transpose(0)
                    xa, xb = W - im_w - xa, W - im_w - xb
                paste(s, f"tt{h}{k % 8}{d}", im, p, q, at=(xa, y), to=(xb, y), z=8, fade_out=.8 if q >= C.END else 0)
        wins.append((a, b))

    circling(.3, P["intro"][1], 5.0, fade_in=1.0)

    a, b = P["v1"]                                                   # the town wakes up: a row more every 8 bars, window after window
    s.pic(sky(s, (4, 14, 70), (40, 90, 170), .9), a, b, X, H / 2, z=1, fade_in=.4, fade_out=.3)
    s.twinkle(a, b, (WHITE, ICE), count=4, z=2)
    st = every(c, a, b, 2)
    for k, (p, q) in enumerate(st):
        tiers = min(4, 1 + 4 * k // len(st))
        lit = 2 + round(k / len(st) * tiers * 16)
        paste(s, f"tn{W}_{k}", C.town_im(W, H, tiers, lit, TWO), p, q, at=(0, H - C.town_im(W, H, tiers, lit, TWO).height), z=6, fade_out=.3 if q >= b else 0)
    wins.append((a, b))

    for nm in ("ch1", "ch2"):
        a, b = P[nm]
        if H > 60:                                                   # user: no letters, present or candy stripes on the big cone; blue spirals instead
            m = min(c.beats, key=lambda v: abs(v - (a + b) / 2))
            look = "Soft 3D ribbon" if nm == "ch1" else "Glitter sash"
            spirals(s, look, a, m)
            spirals(s, look, m, b, -1)
            wins.append((a, b))
            continue
        flip = (nm == "ch2") ^ TWO
        s.pic(sky(s, (110, 8, 22) if not flip else (6, 80, 40), (50, 4, 40) if not flip else (4, 40, 70), .9), a, b, X, H / 2, z=1, fade_in=.3, fade_out=.3)
        s.twinkle(a, b, (GOLD, WHITE), count=5, z=2)
        cols = (WHITE, GOLD) if not flip else (GOLD, WHITE)
        for k, (p, q) in enumerate(every(c, a, b, 2)):
            lw, lh, gap = 8, 7, 1
            im = C.stack_im("BOSTON", lw, lh, gap, cols if k % 2 else cols[::-1])
            paste(s, f"bst{H}_{k % 2}{int(flip)}", im, p, q, at=((W - lw) // 2, (H - im.height) // 2), z=12, fade_out=.3 if q >= b else 0)
        accents(a, b)
        wins.append((a, b))

    for nm in ("post1", "post2"):
        a, b = P[nm]
        two = (nm == "post2") ^ TWO
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            paste(s, f"pb{W}_{k % 3}{int(two)}", C.bulbs_im(W, H, k % 3, two), p, q, z=4, fade_out=.3 if q >= b else 0)
        accents(a, b)
        wins.append((a, b))

    a, b = min(c.beats, key=lambda t: abs(t - 88)), P["v2"][1]
    s.pic(sky(s, (20, 50, 140), (110, 170, 230), .8), a, b, X, H / 2, z=1, fade_out=.3)
    s.twinkle(a, b, (WHITE,), count=4, z=2)
    w = W // 2 + 1
    for k, (p, q) in enumerate(every(c, a, b, 1)):
        beam = (0, 1, 0, -1)[(k + 2 * TWO) % 4]
        paste(s, f"tl{w}{beam}", C.lighthouse_im(w, H, beam), p, q, at=((W - w) // 2, 0), z=8, fade_out=.3 if q >= b else 0)
    wins.append((a, b))

    a, b = P["bridge"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"xt{W}_{k % 6}", C.cone_tree_im(W, H, k % 6, TWO), p, q, z=4, fade_out=.4 if q >= b else 0)
    accents(a, b, 1)
    wins.append((a, b))

    circling(P["final"][0], C.END, 7.0, fade_in=.4, fade_out=.8)
    _ = BLUE
    s.windows = sorted(wins)
