"""Find when the drums really play in a song, and every kick, snare and cymbal hit, for drawn drummers and beat props.

    python drum_hits.py SONG.mp3 OUT.json [--parts 3]

Splits the song into overlapping parts, separates the drum stem of each in its own process (CPU: about 0.6 x the song's
length with 3 parts on 12 cores), then picks the onsets per band. OUT.json = {"kick": [s], "snare": [s], "cym": [s],
"on": [[from, to], ...]}; "on" = the kit is playing (> -36 dB, gaps up to 2 s closed).
Used by stories/scenes/dream_common.py (Dream On: the kit enters at 1:08 and is silent for the whole second verse).
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

PAD = 4.0                                    # seconds of context on each side of a part, cut off again


def separate(wav, a, b, out, threads):
    import soundfile as sf
    import torch
    from demucs.apply import apply_model
    from demucs.pretrained import get_model
    torch.set_num_threads(threads)
    x, sr = sf.read(wav, dtype="float32")
    mean, std = x.mean(), x.std()
    i0, i1 = int(max(0, a - PAD) * sr), int(min(len(x) / sr, b + PAD) * sr)
    m = get_model("htdemucs").eval()
    with torch.no_grad():
        o = apply_model(m, (torch.from_numpy(x[i0:i1].T.copy())[None] - mean) / std, shifts=0, split=True, overlap=0.1)[0]
    d = (o[m.sources.index("drums")] * std + mean).numpy().mean(0)
    np.save(out, d[int(a * sr) - i0: min(int(b * sr), len(x)) - i0])


def hits(y, sr):
    from scipy.signal import find_peaks, stft
    hop = 220
    f, t, z = stft(y, sr, nperseg=1024, noverlap=1024 - hop)
    mag, out = np.abs(z), {}
    for name, lo, hi, thr, gap in (("kick", 35, 110, .16, .16), ("snare", 200, 2500, .2, .16), ("cym", 6000, 10500, .35, .6)):
        e = mag[(f >= lo) & (f < hi)].sum(0)
        rise = np.maximum(0, e - np.roll(e, 3))
        rise[:3] = 0
        p, _ = find_peaks(rise, height=thr * np.percentile(rise, 99.5), distance=int(gap * sr / hop))
        out[name] = [round(float(t[i]), 3) for i in p]
    spans = []
    for i in range(len(y) // sr):
        if 20 * np.log10(np.sqrt((y[i * sr:(i + 1) * sr] ** 2).mean()) + 1e-6) > -36:
            if spans and i - spans[-1][1] <= 2:
                spans[-1][1] = i + 1
            else:
                spans.append([i, i + 1])
    out["on"] = [s for s in spans if s[1] - s[0] >= 2]
    return out


def main():
    if sys.argv[1] == "--part":
        return separate(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5], int(sys.argv[6]))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("song", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--parts", type=int, default=3)
    a = ap.parse_args()
    import soundfile as sf
    from scipy.signal import resample_poly
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "full.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a.song), "-ar", "44100", "-ac", "2", str(wav)], check=True)
        dur = sf.info(wav).duration
        cut = np.linspace(0, dur, a.parts + 1)
        threads = max(1, (os.cpu_count() or 4) // (a.parts + 1))
        jobs = [subprocess.Popen([sys.executable, __file__, "--part", str(wav), str(p), str(q), f"{td}/{k}.npy", str(threads)])
                for k, (p, q) in enumerate(zip(cut, cut[1:]))]
        if any([j.wait() for j in jobs]):
            sys.exit("stem separation failed")
        y = np.concatenate([np.load(f"{td}/{k}.npy") for k in range(a.parts)])
    out = hits(resample_poly(y, 1, 2), 22050)
    a.out.write_text(json.dumps(out))
    print({k: len(v) for k, v in out.items() if k != "on"}, "playing", out["on"])


if __name__ == "__main__":
    main()
