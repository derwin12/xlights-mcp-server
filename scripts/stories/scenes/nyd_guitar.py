"""U2 'New Year's Day' - the picks of the guitar solo (178.05-215.92 s): python nyd_guitar.py SONG.mp3 OUT.json

Separates the solo in two halves at the same time (demucs htdemucs, 'other' stem), finds the picked notes and writes
[[seconds, place of the pitch 0..1, strength 0..1], ...]. Read by nyd_common.picks()."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

A, MID, B = 176.0, 197.0, 218.0


def part(wav, a, b, out):
    import soundfile as sf
    import torch
    from demucs.apply import apply_model
    from demucs.pretrained import get_model
    torch.set_num_threads(4)
    x, sr = sf.read(wav, dtype="float32")
    m, s, i0 = x.mean(), x.std(), int((a - 3) * sr)
    net = get_model("htdemucs").eval()
    with torch.no_grad():
        o = apply_model(net, (torch.from_numpy(x[i0:int((b + 3) * sr)].T.copy())[None] - m) / s, shifts=0, split=True, overlap=.1)[0]
    np.save(out, (o[net.sources.index("other")] * s + m).numpy().mean(0)[3 * sr:3 * sr + int((b - a) * sr)])


def main(song, out):
    import librosa
    with tempfile.TemporaryDirectory() as td:
        wav = f"{td}/full.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", song, "-ar", "44100", "-ac", "2", wav], check=True)
        jobs = [subprocess.Popen([sys.executable, __file__, "--part", wav, str(p), str(q), f"{td}/{k}.npy"]) for k, (p, q) in enumerate(((A, MID), (MID, B)))]
        if any([j.wait() for j in jobs]):
            sys.exit("stem separation failed")
        y = np.concatenate([np.load(f"{td}/{k}.npy") for k in (0, 1)])
    sr, hop = 22050, 512
    y = librosa.resample(y, orig_sr=44100, target_sr=sr)
    on = [x + A for x in librosa.onset.onset_detect(y=y, sr=sr, hop_length=hop, units="time", delta=.05)]
    cq = np.abs(librosa.cqt(y, sr=sr, hop_length=hop, fmin=librosa.midi_to_hz(54), n_bins=36))
    tc, env = A + np.arange(cq.shape[1]) * hop / sr, librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    raw = []
    for x in (x for x in on if 178.0 <= x < 215.8):
        c = cq[:, (tc >= x + .02) & (tc < x + .16)].mean(1) * np.linspace(.6, 1.5, 36)           # the lead sits on the high strings
        i = int(round((x - A) * sr / hop))
        raw.append((float(x), int(c.argmax()), float(env[max(0, i - 1):i + 3].max())))
    lo, hi = np.percentile([r[1] for r in raw], [4, 96])
    top = np.percentile([r[2] for r in raw], 90)
    res = [[round(a, 3), round(float(np.clip((b - lo) / (hi - lo), 0, 1)), 2), round(min(1., c / top), 2)] for a, b, c in raw]
    Path(out).write_text(json.dumps(res))
    print(f"guitar: {len(res)} picks")


if sys.argv[1] == "--part":
    part(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
else:
    main(*sys.argv[1:3])
