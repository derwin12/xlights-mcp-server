"""How alike is a song to the last ones, prop by prop?

    python scripts/compare_songs.py "E:/Show/Artist - Title (2026).xsq" [--last 6] [--limit 0.8]

For each row it compares the share of time each effect type is on (1.00 = the same mix) with the most recent other
"(20xx).xsq" songs in the same folder, and lists the rows above --limit. Effect types only: colours, pictures and
timing are not compared, so rows that always show faces, words or drawn pictures are left out.
"""
import argparse
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

SKIP = re.compile(r"Bulb |.*Gnome|Matrix|.*Matrix|TV-|3D Cube|Radio_|TuneTo|MH-|99 ")


def mixes(path):
    out = {}
    for el in ET.parse(path).getroot().find("ElementEffects"):
        if el.get("type") == "timing" or SKIP.match(el.get("name")):
            continue
        c = Counter()
        for e in el.iter("Effect"):
            c[e.get("name")] += int(e.get("endTime")) - int(e.get("startTime"))
        if sum(c.values()):
            out[el.get("name")] = {k: v / sum(c.values()) for k, v in c.items()}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--last", type=int, default=6)
    ap.add_argument("--limit", type=float, default=0.8)
    a = ap.parse_args()
    others = sorted((p for p in a.xsq.parent.glob("*(20[0-9][0-9]).xsq") if p.resolve() != a.xsq.resolve()), key=lambda p: -p.stat().st_mtime)[: a.last]
    me, rest = mixes(a.xsq), [mixes(p) for p in others]
    print("compared with:", "; ".join(p.stem for p in others))
    rows = []
    for name, mix in me.items():
        v = [sum(min(mix.get(k, 0), o[name].get(k, 0)) for k in mix) for o in rest if name in o]
        if v:
            rows.append((sum(v) / len(v), name, ", ".join(f"{k} {x:.0%}" for k, x in sorted(mix.items(), key=lambda i: -i[1])[:3])))
    rows.sort(reverse=True)
    if not rows:
        return print("nothing to compare")
    print(f"average overlap {sum(r[0] for r in rows) / len(rows):.0%} over {len(rows)} rows; above {a.limit:.0%}:")
    for s, name, top in rows:
        if s >= a.limit:
            print(f"  {s:.0%}  {name}: {top}")


if __name__ == "__main__":
    main()
