"""Replace a stretch of lyric timing tracks with corrected phrases (phrase, word and phoneme layers).

User 2026-12-11 (Bieber Megamix, 1:50-2:25): Whisper looped one line ~15 times over a whole verse. Re-transcribe the
stretch on the vocal stem (radio_edit.stems + faster_whisper medium, word timestamps), take the published words
(lrclib plainLyrics) where they exist, give each word Whisper's time, and write a JSON:

    [{"words": [["tonight", 118.92, 119.70], ["i", 119.80, 120.0], ...]}, ...]     (one object per phrase)

    python scripts/replace_lyrics.py SEQ.xsq --range 109.42-143.05 --json fix.json [--tracks "Lyrics" ...]

Every mark that starts inside the range is removed from each track (all layers); tracks with no mark in the range
are left alone (e.g. the other singer's track). The phrase label is the words joined; phonemes come from the
project's own word -> phoneme rules (xlights_mcp.audio.lyrics). A word may carry its sung form for the phonemes as
"3012=thirty twelve". Upper-case tracks get upper-case words. Then retext_lyrics.py, blank_repeated_words.py, re-run
gnome_colors / add_end_fade, check_xsq_refs.py. Backup .prereplace.
"""

import argparse
import json
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from xlights_mcp.audio.lyrics import LyricWord, _words_to_phonemes  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--range", required=True, help="a-b seconds: marks starting inside are replaced")
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--tracks", nargs="*", default=None, help="default: every timing track named Lyrics*")
    a = ap.parse_args()
    r0, r1 = (int(round(float(v) * 1000)) for v in a.range.split("-"))
    phrases = json.loads(a.json.read_text(encoding="utf-8"))
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prereplace"))
    w = Writer(a.xsq)
    tracks = [e for e in w.eff if e.get("type") == "timing" and
              (e.get("name") in a.tracks if a.tracks else e.get("name", "").startswith("Lyrics"))]
    for tr in tracks:
        lays = tr.findall("EffectLayer")
        if len(lays) < 3 or not any(r0 <= int(e.get("startTime")) < r1 for e in lays[0]):
            continue
        up = any((e.get("label") or "").isupper() for e in lays[0])
        case = str.upper if up else str.lower
        n = 0
        for lay in lays:
            for e in [e for e in lay if r0 <= int(e.get("startTime")) < r1]:
                lay.remove(e)
                n += 1
        for ph in phrases:
            words = [(wd.split("=")[0], wd.split("=")[-1], round(s * 1000), round(e * 1000)) for wd, s, e in ph["words"]]
            p0, p1 = words[0][2], words[-1][3]
            ET.SubElement(lays[0], "Effect", {"label": case(" ".join(x[0] for x in words)), "startTime": str(p0),
                                              "endTime": str(p1)})
            for label, sung, s, e in words:
                ET.SubElement(lays[1], "Effect", {"label": case(label), "startTime": str(s), "endTime": str(e)})
                evs = _words_to_phonemes([LyricWord(word=sung, start_time=s / 1000, end_time=e / 1000)])
                for k, ev in enumerate(evs):
                    t0 = max(s, ev.start_time_ms)
                    t1 = e if k == len(evs) - 1 else min(e, evs[k + 1].start_time_ms)
                    if t1 > t0:
                        ET.SubElement(lays[2], "Effect", {"label": ev.phoneme, "startTime": str(t0),
                                                          "endTime": str(t1)})
        for lay in lays:
            lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
        print(f"{tr.get('name')}: {n} marks in {r0 / 1000:.2f}-{r1 / 1000:.2f} replaced by {len(phrases)} phrases")
    w.save()


if __name__ == "__main__":
    main()
