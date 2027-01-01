"""Collapse a sequence's model layers - user 2026-12-07 (Gene Autry 'Frosty The Snowman' production: the trees had 70
layers with at most 19 effects playing at once; "collapse the production file").

    python scripts/collapse_layers.py SEQ.xsq [--model NAME ...] [--dry-run]

The story scripts stack their effects on new layers (one per draw level / overlap), so most layers hold a few effects.
This packs them onto as few layers as possible without changing what renders: working from the bottom layer up, each
effect goes on the lowest layer that is still above every effect it overlapped in time and sat above before. So for
any two effects that play at the same time their order (and so blending, Canvas reads, masks) is unchanged; effects
that never overlap may share a layer. Rows keep at least 2 layers. Only whole-model EffectLayer rows are touched (submodel / strand rows and timing
tracks are left as they are). Run it last (after fit_story_pictures.py); re-run after any rebuild - the story
scripts' --overlay re-runs clear and re-stack their own layers, they don't depend on the layout.
"""
import argparse
import xml.etree.ElementTree as ET


def collapse(el):
    layers = el.findall("EffectLayer")
    n_old = len(layers)
    if n_old < 2:
        return n_old, n_old
    for lay in layers:
        if lay.attrib:
            raise SystemExit(f"{el.get('name')}: EffectLayer has attributes {lay.attrib} - not handled")
    placed = []                                  # (start, end, height) of effects already placed (lower layers)
    heights = {}
    for lay in reversed(layers):                 # bottom layer first (index 0 is the top in the .xsq)
        new = []
        for e in lay:
            a, b = int(e.get("startTime")), int(e.get("endTime"))
            h = 1 + max((ph for pa, pb, ph in placed if pa < b and a < pb), default=-1)
            heights[e] = h
            new.append((a, b, h))
        placed.extend(new)                       # same-layer effects never overlap, so add them after the layer
    # keep at least 2: add_end_fade / add_stake_stomps etc. write to a row's second layer (an empty top one is free)
    n_new = max(2, 1 + max(heights.values(), default=0))
    effects = [(e, heights[e]) for lay in layers for e in lay]
    for lay in layers:
        el.remove(lay)
    out = [ET.Element("EffectLayer") for _ in range(n_new)]
    for e, h in sorted(effects, key=lambda x: int(x[0].get("startTime"))):
        out[n_new - 1 - h].append(e)
    # EffectLayers come before SubModelEffectLayer / Strand children
    pos = 0
    for i, lay in enumerate(out):
        el.insert(pos + i, lay)
    return n_old, n_new


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--model", nargs="*", help="only these rows (default: every model row)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    tot_old = tot_new = 0
    for el in r.find("ElementEffects"):
        if el.get("type") != "model" or (a.model and el.get("name") not in a.model):
            continue
        n_old, n_new = collapse(el)
        tot_old += n_old
        tot_new += n_new
        if n_new < n_old:
            print(f"  {el.get('name')}: {n_old} -> {n_new} layers")
    print(f"total {tot_old} -> {tot_new} layers")
    if not a.dry_run:
        tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
