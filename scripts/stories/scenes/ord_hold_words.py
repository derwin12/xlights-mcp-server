"""'Ordinary': hold every word before a gap for as long as the vocal stem stays within 18 dB of a typical word.
Run once after the base build's --redo fix, then --redo xsq. Edits fixed.json in place (fixed.json.prehold = before)."""
import json
import shutil
import sys
import wave

import numpy as np

D = sys.argv[1]
shutil.copy2(D + "/fixed.json", D + "/fixed.json.prehold")
F = json.load(open(D + "/fixed.json", encoding="utf-8"))
w = wave.open(D + "/song16k.wav")
y, sr = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float), w.getframerate()


def db(a, b):
    v = y[int(a * sr):max(int(b * sr), int(a * sr) + 160)]
    return 20 * np.log10(np.sqrt((v ** 2).mean()) + 1) if len(v) else 0.0


W = [(p, x) for p in F for x in p["words"]]
ref, n = np.percentile([db(x["s"], x["e"]) for _, x in W], 50), 0
for (p, a), b in zip(W, [x for _, x in W[1:]] + [{"s": 183.5}]):
    if b["s"] - a["e"] <= .35:
        continue
    t = a["e"]
    while t + .1 < b["s"] - .05 and db(t, t + .1) > ref - 18:
        t += .1
    if t - a["e"] > .25:
        a["e"], n = round(t, 3), n + 1
        p["end"] = max(p["end"], a["e"])
json.dump(F, open(D + "/fixed.json", "w", encoding="utf-8"), indent=1)
print(f"{n} words held longer")
