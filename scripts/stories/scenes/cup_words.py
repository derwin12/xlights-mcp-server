"""'Cupid Shuffle' V2 - timing from the October build put on the song's fixed grid: cup_words.py OLD_fixed.json OUT_DIR

- hook lines ('down, down ...') drifted up to 1.1 s: each bar is one line of eight even syllables (checked on the vocal stem),
  so every hook bar gets its line on the eighths; two lines Whisper had missed come back that way
- the 'right' calls of refrain 4 sat about 0.8 s late: they follow refrain 5's pattern (the 'left' calls prove it)
Also writes beats.json, sections.json, cues.json (one male singer; 'all' in hooks and refrains) and the colour story.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402

src, out = Path(sys.argv[1]), Path(sys.argv[2])
norm = lambda w: re.sub(r"\W", "", w.lower())  # noqa: E731
ph = json.loads(src.read_text(encoding="utf-8"))
is_hook = lambda p: [norm(w["w"]) for w in p["words"]][:2] == ["down", "down"]  # noqa: E731
line = next([w["w"] for w in p["words"]] for p in ph if is_hook(p) and len(p["words"]) == 8)
hooks = [C.P[n] for n in ("hook1", "hook2", "hook3", "hook4")]
keep = []
for p in ph:
    if is_hook(p):
        continue
    if any(a - .3 < (p["start"] + p["end"]) / 2 < b - .3 for a, b in hooks):
        print(f"dropped inside a hook: {p['start']:.1f}-{p['end']:.1f} ({len(p['words'])} words)")
        continue
    keep.append(p)
E8 = C.BEAT / 2
for a, b in hooks:
    for n in range(round((b - a) / (4 * C.BEAT))):
        t = a + n * 4 * C.BEAT
        ws = [{"w": w, "s": round(t + i * E8, 3), "e": round(t + (i + .92) * E8, 3), "p": 1.0} for i, w in enumerate(line)]
        keep.append({"start": ws[0]["s"], "end": ws[-1]["e"], "text": " ".join(line), "words": ws})
keep.sort(key=lambda p: p["start"])


def rights(a):
    return [p for p in keep if a - 1 < p["start"] < a + 3 and any(norm(w["w"]) == "right" for w in p["words"])]


r4, r5 = rights(C.g(56)), rights(C.g(64))
w4, w5 = [w for p in r4 for w in p["words"]], [w for p in r5 for w in p["words"]]
print("refrain 4 / 5 right words", len(w4), len(w5))
if [norm(w["w"]) for w in w4] == [norm(w["w"]) for w in w5]:
    for x, y in zip(w4, w5):
        x["s"], x["e"] = round(y["s"] - 32 * C.BEAT, 3), round(y["e"] - 32 * C.BEAT, 3)
else:                                                          # same calls, other filler words: map by the 'right's
    t4 = [w["s"] for w in w4 if norm(w["w"]) == "right"]
    t5 = [w["s"] - 32 * C.BEAT for w in w5 if norm(w["w"]) == "right"]
    pts = [(w4[0]["s"], w5[0]["s"] - 32 * C.BEAT)] + list(zip(t4, t5)) + [(w4[-1]["e"], w5[-1]["e"] - 32 * C.BEAT)]

    def m(t):
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if t <= b:
                return round(u + (v - u) * (t - a) / max(.001, b - a), 3)
        return round(pts[-1][1], 3)
    for x in w4:
        x["s"], x["e"] = m(x["s"]), m(x["e"])
for p in keep:
    p["start"], p["end"] = p["words"][0]["s"], p["words"][-1]["e"]
for p, q in zip(keep, keep[1:]):                               # no phrase runs into the next
    for w in p["words"]:
        w["e"] = min(w["e"], q["start"] - .01)
    p["words"] = [w for w in p["words"] if w["e"] - w["s"] > .03]
    p["end"] = p["words"][-1]["e"] if p["words"] else p["start"]
keep = [p for p in keep if p["words"] and p["start"] < C.END - .3]
out.mkdir(parents=True, exist_ok=True)
(out / "fixed.json").write_text(json.dumps(keep), encoding="utf-8")
t0 = C.G0 - 37 * 4 * C.BEAT
n = int((C.END - t0) / C.BEAT)
(out / "beats.json").write_text(json.dumps([[round(t0 + i * C.BEAT, 3), i % 4 + 1] for i in range(n)]))
kind = {"int": ("intro", .3), "cro": ("verse", .5), "hoo": ("chorus", .8), "ver": ("verse", .55), "ref": ("chorus", .95), "bri": ("pre", .4), "out": ("outro", .8)}
(out / "sections.json").write_text(json.dumps([[a, b, *(("peak", 1.0) if nm == "hook4" else kind[nm[:3]])] for nm, (a, b) in C.PARTS]))
cues = [[a, "all" if nm in C.LOUD or nm == "crowd" else "male"] for nm, (a, _) in C.PARTS]
(out / "cues.json").write_text(json.dumps(cues))
H = lambda *cs: ["#%02X%02X%02X" % c for c in cs]  # noqa: E731
G, B, R, Y, V, M, W, L = C.GREEN, C.BLUE, C.RED, C.MUSTARD, C.VIOLET, C.MAGENTA, C.WHITE, C.LAMP
roles = ("outline", "trees", "arches", "stars", "topper", "icicles", "flood", "megatree")
story = {k: dict(zip(roles, map(lambda x: H(*x), v))) for k, v in {
    "verse": ((B, Y), (G, Y), (R, Y), (Y, W), (R, W), (B, W), (G, B), (G, B, Y)),
    "pre": ((B, V), (V, L), (B, L), (L, W), (V, W), (B, W), (V, B), (B, V, L)),
    "chorusA": ((G, W), (R, Y), (B, G), (Y, W), (G, W), (Y, W), (B, R), (R, G, B)),
    "chorusB": ((M, L), (V, B), (Y, M), (L, W), (M, W), (L, W), (V, M), (M, V, Y)),
    "peak": ((M, Y), (B, L), (V, Y), (W, M), (Y, W), (W, M), (M, B), (M, Y, B)),
    "outro": ((V, L), (M, L), (B, Y), (L, W), (M, W), (L, W), (V, M), (M, L, V))}.items()}
story["sparkle"] = {k: H(W if k in ("chorusA", "peak") else L if k in ("chorusB", "pre", "outro") else Y)[0] for k in ("verse", "pre", "chorusA", "chorusB", "peak", "outro")}
(out / "story.json").write_text(json.dumps(story, indent=1))
print(f"{len(keep)} phrases, {sum(len(p['words']) for p in keep)} words, {n} beats")
