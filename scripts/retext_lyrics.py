"""Rebuild the per-word lyric Text effects on a matrix (e.g. TV-Right) from one or more lyric timing tracks - for when
the user types / corrects lyric tracks in xLights after the build (user: "you didn't update the text on the matrix").

    python scripts/retext_lyrics.py SEQ.xsq --model TV-Right --width 150 "Lyrics - Singing Tree Male" "Lyrics - Singing Tree Female"

Replaces the model's word Text effects (the layer holding its Text effects) with one Text effect per word from the
tracks' word layers (layer 2), merged in time order; a word that overlaps the next is cut at the next word's start.
Each new effect copies the old effects' settings (font family, placement), takes the bold OS font sized to fit --width
like map_sequence --os-font-text, and keeps the colour (palette) of the old word playing at that moment, so the colour
story stays. Prints counts only. Backs the sequence up as .preretext. Close it in xLights first (force=false).
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

NO_PUNCT = str.maketrans("", "", ".,!?;:\"")


def fit_pt(width: int, word: str) -> int:
    return max(14, min(40, int(width * 0.92 / (0.72 * max(1, len(word))))))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("tracks", nargs="+")
    ap.add_argument("--model", required=True)
    ap.add_argument("--width", type=int, required=True, help="model width in pixels (font fit)")
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    db = root.find("EffectDB")
    db_list = list(db)
    eff = root.find("ElementEffects")
    model = next(e for e in eff if e.get("type") == "model" and e.get("name") == a.model)
    layer = next(l for l in model.findall("EffectLayer") if l.find("Effect[@name='Text']") is not None)
    old = [e for e in layer.findall("Effect") if e.get("name") == "Text"]
    template = db_list[int(old[0].get("ref"))].text or ""
    old_spans = [(int(e.get("startTime")), int(e.get("endTime")), e.get("palette")) for e in old]

    def palette_at(t):
        best = min(old_spans, key=lambda s: 0 if s[0] <= t < s[1] else min(abs(t - s[0]), abs(t - s[1])))
        return best[2]

    words = []
    for name in a.tracks:
        tr = next(e for e in eff if e.get("type") == "timing" and e.get("name") == name)
        wl = tr.findall("EffectLayer")[1]
        for e in wl.findall("Effect"):
            w = e.get("label", "").upper().translate(NO_PUNCT).replace("&", "AND").strip()
            if w:
                words.append([int(e.get("startTime")), int(e.get("endTime")), w])
    words.sort()
    for cur, nxt in zip(words, words[1:]):           # one word at a time on the matrix
        if cur[1] > nxt[0]:
            cur[1] = nxt[0]
    words = [w for w in words if w[1] - w[0] >= 25]

    def ref_for(settings):
        for i, d in enumerate(db_list):
            if (d.text or "") == settings:
                return i
        d = ET.SubElement(db, "Effect")
        d.text = settings
        db_list.append(d)
        return len(db_list) - 1

    shutil.copy2(a.xsq, a.xsq.with_name(a.xsq.name + ".preretext"))
    for e in old:
        layer.remove(e)
    for t0, t1, w in words:
        s = re.sub(r"E_TEXTCTRL_Text=[^,]*", f"E_TEXTCTRL_Text={w}", template)
        s = re.sub(r"E_FONTPICKER_Text_Font=[^,]*", f"E_FONTPICKER_Text_Font=bold arial {fit_pt(a.width, w)} windows-1252", s)
        attrs = {"ref": str(ref_for(s)), "name": "Text", "startTime": str(t0), "endTime": str(t1)}
        pal = palette_at(t0)
        if pal is not None:
            attrs["palette"] = pal
        ET.SubElement(layer, "Effect", attrs)
    # keep the layer in time order
    effs = sorted(layer.findall("Effect"), key=lambda e: int(e.get("startTime")))
    for e in list(layer):
        layer.remove(e)
    for e in effs:
        layer.append(e)
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{a.model}: {len(old)} old word effects replaced by {len(words)} from {len(a.tracks)} track(s)")


if __name__ == "__main__":
    main()
