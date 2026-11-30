"""Spinner-style effects for the two Ornament props (Ornament Left / Ornament Right, 18 submodels each) - user
2026-11-30: "I have two props that are similar to the SS Spinner - the ornament props".

    python scripts/add_ornaments.py SEQ.xsq --chorus "52.2-87.2;133.0-165.2;..." [--palette-row "Group - Arches"]

Moves and settings are the user's own (ornament_moves.json: the most used full settings per row/effect on the
ornaments in 156 E:/2023/ShowFolder3D sequences - whole-prop Shockwave 1953, SingleStrand chases on SpiralsCCW 1296 /
Arms 1253 / SpiralsCW 811 / Spinner 794 / Petals 724, Pinwheel 891, Large Fireworks Shockwave 648, OuterDiamonds On 484),
timed like the SS Spinners in add_spinners_flakes.py:
  every bar   two chase submodels per section (beats 1-2 / 3-4), mirrored L/R (SpiralsCCW on one = SpiralsCW on the other)
  choruses    whole-prop Shockwaves (L on 2/4, R on 1/3), Large Fireworks burst on the downbeat, OuterDiamonds flash on 3
  verses      an Arms flash on beat 3 of every other bar
  chorus open a whole-prop Pinwheel on the first chorus bar (second layer)
Colours come per bar from the palette row (the colour story). Re-running replaces both ornaments' rows.
"""
import argparse
import json
import random
from pathlib import Path

from add_spinners_flakes import Writer, timing

MOVES = json.loads((Path(__file__).parent / "ornament_moves.json").read_text())
ORN = ["Ornament Left", "Ornament Right"]
MIRROR = {"SpiralsCCW": "SpiralsCW", "SpiralsCW": "SpiralsCCW"}
CHASES = ["SpiralsCCW", "Arms", "Spinner", "Petals", "SpiralsCW"]


def mv(row, eff):
    return MOVES[f"{row}|{eff}"]["settings"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True, help="chorus spans in seconds: 'a-b;c-d;...'")
    ap.add_argument("--palette-row", default="Group - Arches")
    a = ap.parse_args()
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    pal_marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(pal_marks) if s <= t + 30), pal_marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    rng = random.Random(Path(a.xsq).stem + "/ornaments")
    els = {m: w.reset(m) for m in ORN}
    picks, prev = {}, None
    for i in range(len(bars) - 1):
        q = [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(5)]
        beat = q[1] - q[0]
        p, ch = pal(q[0]), in_chorus(q[0] + 10)
        first = ch is not None and (not i or in_chorus(bars[i - 1] + 10) != ch)
        sec = ("c", ch) if ch is not None else ("v", sum(1 for c0, _ in choruses if c0 <= q[0]))
        if sec not in picks:
            options = [s for s in CHASES if not prev or s not in prev]
            picks[sec] = rng.sample(options, 2)
            prev = picks[sec]
        sa, sb = picks[sec]
        for side, orn in enumerate(ORN):
            el = els[orn]
            x, y = (sa, sb) if side == 0 else (MIRROR.get(sa, sa), MIRROR.get(sb, sb))
            w.add(el, x, "SingleStrand", q[0], q[2], mv(x, "SingleStrand"), p)
            w.add(el, y, "SingleStrand", q[2], q[4], mv(y, "SingleStrand"), p)
            if ch is not None:
                for b in ((1, 3) if side == 0 else (0, 2)):
                    w.add(el, "(whole)", "Shockwave", q[b], q[b] + min(475, beat), mv("(whole)", "Shockwave"), p)
                w.add(el, "Large Fireworks", "Shockwave", q[0], q[0] + min(350, beat), mv("Large Fireworks", "Shockwave"), p)
                w.add(el, "OuterDiamonds", "On", q[2], q[2] + min(450, beat), mv("OuterDiamonds", "On"), p)
            elif i % 2 == side:
                w.add(el, "Arms", "On", q[2], q[2] + min(300, beat), mv("Arms", "On"), p)
            if first:
                w.add(el, "(whole)", "Pinwheel", q[0], bars[i + 1], mv("(whole)", "Pinwheel"), p, layer=1)
    w.save()
    print(f"{w.count} effects on {', '.join(els)}; chase pairs per section: {list(picks.values())[:6]} ...")


if __name__ == "__main__":
    main()
