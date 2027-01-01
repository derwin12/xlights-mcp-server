"""Add a sung phrase the lyric alignment missed to lyric timing tracks (phrase, word and phoneme layers).

User 2026-12-11 (Bieber Megamix): "we are missing the singing at 12.5s" - two ad-lib words between lines were in the
vocal stem and in Whisper's words, but not in fixed.json, so no face sang them. Time the words off the vocal stem's
level (radio_edit.stems), then:

    python scripts/add_lyric_phrase.py SEQ.xsq --words "oh:11.55-12.15:O,oh:12.30-12.65:O" \
        --tracks "Lyrics" "Lyrics - Singing Tree Male" ...

Each word is WORD:START-END:PHONEMES (phonemes space-separated, spread evenly over the word; xLights mouth names AI E
etc FV L MBP O U WQ rest). The phrase spans the words. A track whose labels are upper case gets upper-case words.
Overlapping marks on a track are refused. Afterwards: retext_lyrics.py for the text matrix, re-run what keys off
the sung spans (gnome_colors, face spans, add_end_fade), check_xsq_refs.py. Backup .prephrase.
"""

import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--words", required=True, help="'word:a-b:PH PH,word:c-d:PH' (seconds)")
    ap.add_argument("--tracks", nargs="+", default=["Lyrics"])
    a = ap.parse_args()
    words = []
    for spec in a.words.split(","):
        w, span, ph = spec.split(":")
        t0, t1 = (int(round(float(v) * 1000)) for v in span.split("-"))
        words.append((w.strip(), t0, t1, ph.split()))
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prephrase"))
    w = Writer(a.xsq)
    for name in a.tracks:
        tr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == name)
        lays = tr.findall("EffectLayer")
        up = any((e.get("label") or "").isupper() for e in lays[0])
        case = str.upper if up else str.lower
        p0, p1 = words[0][1], words[-1][2]
        marks = [(0, case(" ".join(x[0] for x in words)), p0, p1)]
        for wd, t0, t1, phs in words:
            marks.append((1, case(wd), t0, t1))
            step = (t1 - t0) / len(phs)
            for i, ph in enumerate(phs):
                marks.append((2, ph, int(t0 + i * step), int(t0 + (i + 1) * step) if i < len(phs) - 1 else t1))
        for lay_i, label, t0, t1 in marks:
            lay = lays[lay_i]
            if any(int(e.get("startTime")) < t1 and int(e.get("endTime")) > t0 for e in lay):
                raise SystemExit(f"{name} layer {lay_i}: {t0}-{t1} overlaps an existing mark - nothing written")
        for lay_i, label, t0, t1 in marks:
            ET.SubElement(lays[lay_i], "Effect", {"label": label, "startTime": str(t0), "endTime": str(t1)})
        for lay in lays:
            lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
        print(f"{name}: phrase {p0 / 1000:.2f}-{p1 / 1000:.2f}, {len(words)} words added")
    w.save()


if __name__ == "__main__":
    main()
