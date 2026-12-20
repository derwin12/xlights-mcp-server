"""Aerosmith 'Dream On' - rebuild words.json: the lyric lines come from SongWork/<name>/genius.txt (by line number),
the times from Whisper's words where they match, spread by letter count between them. The title waves (3:01-3:35) are
timed by hand on the vocal stem. Run once before `song_to_package --redo fix` (the aligner then refines the times)."""
import difflib
import json
import re
from pathlib import Path

W = Path("F:/ShowFolderAI/SongWork/Aerosmith-Dream-On")
lines = [x for x in (W / "genius.txt").read_text(encoding="utf-8").split("\n") if x.strip()]
# (line number in genius.txt, start, end)
SPANS = [(6, 37.65, 42.6), (7, 43.2, 49.6), (8, 51.42, 54.9), (9, 56.4, 60.9), (10, 62.36, 64.9), (11, 65.2, 70.4),
         (13, 73.49, 77.2), (14, 77.3, 80.3), (15, 80.5, 83.4), (16, 83.6, 87.4), (18, 99.61, 104.6), (19, 105.99, 110.8),
         (20, 113.32, 115.2), (21, 118.44, 123.2)]
CH = [(23, 123.99, 126.7), (24, 126.75, 129.9), (25, 130.1, 132.9), (26, 133.0, 136.4)]
SPANS += CH + [(29, 163.54, 166.2), (30, 166.3, 169.4), (31, 169.6, 172.4), (32, 172.5, 176.8)]
SPANS += [(23, 222.97, 225.45), (24, 225.49, 228.6), (25, 228.91, 231.3), (26, 231.38, 234.6),
          (23, 234.74, 237.15), (24, 237.27, 240.4), (25, 240.6, 243.1), (26, 243.2, 246.7)]
HAND = [(181.72, 182.30, 182.95), (183.30, 183.80, 184.40), (184.80, 185.15, 185.75),
        (193.70, 194.15, 194.80), (195.20, 195.55, 196.25), (196.70, 197.05, 197.60),
        (205.20, 205.75, 206.50), (206.75, 207.20, 208.00), (208.30, 208.72, 209.30), (209.82, 210.15, 210.85),
        (211.25, 211.65, 212.35), (212.75, 213.05, 213.75), (214.15, 214.45, 214.95)]


def nm(w):
    return re.sub(r"[^a-z']", "", w.lower().replace("’", "'"))


old = [w for p in json.loads((W / "fixed.v0.json").read_text(encoding="utf-8")) for w in p["words"]]
out = []


def phrase(ws):
    ws = [dict(w=w, s=round(s, 2), e=round(e, 2), p=1.0) for w, s, e in ws]
    out.append(dict(start=ws[0]["s"], end=ws[-1]["e"], text=" ".join(w["w"] for w in ws), words=ws))


for n, a, b in SPANS:
    new = [x for x in re.sub(r"[\u200b\u200c\ufeff,?.!]", "", lines[n - 1]).replace("’", "'").split() if nm(x)]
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
    phrase([(w, st[i], min(st[i + 1] if i + 1 < len(st) else b, st[i] + 2.6)) for i, w in enumerate(new)])
for k, (s, m, e) in enumerate(HAND):
    phrase([("dream", s, m), ("on", m, e)])
TAIL = " ".join([nm(x) for x in lines[37 - 1].split() if nm(x)][2: 2 + 6])
for tail, s in ((TAIL, (185.88, 186.2, 186.42, 186.78, 187.15, 187.5, 188.75)),
                (TAIL, (197.66, 197.98, 198.28, 198.56, 198.9, 199.3, 199.95))):
    phrase([(w, s[i], s[i + 1]) for i, w in enumerate(tail.split())])
phrase([("ah", 215.45, 219.6)])
out.sort(key=lambda p: p["start"])
(W / "words.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(len(out), "phrases", sum(len(p["words"]) for p in out), "words")
