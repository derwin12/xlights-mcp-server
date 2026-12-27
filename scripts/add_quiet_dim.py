"""Dim the whole house in the quiet parts of a song, following its loudness bar by bar (user 2026-12-26: "quiet portions of
a song should be reflected in the sequence by the reduction of light, keeping lighting subtle during those times").

    python scripts/add_quiet_dim.py SEQ.xsq LOUD.json [--also "Nelly Gnome" ...] [--full -2.5] [--low -7] [--floor 30]

LOUD.json: [[bar start, bar end, dB below the loudest bar], ...]. Puts white On effects with the layer blend "Brightness" on
a new top layer of the whole-house group and of each --also row (their submodels too: xLights draws those after the
model). The blend multiplies, so colours keep their hue. Bars at --full dB or louder stay untouched, --low dB or quieter
sit at --floor percent. The light falls over a bar and comes back right on the bar line, so big hits still land.
Re-running replaces it. Run add_end_fade.py before this, check_xsq_refs.py after.
"""
import argparse
import json
import xml.etree.ElementTree as ET

from set_faces import pal

MARK = "X_Effect_Description=Quiet dim"


def curve(bars, full, low, floor):
    """[(t0, t1, level0, level1)] in ms and percent."""
    raw = [100 - (100 - floor) * min(1, max(0, (full - db) / (full - low))) for _a, _b, db in bars]
    lev = [(raw[max(0, i - 1)] + 2 * v + raw[min(len(raw) - 1, i + 1)]) / 4 for i, v in enumerate(raw)]
    # loud bars keep their own level (the hit); quiet ones are smoothed but barely lifted by a loud neighbour
    lev = [v if v >= 90 else min(m, v + 10) for v, m in zip(raw, lev)]
    lev = [round(v / 5) * 5 for v in lev]
    snap = lambda t: int(round(t * 1000 / 25) * 25)  # noqa: E731
    out, cur = [], lev[0]
    for (a, b, _), v in zip(bars, lev):
        a, b = snap(a) if out else 0, snap(b)
        if v < cur:
            out.append((a, b, cur, v))
        elif v > cur:
            up = a + 100
            out += [(a, up, cur, v), (up, b, v, v)]
        else:
            out.append((a, b, v, v))
        cur = v
    merged = []
    for s in out:
        if merged and merged[-1][2] == merged[-1][3] == s[2] == s[3]:
            merged[-1] = (merged[-1][0], s[1], s[2], s[3])
        else:
            merged.append(s)
    return merged


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("loud")
    ap.add_argument("--group", default="99 Whole House w Matrix (last group)")
    ap.add_argument("--also", nargs="*", default=[])
    ap.add_argument("--full", type=float, default=-2.5)
    ap.add_argument("--low", type=float, default=-7)
    ap.add_argument("--floor", type=float, default=30)
    a = ap.parse_args()
    segs = curve(json.load(open(a.loud)), a.full, a.low, a.floor)
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    cache = {}

    def ref(l0, l1):
        if (l0, l1) not in cache:
            ET.SubElement(db, "Effect").text = (
                f"E_TEXTCTRL_Eff_On_End={l1},E_TEXTCTRL_Eff_On_Start={l0},T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0,"
                f"T_CHOICE_LayerMethod=Brightness,T_SLIDER_EffectLayerMix=0,{MARK}")
            cache[l0, l1] = str(len(db) - 1)
        return cache[l0, l1]

    ET.SubElement(pals, "ColorPalette").text = pal(["#FFFFFF"])
    white = str(len(pals) - 1)

    def fill(layer):
        for t0, t1, l0, l1 in segs:
            if min(l0, l1) < 100 and t0 < end:
                ET.SubElement(layer, "Effect", ref=ref(l0, l1), name="On", startTime=str(t0), endTime=str(min(t1, end)), palette=white)

    def top_layer(row, tag, attrs):
        old = [x for x in row.findall(tag) if x.get("name") == attrs.get("name")
               and any(MARK in (db[int(e.get("ref"))].text or "") for e in x if e.get("ref"))]
        for x in old:
            row.remove(x)
        same = [x for x in row.findall(tag) if x.get("name") == attrs.get("name")]
        lay = ET.Element(tag, {k: v for k, v in attrs.items() if k != "layer"})
        row.insert(list(row).index(same[0]), lay)
        if tag == "SubModelEffectLayer":                       # layers of one submodel are numbered from the top
            for i, x in enumerate([lay] + same):
                if i:
                    x.set("layer", str(i))
        fill(lay)

    for name in [a.group] + a.also:
        row = next((x for x in eff if x.get("type") == "model" and x.get("name") == name), None)
        if row is None:
            print(f"  {name!r}: no such row, skipped")
            continue
        top_layer(row, "EffectLayer", {})
        for sub in dict.fromkeys(x.get("name") for x in row.findall("SubModelEffectLayer")):
            top_layer(row, "SubModelEffectLayer", {"name": sub})
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(" ".join(f"{t0 / 1000:.0f}-{t1 / 1000:.0f}s:{l0:.0f}>{l1:.0f}" if l0 != l1 else f"{t0 / 1000:.0f}-{t1 / 1000:.0f}s:{l0:.0f}"
                   for t0, t1, l0, l1 in segs if t1 - t0 > 200))


if __name__ == "__main__":
    main()
