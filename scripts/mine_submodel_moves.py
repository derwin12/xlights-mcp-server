"""Mine the user's own settings per (prop family, submodel, effect) for the SS Spinners, the Ornaments and the ChromaFlakes / EFlake46 (user
2026-12-02: "look at using submodels more. they provide more distinction and perhaps not do it on all 3 or 5 every time").

    python scripts/mine_submodel_moves.py [--shows $SHOW_PROD $SHOW_QA]
        [--out scripts/spinner_submodel_moves.json]

For every sequence in the shows (one count per file name), each Effect on an SS Spinner (L / R / M / Showstopper
Spinner) or Ornament (Left / Right) submodel row is keyed "SS|<submodel>|<effect>" or "ORN|<submodel>|<effect>". The
output keeps, per key: the most used full settings string, how many songs used the pair, and the median length in
beats (from the song's Beats track) - add_spinner_submodels.py builds its moves from it. Effects that need a timing
track, a file or a model type (VU Meter, Pictures, Faces ...) are left out.
"""
from show_folders import show_path  # role -> path, see docs/show-folders.md

import argparse
import collections
import glob
import json
import statistics
import xml.etree.ElementTree as ET
from pathlib import Path

FAMILY = {"SS Spinner L": "SS", "SS Spinner R": "SS", "SS Spinner M": "SS", "Showstopper Spinner": "SS",
          "SS Spinner": "SS", "Ornament Left": "ORN", "Ornament Right": "ORN",
          # user 2026-12-02: the flakes too
          "ChromaFlake 36 3 Prong - 01L": "CF", "ChromaFlake 36 3 Prong - 02R": "CF", "EFlake46": "EF",
          "Spiral X NSR (Tree) 1": "NSR", "Spiral X NSR (Tree) 2": "NSR"}
KEEP = {"SingleStrand", "On", "Pinwheel", "Color Wash", "Shockwave", "Spirals", "Bars", "Twinkle", "Ripple", "Fill",
        "Marquee", "Fan", "Morph", "Galaxy", "Shimmer", "Meteors", "Butterfly", "Curtain", "Warp", "Wave", "Shape",
        "Spirograph", "Strobe", "Circles"}


def beat_ms(ee):
    for name in ("Beats", "Beat Count"):
        el = next((e for e in ee if e.get("type") == "timing" and e.get("name") == name), None)
        if el is not None:
            t = sorted(int(e.get("startTime")) for e in el.iter("Effect"))
            if len(t) > 32:
                return statistics.median(b - a for a, b in zip(t, t[1:]))
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shows", nargs="+", default=None)
    ap.add_argument("--out", default=str(Path(__file__).parent / "spinner_submodel_moves.json"))
    a = ap.parse_args()
    if not a.shows:
        a.shows = [show_path("prod"), show_path("qa")]
    settings = collections.defaultdict(collections.Counter)
    songs = collections.defaultdict(set)
    beats = collections.defaultdict(list)
    seen = set()
    for show in a.shows:
        for f in sorted(glob.glob(f"{show}/*.xsq")):
            name = Path(f).name
            if name in seen:
                continue
            seen.add(name)
            try:
                r = ET.parse(f).getroot()
            except ET.ParseError:
                continue
            db = [e.text or "" for e in r.find("EffectDB")] if r.find("EffectDB") is not None else []
            ee = r.find("ElementEffects")
            if ee is None:
                continue
            bm = beat_ms(ee)
            for el in ee:
                fam = FAMILY.get(el.get("name"))
                if not fam:
                    continue
                for sm in el.findall("SubModelEffectLayer"):
                    for e in sm.findall("Effect"):
                        eff = e.get("name")
                        if eff not in KEEP:
                            continue
                        ref = int(e.get("ref", -1))
                        s = db[ref] if 0 <= ref < len(db) else ""
                        if "Timing" in s and "Track" in s:
                            continue
                        key = f"{fam}|{sm.get('name')}|{eff}"
                        settings[key][s] += 1
                        songs[key].add(name)
                        if bm:
                            beats[key].append((int(e.get("endTime")) - int(e.get("startTime"))) / bm)
    out = {}
    for key, c in sorted(settings.items(), key=lambda kv: -len(songs[kv[0]])):
        s, n = c.most_common(1)[0]
        out[key] = {"settings": s, "songs": len(songs[key]), "uses": n, "of": sum(c.values()),
                    "beats": round(statistics.median(beats[key]), 2) if beats[key] else None}
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(f"{len(seen)} sequences, {len(out)} submodel/effect pairs -> {a.out}")
    for k in list(out)[:25]:
        print(f"  {out[k]['songs']:4d} songs  {out[k]['beats']} beats  {k}")


if __name__ == "__main__":
    main()
