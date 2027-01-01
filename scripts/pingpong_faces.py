"""Bounce a lyric track's words from singing face to singing face (Teknova 'Popcorn 2k18': each 'pop' hops across the yard).

    python scripts/pingpong_faces.py SEQ.xsq --faces "Nelly Gnome,Nellis Gnome,Bulb Yellow,Bulb Red,Bulb Green,Bulb Blue" \
        --group "0-14.8=Bulb Yellow,Bulb Red,Bulb Green,Bulb Blue" --group "45.6-59.5=Nelly Gnome,Nellis Gnome" \
        --together "14.8,74.5,150" [--source Lyrics] [--prefix "Pops - "]

--faces lists the faces in their order across the yard. Each word of --source goes to ONE face; the next word goes to
the next face, bouncing end to end (1 2 3 4 3 2 1 ...). --group a-b=faces bounces only among those faces in that span
(seconds). --together t,... sends the word nearest each time (within 0.15 s) to every face at once.
Writes one timing track per face (<prefix><face>: phrase = word, word, phonemes copied from --source) and points the
face's Faces effects at it (a new EffectDB entry, so shared refs are not touched). A face with no Faces effect gets one
via set_faces.py afterwards: --face "Nelly Gnome=Nelly Gnome:Auto:Pops - Nelly Gnome:Static" --palette "Nelly Gnome=".
Backs the file up as .prepingpong. Re-run add_end_fade.py after set_faces (it appends rows).
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_timing_tracks import _insert  # noqa: E402


def bounce(n, i):
    if n == 1:
        return 0
    k = i % (2 * n - 2)
    return k if k < n else 2 * n - 2 - k


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--faces", required=True)
    ap.add_argument("--group", action="append", default=[])
    ap.add_argument("--together", default="")
    ap.add_argument("--source", default="Lyrics")
    ap.add_argument("--prefix", default="Pops - ")
    a = ap.parse_args()
    faces = [f.strip() for f in a.faces.split(",")]
    groups = []
    for g in a.group:
        span, names = g.split("=", 1)
        t0, t1 = (float(v) for v in span.split("-"))
        groups.append((t0 * 1000, t1 * 1000, [n.strip() for n in names.split(",")]))
    together = [float(t) * 1000 for t in a.together.split(",") if t.strip()]

    shutil.copyfile(a.xsq, a.xsq + ".prepingpong")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, eff, disp = r.find("EffectDB"), r.find("ElementEffects"), r.find("DisplayElements")
    src = next(e for e in eff if e.get("type") == "timing" and e.get("name") == a.source)
    layers = src.findall("EffectLayer")
    words = [(x.get("label"), int(x.get("startTime")), int(x.get("endTime"))) for x in layers[1]]
    phon = [(x.get("label"), int(x.get("startTime")), int(x.get("endTime"))) for x in layers[2]] if len(layers) > 2 else []
    tog = {min(range(len(words)), key=lambda i: abs(words[i][1] - t)) for t in together}
    tog = {i for i in tog if any(abs(words[i][1] - t) <= 150 for t in together)}

    out = {f: [[], [], []] for f in faces}
    counters = {}
    for i, (w, s, e) in enumerate(words):
        if i in tog:
            who = faces
        else:
            g = next((g for g in groups if g[0] <= s < g[1]), None)
            pool = g[2] if g else faces
            key = id(g) if g else None
            if counters.get("last") != key:           # a new span starts the bounce at its first face
                counters[key] = 0
                counters["last"] = key
            who = [pool[bounce(len(pool), counters[key])]]
            counters[key] += 1
        for f in who:
            out[f][0].append((w, s, e))
            out[f][1].append((w, s, e))
            out[f][2] += [p for p in phon if s <= p[1] < e]
    for f in faces:
        _insert(disp, eff, a.prefix + f, out[f], replace=True)

    for el in eff:
        if el.get("type") == "model" and el.get("name") in faces:
            for fx in el.iter("Effect"):
                if fx.get("name") == "Faces":
                    txt = re.sub(r"E_CHOICE_Faces_TimingTrack=[^,]*",
                                 f"E_CHOICE_Faces_TimingTrack={a.prefix}{el.get('name')}", db[int(fx.get("ref"))].text)
                    ET.SubElement(db, "Effect").text = txt
                    fx.set("ref", str(len(db) - 1))
                    print(f"{el.get('name')}: Faces -> {a.prefix}{el.get('name')}")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    for f in faces:
        print(f"  {f}: {len(out[f][1])} words")


if __name__ == "__main__":
    main()
