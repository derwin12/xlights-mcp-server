"""Radio edit: remove the vocal (only) for short spans of a song - e.g. a swear word - keeping the music under it.

    python scripts/radio_edit.py SONG.mp3 --cut 219.25-220.20 [--cut A-B ...] [--fade 0.03]

demucs (htdemucs) separates ~10 s around each span; inside the span the mix is replaced by the music-only stems with
short crossfades. Find the span from the lyric track's word times, then tighten it on the vocal energy (the script prints
it around each cut). The original is kept as SONG.explicit.mp3 (never overwritten); re-runs start from that file.
demucs' own file writer needs torchcodec, so the model is called directly and written with soundfile.
"""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf


def stems(x, sr):
    import torch
    from demucs.apply import apply_model
    from demucs.pretrained import get_model
    m = get_model("htdemucs")
    m.eval()
    wav = torch.from_numpy(x.T.copy())[None]
    ref = wav.mean(0).mean(0)
    with torch.no_grad():
        out = apply_model(m, (wav - ref.mean()) / ref.std(), shifts=1, split=True, overlap=0.25)[0]
    out = out * ref.std() + ref.mean()
    src = dict(zip(m.sources, out))
    return sum(v for k, v in src.items() if k != "vocals").numpy().T, src["vocals"].numpy().T


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mp3", type=Path)
    ap.add_argument("--cut", action="append", required=True, help="start-end seconds")
    ap.add_argument("--fade", type=float, default=0.03)
    a = ap.parse_args()
    orig = a.mp3.with_name(a.mp3.stem + ".explicit" + a.mp3.suffix)
    if not orig.exists():
        shutil.copyfile(a.mp3, orig)
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "full.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(orig), "-ar", "44100", "-ac", "2", str(wav)], check=True)
        x, sr = sf.read(wav, dtype="float32")
        y = x.copy()
        for c in a.cut:
            s0, s1 = (float(v) for v in c.split("-"))
            w0, w1 = max(0.0, s0 - 5), min(len(x) / sr, s1 + 5)
            seg = x[int(w0 * sr):int(w1 * sr)]
            music, voc = stems(seg, sr)
            env = np.sqrt(np.convolve(voc.mean(1) ** 2, np.ones(int(0.05 * sr)) / int(0.05 * sr), "same"))
            print(f"cut {s0:.2f}-{s1:.2f}: vocal level around it (every 0.1 s from {s0 - 0.5:.1f}):")
            print("  " + " ".join(f"{env[int((t - w0) * sr)]:.2f}" for t in np.arange(s0 - 0.5, s1 + 0.5, 0.1)))
            ia, n, ja, nf = int(round(s0 * sr)), int(round((s1 - s0) * sr)), int(round((s0 - w0) * sr)), int(a.fade * sr)
            wgt = np.ones(n, dtype="float32")
            wgt[:nf] = np.linspace(0, 1, nf)
            wgt[-nf:] = np.linspace(1, 0, nf)
            y[ia:ia + n] = x[ia:ia + n] * (1 - wgt[:, None]) + music[ja:ja + n] * wgt[:, None]
        clean = Path(td) / "clean.wav"
        sf.write(clean, y, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(clean), "-c:a", "libmp3lame", "-q:a", "2", str(a.mp3)],
                       check=True)
    print(f"wrote {a.mp3} (original kept as {orig.name})")


if __name__ == "__main__":
    main()
