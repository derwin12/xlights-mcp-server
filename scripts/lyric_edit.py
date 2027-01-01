"""Fix sung words after the sequence is built: scrub a word, or hold a word longer (a sung-out last note).

    python scripts/lyric_edit.py SEQ.xsq [SEQ2.xsq ...] --scrub bullshit --hold zero=2.7 [--json SongWork/x/fixed.json ...]
    python scripts/lyric_edit.py SEQ.xsq --merge "some more=someone"

--scrub WORD (every occurrence): removes the word and its phonemes from every lyric timing track (so faces stay shut
while radio_edit.py mutes it), drops it from phrase labels, and deletes Text effects showing it (Lyrics Matrix / TV);
blanks leftover EffectDB text so no trace stays in the file.
--hold WORD=SECONDS (last occurrence only; WORD@T=SECONDS = the occurrence nearest T seconds): word, phrase and final phoneme end at start + SECONDS, and the Text effect
showing that word is stretched to match (up to the next text). WORD=SECONDS* holds EVERY occurrence (Friends In Low
Places: each 'okay' is sung out for ~3 s, the aligner gave it 0.3 s).
--merge "A B=AB": a word Whisper split in two (Fast Car's "someone" heard as "some more"): every place the two words
follow each other becomes one word AB (word layer, phrase labels), and the Text effects showing them become one
showing AB over both spans. Phonemes are left as they were.
--json: also edits SongWork words.json / fixed.json so a rebuild keeps the fix. Each file is backed up as .prelyricfix.
"""
import argparse
import json
import re
import shutil
import xml.etree.ElementTree as ET


def norm(w):
    return re.sub(r"[^a-z']", "", w.lower())


def merge_xsq(r, db, tracks, merges, report):
    for pair, new in merges:
        w1, w2 = pair
        spans = []
        for el in tracks:
            ls = el.findall("EffectLayer")
            words = sorted(ls[1], key=lambda e: int(e.get("startTime")))
            for x, y in zip(words, words[1:]):
                if norm(x.get("label") or "") == w1 and norm(y.get("label") or "") == w2 and                         int(y.get("startTime")) - int(x.get("endTime")) < 400 and y in list(ls[1]):
                    spans.append((int(x.get("startTime")), int(y.get("startTime")), int(y.get("endTime"))))
                    x.set("label", new)
                    x.set("endTime", y.get("endTime"))
                    ls[1].remove(y)
            for e in ls[0]:
                lab = e.get("label") or ""
                e.set("label", re.sub(rf"{w1}\s+{w2}", new, lab, flags=re.I))
        starts = {s for s, _, _ in spans}
        seconds = {(s2, e2) for _, s2, e2 in spans}
        for el in r.find("ElementEffects"):
            for lay in el.iter("EffectLayer"):
                for e in list(lay):
                    if e.get("name") != "Text" or e.get("ref") is None:
                        continue
                    st = db[int(e.get("ref"))].text or ""
                    m = re.search(r"E_TEXTCTRL_Text=([^,]*)", st)
                    if not m:
                        continue
                    t0 = int(e.get("startTime"))
                    if norm(m.group(1)) == w1 and any(abs(t0 - s) < 120 for s in starts):
                        txt = new.upper() if m.group(1).isupper() else new
                        ns = st.replace(f"E_TEXTCTRL_Text={m.group(1)},", f"E_TEXTCTRL_Text={txt},")
                        edb = r.find("EffectDB")
                        ET.SubElement(edb, "Effect").text = ns
                        db.append(edb[-1])
                        e.set("ref", str(len(edb) - 1))
                        e2 = min(((s2, e2) for s2, e2 in seconds if 0 < s2 - t0 < 1500), default=(0, None))[1]
                        if e2:
                            e.set("endTime", str(max(int(e.get("endTime")), e2)))
                    elif norm(m.group(1)) == w2 and any(abs(t0 - s2) < 120 for s2, _ in seconds):
                        lay.remove(e)
        report.append(f"merged '{w1} {w2}' -> '{new}' at {sorted(starts)}")


def hold_one(r, db, tracks, word, last, new_end, report):
    """One sung-out word at `last` ms: word, phrase and final phoneme end at new_end; its Text effects stretch too."""
    for el in tracks:
        for lay in el.findall("EffectLayer"):
            cand = [e for e in lay if int(e.get("startTime")) <= last + 60 < int(e.get("endTime")) + 60
                    or (int(e.get("startTime")) >= last - 10 and int(e.get("endTime")) <= last + 1500)]
            if cand:
                e = max(cand, key=lambda x: int(x.get("endTime")))
                if int(e.get("endTime")) < new_end and not any(int(x.get("startTime")) >= int(e.get("endTime"))
                                                                and int(x.get("startTime")) < new_end for x in lay):
                    e.set("endTime", str(new_end))
    for el in r.find("ElementEffects"):
        for lay in el.iter("EffectLayer"):
            for e in lay:
                if e.get("name") == "Text" and e.get("ref") is not None and abs(int(e.get("startTime")) - last) < 80:
                    m = re.search(r"E_TEXTCTRL_Text=([^,]*)", db[int(e.get("ref"))].text or "")
                    if m and norm(m.group(1)) == word:
                        nxt = [int(x.get("startTime")) for x in lay if int(x.get("startTime")) > int(e.get("startTime"))]
                        e.set("endTime", str(min([new_end] + nxt)))
                        report.append(f"held {word.upper()} text on {el.get('name')}")
    report.append(f"held last '{word}' {last} -> {new_end}")


def edit_xsq(p, scrub, hold, merges=()):
    shutil.copyfile(p, p + ".prelyricfix")
    tree = ET.parse(p)
    r = tree.getroot()
    db = list(r.find("EffectDB"))
    tracks = [el for el in r.find("ElementEffects") if el.get("type") == "timing" and len(el.findall("EffectLayer")) >= 2]
    report = []
    merge_xsq(r, db, tracks, merges, report)
    for word in scrub:
        spans = {(int(e.get("startTime")), int(e.get("endTime"))) for el in tracks for e in el.findall("EffectLayer")[1]
                 if norm(e.get("label") or "") == word}
        for el in tracks:
            ls = el.findall("EffectLayer")
            for e in list(ls[0]):
                lab = e.get("label") or ""
                if re.search(rf"\b{word}\b", lab, re.I):
                    e.set("label", re.sub(rf"\s*\b{word}\b", "", lab, flags=re.I).strip())
            for lay in ls[1:]:
                for e in list(lay):
                    a, b = int(e.get("startTime")), int(e.get("endTime"))
                    if any(s0 - 30 <= a and b <= s1 + 30 for s0, s1 in spans):
                        lay.remove(e)
        for el in r.find("ElementEffects"):
            for lay in el.iter("EffectLayer"):
                for e in list(lay):
                    if e.get("name") == "Text" and e.get("ref") is not None:
                        m = re.search(r"E_TEXTCTRL_Text=([^,]*)", db[int(e.get("ref"))].text or "")
                        if m and norm(m.group(1)) == word:
                            lay.remove(e)
                            report.append(f"removed text on {el.get('name')}")
        for e in db:
            if e.text and re.search(rf"E_TEXTCTRL_Text={word},", e.text, re.I):
                e.text = re.sub(rf"E_TEXTCTRL_Text={word},", "E_TEXTCTRL_Text=,", e.text, flags=re.I)
        report.append(f"scrubbed '{word}' at {sorted(spans)}")
    for word, secs, every, at in hold:
        starts = sorted({int(e.get("startTime")) for el in tracks for e in el.findall("EffectLayer")[1]
                         if norm(e.get("label") or "") == word})
        if at is not None and starts:
            starts = [min(starts, key=lambda t: abs(t - at * 1000))]
        for last in (starts if every else starts[-1:]):
            hold_one(r, db, tracks, word, last, last + int(secs * 1000), report)
    ET.indent(tree, space="    ")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(p, report)


def edit_json(p, scrub, hold, merges=()):
    shutil.copyfile(p, p + ".prelyricfix")
    d = json.load(open(p, encoding="utf-8"))
    for (w1, w2), new in merges:
        for ph in d:
            ws, out, i = ph["words"], [], 0
            while i < len(ws):
                if i + 1 < len(ws) and norm(ws[i]["w"]) == w1 and norm(ws[i + 1]["w"]) == w2:
                    out.append(dict(ws[i], w=new, e=ws[i + 1]["e"]))
                    i += 2
                else:
                    out.append(ws[i])
                    i += 1
            ph["words"] = out
            if "text" in ph:
                ph["text"] = re.sub(rf"{w1}\s+{w2}", new, ph["text"], flags=re.I)
    for ph in d:
        ws = [w for w in ph["words"] if norm(w["w"]) not in scrub]
        if len(ws) != len(ph["words"]):
            ph["words"] = ws
            if "text" in ph:
                for word in scrub:
                    ph["text"] = re.sub(rf"\s*\b{word}\b", "", ph["text"], flags=re.I).strip()
            if ws and "end" in ph:
                ph["end"] = ws[-1]["e"]
    for word, secs, every, at in hold:
        hits = [(ph, w) for ph in d for w in ph["words"] if norm(w["w"]) == word]
        if at is not None and hits:
            hits = [min(hits, key=lambda h: abs(h[1]["s"] - at))]
        for ph, w in (hits if every else hits[-1:]):
            w["e"] = max(w["e"], w["s"] + secs)
            if "end" in ph:
                ph["end"] = max(ph["end"], w["e"])
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(p, "ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", nargs="+")
    ap.add_argument("--scrub", action="append", default=[])
    ap.add_argument("--hold", action="append", default=[], help="WORD=SECONDS")
    ap.add_argument("--json", action="append", default=[])
    ap.add_argument("--merge", action="append", default=[], help='"A B=AB"')
    a = ap.parse_args()
    merges = [(tuple(norm(x) for x in m.split("=")[0].split()), m.split("=")[1].strip()) for m in a.merge]
    scrub = [norm(w) for w in a.scrub]
    hold = [(norm(h.split("=")[0].split("@")[0]), float(h.split("=")[1].rstrip("*")), h.endswith("*"),
             float(h.split("=")[0].split("@")[1]) if "@" in h.split("=")[0] else None) for h in a.hold]
    for p in a.xsq:
        edit_xsq(p, scrub, hold, merges)
    for p in a.json:
        edit_json(p, scrub, hold, merges)


if __name__ == "__main__":
    main()
