"""Split a song's "Lyrics" timing track into "Lyrics - Lead" and "Lyrics - Backing" (user 2026-12-11, Boney M 'Rivers
of Babylon': "do we have the singing bulbs set up to sing background vs main singer").

    python scripts/split_lead_backing.py SEQ.xsq --json SongWork/<name>/fixed.json --genius SongWork/<name>/genius.txt \
        [--hums "mmm,hmm,ahh,ooh"] [--both "20.4-53.4;141.5-158.5;175-191.4"]

A phrase is BACKING only when it matches a parenthesised Genius line (the call-backs) or is all hums ("mmm", "ahh").
Phrases inside --both spans (hooks / hums the whole group sings) go on both tracks, backing-only ones too; every
other phrase is LEAD.
Phrase, word and phoneme layers are copied by phrase span. Then point the faces at them, e.g. the lead singer's
gnome + one bulb on "Lyrics - Lead", the other bulbs on "Lyrics - Backing". Re-running replaces both tracks.
`backing_phrases()` is shared with mark_backing_lyrics.py. Backup .presplit.
"""
import argparse
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def _words(s):
    return re.sub(r"[^a-z' ]", " ", s.lower()).split()


def backing_phrases(phrases, genius_lines, hums=("mmm", "hmm", "ahh", "ah", "ooh", "oh")):
    """Indices of phrases sung by the backing singers only: parenthesised Genius lines and pure hums."""
    paren = [set(_words(l)) for l in genius_lines if l.strip().startswith("(") and l.strip().endswith(")")]
    lines = [set(_words(l)) for l in genius_lines if l.strip() and not l.strip().startswith("[")]
    out = []
    for i, ph in enumerate(phrases):
        ws = [w["w"].lower() for w in ph["words"]]
        if ws and all(re.sub(r"[^a-z]", "", w) in hums or re.fullmatch(r"h?m+|a+h+", re.sub(r"[^a-z]", "", w))
                      for w in ws):
            out.append(i)
            continue
        pw = set(_words(" ".join(ws)))
        if not paren or not pw:
            continue
        jac = lambda a, b: len(a & b) / max(1, len(a | b))   # noqa: E731
        best_paren = max(jac(p, pw) for p in paren)
        best_any = max(jac(l, pw) for l in lines)
        if best_paren >= 0.5 and best_paren >= best_any - 1e-9:
            out.append(i)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--genius", type=Path)
    ap.add_argument("--both", default="", help="spans 'a-b;c-d' (s) where the whole group sings")
    ap.add_argument("--source", default="Lyrics")
    a = ap.parse_args()
    P = json.loads(a.json.read_text(encoding="utf-8"))
    G = a.genius.read_text(encoding="utf-8").splitlines() if a.genius else []
    back = set(backing_phrases(P, G))
    both = [tuple(float(v) for v in s.split("-")) for s in a.both.split(";") if s]
    spans = {"Lead": [], "Backing": []}
    for i, ph in enumerate(P):
        s0, s1 = int(ph["words"][0]["s"] * 1000), int(ph["words"][-1]["e"] * 1000)
        mid = (ph["words"][0]["s"] + ph["words"][-1]["e"]) / 2
        group = any(x <= mid < y for x, y in both)
        if i not in back or group:
            spans["Lead"].append((s0, s1))
        if i in back or group:
            spans["Backing"].append((s0, s1))
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".presplit"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    ee, de = r.find("ElementEffects"), r.find("DisplayElements")
    src = next(e for e in ee if e.get("type") == "timing" and e.get("name") == a.source)
    src_disp = next(d for d in de if d.get("type") == "timing" and d.get("name") == a.source)
    for role in ("Lead", "Backing"):
        name = f"Lyrics - {role}"
        for parent in (ee, de):
            for e in [e for e in parent if e.get("type") == "timing" and e.get("name") == name]:
                parent.remove(e)
        el = ET.Element("Element", {"type": "timing", "name": name})
        for lay in src.findall("EffectLayer"):
            nl = ET.SubElement(el, "EffectLayer")
            for e in lay:
                t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
                if any(s0 - 30 <= t0 and t1 <= s1 + 30 for s0, s1 in spans[role]):
                    nl.append(ET.Element("Effect", dict(e.attrib)))
        ee.insert(list(ee).index(src) + 1, el)
        d = ET.Element("Element", dict(src_disp.attrib))
        d.set("name", name)
        de.insert(list(de).index(src_disp) + 1, d)
        print(f"{name}: {len(spans[role])} phrases")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print("backing-only phrases:", sorted(back))


if __name__ == "__main__":
    main()
