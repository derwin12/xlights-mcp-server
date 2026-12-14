"""KISS 'Rock And Roll All Nite' - line drawings sketched onto the mega trees over the riff, one per bar, with
xLights' Sketch effect (user 2026-12-14: "are you able to do a sketch effect?" ... "lets do a mix").
--overlay, cuts nothing (the red base Shockwaves / white rings of kiss_tree_intro stay underneath):

    python matrix_scenes.py stories/scenes/kiss_tree_sketch.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_sketch.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  bar 1 (0.175)  two lightning bolts strike down the tree, then a star on the top
  bar 2 (1.8)    an electric guitar drawn from the body up the neck
  bar 3 (3.45)   R / O / C / K stacked down the tree, one letter per beat
  bar 4 (5.1)    our hot rod (tree on the roof) in outline - kiss_tree_car drives the coloured one later
It replaces kiss_tree's sprite bolts on bars 2-4 (taken off the rows; kiss_tree no longer draws them).

Sketch definition: paths split by '|', points ';'-separated, 'x,y' in 0..1 of the buffer with y UP (0 = base),
'L' line, 'Q' ctrl,end quadratic, 'c' closes; commas inside the setting are written '&comma;'. Each path takes the
next palette colour and the paths draw one after the other in proportion to their length. Pictures stay within
the middle half of the buffer: a 360 tree shows only about half its strings from the street.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from kiss_common import GOLD, GREEN, RED, SILVER, WHITE  # noqa: E402
from matrix_scenes import Fx, palette, snap  # noqa: E402

PREFIX = "kiss_tree_sketch"


def path(pts, closed=False):
    """[(x, y), ...] or ('Q', cx, cy, x, y) items -> one sketch path."""
    first, *rest = pts
    out = [f"{first[0]:.4f},{first[1]:.4f}"]
    for p in rest:
        if p[0] == "Q":
            out.append(f"Q{p[1]:.4f},{p[2]:.4f},{p[3]:.4f},{p[4]:.4f}")
        else:
            out.append(f"L{p[0]:.4f},{p[1]:.4f}")
    return ";".join(out) + (";c" if closed else ";")


def ring(cx, cy, rx, ry, n=8):
    """A closed oval of quadratic segments."""
    pts = [(cx + rx, cy)]
    for i in range(1, n + 1):
        a0, a1 = 2 * math.pi * (i - 0.5) / n, 2 * math.pi * i / n
        k = 1 / math.cos(math.pi / n)
        pts.append(("Q", cx + rx * k * math.cos(a0), cy + ry * k * math.sin(a0),
                    cx + rx * math.cos(a1), cy + ry * math.sin(a1)))
    return path(pts)


def star(cx, cy, r, ry):
    pts = []
    for i in range(11):
        a = math.pi / 2 + i * math.pi / 5
        k = 1 if i % 2 == 0 else 0.42
        pts.append((cx + r * k * math.cos(a), cy + ry * k * math.sin(a)))
    return path(pts)


# ----------------------------------------------------------------- the drawings (x across 0.25..0.75, y up)

def bolts(fy):
    b1 = path([(0.40, 0.80), (0.58, 0.64), (0.44, 0.62), (0.64, 0.42), (0.48, 0.40), (0.70, 0.12)])
    b2 = path([(0.62, 0.76), (0.40, 0.56), (0.55, 0.53), (0.34, 0.30), (0.48, 0.28), (0.30, 0.04)])
    return [b1, b2, star(0.5, 0.89, 0.13, 0.13 * fy)]


def guitar(fy):
    # body: a double-cut shape round (0.5, 0.25); neck up to 0.78; headstock to 0.92; bridge + pickups
    body = path([(0.50, 0.10), ("Q", 0.30, 0.10, 0.32, 0.22), ("Q", 0.33, 0.30, 0.38, 0.32),
                 ("Q", 0.32, 0.40, 0.40, 0.44), ("Q", 0.46, 0.40, 0.47, 0.36),
                 (0.53, 0.36), ("Q", 0.55, 0.46, 0.63, 0.42), ("Q", 0.66, 0.36, 0.62, 0.30),
                 ("Q", 0.70, 0.22, 0.66, 0.14), ("Q", 0.60, 0.09, 0.50, 0.10)], closed=True)
    neck = path([(0.47, 0.36), (0.47, 0.80), (0.53, 0.80), (0.53, 0.36)])
    head = path([(0.47, 0.80), (0.44, 0.93), (0.56, 0.95), (0.53, 0.80)])
    pick = path([(0.43, 0.18), (0.57, 0.18)]) + "|" + path([(0.43, 0.26), (0.57, 0.26)])
    strings = path([(0.50, 0.15), (0.50, 0.92)])
    return [body, neck, head, pick, strings]


LETTER = {   # in a unit box, y up
    "R": [[(0, 0), (0, 1), (0.75, 1), ("Q", 1, 1, 1, 0.75), ("Q", 1, 0.5, 0.75, 0.5), (0, 0.5)],
          [(0.4, 0.5), (1, 0)]],
    "O": "ring",
    "C": [[(1, 0.85), ("Q", 0.85, 1, 0.5, 1), ("Q", 0, 1, 0, 0.5), ("Q", 0, 0, 0.5, 0),
           ("Q", 0.85, 0, 1, 0.15)]],
    "K": [[(0, 1), (0, 0)], [(1, 1), (0, 0.45)], [(0.3, 0.6), (1, 0)]],
}


def letter(ch, cx, cy, w, h):
    if LETTER[ch] == "ring":
        return [ring(cx, cy, w / 2, h / 2)]
    X = lambda u: cx - w / 2 + u * w    # noqa: E731
    Y = lambda v: cy - h / 2 + v * h    # noqa: E731
    return [path([("Q", X(p[1]), Y(p[2]), X(p[3]), Y(p[4])) if p[0] == "Q" else (X(p[0]), Y(p[1])) for p in pts])
            for pts in LETTER[ch]]


def hotrod(fy):
    # side view facing right, half the tree wide: a long low body, a chopped cab, two wheels under it, a little
    # Christmas tree on the roof
    yb, r, f = 0.44, 0.07, fy
    lo, belt, roof = yb + 0.05 * f, yb + 0.19 * f, yb + 0.34 * f
    body = path([(0.25, lo), (0.25, belt), (0.40, belt), (0.44, roof), (0.58, roof), (0.62, belt),
                 (0.75, belt - 0.03 * f), (0.75, lo)], closed=True)
    w1 = ring(0.34, yb, r, r * f, 6)
    w2 = ring(0.65, yb, r, r * f, 6)
    tree = path([(0.46, roof), (0.51, roof + 0.22 * f), (0.56, roof)], closed=True)
    return [body, w1, w2, tree]


def sketch(paths):
    return "|".join(paths).replace(",", "&comma;")


def build(s):
    s.windows = [(0.0, 0.0)]
    W, H = s.W, s.H
    _ = (W,)
    fy = 0.7          # y fraction per x fraction for a round look (sprites are drawn FY = 0.7 H/W rows per column)
    thick = 2 if H >= 60 else 1
    bars = [0.175, 1.8, 3.45, 5.1, 6.725]
    beats3 = [3.45, 3.875, 4.275, 4.7]

    def put(t0, t1, paths, cols, draw, z=36, fade=0.2, th=thick):
        st = {"E_TEXTCTRL_SketchDef": sketch(paths), "E_SLIDER_DrawPercentage": str(draw),
              "E_SLIDER_Thickness": str(th), "E_CHECKBOX_MotionEnabled": "0", "T_TEXTCTRL_Fadeout": str(fade)}
        s.fx.append(Fx("Sketch", snap(t0), snap(t1), st, palette(*cols), z, {}))

    put(bars[0], bars[1] - 0.05, bolts(fy), (WHITE, GOLD, GOLD), 45)
    put(bars[1], bars[2] - 0.05, guitar(fy), (RED, SILVER, SILVER, GOLD, WHITE), 65)
    lw, lh = 0.26, 0.15 if H >= 60 else 0.16
    for i, (ch, t) in enumerate(zip("ROCK", beats3)):
        cy = 0.80 - i * (lh + 0.05)
        put(t, bars[3] - 0.05, letter(ch, 0.5, cy, lw, lh), ((RED, GOLD, WHITE, GREEN)[i],) * 3,
            round(100 * 0.33 / (bars[3] - 0.05 - t)), fade=0.15)
    put(bars[3], bars[4] - 0.05, hotrod(fy), (RED, SILVER, SILVER, GREEN), 60, th=1)
    print(f"sketch: {len(s.fx)} Sketch effects, thickness {thick}")
