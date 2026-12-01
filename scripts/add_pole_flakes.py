"""Snowflakes and stars on the pixel poles (Pole 1..5 = Pole N Sflake 1-3 + Pole N Star) - user 2026-11-30: "need to
map our snowflake effects to our Pixel Pole 1 thru 5 as they are groups of snowflakes ... could use shockwaves".

    python scripts/add_pole_flakes.py SEQ.xsq --chorus "104.8-128.5;..." [--palette-row "Eaves - Icicles"]

The user's own pole moves (pole_flake_moves.json, 137 E:/2023/ShowFolder3D sequences): Shockwaves on the single
snowflakes 7798 (about 0.3 s), on the stars 3286, On flashes on flakes 3171 / stars 2607. Written on the single models,
like his:
  verses    a shockwave climbs each pole one beat at a time (Sflake 1 -> 2 -> 3 -> Star), each pole a beat behind the
            one before, so a wave rolls along the row of poles
  choruses  all five poles fire together on every beat, climbing (beat 1 flake 1 ... beat 4 the star); the stars
            flash (On) on each downbeat
  after each chorus the bar ends with every flake flashing once
Colours come per bar from the palette row (the icicles' colour story suits snowflakes). Re-running replaces these
rows; run add_end_fade.py afterwards (rows are appended).
"""
import argparse
import json
from pathlib import Path

from add_spinners_flakes import Writer, timing

MOVES = json.loads((Path(__file__).parent / "pole_flake_moves.json").read_text())
FLAKE_SHOCK = MOVES["Sflake|Shockwave"][0]
STAR_SHOCK = MOVES["Star|Shockwave"][0]
FLAKE_ON = "E_TEXTCTRL_Eff_On_End=0"
STAR_ON = MOVES["Star|On"][0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--palette-row", default="Eaves - Icicles")
    ap.add_argument("--poles", type=int, default=5)
    a = ap.parse_args()
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next((e for e in w.eff if e.get("name") == a.palette_row), None)
    if ref_row is None:
        ref_row = next(e for e in w.eff if e.get("name") == "Group - Arches")
    pal_marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(pal_marks) if s <= t + 30), pal_marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    poles = [[f"Pole {n} Sflake 1", f"Pole {n} Sflake 2", f"Pole {n} Sflake 3", f"Pole {n} Star"]
             for n in range(1, a.poles + 1)]
    els = {m: w.reset(m) for pole in poles for m in pole}
    beats = []
    for i in range(len(bars) - 1):
        beats += [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(4)]
    beats.append(bars[-1])
    for j in range(len(beats) - 1):
        t0, t1 = beats[j], beats[j + 1]
        beat = t1 - t0
        p, ch = pal(t0), in_chorus(t0 + 10)
        if ch is None:
            for n, pole in enumerate(poles):
                level = (j - n) % 4                    # each pole a beat behind the one before
                m = pole[level]
                w.add(els[m], "(whole)", "Shockwave", t0, t0 + min(325 if level < 3 else 500, beat),
                      STAR_SHOCK if level == 3 else FLAKE_SHOCK, p)
        else:
            level = j % 4
            for pole in poles:
                m = pole[level]
                w.add(els[m], "(whole)", "Shockwave", t0, t0 + min(325 if level < 3 else 500, beat),
                      STAR_SHOCK if level == 3 else FLAKE_SHOCK, p)
                if level == 0:
                    w.add(els[pole[3]], "(whole)", "On", t0, t0 + min(200, beat), STAR_ON, p, layer=1)
            if in_chorus(t1 + 10) is None:             # the chorus ends: every flake flashes once
                for pole in poles:
                    for m in pole[:3]:
                        w.add(els[m], "(whole)", "On", t0, t0 + min(500, beat), FLAKE_ON, p, layer=1)
    w.save()
    print(f"{w.count} effects on {len(els)} pole flake/star rows")


if __name__ == "__main__":
    main()
