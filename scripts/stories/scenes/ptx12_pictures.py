"""Pentatonix 12 Days: drawn gift pictures on the mega trees, the mini matrices and Matrix - 2R.

    python scripts/stories/scenes/ptx12_pictures.py SEQ.xsq [--dry] [--sheet DIR]

  AA Mega Super Tree (32x75, 210 deg) / AA Mega Tree (28x50, 180 deg): each sung gift pops onto the tree over the
      shaders (nothing cut); the partridge lines show the pear tree with the partridge, bigger
  Matrix-mini-left / -right (25x24): the gifts take turns left / right, each one sliding off toward the other mini
      as the next arrives, over light snowfall in the day's colours
  Matrix - 2R (48x32): the day's NEW gift, big, held through the verse (user: the running-total counter was confusing)
Same drawings as the Garage Left gift video (ptx12_gifts.draw_gift). Run fit_story_pictures.py afterwards.
"""
from __future__ import annotations

import argparse
import math
import shutil
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Story, write_xsq  # noqa: E402
from ptx12_gifts import Pen, draw_gift  # noqa: E402
from ptx12_props import COL, TWINKLE, Song, add, dim, st  # noqa: E402

SS = 8
SNOWFLAKES = "E_CHOICE_Falling=Driving,E_SLIDER_Snowflakes_Count={n},E_SLIDER_Snowflakes_Speed={sp},E_SLIDER_Snowflakes_Type={ty}"
TREES = {"AA Mega Super Tree": (32, 75), "AA Mega Tree": (28, 50)}
MINIS = {"Matrix-mini-left": (25, 24), "Matrix-mini-right": (25, 24)}
TWO_R = ("Matrix - 2R", (48, 32))


def gift_rgba(n: int, w: int, t: float = 0.6) -> Image.Image:
    """Gift n drawn w pixels wide (design box 26 x 27 units) on a transparent canvas."""
    h = math.ceil(w * 27 / 26)
    big = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    draw_gift(n, Pen(big, w * SS / 26, 0, 0), t)
    return big.resize((w, h), Image.BOX)


def build(S: Song):
    over, plain = {}, {}
    marks = sorted((a, b, n) for n in range(1, 13) for a, b in S.marks[n])
    days = sorted((a, n) for n, (a, b) in S.days.items())

    def nxt_after(i):
        return marks[i + 1][0] if i + 1 < len(marks) else S.end

    # ---------------- mega trees: over the shaders, nothing cut
    for m, (W, H) in TREES.items():
        s = Story(W, H, S.cues, "ptx12_pics")
        s.windows = [(0, 0)]
        keys = {n: s.image(f"g{n}_{W}", gift_rgba(n, int(W * (0.9 if n == 1 else 0.72)))) for n in range(1, 13)}
        for i, (a, b, n) in enumerate(marks):
            end = min(nxt_after(i), max(b, a + 0.8) + 1.5)
            y = H * (0.52 if n == 1 else 0.6)
            s.show(keys[n], a, end, W / 2, y, enter="pop", exit=None, z=30)
        over[m] = s

    # ---------------- minis: gifts take turns, sliding toward the other mini
    for side, (m, (W, H)) in enumerate(MINIS.items()):
        s = Story(W, H, S.cues, "ptx12_pics")
        keys = {n: s.image(f"g{n}_{W}", gift_rgba(n, 22)) for n in range(1, 13)}
        for j, (a, n) in enumerate(days):
            nd = days[j + 1][0] if j + 1 < len(days) else S.end
            mcol, acc = COL[n]
            add(s, "Snowflakes", a, nd, st(SNOWFLAKES, n=6, sp=5, ty=n % 5 + 1, fade=(0.3, 0.3)),
                (dim(mcol, 0.6), dim(acc, 0.5), (120, 120, 140)), 0)
        k = 0
        for i, (a, b, n) in enumerate(marks):
            mine = (k % 2) == side
            k += 1
            if not mine:
                continue
            # held until the line after next starts (the other mini takes the next one)
            end = marks[i + 2][0] if i + 2 < len(marks) else S.end
            toward = "right" if side == 0 else "left"
            s.show(keys[n], a, min(end, a + 6.0), W / 2, H / 2, enter="pop", exit=toward, exit_s=0.4, z=20)
        plain[m] = s

    # ---------------- 2R: the day's new gift, big
    m, (W, H) = TWO_R
    s = Story(W, H, S.cues, "ptx12_pics")
    for j, (a, n) in enumerate(days):
        nd = days[j + 1][0] if j + 1 < len(days) else S.end
        mcol, acc = COL[n]
        key = s.image(f"g{n}_big", gift_rgba(n, 29))
        add(s, "Twinkle", a, nd, st(TWINKLE, n=20, st=30, fade=(0.3, 0.3)), (dim(mcol, 0.5), dim(acc, 0.5)), 0)
        beats = [t for t in S.cues.bars_in(a + 0.6, nd - 0.5)]
        s.show(key, a, nd - 0.05, W / 2, H / 2, enter="pop", exit="fade", exit_s=0.3, hits=beats, amp=1, z=20)
    plain[m] = s
    return over, plain


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--sheet", type=Path)
    a = ap.parse_args()
    S = Song(a.xsq)
    over, plain = build(S)
    for d in (over, plain):
        for m, s in d.items():
            print(f"{m}: {len(s.fx)} effects, {len(s.images)} pictures")
    if a.sheet:
        from matrix_scenes import sheet
        a.sheet.mkdir(parents=True, exist_ok=True)
        for m, s in {**over, **plain}.items():
            sheet(s, [10, 31, 41, 57, 63, 95, 150, 168], a.sheet / f"{m}.png")
    if a.dry:
        return
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prepics"))
    print(write_xsq(plain, a.xsq, a.xsq, overlay=False)["images"])
    print(write_xsq(over, a.xsq, a.xsq, overlay=True)["images"])


if __name__ == "__main__":
    main()
