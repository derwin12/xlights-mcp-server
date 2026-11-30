"""Fix sung words after the sequence is built: scrub a word, or hold a word longer (a sung-out last note).

    python scripts/lyric_edit.py SEQ.xsq [SEQ2.xsq ...] --scrub bullshit --hold zero=2.7 [--json SongWork/x/fixed.json ...]

--scrub WORD (every occurrence): removes the word and its phonemes from every lyric timing track (so faces stay shut
while radio_edit.py mutes it), drops it from phrase labels, and deletes Text effects showing it (Lyrics Matrix / TV);
blanks leftover EffectDB text so no trace stays in the file.
--hold WORD=SECONDS (last occurrence only): word, phrase and final phoneme end at start + SECONDS, and the Text effect
showing that word is stretched to match (up to the next text).
--json: also edits SongWork words.json / fixed.json so a rebuild keeps the fix. Each file is backed up as .prelyricfix.
"""
import argparse
import json
import re
import shutil
import xml.etree.ElementTree as ET


def norm(w):
    return re.sub(r"[^a-z']", "", w.lower())


def edit_xsq(p, scrub, hold):
    shutil.copyfile(p, p + ".prelyricfix")
    tree = ET.parse(p)
    r = tree.getroot()
    db = list(r.find("EffectDB"))
    tracks = [el for el in r.find("ElementEffects") if el.get("type") == "timing" and len(el.findall("EffectLayer")) >= 2]
    report = []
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
    for word, secs in hold:
        starts = [int(e.get("startTime")) for el in tracks for e in el.findall("EffectLayer")[1]
                  if norm(e.get("label") or "") == word]
        if not starts:
            continue
        last = max(starts)
        new_end = last + int(secs * 1000)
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
    ET.indent(tree, space="    ")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(p, report)


def edit_json(p, scrub, hold):
    shutil.copyfile(p, p + ".prelyricfix")
    d = json.load(open(p, encoding="utf-8"))
    for ph in d:
        ws = [w for w in ph["words"] if norm(w["w"]) not in scrub]
        if len(ws) != len(ph["words"]):
            ph["words"] = ws
            if "text" in ph:
                for word in scrub:
                    ph["text"] = re.sub(rf"\s*\b{word}\b", "", ph["text"], flags=re.I).strip()
            if ws and "end" in ph:
                ph["end"] = ws[-1]["e"]
    for word, secs in hold:
        hits = [(ph, w) for ph in d for w in ph["words"] if norm(w["w"]) == word]
        if hits:
            ph, w = hits[-1]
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
    a = ap.parse_args()
    scrub = [norm(w) for w in a.scrub]
    hold = [(norm(h.split("=")[0]), float(h.split("=")[1])) for h in a.hold]
    for p in a.xsq:
        edit_xsq(p, scrub, hold)
    for p in a.json:
        edit_json(p, scrub, hold)


if __name__ == "__main__":
    main()
