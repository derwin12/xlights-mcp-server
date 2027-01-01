"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - rebuild fixed.json (then `song_to_package --redo xsq`).

Whisper heard the sung verses well, but the remix's chopped hook as nonsense ('it's my way', 'play with me', "i'm going
to play with you": the chopped run-away lines). The spoken film sample over the intro (a man's voice, 0-31 s) is not
sung: dropped, so no face mouths it. Verse lines: genius.txt by line number, times from Whisper's matching words,
spread by letter count between them. Chops: one hook phrase per chop, on Whisper's times where it found them, else on
the Bars grid (rise: per bar then per half bar).
"""
import difflib
import json
import re
from pathlib import Path

W = Path("F:/ShowFolderAI/SongWork/Carly-Rae-Jepsen-Run-Away-With-Me")
lines = [x for x in (W / "genius.txt").read_text(encoding="utf-8").split("\n") if x.strip()]
old = [w for p in json.loads((W / "fixed.v0.json").read_text(encoding="utf-8")) for w in p["words"]]
# 95-155 s: Whisper on the clean vocal stem (words.stem95.json, user 2026-12-22: "around 2 mins the lyric matrix is
# way off") - the full-mix words had verse 2 ~4 s late and the drop 1 chops on the wrong beats
stem = [dict(w=w, s=a, e=b) for f in ("words.stem70.json", "words.stem95.json", "words.stem153.json")
        for a, b, w in json.loads((W / f).read_text(encoding="utf-8"))]
old = [w for w in old if not 70 <= w["s"] < 160.6] + [w for w in stem if w["s"] >= 72.5]
BAR = 1.932

# (genius line, first word, last word (None = to the end), start, end)
SPANS = [(6, 0, None, 50.19, 51.95), (7, 0, None, 52.21, 53.7), (8, 0, None, 54.26, 55.9), (9, 0, None, 55.99, 57.6),
         (10, 0, None, 58.10, 59.0), (11, 0, 5, 60.01, 61.95), (11, 5, None, 62.83, 65.6),
         (12, 0, None, 65.80, 67.4), (13, 0, None, 67.51, 69.1), (14, 0, None, 69.54, 71.4), (15, 0, None, 71.54, 73.0),
         (36, 0, None, 131.0, 132.7), (37, 0, None, 132.8, 134.4), (38, 0, None, 134.4, 136.4),
         (39, 0, None, 136.6, 138.2), (40, 0, None, 138.4, 139.4), (41, 0, 5, 139.8, 142.3),
         # rise 1 is Carly's pre-chorus solo, not chops (user: "the lyrics at 1min 20s is a mess ... just grab the solo part")
         (16, 0, None, 73.28, 74.4), (17, 0, None, 75.42, 77.9), (19, 0, None, 79.3, 81.6), (20, 0, None, 81.84, 85.4),
         (21, 0, None, 85.72, 89.3), (22, 0, 6, 89.66, 92.5),
         (43, 0, None, 144.6, 146.9), (44, 0, None, 147.1, 150.6), (45, 0, None, 151.1, 154.6), (46, 0, 6, 155.44, 160.6),
         # drop 2 at 2:47-2:55: too muffled to read words off - left silent (user)
         ]


def nm(w):
    return re.sub(r"[^a-z']", "", w.lower().replace("’", "'"))


out = []


def phrase(ws):
    ws = [dict(w=w, s=round(s, 3), e=round(e, 3), p=1.0) for w, s, e in ws]
    out.append(dict(start=ws[0]["s"], end=ws[-1]["e"], text=" ".join(w["w"] for w in ws), words=ws))


for n, i0, i1, a, b in SPANS:
    new = [x for x in re.sub(r"\(.*?\)|[\u200b\u200c\ufeff,?.!]", "", lines[n - 1]).replace("’", "'").split() if nm(x)]
    new = new[i0:i1]
    src = [w for w in old if a - 0.3 <= w["s"] < b + 0.2]
    sm = difflib.SequenceMatcher(None, [nm(w["w"]) for w in src], [nm(x) for x in new], autojunk=False)
    t = {0: a}
    for m in sm.get_matching_blocks():
        for k in range(m.size):
            t[m.b + k] = min(max(src[m.a + k]["s"], a), b - 0.1)
    t[len(new)] = b
    keys = sorted(t)
    st = []
    for i in range(len(new)):
        lo, hi = max(k for k in keys if k <= i), min(k for k in keys if k > i)
        L = [len(x) + 1 for x in new[lo:hi]]
        st.append(t[lo] + (t[hi] - t[lo]) * sum(L[: i - lo]) / sum(L))
    for i in range(1, len(st)):
        st[i] = max(st[i], st[i - 1] + 0.06)
    phrase([(w, st[i], min(st[i + 1] if i + 1 < len(st) else b, st[i] + 3.4)) for i, w in enumerate(new)])


def chop(words, t, dur):
    """One chopped hook phrase from t over dur seconds, words spread by letter count."""
    L = [len(x) + 1 for x in words]
    ts = [t + dur * sum(L[:i]) / sum(L) for i in range(len(words) + 1)]
    phrase([(w, ts[i], ts[i + 1]) for i, w in enumerate(words)])


LRA = ["let's", "run", "away"]
RAM = ["run", "away", "with", "me"]
# drop 1: the chops as the vocal stem has them - 'hey baby', 'I'll be your secret', 'run away with me'
HB, SEC = ["hey", "baby"], ["I'll", "be", "your", "secret"]
for t, d in ((97.1, 1.0), (100.8, 1.0), (104.7, 1.1), (111.3, 0.9), (112.9, 0.5), (116.0, 1.1), (118.7, 0.6), (122.7, 1.7)):
    chop(HB, t, d)
for t, d in ((102.0, 1.4), (106.7, 1.9), (117.2, 1.4), (119.8, 2.5)):
    chop(SEC, t, d)
chop(["slow", "down", "feel", "it"], 99.0, 1.4)
chop(RAM, 110.0, 1.2)
chop(RAM, 125.0, 1.9)
# drop 2 (164.7-191.6): the chopped "I'd run away with you", Whisper's hits, then on the bars
IRA = ["I'd", "run", "away", "with", "you"]
for t in (177.41, 179.91, 181.67, 183.35, 184.91):
    chop(IRA, t, 1.25)
for t in (185.90, 187.80, 189.73):
    chop(IRA, t, 1.4)
# last run (191.6-207.2): 'run away with me' twice per line
for t in (197.02, 198.61, 203.59, 205.97):
    chop(RAM, t, 1.1)
out.sort(key=lambda p: p["start"])
for a, b in zip(out, out[1:]):                       # no overlaps
    if a["end"] > b["start"]:
        a["words"][-1]["e"] = a["end"] = round(b["start"] - 0.02, 3)
(W / "fixed.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(len(out), "phrases", sum(len(p["words"]) for p in out), "words")
