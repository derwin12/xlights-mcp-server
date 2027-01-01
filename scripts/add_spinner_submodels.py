"""Submodel choreography for the 3 SS Spinners and the 2 Ornaments (user 2026-12-02: "i would rather not use the groups
but look at using submodels more. they provide more distinction and perhaps not do it on all 3 or 5 every time").

    python scripts/add_spinner_submodels.py SEQ.xsq --chorus "38.1-68.7;94.8-125.3;..." [--palette-row "Group - Arches"]

Replaces the rows of SS Spinner L / M (Showstopper Spinner on ShowFolderQA) / R and Ornament Left / Right, i.e. what
add_spinners_flakes.py (SS part), add_ornaments.py and enhance_layout put there. Everything goes on SUBMODELS - no
whole-prop effects and no submodel groups - with the user's own settings per submodel/effect
(spinner_submodel_moves.json, from mine_submodel_moves.py).

Move kinds, per prop family (the user's most used pairs):
  chase  SingleStrand over 2 beats on one submodel (Cascading Arches, Outer Swirls, Big Petals, Stars, Spirals ...)
  hit    a short On / Shockwave / Color Wash on a submodel on one beat (Starburst, All Rings, Arms, OuterDiamonds ...)
  bed    a Pinwheel / Spirals / Bars / Color Wash / Twinkle on another submodel under it for the whole block
Each section draws its own submodels, so verse 1, verse 2 and each chorus look different. Each 2-bar block takes a
STAGE - who plays and how - so only some of the five props are lit at a time:
  verses   centre solo, spinner pair (L/R mirrored), ornament pair, call and response (left 1-2, right 3-4),
           a walk across the yard (one prop per beat), outside-in (ornaments, spinners, then M)
  choruses the verse stages plus: all five (chorus opening and every 4th block), the spinner trio, even/odd petals
           (Big Petals-Even on 1/3, Odd on 2/4), ornaments + centre, ping-pong across all five
Fades (user): beds fade in/out 0.5 s, chases fade out 0.25 s, hits 0.2 s (the user's medians; capped at 40% of
the effect) - --no-fades keeps the mined settings as they are.
Props that sit a block out keep a slow bed on another submodel (user: v2 was "too empty"); in choruses the playing
props also get their bed under the chases.
The ornaments' small centre parts (Center Flake, Ring 1 Inner, Center Star) always play together with an outer part
(Outer Ring / Petals), same effect and time (user: "just the few pixels in the center" is not enough).
The MIDDLE spinner has its own part (user 2026-12-24: "treat the showstopper middle being a bit different than the other
2, dont simply duplicate the effects"): its own chases, hits, beds and designed moves per section, never the ones L and R
use in that section, and in the stages where all three play it answers with another part of the wheel.
Left/right pairs mirror (Outer Swirl Left <-> Right, SpiralsCW <-> CCW). Colours come per bar from the palette row.
Re-run add_end_fade.py afterwards (rows are re-added at the end).
"""
import argparse
import json
import random
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer, timing
from spinner_designs import MOVES as DESIGNS, mirror_settings

MOVES = json.loads((Path(__file__).parent / "spinner_submodel_moves.json").read_text())
MIRROR = {"33 Outer Swirl Left": "34 Outer Swirl Right", "18 Swirl Right": "19 Swirl Left",
          "58 Inner Swirl Left": "59 Inner Swirl Right", "SpiralsCW": "SpiralsCCW"}
MIRROR.update({v: k for k, v in list(MIRROR.items())})

POOLS = {
    "SS": {
        "chase": ["01 Cascading Arches", "33 Outer Swirl Left", "08 Big Petals", "13 All Rings", "17 Spinners - Short",
                  "26 Arrows-Long", "60 Center Rings", "18 Swirl Right", "43 Small Hearts", "23 Fireworks",
                  "66 Stars", "67 More Stars", "20 Arrows", "02 Cascading Arches-Odd", "10 Big Petals-Even",
                  "35 Outer Rings", "16 Spinners - Long", "52 Cascading Leaf", "25 Snowflake"],
        "hit": [("57 Starburst", "On"), ("13 All Rings", "On"), ("66 Stars", "On"), ("60 Center Rings", "On"),
                ("67 More Stars", "On"), ("01 Cascading Arches", "On"), ("17 Spinners - Short", "On"),
                ("25 Snowflake", "On"), ("60 Center Rings", "Shockwave"), ("13 All Rings", "Shockwave"),
                ("04 Circles (V)", "Shockwave"), ("35 Outer Rings", "Shockwave"), ("57 Starburst", "Color Wash")],
        "bed": [("43 Small Hearts", "Pinwheel"), ("60 Center Rings", "Pinwheel"), ("08 Big Petals", "Pinwheel"),
                ("17 Spinners - Short", "Pinwheel"), ("01 Cascading Arches", "Pinwheel"), ("66 Stars", "Pinwheel"),
                ("08 Big Petals", "Color Wash"), ("33 Outer Swirl Left", "Spirals"), ("43 Small Hearts", "Twinkle"),
                ("67 More Stars", "Spirals"), ("01 Cascading Arches", "Bars"), ("13 All Rings", "Marquee")],
    },
    "ORN": {
        "chase": ["Spinner", "Arms", "Petals", "SpiralsCW", "Small Circles", "Center Flake", "OuterDiamonds",
                  "Center Star", "Rings", "Fireworks"],
        "hit": [("Arms", "On"), ("OuterDiamonds", "On"), ("Large Fireworks", "Shockwave"), ("Arms", "Shockwave"),
                ("Center Star", "Color Wash"), ("OuterDiamonds", "Color Wash"), ("Center Flake", "Color Wash"),
                ("Center Flake", "On"), ("Center Star", "On"), ("OuterDiamonds", "Fill")],
        "bed": [("OuterDiamonds", "Pinwheel"), ("Center Star", "Pinwheel"), ("Center Flake", "Pinwheel"),
                ("Spinner", "Pinwheel"), ("Petals", "Bars"), ("Petals", "Spirals"), ("Small Circles", "Pinwheel"),
                ("Arms", "Pinwheel"), ("OuterDiamonds", "Twinkle"), ("Petals", "Color Wash")],
    },
}
# user (2026-12-02): the small centre submodels are only a few pixels - never use them alone, always pair them with an
# outer part of the ornament (same effect, same time): outer ring or outer petals
CENTRE_PAIR = {"ORN": {"Center Flake": ["Outer Ring", "Petals"], "Ring 1 Inner": ["Petals", "Outer Ring"],
                       "Center Star": ["Petals", "Outer Ring"]},
               # the spinner's centre parts (user: "yes" - same rule): inner part -> its outer twin or the outline
               "SS": {"60 Center Rings": ["70 Outline", "35 Outer Rings"], "61 Inner Circle": ["65 Outer Balls", "70 Outline"],
                      "63 Center Balls-Odd": ["65 Outer Balls", "70 Outline"], "64 Center Balls-Even": ["65 Outer Balls", "70 Outline"],
                      "53 Leaf": ["35 Outer Rings", "70 Outline"], "54 Leaf-Odd": ["35 Outer Rings", "70 Outline"],
                      "55 Leaf-Even": ["35 Outer Rings", "70 Outline"], "58 Inner Swirl Left": ["33 Outer Swirl Left", "70 Outline"],
                      "59 Inner Swirl Right": ["34 Outer Swirl Right", "70 Outline"],
                      "62 Spinners - Inner": ["36 Spinners - Outer", "70 Outline"], "Inner Bands": ["Outer Band", "70 Outline"]}}
VERSE_STAGES = ["centre", "spinner_pair", "ornament_pair", "call_response", "walk", "outside_in",
                "design_orn", "design_ss", "design_mix", "design_orn"]
CHORUS_STAGES = VERSE_STAGES[1:6] + ["trio", "even_odd", "orn_centre", "ping_pong", "trio", "orn_centre",
                                     "design_orn", "design_ss", "design_mix", "design_all"]


FADES = {"bed": (0.5, 0.5), "chase": (0.0, 0.25), "hit": (0.0, 0.2)}   # seconds in / out (user's medians, slow song)


def with_fade(st, kind, ms):
    """Set the effect's own fade in/out (user: are we making use of the fade in and fade out?) - capped at 40% of it."""
    fi, fo = (min(v, ms * 0.4 / 1000) for v in FADES[kind])
    parts = [x for x in st.split(",") if x and not x.startswith(("T_TEXTCTRL_Fadein=", "T_TEXTCTRL_Fadeout="))]
    if fi >= 0.05:
        parts.append(f"T_TEXTCTRL_Fadein={fi:.2f}")
    if fo >= 0.05:
        parts.append(f"T_TEXTCTRL_Fadeout={fo:.2f}")
    return ",".join(sorted(parts))


def settings(fam, sub, eff):
    m = MOVES.get(f"{fam}|{sub}|{eff}")
    return m["settings"] if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True, help="chorus spans in seconds: 'a-b;c-d;...'")
    ap.add_argument("--palette-row", default="Group - Arches")
    ap.add_argument("--no-fades", action="store_true", help="keep the mined settings' own fades (mostly none)")
    ap.add_argument("--seed", help="random seed name (default: the file stem)")
    a = ap.parse_args()

    layout = ET.parse(Path(a.xsq).parent / "xlights_rgbeffects.xml").getroot()
    models = {m.get("name"): {s.get("name") for s in m.findall("subModel")} for m in layout.find("models")}
    mid = "SS Spinner M" if "SS Spinner M" in models else "Showstopper Spinner"
    # yard order, left to right
    PROPS = {"OL": ("Ornament Left", "ORN"), "L": ("SS Spinner L", "SS"), "M": (mid, "SS"),
             "R": ("SS Spinner R", "SS"), "OR": ("Ornament Right", "ORN")}

    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    pal_marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(pal_marks) if s <= t + 30), pal_marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    rng = random.Random((a.seed or Path(a.xsq).stem) + "/spinner-submodels")
    els = {k: w.reset(name) for k, (name, _) in PROPS.items()}

    def sub_for(key, sub):
        """The submodel name on this prop (mirrored on the right-hand props), or None if it doesn't have it."""
        name, fam = PROPS[key]
        if key in ("R", "OR"):
            sub = MIRROR.get(sub, sub)
        if sub not in models[name] and sub + " PPD" in models[name]:
            sub += " PPD"
        if sub not in models[name] and sub.endswith(" PPD") and sub[:-4] in models[name]:
            sub = sub[:-4]
        return sub if sub in models[name] else None

    used = set()

    def put(key, kind, sub, eff, t0, t1, p, st=None, pair=True):
        used.add(key)
        name, fam = PROPS[key]
        s = sub_for(key, sub)
        if st is None:
            st = settings(fam, sub if key not in ("R", "OR") else MIRROR.get(sub, sub), eff) or settings(fam, sub, eff)
        elif key in ("R", "OR"):
            st = mirror_settings(st)
        if s and st is not None and not a.no_fades:
            st = with_fade(st, kind, t1 - t0)
        if s and st is not None:
            w.add(els[key], s, eff, t0, t1, st, p)
            if pair and s in CENTRE_PAIR[fam]:
                # partner: the first outer part that is free for the whole span (else the first one, trimmed)
                rows = {l.get("name"): l for l in els[key].findall("SubModelEffectLayer")}
                outs = [x for x in (sub_for(key, o) for o in CENTRE_PAIR[fam][s]) if x]
                free = [o for o in outs if o not in rows or not len(rows[o]) or int(rows[o][-1].get("endTime")) <= t0]
                o = (free or outs or [None])[0]
                if o is None:
                    return
                po = settings(fam, o, eff) or st
                w.add(els[key], o, eff, t0, t1, po if a.no_fades else with_fade(po, kind, t1 - t0), p)

    # per section: a look for each family - two chases, two hits, a bed - never reusing the last section's chases
    looks, last = {}, {"SS": [], "ORN": []}
    mid_rng, mid_last = random.Random((a.seed or Path(a.xsq).stem) + "/spinner-middle"), {"chase": [], "design": []}

    def base(sub):
        return sub.split("-")[0].split(" PPD")[0].strip()      # Big Petals-Even counts as Big Petals

    def mid_look(ss):
        """The middle spinner's own look: nothing L / R use in this section, only parts the middle one has."""
        taken = {base(x) for x in ss["chase"]} | {base(x[0]) for x in ss["hit"] + [ss["bed"], ss["rest"]]}
        taken |= {base(MIRROR[x]) for x in ss["chase"] if x in MIRROR}
        pool = {k: [x for x in v if sub_for("M", x if k == "chase" else x[0])
                    and base(x if k == "chase" else x[0]) not in taken] for k, v in POOLS["SS"].items()}
        fresh = [x for x in pool["chase"] if x not in mid_last["chase"]]
        ch = mid_rng.sample(fresh if len(fresh) >= 3 else pool["chase"], 3)
        hits = mid_rng.sample(pool["hit"], 2)
        beds = [b for b in pool["bed"] if b[0] not in ch] or pool["bed"]
        b1 = mid_rng.choice(beds)
        rest = mid_rng.choice([b for b in beds if b[0] != b1[0]] or beds)
        des = [d for d, (_, fxs) in DESIGNS["SS"].items()
               if d not in ss["design"] and all(sub_for("M", f.sub) for f in fxs)]
        new = [d for d in des if d not in mid_last["design"]]
        des = mid_rng.sample(new if len(new) >= 2 else des, min(3, len(new if len(new) >= 2 else des)))
        mid_last.update(chase=ch, design=des)
        return {"chase": ch, "hit": hits, "bed": b1, "rest": rest, "design": des}

    def lkey(key):
        return "MID" if key == "M" else PROPS[key][1]

    def look(sec):
        if sec not in looks:
            lk = {}
            for fam, pool in POOLS.items():
                ch = rng.sample([s for s in pool["chase"] if s not in last[fam]], 3)
                hits = rng.sample(pool["hit"], 2)
                beds = [b for b in pool["bed"] if b[0] not in ch]
                b1 = rng.choice(beds)
                rest = rng.choice([b for b in beds if b[0] != b1[0]])
                lk[fam] = {"chase": ch, "hit": hits, "bed": b1, "rest": rest,
                           "design": rng.sample([d for d in DESIGNS[fam] if d not in last.get(fam + "d", [])], 3)}
                last[fam + "d"] = lk[fam]["design"]
                last[fam] = ch
            lk["MID"] = mid_look(lk["SS"])
            looks[sec] = lk
        return looks[sec]

    stage_log, stages_left = [], {}
    nblock = (len(bars) - 1 + 1) // 2
    for blk in range(nblock):
        i0 = blk * 2
        i1 = min(i0 + 2, len(bars) - 1)
        t0 = bars[i0]
        ch = in_chorus(t0 + 10)
        sec = ("c", ch) if ch is not None else ("v", sum(1 for c0, _ in choruses if c0 <= t0))
        lk = look(sec)
        first = ch is not None and (blk == 0 or in_chorus(bars[i0 - 1] + 10) != ch)
        if ch is not None and (first or sum(1 for s in stage_log if s[1] == sec) % 4 == 3):
            stage = "all"
        else:
            bag = stages_left.setdefault(sec, [])
            if not bag:
                bag.extend(rng.sample(CHORUS_STAGES if ch is not None else VERSE_STAGES,
                                      len(CHORUS_STAGES if ch is not None else VERSE_STAGES)))
                if stage_log and bag[0] == stage_log[-1][2]:
                    bag.append(bag.pop(0))
            stage = bag.pop(0)
        stage_log.append((blk, sec, stage))
        used.clear()

        for i in range(i0, i1):
            q = [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(5)]
            beat = q[1] - q[0]
            hit = min(int(beat * 0.9), 600)
            p = pal(q[0])
            alt = i % 2       # second bar of the block swaps the chase pair

            def chase(key, b0, b1, n=0):
                c = lk[lkey(key)]["chase"]
                put(key, "chase", c[(n + alt) % len(c)], "SingleStrand", q[b0], q[b1], p)

            def hit_(key, b, n=0):
                h = lk[lkey(key)]["hit"][n % 2]
                put(key, "hit", h[0], h[1], q[b], q[b] + hit, p)

            def bed(key):
                sub, eff = lk[lkey(key)]["bed"]
                if i == i0:
                    put(key, "bed", sub, eff, bars[i0], bars[i1], p)

            def design(key, n=0):
                """Play this section's n-th designed move on the prop (one 4-beat move per bar; parts the prop
                lacks are skipped - M has no Outer/Mid/Inner Band, so a band move falls back to the next design)."""
                fam = PROPS[key][1]
                opts = lk[lkey(key)]["design"]
                for k in range(len(opts)):
                    beats, fxs = DESIGNS[fam][opts[(n + k) % len(opts)]]
                    if all(sub_for(key, f.sub) for f in fxs):
                        break
                else:
                    return
                for f in fxs:
                    b0, b1 = f.b0 * 4 / beats, f.b1 * 4 / beats
                    t0 = q[0] + int(b0 * beat)
                    t1 = q[0] + int(b1 * beat)
                    put(key, f.kind, f.sub, f.eff, t0, t1, p, st=f.settings, pair=False)

            if stage == "centre":
                chase("M", 0, 2); chase("M", 2, 4, 1); hit_("M", 2)
            elif stage == "spinner_pair":
                for k in ("L", "R"):
                    chase(k, 0, 2); chase(k, 2, 4, 1)
                if ch is not None:
                    bed("M")
            elif stage == "ornament_pair":
                for k in ("OL", "OR"):
                    chase(k, 0, 2); hit_(k, 2); chase(k, 3, 4, 1)
                if ch is not None:
                    hit_("M", 0)
            elif stage == "call_response":
                pair = ("OL", "OR") if (blk % 2) else ("L", "R")
                chase(pair[0], 0, 2); chase(pair[1], 2, 4)
                if ch is not None:
                    hit_("M", 1); hit_("M", 3, 1)
            elif stage == "walk":
                order = ["OL", "L", "M", "R"] if alt == 0 else ["OR", "R", "M", "L"]
                for b, k in enumerate(order):
                    hit_(k, b, b)
            elif stage == "outside_in":
                hit_("OL", 0); hit_("OR", 0)
                hit_("L", 1); hit_("R", 1)
                chase("M", 2, 4)
            elif stage == "trio":
                chase("L", 0, 2); chase("R", 0, 2)
                chase("M", 2, 4, 1); hit_("M", 0)
                hit_("L", 3, 1); hit_("R", 3, 1)
            elif stage == "even_odd":
                hit_("M", 0); chase("M", 1, 3, 2); hit_("M", 3, 1)      # the middle answers, no petals
                for k in ("L", "R"):
                    for b in (0, 2):
                        put(k, "hit", "10 Big Petals-Even", "On", q[b], q[b] + hit, p)
                    for b in (1, 3):
                        put(k, "hit", "09 Big Petals- Odd", "On", q[b], q[b] + hit, p)
                for k in ("OL", "OR"):
                    bed(k)
            elif stage == "orn_centre":
                for k in ("OL", "OR"):
                    bed(k); chase(k, 0, 2); chase(k, 2, 4, 1)
                chase("M", 0, 2, 2); hit_("M", 2)
            elif stage == "ping_pong":
                for b, k in enumerate(["OL", "L", "R", "OR"] if alt == 0 else ["OR", "R", "L", "OL"]):
                    hit_(k, b)
                bed("M")
            elif stage == "design_orn":
                design("OL"); design("OR")
                if ch is not None:
                    hit_("M", 0)
            elif stage == "design_ss":
                design("L"); design("R"); design("M", 1)
            elif stage == "design_mix":
                design("OL", 1); design("OR", 1); design("M")
            elif stage == "design_all":
                for k in PROPS:
                    design(k, 2 if k == "M" else 0)
            elif stage == "all":
                for k in PROPS:
                    bed(k)
                for k in ("OL", "OR"):
                    chase(k, 0, 2); chase(k, 2, 4, 1)
                for k in ("L", "R"):
                    chase(k, 1, 3, 2)
                hit_("M", 0); chase("M", 2, 4)
        # user (v2 "now it is too empty"): nobody goes dark - props that sit the block out keep a slow submodel bed
        # (a different one from the stage's), and in choruses the playing props get their bed under the chases
        playing = set(used)
        p0 = pal(bars[i0])
        for k, (name, fam) in PROPS.items():
            lk_f = lk[lkey(k)]
            if k not in playing:
                put(k, "bed", lk_f["rest"][0], lk_f["rest"][1], bars[i0], bars[i1], p0)
            elif ch is not None and stage not in ("all", "even_odd", "orn_centre"):
                put(k, "bed", lk_f["bed"][0], lk_f["bed"][1], bars[i0], bars[i1], p0)
    w.save()
    print(f"{w.count} effects on {', '.join(n for n, _ in PROPS.values())}")
    for sec, lk in looks.items():
        print(f"  {sec}: SS chases {lk['SS']['chase']} bed {lk['SS']['bed']}; ORN chases {lk['ORN']['chase']} bed {lk['ORN']['bed']}")
        print(f"      middle: chases {lk['MID']['chase']} hits {lk['MID']['hit']} bed {lk['MID']['bed']} designs {lk['MID']['design']}")
    import collections
    print("  stages:", dict(collections.Counter(s for _, _, s in stage_log)))


if __name__ == "__main__":
    main()
