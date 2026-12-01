"""Triple arches (Group - Triple Arches: Triple Arches-1..4) - a variation on the regular arches (user 2026-11-30: "i
have triple arches .. we could use something like the arches on them as well. perhaps with a bit of a variation").

    python scripts/add_triple_arches.py SEQ.xsq --chorus "104.8-128.5;..." [--palette-row "Group - House Outline"]

The regular arches (enhance_layout) chase every other bar with a Ripple at section changes. The triple arches use the
user's own triple-arch moves instead (triple_arch_moves.json: most used settings on Group - Triple Arches in 332
E:/2023/ShowFolder3D sequences - SingleStrand 18342, On 1564, Color Wash 1520, Morph 1211, Shockwave 959, Bars 570,
Fill 518), on a different rhythm and in another role's colours:
  verses    a chase every half bar, each arch on its own (Per Model Default, fade from head), direction ping-pong
  choruses  Fill up on beats 1 and 3, a chase on 2 and 4, a Morph rising on every bar (second layer)
  chorus 1st bar  Bars up (3 bars) on the second layer; the bar after a chorus: a big Shockwave
Colours come per bar from the palette row (default: the house outline's, so they differ from the arches).
Re-running replaces the group's row. Run add_end_fade.py afterwards (this appends a row).
"""
import argparse
import json
from pathlib import Path

from add_spinners_flakes import Writer, timing

MOVES = json.loads((Path(__file__).parent / "triple_arch_moves.json").read_text())
GROUP = "Group - Triple Arches"


def pick(eff, want):
    """The user's most used setting of `eff` that contains every string in `want`."""
    return next(s for s in MOVES[eff] if all(w in s for w in want))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--palette-row", default="Group - House Outline")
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

    lr = pick("SingleStrand", ["Chase_Type1=Left-Right", "Fade_Type=From Head"])
    rl = pick("SingleStrand", ["Chase_Type1=Right-Left", "Fade_Type=From Head"])
    fill = pick("Fill", ["Fill_Direction=Up"])
    morph = pick("Morph", ["MorphDuration=40", "Morph_End_Y1=100"])
    bars_up = pick("Bars", ["Bars_Direction=up", "Bars_BarCount=3"])
    shock = pick("Shockwave", ["Shockwave_End_Radius=141"])
    el = w.reset(GROUP)
    for i in range(len(bars) - 1):
        q = [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(5)]
        beat = q[1] - q[0]
        p, ch = pal(q[0]), in_chorus(q[0] + 10)
        prev = in_chorus(bars[i - 1] + 10) if i else None
        if ch is None:
            w.add(el, "(whole)", "SingleStrand", q[0], q[2], lr if i % 2 == 0 else rl, p)
            w.add(el, "(whole)", "SingleStrand", q[2], q[4], rl if i % 2 == 0 else lr, p)
            if prev is not None:
                w.add(el, "(whole)", "Shockwave", q[0], q[0] + min(850, 2 * beat), shock, p, layer=1)
        else:
            for k in range(4):
                w.add(el, "(whole)", "Fill" if k % 2 == 0 else "SingleStrand", q[k], q[k + 1],
                      fill if k % 2 == 0 else (lr if k == 1 else rl), p)
            if prev != ch:
                w.add(el, "(whole)", "Bars", q[0], q[4], bars_up, p, layer=1)
            else:
                w.add(el, "(whole)", "Morph", q[0], q[0] + min(850, 2 * beat), morph, p, layer=1)
    w.save()
    print(f"{w.count} effects on {GROUP}")


if __name__ == "__main__":
    main()
