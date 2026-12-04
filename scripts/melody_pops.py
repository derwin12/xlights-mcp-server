"""Pops for an instrumental from its melody stem: one 'pop' per melody note, snapped to the eighth-note grid
(EON 'Popcorn' remix, user: "when do the pop words show - they seem somewhat random" - onsets of the full mix
missed most of the tune in the drops and caught pads/risers elsewhere).

    python scripts/melody_pops.py STEM.wav BEATS_FROM.xsq OUT_fixed.json [--from 3] [--to 255] [--rel 0.55]

STEM = demucs htdemucs 'other' (the lead synth). The grid comes from the sequence's 'Beats' timing track (8ths =
each beat and its midpoint). A slot gets a pop when a stem onset lands within 60 ms of it and its strength is at
least --rel x the 80th percentile of all the stem's onsets (one bar for the whole song: the drops' notes are
the strong ones, pads in the breaks fall under it), and the stem is audible there. Words are grouped into phrases at rests (> 0.6 s) or every 8 notes, in fixed.json form
(phrases of {"w": "pop", "s", "e"}), ready for song_to_package --redo xsq. Backs OUT up as .prepops.
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import librosa
import numpy as np


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stem")
    ap.add_argument("xsq")
    ap.add_argument("out", type=Path)
    ap.add_argument("--from", dest="t0", type=float, default=3.0)
    ap.add_argument("--to", dest="t1", type=float, default=1e9)
    ap.add_argument("--rel", type=float, default=0.55)
    a = ap.parse_args()

    r = ET.parse(a.xsq).getroot()
    beats = next(np.array([int(x.get("startTime")) / 1000 for x in e.iter("Effect")])
                 for e in r.iter("Element") if e.get("type") == "timing" and e.get("name") == "Beats"
                 and any(True for _ in e.iter("Effect")))
    grid = np.concatenate([[b, b + d / 2] for b, d in zip(beats[:-1], np.diff(beats))])

    y, sr = librosa.load(a.stem, sr=22050)
    hop = 256
    env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    on = librosa.onset.onset_detect(onset_envelope=env, sr=sr, hop_length=hop, units="time")
    st = env[librosa.time_to_frames(on, sr=sr, hop_length=hop)]
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    loud = 20 * np.log10(rms + 1e-9)

    ref = np.percentile(st[(on >= a.t0) & (on <= a.t1)], 80)
    pops = []
    for g in grid:
        if not (a.t0 <= g <= a.t1):
            continue
        near = np.abs(on - g) < 0.06
        if not near.any():
            continue
        if st[near].max() < a.rel * ref:
            continue
        f = librosa.time_to_frames(g, sr=sr, hop_length=hop)
        if loud[f:f + 8].max() < -38:
            continue
        pops.append(float(g))

    phrases, cur = [], []
    for t in pops:
        if cur and (t - cur[-1] > 0.6 or len(cur) >= 8):
            phrases.append(cur)
            cur = []
        cur.append(t)
    if cur:
        phrases.append(cur)
    out = []
    for p in phrases:
        ws = []
        for i, t in enumerate(p):
            e = min(t + 0.18, p[i + 1] - 0.03) if i + 1 < len(p) else t + 0.2
            ws.append({"w": "pop", "s": round(t, 3), "e": round(e, 3), "p": 1.0})
        out.append({"start": ws[0]["s"], "end": ws[-1]["e"], "text": " ".join("pop" for _ in ws), "words": ws})
    if a.out.exists():
        shutil.copy(a.out, a.out.with_name(a.out.name + ".prepops"))
    a.out.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"{len(pops)} pops in {len(out)} phrases")


if __name__ == "__main__":
    main()
