"""Mine a library of short SS Spinner *moves* from the user's own sequences (user 2026-11-30: "build a library of cool
effects for the showstopper spinner").

    python scripts/mine_spinner_moves.py [--show E:/2023/ShowFolder3D] [--prop "SS Spinner L"] [--top 20]
        [--out scripts/spinner_library/candidates.json]

A move is everything on the spinner (all submodel rows and layers) inside a 2-bar window (8 beats of the song's own
Beats track), with times stored in beats so it fits any tempo. Windows are compared by a signature (submodel, effect,
start/end to the half beat); a move that the user put into several songs counts once per song. Exact repeats are rare (7125
windows, 4946 distinct), so the picks favour variety: several effect kinds and submodels, one move per song, not two
with mostly the same submodel/effect pairs; the user's ratings then decide what is cool and written with full settings and palettes, ready for
build_spinner_preview.py and add_spinners_flakes.py.
"""
import argparse
import bisect
import collections
import glob
import json
import math
import re
import os
import xml.etree.ElementTree as ET
from pathlib import Path
import local_paths  # noqa: E402

SKIP = {"Faces", "Pictures", "Video", "Shader", "Text", "VU Meter", "Lyrics", "Guitar", "Piano", "DMX", "Moving Head",
        "Servo", "State", "Duplicate", "Off"}
WIN = 8           # beats per move (2 bars)


def beat_track(ee):
    for name in ("Beats", "Beat Count"):
        el = next((e for e in ee if e.get("type") == "timing" and e.get("name") == name), None)
        if el is not None:
            t = sorted(int(e.get("startTime")) for e in el.iter("Effect"))
            if len(t) > 32:
                return t
    return None


def to_beats(beats, t):
    i = bisect.bisect_right(beats, t) - 1
    i = max(0, min(i, len(beats) - 2))
    return i + (t - beats[i]) / max(1, beats[i + 1] - beats[i])


def mine_file(path, prop):
    try:
        r = ET.parse(path).getroot()
    except ET.ParseError:
        return []
    ee = r.find("ElementEffects")
    el = next((e for e in ee if e.get("name") == prop and e.get("type") == "model"), None)
    beats = beat_track(ee)
    if el is None or beats is None:
        return []
    db = [e.text or "" for e in r.find("EffectDB")]
    pals = [e.text or "" for e in r.find("ColorPalettes")]
    effs = []
    rows = [("(whole)", int(l.get("layer", k)), l) for k, l in enumerate(el.findall("EffectLayer"))]
    rows += [(s.get("name"), int(s.get("layer", 0)), s) for s in el.findall("SubModelEffectLayer")]
    for sub, layer, lay in rows:
        for e in lay.findall("Effect"):
            if e.get("name") in SKIP:
                continue
            t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
            ref, pal = e.get("ref"), e.get("palette")
            effs.append(dict(sub=sub, layer=layer, name=e.get("name"), b0=to_beats(beats, t0), b1=to_beats(beats, t1),
                             settings=db[int(ref)] if ref and int(ref) < len(db) else "",
                             palette=pals[int(pal)] if pal and int(pal) < len(pals) else ""))
    out = []
    nb = len(beats)
    for w0 in range(0, nb - WIN, 4):
        inside = [e for e in effs if w0 - 0.05 <= e["b0"] < w0 + WIN - 0.25]
        if len(inside) < 2:
            continue
        move = []
        for e in inside:
            b0 = round((e["b0"] - w0) * 4) / 4
            b1 = round((min(e["b1"], w0 + WIN) - w0) * 4) / 4
            if b1 - b0 < 0.2:
                continue
            move.append(dict(e, b0=b0, b1=b1))
        if len(move) >= 2:
            out.append(dict(song=Path(path).stem, at_ms=beats[w0], effects=move))
    return out


def signature(m):
    return tuple(sorted((e["sub"], e["name"], round(e["b0"] * 2) / 2, round(e["b1"] * 2) / 2) for e in m["effects"]))


def pairs(m):
    return {(e["sub"], e["name"]) for e in m["effects"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--show", default=str(local_paths.SHOW))
    ap.add_argument("--prop", default="SS Spinner L")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--out", default=str(Path(__file__).parent / "spinner_library" / "candidates.json"))
    a = ap.parse_args()
    groups = collections.defaultdict(list)
    files = [f for f in glob.glob(os.path.join(a.show, "*.xsq"))
             if f'name="{a.prop}"' in open(f, encoding="utf-8", errors="ignore").read()]
    for f in files:
        for m in mine_file(f, a.prop):
            groups[signature(m)].append(m)
    print(f"{len(files)} sequences, {sum(map(len, groups.values()))} windows, {len(groups)} distinct moves")
    scored = []
    for sig, ms in groups.items():
        m = ms[0]
        n_fx = len(m["effects"])
        if n_fx > 24:                                   # busy beyond reading on 2 bars
            continue
        songs = {x["song"] for x in ms}
        kinds = {e["name"] for e in m["effects"]}
        subs = {e["sub"] for e in m["effects"]}
        score = (len(kinds) + 0.5 * min(len(subs), 5) + 0.3 * math.log(n_fx) + 2 * (len(songs) - 1)
                 + (0.5 if any(e["sub"] == "(whole)" for e in m["effects"]) else 0))
        scored.append((score, len(songs), ms))
    scored.sort(key=lambda s: -s[0])
    chosen, used_songs = [], set()
    for score, n, ms in scored:
        m = ms[0]
        fam = re.sub(r"[^a-z]", "", m["song"].lower())[:14]
        if fam in used_songs:                           # one move per song (and its copies)
            continue
        p = pairs(m)
        if any(len(p & pairs(c["effects_of"])) / len(p | pairs(c["effects_of"])) > 0.4 for c in chosen):
            continue
        used_songs.add(fam)
        chosen.append(dict(id=f"m{len(chosen) + 1:02d}", score=round(score, 1), songs=n,
                           examples=sorted({x["song"] for x in ms})[:5], source=m["song"], at_ms=m["at_ms"],
                           beats=WIN, effects=m["effects"], effects_of=m))
        if len(chosen) >= a.top:
            break
    for c in chosen:
        c.pop("effects_of")
        desc = ", ".join(f'{e["name"]} on {e["sub"]}' for e in sorted(c["effects"], key=lambda e: e["b0"])[:4])
        print(f'{c["id"]}  {c["songs"]:3d} songs  {len(c["effects"]):2d} fx  {desc}')
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(chosen, indent=1))
    print("wrote", a.out)


if __name__ == "__main__":
    main()
