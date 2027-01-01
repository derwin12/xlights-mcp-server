"""Speed up SingleStrand chases to the song's tempo (user 2026-12-13, Sia 'Round and Round': "the front arches seem too
slow for the quick tempo" - enhance_layout / vary_chases give each 2-bar chase effect ONE sweep, ~4 s at 117 BPM).

    python scripts/speed_chases.py SEQ.xsq --rows "Group - Arches" "Group - Yard Boarders" \
        [--chorus "a-b;c-d"] [--verse-beats 2] [--chorus-beats 1]

Each SingleStrand Chase effect on the rows gets Chase_Rotations = its length / (N beats), N = --chorus-beats inside a
--chorus span, else --verse-beats, so a sweep lands on the beat grid (effects start on bars). The beat is the median
spacing of the "Beats" timing track (--bpm overrides). Effects that share a setting get their own EffectDB entry.
Backs the sequence up as .prespeed. Close it in xLights first. Run check_xsq_refs.py after.
"""
import argparse
import re
import shutil
import statistics
from pathlib import Path


def beat_len(x: str, bpm: float | None) -> float:
    if bpm:
        return 60.0 / bpm
    m = re.search(r'<Element type="timing" name="Beats"[^>]*>(.*?)</Element>', x, re.S)
    if not m:
        raise SystemExit("no Beats timing track - pass --bpm")
    ts = [int(t) for t in re.findall(r'startTime="(\d+)"', m.group(1))]
    return statistics.median(b - a for a, b in zip(ts, ts[1:])) / 1000.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--rows", nargs="+", required=True)
    ap.add_argument("--chorus", default="", help="'a-b;c-d' seconds")
    ap.add_argument("--verse-beats", type=float, default=2)
    ap.add_argument("--chorus-beats", type=float, default=1)
    ap.add_argument("--bpm", type=float)
    a = ap.parse_args()

    x = a.xsq.read_text(encoding="utf-8")
    beat = beat_len(x, a.bpm)
    spans = [tuple(float(v) for v in s.split("-")) for s in a.chorus.split(";") if s.strip()]
    dbm = re.search(r"<EffectDB>(.*?)</EffectDB>", x, re.S)
    db = re.findall(r"<Effect>(.*?)</Effect>", dbm.group(1), re.S)
    index = {s: i for i, s in enumerate(db)}
    added = []

    def ref_for(setting: str) -> int:
        if setting not in index:
            index[setting] = len(db) + len(added)
            added.append(setting)
        return index[setting]

    changed = 0
    for row in a.rows:
        i = x.find(f'<Element type="model" name="{row}"', x.find("<ElementEffects"))
        if i < 0:
            print(f"{row}: no row")
            continue
        j = x.find("</Element>", i)
        blk = x[i:j]

        def fix(m):
            nonlocal changed
            e = m.group(0)
            if 'name="SingleStrand"' not in e:
                return e
            st = int(re.search(r'startTime="(\d+)"', e).group(1))
            en = int(re.search(r'endTime="(\d+)"', e).group(1))
            r = int(re.search(r'ref="(\d+)"', e).group(1))
            setting = db[r] if r < len(db) else added[r - len(db)]
            if "E_NOTEBOOK_SSEFFECT_TYPE=Chase" not in setting or "Chase_Rotations" not in setting:
                return e
            mid = (st + en) / 2000.0
            n = a.chorus_beats if any(p <= mid < q for p, q in spans) else a.verse_beats
            rot = max(1, round((en - st) / 1000.0 / (beat * n)))
            new = re.sub(r"E_TEXTCTRL_Chase_Rotations=[\d.]+", f"E_TEXTCTRL_Chase_Rotations={rot:.1f}", setting)
            if new == setting:
                return e
            changed += 1
            return e.replace(f'ref="{r}"', f'ref="{ref_for(new)}"')

        blk = re.sub(r"<Effect [^>]*>", fix, blk)
        x = x[:i] + blk + x[j:]

    if added:
        dbm = re.search(r"<EffectDB>(.*?)</EffectDB>", x, re.S)
        x = x[:dbm.end(1)] + "".join(f"<Effect>{s}</Effect>" for s in added) + x[dbm.end(1):]
    bak = a.xsq.with_suffix(a.xsq.suffix + ".prespeed")
    if not bak.exists():
        shutil.copy2(a.xsq, bak)
    a.xsq.write_text(x, encoding="utf-8")
    print(f"beat {beat:.3f} s: {changed} chases sped up on {', '.join(a.rows)} "
          f"({a.verse_beats:g} beats/sweep, {a.chorus_beats:g} in choruses); {len(added)} new settings")


if __name__ == "__main__":
    main()
