"""Re-time the words of lyric lines the aligner could not place, using Whisper's own word timestamps as anchors
(user 2026-12-02, Mariah Carey: "the lyric matrix is not matched very well ... nor does the singing face").

    python scripts/whisper_anchor_words.py SongWork/<name>/fixed.json [--whisper SongWork/<name>/words.whisper.json]
        [--max-off 0.35]

When the text comes from lrclib (lrc_to_words.py) and NUSAutoLyrixAlign fails on a line, lyrics_align keeps the
line's lrclib timing - its words spread EVENLY, and on a video edit the lrclib offset may not hold all song (Mariah
Carey: lines 1-3.6 s off). Whisper misheard some words but heard each at the right moment, so for every line whose
words are evenly spaced OR whose words sit more than --max-off s (median) from the same words in Whisper:
  0. the line is shifted by that median offset;
  1. each lyric word is matched to a Whisper word inside the line's window (+-0.6 s) by spelling similarity
     (difflib ratio >= 0.6), in order (monotonic) - those words take Whisper's start / end;
  2. words between two anchors share the gap by their letter count (a long word holds longer);
  3. words before the first / after the last anchor fill to the line's edges the same way.
Lines the aligner did place are left alone. Writes fixed.json (backup fixed.prewhisper.json once). Prints counts
only - never lyric text.
"""
import argparse
import difflib
import json
import re
import shutil
from pathlib import Path


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def evenly_spaced(words):
    gaps = [b["s"] - a["s"] for a, b in zip(words, words[1:])]
    return len(gaps) >= 2 and max(gaps) - min(gaps) < 0.03


def line_offset(words, ww):
    """Median (whisper time - our time) over the line's words that Whisper heard with nearly the same spelling."""
    offs = []
    for w in words:
        if len(norm(w["w"])) < 3:
            continue
        c = [x for x in ww if abs(x["s"] - w["s"]) < 4 and difflib.SequenceMatcher(None, norm(w["w"]), norm(x["w"])).ratio() >= 0.8]
        if c:
            offs.append(min(c, key=lambda x: abs(x["s"] - w["s"]))["s"] - w["s"])
    offs.sort()
    return offs[len(offs) // 2] if offs else None


def spread(words, t0, t1):
    """Give words [t0, t1) in proportion to their letter counts (a word gets at least 0.12 s)."""
    if not words or t1 <= t0:
        return
    n = [max(2, len(norm(w["w"]))) for w in words]
    tot = sum(n)
    t = t0
    for w, k in zip(words, n):
        d = (t1 - t0) * k / tot
        w["s"], w["e"] = round(t, 3), round(t + max(0.12, d * 0.92), 3)
        t += d


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fixed", type=Path)
    ap.add_argument("--whisper", type=Path)
    ap.add_argument("--even", type=Path)
    ap.add_argument("--max-off", type=float, default=0.35, help="re-time a line whose words are this far from Whisper's")
    a = ap.parse_args()
    d = a.fixed.parent
    whisper = json.load(open(a.whisper or d / "words.whisper.json", encoding="utf-8"))
    fixed = json.load(open(a.fixed, encoding="utf-8"))
    ww = sorted((w for seg in whisper for w in seg.get("words", [])), key=lambda w: w["s"])
    bak = a.fixed.with_name("fixed.prewhisper.json")
    if not bak.exists():
        shutil.copy(a.fixed, bak)
    lines = words_total = anchored = 0
    shifted = 0
    for fx in fixed:
        off = line_offset(fx["words"], ww)
        if not (evenly_spaced(fx["words"]) or (off is not None and abs(off) > a.max_off)):
            continue
        lines += 1
        if off is not None and abs(off) > a.max_off:          # move the whole line first
            shifted += 1
            for w in fx["words"]:
                w["s"], w["e"] = round(w["s"] + off, 3), round(w["e"] + off, 3)
            fx["start"], fx["end"] = round(fx["start"] + off, 3), round(fx["end"] + off, 3)
        t0, t1 = fx["start"], fx["end"]
        cand = [w for w in ww if t0 - 0.6 <= w["s"] < t1 + 0.6]
        words = fx["words"]
        words_total += len(words)
        anchors = {}                                   # word index -> whisper word
        j = 0
        for i, w in enumerate(words):
            best, bj = 0.0, None
            for k in range(j, min(len(cand), j + 6)):  # look a few words ahead, keep order
                r = difflib.SequenceMatcher(None, norm(w["w"]), norm(cand[k]["w"])).ratio()
                if r > best:
                    best, bj = r, k
            if bj is not None and best >= 0.6:
                anchors[i] = cand[bj]
                j = bj + 1
        anchored += len(anchors)
        if not anchors:
            continue
        idx = sorted(anchors)
        for i in idx:
            words[i]["s"], words[i]["e"] = round(anchors[i]["s"], 3), round(anchors[i]["e"], 3)
        spread(words[:idx[0]], min(t0, words[idx[0]]["s"] - 0.12 * idx[0]), words[idx[0]]["s"])
        for p, q in zip(idx, idx[1:]):
            spread(words[p + 1:q], words[p]["e"], words[q]["s"])
        spread(words[idx[-1] + 1:], words[idx[-1]]["e"], max(t1, words[idx[-1]]["e"] + 0.2))
        fx["start"], fx["end"] = round(min(fx["start"], words[0]["s"]), 3), round(max(fx["end"], words[-1]["e"]), 3)
    json.dump(fixed, open(a.fixed, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{lines} lines re-timed ({shifted} shifted by their offset to Whisper); {anchored} of {words_total} of their "
          f"words anchored to Whisper word times, the rest spread by letter count between anchors -> {a.fixed}")


if __name__ == "__main__":
    main()
