"""U2 'New Year's Day' - the mega trees (--overlay; native layers show in the second half of verse 1).

intro + riff: northern lights round the whole cone over a snowy forest. verse 1: the year stacked up the tree. chorus 1: layered
spirals. verse 2: the red sky with a torchlight crowd round the foot. verse 3: gold cracks light the cone from the middle.
chorus 2: 2026 stacked, the glow climbs to the top. 2027: the year stacked, fireworks all round. tour: lanterns float up past the
northern lights. solo: rockets climb and burst. final: 2027 again and the party. dawn: the sun comes up the cone.
The second tree swaps colours and turns the other way.
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
import spiral_looks as LOOK  # noqa: E402
from nyd_common import CORAL, CRIM, END, FADE, GOLD, P, SNOW, TEAL, VIOLET, WHITE, every, paste, rgba, steps  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "nyd_tree"
# ground, its dark side, the bright line, the soft line, the sparks
SCHEMES = (("#3A0C9A", "#1C0660", "#FFB81E", "#C07A20", "#FFE6C0"), ("#006478", "#003450", "#B4FFEC", "#00C8AA", "#FFFFFF"),
           ("#8A0824", "#4A0418", "#FFD79A", "#FF683C", "#FFFFFF"))


@lru_cache(None)
def forest_im(w, h):
    """Snow and firs all the way round the foot of the cone."""
    im = C.hills_im(w, h, wrap=True).copy()
    out = Image.new("RGBA", (w, h + 12), (0, 0, 0, 0))
    n = 5
    for i in range(n):
        f = C.fir_im((15, 11, 17, 12, 14)[i])
        x = round(i * w / n)
        for dx in (0, -w):
            if 0 <= x + dx < w:
                out.alpha_composite(f, (max(0, min(w - f.width, x + dx)), h + 8 - f.height))
    out.alpha_composite(im, (0, 12))
    return out


@lru_cache(None)
def torches_im(w, h, k, two):
    """The crowd round the foot, torches up; the glow over them flickers."""
    im = Image.new("RGBA", (w, h), rgba((150, 6, 24) if not two else (110, 10, 60)))
    d = ImageDraw.Draw(im)
    for y in range(h):
        u = y / h
        a, b = ((120, 4, 24), (250, 90, 30)) if not two else ((90, 6, 60), (240, 50, 60))
        d.line([(0, y), (w, y)], fill=rgba(tuple(int(p + (q - p) * u) for p, q in zip(a, b))))
    r = w * .22                                                                # the sun, low in the red sky
    d.ellipse([w / 2 - r, h * .34 - r, w / 2 + r, h * .34 + r], fill=rgba(GOLD))
    cr = C.crowd_im(w, round(h * .34), k % 2, (VIOLET, CRIM, TEAL, C.SLATE), True)
    im.alpha_composite(cr, (0, h - cr.height))
    return im


@lru_cache(None)
def crack_im(w, h, grow, k, two):
    """Zigzags of light spread up and down from the middle; grow 0..1."""
    im = Image.new("RGBA", (w, h), rgba((60, 6, 50) if not two else (10, 40, 90)))
    d = ImageDraw.Draw(im)
    for i in range(6):
        x0 = (i + .5) * w / 6
        for sg in (-1, 1):
            pts = [(x0, h / 2)]
            n = 9
            for j in range(1, n + 1):
                if j / n > grow:
                    break
                pts.append((x0 + ((j * 5 + i * 3) % 7 - 3), h / 2 + sg * j * h / 2 / n))
            if len(pts) > 1:
                d.line(pts, fill=rgba((GOLD, CRIM, CORAL)[(i + k) % 3]), width=3)
                d.line(pts, fill=rgba(WHITE))
    return im


@lru_cache(None)
def climb_im(w, h, u, k, two):
    """Light fills the cone from the foot up to u (0..1), its edge a running wave."""
    im = Image.new("RGBA", (w, h), rgba((8, 20, 80) if not two else (40, 10, 90)))
    d = ImageDraw.Draw(im)
    c1, c2 = (TEAL, C.FROST) if not two else (VIOLET, CORAL)
    for x in range(w):
        y0 = h * (1 - u) + 2.4 * math.sin(2 * math.pi * (x / w * 3 + k / 4))
        for y in range(max(0, int(y0)), h):
            v = (y - y0) / max(1, h - y0)
            d.point((x, y), fill=rgba(tuple(int(q + (p - q) * v) * 7 // 10 for p, q in zip(c1, c2))))
        d.rectangle([x, y0 - 1, x, y0], fill=rgba(WHITE))
    return im


def spirals(s, look, scheme, a, b, way=1):
    fx = dict(LOOK.designs(*scheme))[look]
    d = b - a
    for i, (name, st, cols, sparkle) in enumerate(fx):
        st = {q: str(v) for q, v in st.items()}
        if name == "Spirals":
            st["E_TEXTCTRL_Spirals_Movement"] = f"{float(st['E_TEXTCTRL_Spirals_Movement']) * d / 6 * way:.2f}"
            st["E_SLIDER_Spirals_Rotation"] = str(int(st["E_SLIDER_Spirals_Rotation"]) * way)
        if name == "Color Wash":
            st["E_TEXTCTRL_ColorWash_Cycles"] = f"{max(1, d / 5):.1f}"
        R.add(s, name, a, b, ",".join(f"{q}={v}" for q, v in st.items()), tuple(tuple(bytes.fromhex(c[1:])) for c in cols), 20 - i, "", (.3, .3))
        s.fx[-1].look = dict(c=tuple(bytes.fromhex(cols[0][1:])), count=2, colors=[tuple(bytes.fromhex(q[1:])) for q in cols], steps=40, seed=1)
        if sparkle:
            s.fx[-1].palette += f",C_COLOURPICKERCTRL_SparklesColour=#FFFFFF,C_SLIDER_SparkleFrequency={sparkle}"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    wins = []
    lw = W // 2 - 4
    lh = (H - 12) // 4

    def aurora(a, b, slow, **f):
        cols = (TEAL, VIOLET) if not TWO else (VIOLET, TEAL)
        st = every(c, a, b, slow)
        for k, (p, q) in enumerate(st):
            paste(s, f"ta{W}_{k % 12}", C.aurora_im(W, H, k % 12, True, cols), p, q, z=1, fade_in=f.get("fade_in", 0) if k == 0 else 0, fade_out=.3 if q >= b else 0)

    def forest(a, b, **f):
        im = forest_im(W, round(H * .14))
        paste(s, f"tf{W}", im, a, b, at=(0, H - im.height), z=6, **f)

    def stack(text, p, q, cols, z=30, **f):
        im = C.stack_im(text, lw, lh, 1, cols)
        paste(s, f"st{H}{text}{cols[0][0][0]}{cols[0][1][2]}{len(cols)}", im, p, q, at=((W - im.width) // 2, (H - im.height) // 2), z=z, **f)

    # ---------------------------------------------------- 1983
    a, b = .3, P["riff"][1]
    lights = C.beat(c, 8.64 if TWO else 5.03)                                    # the cones build: snow, forest, then the northern lights
    aurora(lights, b, 2, fade_in=1.2)
    forest(C.beat(c, 5.03 if TWO else 1.42), b, fade_in=1.2, fade_out=.3)
    C.snowfall(s, C.beat(c, 5.03) if TWO else 1, b, 18, z=20, fall=5)
    for k, t in enumerate(c.bars_in(lights - .1, P["riff"][0] - .1)):                    # each bar a light climbs the cone ...
        s.sweep(t, t + 1.7, (WHITE, TEAL)[(k + TWO) % 2], "bottom", tail=VIOLET, z=9)
    for k, t in enumerate(C.drums("cym", C.beat(c, 19.45 if TWO else 12.25), C.beat(c, 51.87))):     # ... then one shoots up on every snare
        cols = (WHITE, GOLD, TEAL, CORAL) if not TWO else (GOLD, WHITE, VIOLET, WHITE)
        s.sweep(t, t + .8, cols[k % 4], "bottom", tail=cols[(k + 1) % 4], z=9)
    wins.append((a, b))

    # ---------------------------------------------------- verse 1: the year up the tree, then the native layers alone
    a, b = P["v1"][0], C.beat(c, 51.87)
    aurora(a, b, 2)
    for t0, t1, yr in C.year_spans(c, a, b):
        stack(str(yr), t0, t1, ((WHITE, TEAL),) if not TWO else ((WHITE, VIOLET),))
    wins.append((a, b))

    # ---------------------------------------------------- chorus 1
    a, b = P["ch1"]
    m = C.beat(c, 80.65), C.beat(c, 87.93)
    for i, (p, q) in enumerate(((a, m[0]), (m[0], m[1]), (m[1], b))):
        spirals(s, ("Glitter sash", "Soft 3D ribbon", "Glitter sash")[i], SCHEMES[(i + TWO) % len(SCHEMES)], p, q, 1 if (i + TWO) % 2 else -1)
    wins.append((a, b))

    # ---------------------------------------------------- verse 2 / 3
    a, b = P["v2"]
    for k, (p, q) in enumerate(steps(c, a, b, 1)):
        paste(s, f"tt{W}_{k % 2}", torches_im(W, H, k % 2, TWO), p, q, z=4, fade_out=.3 if q >= b else 0)
    wins.append((a, b))
    a, b = P["v3"]
    st = steps(c, a, b, 1)
    br = C.beat(c, 128.14)
    for k, (p, q) in enumerate(st):
        g = round(min(1, .25 + .5 * (p - a) / (br - a)) if p < br - .05 else 1, 1)
        paste(s, f"tc{W}_{g}_{k % 3}", crack_im(W, H, g, k % 3, TWO), p, q, z=4, fade_out=.3 if q >= b else 0)
    s.ring(br, X, H / 2, WHITE, r=H * .7, width=5, dur=1.0, z=12)
    wins.append((a, b))

    # ---------------------------------------------------- chorus 2: 2026, the light climbs
    a, b = P["ch2"]
    st = steps(c, a, b, 1)
    for k, (p, q) in enumerate(st):
        u = round(.12 + .88 * k / len(st), 2)
        paste(s, f"tk{W}_{k}", climb_im(W, H, u, k % 4, TWO), p, q, z=4)
        stack("2026", p, q, ((WHITE, C.FROST),) if k % 2 else ((WHITE, WHITE),))
    wins.append((a, b))

    # ---------------------------------------------------- 2027, and the party
    pairs = ((GOLD, WHITE), (WHITE, GOLD), (GOLD, CORAL), (WHITE, TEAL)) if not TWO else ((WHITE, GOLD), (TEAL, WHITE), (WHITE, CORAL), (GOLD, WHITE))

    def party(a, b, every_n, digits=True, seed=0):
        s.pic(C.sky(s, *(((60, 10, 100), (20, 10, 70)) if not TWO else ((8, 30, 100), (60, 10, 90))), 1), a, b, X, H / 2, z=1, fade_out=.3)
        s.twinkle(a, b, (GOLD, WHITE), count=8, z=2)
        C.show_fireworks(s, a, b, every_n=every_n, sizes=(15, 17, 13) if H > 60 else (13, 14, 11), top=.08, low=.92, z=8, launch=False, seed=seed + 3 * TWO, xs=(4, W - 5, X, 8, W - 9))
        if digits:
            for k, (p, q) in enumerate(every(c, a, b, 2)):
                stack("2027", p, q, (pairs[k % 4],))
        wins.append((a, b))

    party(*P["midnight"], 1)

    # ---------------------------------------------------- lanterns rise past the northern lights
    a, b = P["tour"]
    aurora(a, b, 2)
    forest(a, b)
    life, gap = 6.5, 1.1
    n = int((b - a - life) / gap) + 1
    for j in range(n):
        t = a + j * gap
        im = C.lantern_im(12 if H > 60 else 10, (CORAL, GOLD, CRIM, VIOLET)[(j + TWO) % 4])
        x = (.08, .55, .3, .78, .18, .66, .42)[j % 7] * W
        paste(s, f"tl{W}_{(j + TWO) % 4}", im, t, t + life, at=(x, H - 14), to=(x + (4 if j % 2 else -4), -14), z=12, fade_in=.4)
    wins.append((a, b))

    # ---------------------------------------------------- the guitar: rockets climb and burst
    a, b = P["solo"]
    s.pic(C.sky(s, *(((10, 12, 80), (90, 20, 100)) if not TWO else ((50, 8, 80), (10, 50, 110))), 1), a, b, X, H / 2, z=1, fade_out=.3)
    s.twinkle(a, b, (WHITE, GOLD, TEAL), count=8, z=2)
    forest(a, b)
    C.show_fireworks(s, a, b, every_n=2, sizes=(15, 17, 13) if H > 60 else (13, 14, 11), top=.05, low=.45, z=10, seed=2 * TWO, xs=(X, 5, W - 6, 9, W - 10, X))
    gh = round(H * .34)                                                          # a small guitar over the forest rocks with the playing
    pk = [t for t, _, _ in C.picks(a, b - .2, .2)]
    gcol = (232, 18, 44) if not TWO else (0, 200, 170)
    for i, t in enumerate([a] + pk):
        e = pk[i] if i < len(pk) else b
        im = C.small_guitar_im(gh, (14, 4, -8, 4)[i % 4] * (-1 if TWO else 1), gcol, i % 2)
        paste(s, f"sg{H}{i % 4}", im, t, e, at=((W - im.width) // 2, H - im.height - 3), z=24)
    for i, (t, u, v) in enumerate(C.picks(a, b - 1, .3)):                          # the notes rise off it, high ones to the right
        pt = s.drawn(f"gn{i % 4}", 2, 2, lambda d, im, q=i % 4: d.rectangle([0, 0, 1, 1], fill=rgba((GOLD, WHITE, CORAL, TEAL)[q])))
        s.pic(pt, t, t + .9, X, H - gh, to=(3 + u * (W - 6), H * .3), z=22, fade_out=.3)
    wins.append((a, b))

    a, b = P["final"]
    m = C.beat(c, 230.34)
    party(a, m, 1, seed=1)
    q0 = C.beat(c, 237.5)
    spirals(s, "Glitter sash", SCHEMES[TWO], m, q0, -1 if TWO else 1)
    wins.append((m, q0))
    party(q0, b, 1, seed=4)

    # ---------------------------------------------------- the first sunrise of 2027
    a, b = P["dawn"]
    s.pic(C.sky(s, (90, 50, 150), (255, 120, 60), 1), a, b, X, H / 2, z=1, fade_in=.4, fade_out=FADE)
    for k, (p, q) in enumerate(every(c, a, b, 1)):
        r = min(round(W * .3), 4 + k)
        h = min(H - 4, 24 + k * 5)
        im = C.sun_im(W, h, r, k % 4)
        paste(s, f"tsun{W}_{k}", im, p, q, at=(0, H - 4 - h), z=4, fade_out=FADE if q >= END else 0)
    paste(s, f"thill{W}", C.hills_im(W, 8, (255, 206, 200), wrap=True), a, b, at=(0, H - 8), z=8, fade_out=FADE)
    wins.append((a, b))
    _ = SNOW
    s.windows = sorted(wins)


