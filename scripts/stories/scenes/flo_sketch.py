"""Flo Rida 'My House' - our neon MY HOUSE sign drawn with xLights' Sketch effect (user 2026-12-15: "incorporate the
logo" -> "can we do that with a sketch effect?"). Our own drawing in the spirit of the EP's neon sign (no cover art,
no artist wordmark - the sequence is shared): a house outline with a chimney, MY inside, HOUSE below in square block
letters. Each tube is drawn twice: a thick dim-teal glow under a thin bright cyan line, traced stroke by stroke.

Sketch definition (see kiss_tree_sketch.py): paths split by '|', points ';', 'x,y' 0..1 of the buffer, y UP,
'L' line, 'c' closes, commas written '&comma;'; the paths draw one after the other in proportion to their length
over the first DrawPercentage % of the effect, then hold.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from matrix_scenes import Fx, palette, snap  # noqa: E402

NEON, GLOW = (40, 255, 230), (0, 70, 80)

LETTER = {   # square block letters in a unit box, y up
    "M": [[(0, 0), (0, 1), (0.5, 0.5), (1, 1), (1, 0)]],
    "Y": [[(0, 1), (0.5, 0.5), (1, 1)], [(0.5, 0.5), (0.5, 0)]],
    "H": [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.5)]],
    "O": [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]],
    "U": [[(0, 1), (0, 0), (1, 0), (1, 1)]],
    "S": [[(1, 1), (0, 1), (0, 0.5), (1, 0.5), (1, 0), (0, 0)]],
    "E": [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, 0.5), (0.75, 0.5)]],
}


def path(pts, closed=False):
    first, *rest = pts
    out = [f"{first[0]:.4f},{first[1]:.4f}"] + [f"L{p[0]:.4f},{p[1]:.4f}" for p in rest]
    return ";".join(out) + (";c" if closed else ";")


def word(text, x0, y0, w, h, gap):
    """Block letters left to right from (x0, y0) (bottom-left), each w x h, gap apart."""
    out = []
    for i, ch in enumerate(text):
        lx = x0 + i * (w + gap)
        for pts in LETTER[ch]:
            out.append(path([(lx + u * w, y0 + v * h) for u, v in pts]))
    return out


def house_paths(x0, x1, eave, peak, floor, chimney=True, door=False):
    cx = (x0 + x1) / 2
    inset = (x1 - x0) * 0.08
    out = [path([(x0, eave), (cx, peak), (x1, eave)]),
           path([(x0 + inset, eave), (x0 + inset, floor), (x1 - inset, floor), (x1 - inset, eave)])]
    if chimney:
        chx = x1 - (x1 - x0) * 0.24
        k0 = eave + (peak - eave) * 0.48             # where the roof line passes the chimney
        out.append(path([(chx, k0), (chx, peak), (chx + (x1 - x0) * 0.08, peak),
                         (chx + (x1 - x0) * 0.08, k0 - (peak - eave) * 0.16)]))
    if door:
        dw = (x1 - x0) * 0.12
        out.append(path([(cx - dw / 2, floor), (cx - dw / 2, floor + (eave - floor) * 0.6),
                         (cx + dw / 2, floor + (eave - floor) * 0.6), (cx + dw / 2, floor)]))
    return out


def logo_paths(aspect):
    """The whole sign in a buffer of width/height `aspect` (66x44 -> 1.5): house top, MY inside, HOUSE below."""
    out = house_paths(0.06, 0.94, 0.62, 0.98, 0.40)
    lh = 0.17
    lw = lh / aspect * 0.85                         # square-ish letters
    out += word("MY", 0.5 - (2 * lw + 0.03) / 2, 0.43, lw, lh, 0.03)
    hh = 0.30
    gap = 0.07
    hw = min((0.92 - 4 * gap) / 5, hh / aspect * 0.85)
    total = 5 * hw + 4 * gap
    out += word("HOUSE", 0.5 - total / 2, 0.04, hw, hh, gap)
    return out


def _sk(paths):
    return "|".join(paths).replace(",", "&comma;")


def put(s, t0, t1, paths, col, draw, thick, z, fade_in=0.0, fade_out=0.3):
    st = {"E_TEXTCTRL_SketchDef": _sk(paths), "E_SLIDER_DrawPercentage": str(round(draw)),
          "E_SLIDER_Thickness": str(thick), "E_CHECKBOX_MotionEnabled": "0",
          "T_TEXTCTRL_Fadeout": f"{fade_out:.2f}"}
    if fade_in:
        st["T_TEXTCTRL_Fadein"] = f"{fade_in:.2f}"
    s.fx.append(Fx("Sketch", snap(t0), snap(t1), st, palette(*([col] * min(8, len(paths)))), z, {}))


def neon_logo(s, t0, t1, draw_s=2.5, z=34, paths=None, fade_out=0.3):
    """Draw the sign over draw_s seconds from t0 and hold it to t1 (glow under the bright tube)."""
    paths = paths or logo_paths(s.W / s.H)
    draw = min(95, 100 * draw_s / max(0.1, t1 - t0))
    thick = 1
    put(s, t0, t1, paths, GLOW, draw, thick + 2, z - 1, fade_out=fade_out)
    put(s, t0, t1, paths, NEON, draw, thick, z, fade_out=fade_out)


def tree_house(s, t0, t1, draw_s=2.0, z=34):
    """The neon house alone, up the middle half of a mega tree (a 360 tree shows ~half its strings)."""
    paths = house_paths(0.25, 0.75, 0.58, 0.78, 0.30, door=True)
    neon_logo(s, t0, t1, draw_s, z, paths)
