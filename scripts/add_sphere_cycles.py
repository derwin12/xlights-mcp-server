"""Beat cycles across the six Pixie Spheres in chosen sections (user 2026-12-11, Boney M 'Rivers of Babylon': "make
the spheres cycle to the various beats for some sections").

    python scripts/add_sphere_cycles.py SEQ.xsq --spans "20.4-53.4;89.4-105;141.5-158.5;158.5-175;175-214" \
        --colors "#10E8A0,#F85068,#D8E818,#0050A0" [--flash river] [--seed babylon]

Each span gets a new cycle pattern every 2 bars, one step per beat:
  sweep      one sphere lit per beat 1 -> 6 (the next span runs 6 -> 1)
  pingpong   1 -> 6 -> 1, one sphere per beat
  middle     middle-out pairs 3+4, 2+5, 1+6 then back in
  oddeven    odd spheres on the beat, even on the off-beat (eighths)
  stack      the bar fills up one more sphere per beat, all out on the downbeat
  chase2     two spheres three apart walk round together (1+4, 2+5, 3+6)
The colour changes each bar (--colors in turn); every lit sphere fades out over most of the beat. Under it a
dim bed of the bar's colour keeps the spheres from going black. --flash WORD: all six flash white on that word.
Rows Sphere 1..6 are rebuilt (they sit below the group row, so they win over it); the group row is left alone -
leave its plan empty in these spans. Backup .presphcyc. Re-run add_end_fade.py after, then check_xsq_refs.py.
"""
import argparse
import random
import shutil
from pathlib import Path

from add_spinners_flakes import Writer, timing
from add_star_parts import on, palette

SPHERES = [f"Sphere {k}" for k in range(1, 7)]
PATTERNS = ["sweep", "pingpong", "middle", "oddeven", "stack", "chase2"]


def steps(pattern, k, rev):
    """Spheres (0-5) lit on step k of a pattern."""
    if pattern == "sweep":
        i = k % 6
        return [5 - i if rev else i]
    if pattern == "pingpong":
        seq = [0, 1, 2, 3, 4, 5, 4, 3, 2, 1]
        i = seq[k % 10]
        return [5 - i if rev else i]
    if pattern == "middle":
        seq = [(2, 3), (1, 4), (0, 5), (1, 4)]
        return list(seq[k % 4])
    if pattern == "oddeven":
        return [0, 2, 4] if k % 2 == 0 else [1, 3, 5]
    if pattern == "chase2":
        i = k % 3
        return [5 - i, 2 - i] if rev else [i, i + 3]
    return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--spans", required=True, help="sections in seconds 'a-b;c-d'")
    ap.add_argument("--colors", required=True)
    ap.add_argument("--flash", default="")
    ap.add_argument("--seed", default="")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".presphcyc"))
    w = Writer(a.xsq)
    r = w.r
    end = int(float(r.findtext("head/sequenceDuration")) * 1000) - 700
    beats = timing(r, "Beats")
    bars = timing(r, "Bars")
    cols = a.colors.split(",")
    rnd = random.Random(a.seed or a.xsq.stem)
    spans = [tuple(int(float(v) * 1000) for v in p.split("-")) for p in a.spans.split(";") if p]
    rows = {m: w.reset(m) for m in SPHERES}             # layer 0 hits + flash, layer 1 bed
    plan = {(m, L): [] for m in SPHERES for L in (0, 1)}

    def put(i, t0, t1, st, pal, layer=0):
        plan[(SPHERES[i], layer)].append((int(t0), int(t1), st, pal))
    order = PATTERNS[:]
    rnd.shuffle(order)
    pi = 0
    for si, (x, y) in enumerate(spans):
        y = min(y, end)
        bb = [b for b in bars if x <= b < y]
        if not bb or bb[0] - x > 300:
            bb = [x] + bb
        blocks = [(bb[i], bb[i + 2] if i + 2 < len(bb) else y) for i in range(0, len(bb), 2)]
        rev = bool(si % 2)
        bar_k = 0
        for b0, b1 in blocks:
            pat = order[pi % len(order)]
            pi += 1
            bt = [t for t in beats if b0 <= t < b1]
            if not bt:
                continue
            k = 0
            for j, (t0, t1) in enumerate(zip(bt, bt[1:] + [b1])):
                if t0 in bars or j == 0:
                    bar_k += 1
                    bar_start = t0
                    beat_in_bar = 0
                col = cols[bar_k % len(cols)]
                pal = palette(w, col)
                dur = t1 - t0
                if pat == "oddeven":                    # eighths: both halves of the beat
                    for h in range(2):
                        for i in steps(pat, 2 * k + h, rev):
                            s0 = t0 + h * dur // 2
                            put(i, s0, s0 + int(dur * 0.45), on(fo=0.12), pal)
                elif pat == "stack":
                    lit = list(range(min(6, (beat_in_bar + 1) * 6 // 4 + (1 if beat_in_bar == 3 else 0))))
                    lit = [5 - i for i in lit] if rev else lit
                    for i in lit:
                        put(i, t0, t0 + int(dur * 0.92),
                              on(fo=0.1 if beat_in_bar == 3 else 0), pal)
                else:
                    for i in steps(pat, k, rev):
                        put(i, t0, t0 + int(dur * 0.9), on(fo=0.3), pal)
                k += 1
                beat_in_bar += 1
            # the dim bed under the block
            for i in range(6):
                put(i, b0, b1, on(start=14, end=14, fi=0.15, fo=0.15), palette(w, cols[bar_k % len(cols)]), layer=1)
    if a.flash:
        el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Lyrics")
        words = [int(e.get("startTime")) for e in el.findall("EffectLayer")[1]
                 if (e.get("label") or "").lower().startswith(a.flash)]
        flashes = [t for t in words if any(x <= t < y for x, y in spans)]
        for m in SPHERES:
            plan[(m, 0)] = [it for it in plan[(m, 0)]
                            if all(it[1] <= t - 30 or it[0] >= t + 600 for t in flashes)]
        for i in range(6):
            for t in flashes:
                put(i, t - 30, t + 600, on(fo=0.4), palette(w, "#FFFFFF"))
    n = 0
    for (m, layer), items in plan.items():
        for t0, t1, st, pal in sorted(items):
            w.add(rows[m], "(whole)", "On", t0, min(t1, end + 650), st, pal, layer=layer)
            n += 1
    w.save()
    print(f"{n} effects on {', '.join(SPHERES)} over {len(spans)} spans; patterns {order}")


if __name__ == "__main__":
    main()
