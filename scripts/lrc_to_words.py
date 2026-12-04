"""Build a Whisper-style words.json from an lrclib record's synced lines, for songs Whisper mishears badly.

    python scripts/lrc_to_words.py SongWork/<name>/words.json --lrclib-id N [--offset 0.0]

Backs the old file up as words.whisper.json (once), then writes one segment per synced line with its words spread
evenly from the line's time to the next line (at most ~0.38 s a word + 0.5 s). Follow with
`song_to_package.py ... --lrclib-id N --redo fix` so lyrics_align matches the lines and the aligner times the words.
"""
import argparse
import json
import re
import shutil
import urllib.request
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", type=Path)
    ap.add_argument("--lrclib-id", type=int, required=True)
    ap.add_argument("--offset", type=float, default=0.0, help="seconds added to every lrclib time")
    a = ap.parse_args()
    rec = json.load(urllib.request.urlopen(f"https://lrclib.net/api/get/{a.lrclib_id}"))
    lines = []
    for ln in rec["syncedLyrics"].splitlines():
        m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\]\s*(.*)", ln)
        if m:
            lines.append((int(m[1]) * 60 + float(m[2]) + a.offset, m[3].strip()))
    end_of_song = float(rec.get("duration") or lines[-1][0] + 5)
    segs = []
    for i, (t, text) in enumerate(lines):
        words = text.split()
        if not words:
            continue
        nxt = lines[i + 1][0] if i + 1 < len(lines) else end_of_song
        end = min(nxt - 0.05, t + 0.38 * len(words) + 0.5)
        step = (end - t) / len(words)
        segs.append({"start": round(t, 3), "end": round(end, 3), "text": " " + text,
                     "words": [{"w": w, "s": round(t + k * step, 3), "e": round(t + (k + 1) * step, 3), "p": 1.0}
                               for k, w in enumerate(words)]})
    backup = a.words.with_name("words.whisper.json")
    if a.words.exists() and not backup.exists():
        shutil.copy2(a.words, backup)
    a.words.write_text(json.dumps(segs, indent=1), encoding="utf-8")
    print(f"wrote {len(segs)} lines ({sum(len(s['words']) for s in segs)} words) to {a.words}")


if __name__ == "__main__":
    main()
