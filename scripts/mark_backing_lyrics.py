"""Show backing-vocal lines differently from the lead on a lyric matrix (user 2026-12-11, Boney M 'Rivers of Babylon':
"should we differentiate the lyrics on the matrix for the main singer vs the background as seen in the lyrics page" -
Genius puts the backing call-backs in parentheses).

    python scripts/mark_backing_lyrics.py SEQ.xsq --model TV-Right --json SongWork/<name>/fixed.json \
        --genius SongWork/<name>/genius.txt [--color "#F85068"] [--scale 0.8] [--style italic]

Text effects on MODEL that start inside those phrases (fixed.json phrase numbers; find them by matching each phrase to
the parenthesised Genius lines) get their own palette colour and an italic font --scale times the lead's size.
Backup .prebacking. Run check_xsq_refs.py after.
"""
import argparse
import json
import re
import shutil
from pathlib import Path

from add_spinners_flakes import Writer
from add_star_parts import palette


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", default="TV-Right")
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--phrases", default="", help="fixed.json phrase numbers; or give --genius to find them")
    ap.add_argument("--genius", type=Path, help="genius.txt: parenthesised lines (and hums) = backing")
    ap.add_argument("--color", default="#F85068")
    ap.add_argument("--scale", type=float, default=0.8)
    ap.add_argument("--style", default="italic")
    a = ap.parse_args()
    P = json.loads(a.json.read_text(encoding="utf-8"))
    if a.genius:
        from split_lead_backing import backing_phrases
        idx = backing_phrases(P, a.genius.read_text(encoding="utf-8").splitlines())
    else:
        idx = [int(x) for x in a.phrases.split(",") if x]
    spans = [(int(P[i]["words"][0]["s"] * 1000) - 40, int(P[i]["words"][-1]["e"] * 1000) + 40) for i in idx]
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prebacking"))
    w = Writer(a.xsq)
    db = list(w.db)
    el = next(e for e in w.eff if e.get("type") == "model" and e.get("name") == a.model)
    pal = palette(w, a.color)
    n = 0
    for lay in el.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            t = int(e.get("startTime"))
            if e.get("name") != "Text" or not any(x <= t < y for x, y in spans):
                continue
            st = db[int(e.get("ref"))].text or ""

            def font(m):
                size = max(8, round(int(m.group(2)) * a.scale))
                return f"E_FONTPICKER_Text_Font={a.style} {m.group(1)} {size} "
            st2 = re.sub(r"E_FONTPICKER_Text_Font=(?:bold |italic |light )*([a-z ]+?) (\d+) ", font, st)
            e.set("ref", w.ref(st2))
            e.set("palette", pal)
            n += 1
    w.save()
    print(f"{a.model}: {n} backing words in {a.style} {a.color} at {a.scale:.0%} size over {len(spans)} phrases")


if __name__ == "__main__":
    main()
