"""Put mined SS Spinner moves one after another into a preview sequence, to render and rate them.

    python scripts/build_spinner_preview.py BASE.xsq OUT.xsq [--moves scripts/spinner_library/candidates.json]
        [--models "SS Spinner L" "SS Spinner R"] [--gap 4]

BASE gives the audio and the Beats track (its effects are all removed). Move k plays for its 8 beats starting at beat
16 + k * (8 + gap), on every model in --models, with the palettes it had in the user's sequence. A timing track
"Spinner Moves" labels each one (m01, m02 ...). Writes OUT.times.json (move id -> start/end ms) for cutting the render.
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def place(r, el, move, beat_ms, pal_ref, db_ref):
    """Write one move on element el; beat_ms(b) maps a (fractional) beat of the move to ms."""
    whole = el.findall("EffectLayer")
    for e in sorted(move["effects"], key=lambda e: e["b0"]):
        t0, t1 = int(beat_ms(e["b0"])), int(beat_ms(e["b1"]))
        if t1 - t0 < 50:
            continue
        if e["sub"] == "(whole)":
            while len(whole) <= e["layer"]:
                whole.append(ET.SubElement(el, "EffectLayer"))
            lays = [whole[e["layer"]]]
        else:
            lays = [l for l in el.findall("SubModelEffectLayer") if l.get("name") == e["sub"]
                    and int(l.get("layer", 0)) == e["layer"]]
            if not lays:
                attrs = {"name": e["sub"]} if not e["layer"] else {"layer": str(e["layer"]), "name": e["sub"]}
                lays = [ET.SubElement(el, "SubModelEffectLayer", attrs)]
        lay = lays[0]
        if len(lay) and int(lay[-1].get("endTime")) > t0:
            t0 = int(lay[-1].get("endTime"))
            if t1 - t0 < 50:
                continue
        ET.SubElement(lay, "Effect", {"ref": db_ref(e["settings"]), "name": e["name"], "startTime": str(t0),
                                      "endTime": str(t1), "palette": pal_ref(e["palette"])})


class Tables:
    def __init__(self, r):
        self.db, self.cp = r.find("EffectDB"), r.find("ColorPalettes")
        self.di = {}
        for i, e in enumerate(self.db):
            self.di.setdefault(e.text or "", i)
        self.ci = {}
        for i, e in enumerate(self.cp):
            self.ci.setdefault(e.text or "", i)

    def db_ref(self, s):
        if s not in self.di:
            ET.SubElement(self.db, "Effect").text = s
            self.di[s] = len(self.db) - 1
        return str(self.di[s])

    def pal_ref(self, s):
        if s not in self.ci:
            ET.SubElement(self.cp, "ColorPalette").text = s
            self.ci[s] = len(self.cp) - 1
        return str(self.ci[s])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("out")
    ap.add_argument("--moves", default=str(Path(__file__).parent / "spinner_library" / "candidates.json"))
    ap.add_argument("--models", nargs="+", default=["SS Spinner L", "SS Spinner R"])
    ap.add_argument("--gap", type=int, default=4)
    a = ap.parse_args()
    moves = json.loads(Path(a.moves).read_text())
    shutil.copyfile(a.base, a.out)
    tree = ET.parse(a.out)
    r = tree.getroot()
    ee = r.find("ElementEffects")
    beats = sorted(int(e.get("startTime")) for e in next(
        x for x in ee if x.get("type") == "timing" and x.get("name") == "Beats").iter("Effect"))
    for el in list(ee):
        if el.get("type") == "timing" and el.get("name") not in ("Beats", "Bars"):
            ee.remove(el)
        elif el.get("type") != "timing":
            ee.remove(el)
    disp = r.find("DisplayElements")
    for d in list(disp):
        if d.get("type") == "timing" and d.get("name") not in ("Beats", "Bars"):
            disp.remove(d)
        elif d.get("type") != "timing":
            d.set("visible", "1" if d.get("name") in a.models else "0")
    for m in a.models:
        if not any(d.get("name") == m for d in disp):
            ET.SubElement(disp, "Element", collapsed="0", type="model", name=m, visible="1", active="1")
    t = Tables(r)
    els = []
    for m in a.models:
        el = ET.SubElement(ee, "Element", type="model", name=m)
        ET.SubElement(el, "EffectLayer")
        els.append(el)
    lab_el = ET.SubElement(ee, "Element", type="timing", name="Spinner Moves")
    lab = ET.SubElement(lab_el, "EffectLayer")
    ET.SubElement(disp, "Element", type="timing", name="Spinner Moves", visible="1", active="1", collapsed="0")
    times = {}
    for k, mv in enumerate(moves):
        b = 16 + k * (8 + a.gap)
        if b + 9 >= len(beats):
            print(f"song too short after {k} moves")
            break

        def beat_ms(x, b=b):
            i = min(int(x), 7)
            return beats[b + i] + (x - i) * (beats[b + i + 1] - beats[b + i])
        for el in els:
            place(r, el, mv, beat_ms, t.pal_ref, t.db_ref)
        t0, t1 = beats[b], beats[b + 8]
        times[mv["id"]] = [t0, t1]
        ET.SubElement(lab, "Effect", label=mv["id"], startTime=str(t0), endTime=str(t1))
    ET.indent(tree, space="    ")
    with open(a.out, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    Path(a.out + ".times.json").write_text(json.dumps(times, indent=1))
    print(f"{len(times)} moves -> {a.out} (ends {max(v[1] for v in times.values()) / 1000:.1f} s)")


if __name__ == "__main__":
    main()
