"""Split a tree group's moves across PAIRS of its trees instead of all of them doing the same thing (user 2026-11-30,
Hit The Road Jack: "for the flat trees perhaps we could pair them up rather than always having all 6 do the same thing").

    python scripts/pair_flat_trees.py SEQ.xsq [--group "Group - Flat Trees"] [--layout xlights_rgbeffects.xml]
                                      [--pairs neighbours|mirror]

Run after replace_vu.py. The group row's layer 0 (enhance_layout's chorus Shockwaves) stays on the group; layers 1-2
(replace_vu's moves) move onto the member rows, by pairs - neighbours = 1+2, 3+4, 5+6 (default, user), mirror = 1+6, 2+5, 3+4:
  2-bar blocks (Spirals / Wave / Bars)  each pair does a different move at the same time, rotating every block
  per-beat chases / fills (choruses)    ping-pong across the pairs: outer, middle, inner, middle ...
  Morphs                                one pair per Morph, in turn
  Pinwheel                              all trees (the big moment)
Settings refs and palettes are reused as they are (the block keeps its colours). Adds the member rows right under the
group (DisplayElements and ElementEffects). Backs up as .prepairs. Re-run add_end_fade.py after (rows added) and
check_xsq_refs.py.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

ROTATE = ["Spirals", "Wave", "Bars"]
PINGPONG = [0, 1, 2, 1]


def members(layout: Path, group: str) -> list[str]:
    x = layout.read_text(encoding="utf-8")
    m = re.search(r'<modelGroup [^>]*name="%s"[^>]*>' % re.escape(group), x)
    if not m:
        raise SystemExit(f"no group {group!r} in {layout}")
    return re.search(r'models="([^"]*)"', m.group(0)).group(1).split(",")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--group", default="Group - Flat Trees")
    ap.add_argument("--layout", type=Path)
    ap.add_argument("--pairs", choices=["neighbours", "mirror"], default="neighbours")
    a = ap.parse_args()
    layout = a.layout or Path(a.xsq).with_name("xlights_rgbeffects.xml")
    trees = members(layout, a.group)
    n = len(trees)
    if a.pairs == "mirror":
        pairs = [[trees[i], trees[n - 1 - i]] for i in range(n // 2)]
        if n % 2:
            pairs[-1].append(trees[n // 2])
    else:
        pairs = [trees[i:i + 2] for i in range(0, n, 2)]
    shutil.copyfile(a.xsq, a.xsq + ".prepairs")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    eff, disp = r.find("ElementEffects"), r.find("DisplayElements")
    g = next(e for e in eff if e.get("type") == "model" and e.get("name") == a.group)
    layers = g.findall("EffectLayer")
    if len(layers) < 2:
        raise SystemExit(f"{a.group}: nothing to pair (only {len(layers)} layer)")
    moved = layers[1:]
    # one representative (ref) per move type, for handing a different move to another pair
    rep = {}
    for L in moved:
        for e in L:
            rep.setdefault(e.get("name"), e.get("ref"))
    rows = {t: [ET.Element("EffectLayer"), ET.Element("EffectLayer")] for t in trees}

    def put(names, e, layer, name=None, ref=None):
        for t in names:
            c = ET.SubElement(rows[t][layer], "Effect", dict(e.attrib))
            if name:
                c.set("name", name)
                c.set("ref", ref)

    beat_k = morph_k = block_k = 0
    for li, L in enumerate(moved):
        lay = min(li, 1)
        for e in sorted(L, key=lambda e: int(e.get("startTime"))):
            nm = e.get("name")
            if nm in ROTATE:
                base = ROTATE.index(nm)
                for p, pr in enumerate(pairs):
                    mv = ROTATE[(base + p + block_k) % len(ROTATE)]
                    if mv == nm or mv not in rep:
                        put(pr, e, lay)
                    else:
                        put(pr, e, lay, mv, rep[mv])
                block_k += 1
            elif nm in ("Fill", "SingleStrand"):
                put(pairs[PINGPONG[beat_k % 4] % len(pairs)], e, lay)
                beat_k += 1
            elif nm == "Morph":
                put(pairs[morph_k % len(pairs)], e, lay)
                morph_k += 1
            else:                                  # Pinwheel and anything else: every tree
                put(trees, e, lay)
        g.remove(L)
    gi = list(eff).index(g)
    di = next((i for i, d in enumerate(disp) if d.get("name") == a.group), len(disp) - 1)
    for k, t in enumerate(trees):
        for old in [x for x in eff if x.get("name") == t] + [x for x in disp if x.get("name") == t]:
            (eff if old in list(eff) else disp).remove(old)
        el = ET.Element("Element", type="model", name=t)
        for L in rows[t]:
            if len(L):
                el.append(L)
        eff.insert(gi + 1 + k, el)
        disp.insert(di + 1 + k, ET.Element("Element", collapsed="0", type="model", name=t, visible="1"))
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    counts = {t: sum(len(L) for L in rows[t]) for t in trees}
    print(f"{a.group}: pairs {[' + '.join(p) for p in pairs]}; effects per tree {counts}")


if __name__ == "__main__":
    main()
