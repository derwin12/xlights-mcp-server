"""Carly Rae Jepsen 'Run Away With Me (Avello Remix)' - the bulbs' own timing tracks.

"Lyrics - Hooks": the "Lyrics" track's phrases / words / phonemes inside the chopped-hook spans only (drop 1,
drop 2 and the last run; rise 1 is her solo). User 2026-12-22: one singing bulb (Bulb Yellow) plus Nelly Gnome while
Carly sings solo; Bulb Red sings this track, so it joins only on the hook.

"Lyrics - Talk Blue" / "Lyrics - Talk Green": the hook track plus the spoken film sample that opens the remix
(0-31 s), split between its two voices (user: "have 2 singing bulbs do that talking"; not on the lyric matrix).
The words are Whisper on the vocal stem (SongWork/<name>/intro_talk.json); the lower voice giving the advice ->
Bulb Blue, the voice answering -> Bulb Green.

    python stories/scenes/rawm_hook_track.py SEQ.xsq
"""
import copy
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import rawm_common as C  # noqa: E402
from song_to_singing_props import word_phonemes  # noqa: E402

NAME = "Lyrics - Hooks"
SPANS = [(C.P["drop1"][0], C.P["drop1"][1]),   # rise 1 is her solo (user)
         (C.P["drop2"][0], C.P["lastrun"][1])]
TALK = Path("F:/ShowFolderAI/SongWork/Carly-Rae-Jepsen-Run-Away-With-Me/intro_talk.json")
# the intro's lines by start time: who says it (the advice: Blue; the answers: Green)
VOICE = {2.76: "Blue", 7.74: "Blue", 9.88: "Blue", 16.6: "Blue", 19.06: "Green", 21.3: "Green", 22.08: "Green",
         29.12: "Blue"}


def ms(t):
    return str(round(t * 40) * 25)


def talk_layers(voice):
    """phrase / word / phoneme effects for one voice's intro lines."""
    ph, wd, pn = [], [], []
    for line in json.loads(TALK.read_text(encoding="utf-8")):
        if VOICE.get(round(line["s"], 2)) != voice:
            continue
        ws = [tuple(w) for w in line["words"]]
        for i, (a, b, w) in enumerate(ws):                       # no zero-length / overlapping words
            if i + 1 < len(ws):
                b = max(min(b, ws[i + 1][0]), a + 0.1)
            else:
                b = max(b, a + 0.15)
            ws[i] = (a, b, w)
        for i in range(1, len(ws)):                              # a word pushed on keeps the next one after it
            if ws[i][0] < ws[i - 1][1]:
                ws[i] = (ws[i - 1][1], max(ws[i][1], ws[i - 1][1] + 0.1), ws[i][2])
        ph.append((ws[0][0], ws[-1][1], " ".join(w for _, _, w in ws)))
        for a, b, w in ws:
            if round(a * 40) >= round(b * 40):
                continue
            wd.append((a, b, w.strip(",.?!").upper()))
            parts = word_phonemes(w)
            tot = sum(k for _, k in parts)
            t = a
            for code, k in parts:
                u = t + (b - a) * k / tot
                if round(u * 40) > round(t * 40):
                    pn.append((t, u, code))
                t = u
    return ph, wd, pn


def add_track(r, src_el, src_de, name, extra=None, after=None):
    ee, de = r.find("ElementEffects"), r.find("DisplayElements")
    for parent in (ee, de):
        for el in list(parent):
            if el.get("name") == name:
                parent.remove(el)
    new = copy.deepcopy(src_el)
    new.set("name", name)
    if extra:
        for L, items in zip(new.findall("EffectLayer"), extra):
            for a, b, label in items:
                ET.SubElement(L, "Effect", label=label, startTime=ms(a), endTime=ms(b))
            L[:] = sorted(L, key=lambda e: int(e.get("startTime")))
    ee.insert(list(ee).index(after if after is not None else src_el) + 1, new)
    d1 = copy.deepcopy(src_de)
    d1.set("name", name)
    de.insert(list(de).index(src_de) + 1, d1)
    return new, d1


p = Path(sys.argv[1])
tree = ET.parse(p)
r = tree.getroot()
ee = r.find("ElementEffects")
src = next(el for el in ee if el.get("type") == "timing" and el.get("name") == "Lyrics")
hooks = copy.deepcopy(src)
for L in hooks.findall("EffectLayer"):
    for e in list(L):
        t = int(e.get("startTime")) / 1000
        if not any(a - 0.05 <= t < b for a, b in SPANS):
            L.remove(e)
d0 = next(el for el in r.find("DisplayElements") if el.get("name") == "Lyrics")
h_el, h_de = add_track(r, hooks, d0, NAME, after=src)
print(f"{NAME}: phrases / words / phonemes {[len(L) for L in h_el.findall('EffectLayer')]}")
prev_el, prev_de = h_el, h_de
for v in ("Blue", "Green"):
    base = copy.deepcopy(h_el)
    prev_el, prev_de = add_track(r, base, prev_de, f"Lyrics - Talk {v}", talk_layers(v), after=prev_el)
    print(f"Lyrics - Talk {v}: {[len(L) for L in prev_el.findall('EffectLayer')]}")
tree.write(p, encoding="UTF-8", xml_declaration=True)
