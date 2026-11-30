"""Copy finished rows onto more props in the same sequence (user 2026-11-30: duplicate the Super Mega Tree and Star
onto the second Mega Tree and Star; give the PixTrees / column matrices / pixie poles the Flat Trees / Icicles looks).

    python scripts/copy_rows.py SEQ.xsq "AAA Mega Super Tree=>AA Mega Tree:20" "Mega Super Star=>Mega Star" ...

SRC=>DST[:N] replaces DST's row with a copy of SRC, dropping SRC's first N effect layers (e.g. the 20 story layers a
matrix_scenes --overlay put on top - rebuild the story at DST's size afterwards). Backs the file up as .precopies.
"""
import argparse
import copy
import shutil
import xml.etree.ElementTree as ET


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("copies", nargs="+", help="SRC=>DST[:skip_layers]")
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".precopies")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    eff, disp = r.find("ElementEffects"), r.find("DisplayElements")
    for spec in a.copies:
        src, rest = spec.split("=>")
        dst, _, skip = rest.partition(":")
        s = next(e for e in eff if e.get("name") == src and e.get("type") == "model")
        for old in [e for e in eff if e.get("name") == dst]:
            eff.remove(old)
        d = copy.deepcopy(s)
        d.set("name", dst)
        for lay in d.findall("EffectLayer")[:int(skip or 0)]:
            d.remove(lay)
        eff.insert(list(eff).index(s) + 1, d)
        if not any(x.get("name") == dst for x in disp):
            de = next((x for x in disp if x.get("name") == src), None)
            nd = copy.deepcopy(de) if de is not None else ET.Element("Element", collapsed="0", type="model")
            nd.set("name", dst)
            nd.set("visible", "1")
            disp.insert(list(disp).index(de) + 1 if de is not None else len(disp), nd)
        print(f"{src} -> {dst}: {sum(1 for _ in d.iter('Effect'))} effects, {len(d.findall('EffectLayer'))} layers")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
