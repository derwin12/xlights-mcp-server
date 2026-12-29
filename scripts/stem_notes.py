"""The notes of a simple keyboard / guitar part, for drawn piano keys: python stem_notes.py STEM.wav OUT.json [--to 45]

STEM.wav = the "other" stem (demucs). Picks the onsets and the strongest pitch (harmonic sum) just after each one.
OUT.json = [[seconds, midi], ...]. Good for a picked riff (Dream On's intro: a key every 0.38 s); octaves can be off by one.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks, resample_poly, stft


def notes(y, sr, lo=48, hi=90):
    hop = 220
    f, _, z = stft(y, sr, nperseg=4096, noverlap=4096 - hop)
    mag = np.abs(z)
    _, t, z2 = stft(y, sr, nperseg=1024, noverlap=1024 - hop)
    m = np.log1p(200 * np.abs(z2))
    rise = np.maximum(0, m[:, 3:] - m[:, :-3]).sum(0)
    peaks, _ = find_peaks(rise, height=0.25 * np.percentile(rise, 99), distance=int(0.14 * sr / hop))
    out = []
    for x in t[peaks + 2]:
        k = int((x + 0.09) * sr / hop)
        if k + 6 > mag.shape[1]:
            continue
        sp = mag[:, k:k + 6].mean(1)
        best = max(range(lo, hi), key=lambda n: sum(
            sp[max(0, round(h * 440 * 2 ** ((n - 69) / 12) / f[1]) - 1):round(h * 440 * 2 ** ((n - 69) / 12) / f[1]) + 2].max() / h ** 0.5
            for h in (1, 2, 3)))
        out.append([round(float(x), 2), best])
    return out


if __name__ == "__main__":
    import soundfile as sf
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stem", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--to", type=float, default=45)
    a = ap.parse_args()
    x, sr = sf.read(a.stem)
    y = resample_poly(x.mean(1) if x.ndim > 1 else x, 1, sr // 22050)[: int(a.to * 22050)]
    n = notes(y, 22050)
    a.out.write_text(json.dumps(n))
    print(len(n), "notes", n[:8])
