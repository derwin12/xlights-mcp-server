"""Mega Star variation on the star's own submodels (user 2026-12-08, Meet Me Next Christmas: "lets incorporate at
least 1 star variation") - until now the stars only had whole-star washes / rings / twinkles.

    python scripts/add_star_parts.py SEQ.xsq --story STORY.json --chorus "a-b;c-d" --hits "34.38,83.25,97.4,159.8"
        [--skip "a-b;c-d"] [--models "Mega Super Star" "Mega Star"]

  point chase   verses (outside --chorus and --skip): Point 1..5 light one per beat (0.9 beat, quick fade), going
                round clockwise on the first model and counter-clockwise on the second, colours from the story's
                verse / pre 'stars' role, every 4th point white.
  hits          on each --hits time: a model with an 'Explosion' / 'Trailed Explosion' submodel flashes it white ->
                gold, fading over 1.1 s; the others step their nested outlines Star Big -> Middle -> Small (0.15 s
                apart).
The submodel rows render over the model's own effects (the washes stay underneath). Re-running replaces the
submodel rows this script writes (Point 1-5, Explosion, Trailed Explosion, Star Big/Middle/Small). Backup .prestarparts.
Close the sequence in xLights first.
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer, timing

ROWS = ["Point 1", "Point 2", "Point 3", "Point 4", "Point 5", "Explosion", "Trailed Explosion", "Star Big",
        "Star Middle", "Star Small"]


def on(fi=0.0, fo=0.15, start=100, end=100):
    s = f"E_TEXTCTRL_Eff_On_Start={start},E_TEXTCTRL_Eff_On_End={end},E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_On_Cycles=1.0"
    if fi:
        s += f",T_TEXTCTRL_Fadein={fi:.2f}"
    if fo:
        s += f",T_TEXTCTRL_Fadeout={fo:.2f}"
    return s


def palette(w, *cols):
    parts = []
    for n in range(8):
        c = cols[n] if n < len(cols) else "#FFFFFF"
        parts.append(f"C_BUTTON_Palette{n + 1}={c}")
    for n in range(8):
        parts.append(f"C_CHECKBOX_Palette{n + 1}={1 if n < len(cols) else 0}")
    text = ",".join(parts)
    pals = w.r.find("ColorPalettes")
    for i, e in enumerate(pals):
        if (e.text or "") == text:
            return str(i)
    ET.SubElement(pals, "ColorPalette").text = text
    return str(len(pals) - 1)


def spans(txt):
    return [tuple(int(float(v) * 1000) for v in p.split("-")) for p in (txt or "").split(";") if p]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--story", required=True)
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--skip", default="")
    ap.add_argument("--hits", default="")
    ap.add_argument("--models", nargs="+", default=["Mega Super Star", "Mega Star"])
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prestarparts"))
    story = json.load(open(a.story))
    w = Writer(a.xsq)
    beats = timing(w.r, "Beats")
    busy = spans(a.chorus) + spans(a.skip)
    end = int(float(w.r.findtext("head/sequenceDuration")) * 1000) - 3000
    vcols = story["verse"]["stars"] + story["pre"]["stars"]
    gold = story["peak"]["stars"][1]
    for mi, model in enumerate(a.models):
        el = next((e for e in w.eff if e.get("name") == model and e.get("type") == "model"), None)
        if el is None:
            print(f"{model}: not in the sequence")
            continue
        for l in [l for l in el.findall("SubModelEffectLayer") if l.get("name") in ROWS]:
            el.remove(l)
        n = 0
        k = 0
        for b0, b1 in zip(beats, beats[1:]):
            if b1 > end or any(x - 200 < b1 and b0 < y + 200 for x, y in busy):
                continue
            pt = (k % 5) + 1 if mi % 2 == 0 else 5 - (k % 5)
            col = "#FFFFFF" if k % 4 == 3 else vcols[(k // 5) % len(vcols)]
            w.add(el, f"Point {pt}", "On", b0, b0 + int((b1 - b0) * 0.9), on(fo=0.15), palette(w, col))
            k += 1
            n += 1
        subs = set()
        hits = [int(float(t) * 1000) for t in a.hits.split(",") if t]
        boom = "Trailed Explosion" if mi == 0 else None
        for t in hits:
            if boom:
                w.add(el, "Explosion", "On", t, t + 1100, on(fo=0.6, start=100, end=0), palette(w, "#FFFFFF", gold))
                w.add(el, boom, "On", t + 100, t + 1300, on(fo=0.7, start=100, end=0), palette(w, gold))
                subs |= {"Explosion", boom}
            else:
                for j, part in enumerate(("Star Big", "Star Middle", "Star Small")):
                    w.add(el, part, "On", t + j * 150, t + j * 150 + 700, on(fo=0.4, start=100, end=0),
                          palette(w, "#FFFFFF" if j == 0 else gold))
                subs |= {"Star Big", "Star Middle", "Star Small"}
        print(f"{model}: {n} point-chase beats, {len(hits)} hits on {sorted(subs)}")
    w.save()


if __name__ == "__main__":
    main()
