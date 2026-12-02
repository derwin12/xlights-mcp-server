"""Submodel choreography for the two ChromaFlakes and EFlake46 (user 2026-12-02: "can we review the chromaflake and
eflake - are we making use of submodels there too?" - same approach as the spinners, add_spinner_submodels.py).

    python scripts/add_flake_submodels.py SEQ.xsq --chorus "38.1-68.7;94.8-125.3;..." [--palette-row "Group - Arches"]

Replaces the rows of ChromaFlake 36 3 Prong - 01L / 02R and EFlake46 (what add_spinners_flakes.py put there).
Everything is on submodels, from two sources:
  mined     the user's own settings per submodel/effect (spinner_submodel_moves.json, CF| / EF| keys)
  designed  moves made from the flakes' geometry (spinner_designs.py CF / EF): arm clock, snowburst, spoke swap,
            heartbeat, frost on the ChromaFlakes; burst out, star size, weave, bloom, arm clock, backlight glow on
            the EFlake
Each section picks its own moves; each 2-bar block takes a STAGE so the three flakes don't always play together:
  verses   ChromaFlake pair (designed, right one mirrored), EFlake solo, arm relay (one arm at a time round the
           left flake, then on round the right one), the user's own chases (Arms / Spokes A-B, Spokes + Tips fill),
           call and response (left flake 1-2, EFlake 2-3, right flake 3-4)
  choruses the verse stages plus all three designed, and a burst together (snowbursts + EFlake burst); a whole-flake
           Shockwave only on each chorus's first downbeat
Flakes sitting a block out keep a quiet bed (ChromaFlake arms twinkle, EFlake backlights twinkle). Small centre parts
(ChromaFlake Inner Star, EFlake Petals) always play with an outer part (Tips / Outer Ring). Fades as on the spinners.
Re-run add_end_fade.py afterwards.
"""
import argparse
import collections
import random
from pathlib import Path

from add_spinners_flakes import Writer, timing, mv
from add_spinner_submodels import with_fade, settings
from spinner_designs import MOVES as DESIGNS, mirror_settings, TWINKLE

CFL, CFR, EF = "ChromaFlake 36 3 Prong - 01L", "ChromaFlake 36 3 Prong - 02R", "EFlake46"
PROPS = {"CL": (CFL, "CF"), "EF": (EF, "EF"), "CR": (CFR, "CF")}
ARM_MIRROR = {f"Arm{k}": f"Arm{7 - k}" for k in range(1, 7)}
CENTRE_PAIR = {"CF": {"Inner Star": ["Tips", "Outer Ring"]}, "EF": {"Petals": ["Tips", "Backlights"]}}
POOLS = {
    "CF": {"chase": ["Arms", "Spokes A", "Spokes B", "Inner Star"],
           "hit": [("Inner Star", "On"), ("Arms", "Fill"), ("Tips", "On"), ("Outer Ring", "On")],
           "bed": [("Inner Star", "Pinwheel"), ("Arms", "Bars"), ("Arms", "Pinwheel")]},
    "EF": {"chase": ["Spokes", "Tips", "Spinner", "Arms", "Burst"],
           "hit": [("Tips", "Fill"), ("Tips", "On"), ("Spokes", "Shockwave"), ("Petals", "Fill")],
           "bed": [("Tips", "Pinwheel"), ("Spokes", "Pinwheel"), ("Spokes", "Spirals"), ("Petals", "Color Wash"),
                   ("Spinner", "Pinwheel"), ("Burst", "Pinwheel")]},
}
REST = {"CF": ("Arms", "Twinkle", TWINKLE), "EF": ("Backlights", "Twinkle", TWINKLE)}
VERSE_STAGES = ["cf_pair", "ef_solo", "relay", "mined", "call_response", "cf_pair", "ef_solo"]
CHORUS_STAGES = VERSE_STAGES + ["all_design", "burst_together", "all_design"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--palette-row", default="Group - Arches")
    ap.add_argument("--seed")
    a = ap.parse_args()
    import xml.etree.ElementTree as ET
    layout = ET.parse(Path(a.xsq).parent / "xlights_rgbeffects.xml").getroot()
    models = {m.get("name"): {s.get("name") for s in m.findall("subModel")} for m in layout.find("models")}
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(marks) if s <= t + 30), marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    rng = random.Random((a.seed or Path(a.xsq).stem) + "/flake-submodels")
    els = {k: w.reset(n) for k, (n, _) in PROPS.items()}
    used = set()

    def put(key, kind, sub, eff, t0, t1, p, st=None, pair=True):
        name, fam = PROPS[key]
        if key == "CR":
            sub = ARM_MIRROR.get(sub, sub)
        if sub not in models[name]:
            return
        if st is None:
            st = settings(fam, sub, eff)
            if st is None:
                return
        elif key == "CR":
            st = mirror_settings(st)
        used.add(key)
        w.add(els[key], sub, eff, t0, t1, with_fade(st, kind, t1 - t0), p)
        if pair and sub in CENTRE_PAIR[fam]:
            rows = {l.get("name"): l for l in els[key].findall("SubModelEffectLayer")}
            outs = [o for o in CENTRE_PAIR[fam][sub] if o in models[name]]
            free = [o for o in outs if o not in rows or not len(rows[o]) or int(rows[o][-1].get("endTime")) <= t0]
            o = (free or outs or [None])[0]
            if o:
                po = settings(fam, o, eff) or st
                w.add(els[key], o, eff, t0, t1, with_fade(po, kind, t1 - t0), p)

    looks, last = {}, {}

    def pick3(fam, kind):
        """3 designed moves, new ones first (CF has only 5, so one of the last section's may come back)."""
        prev = last.get((fam, kind), [])          # the last verse's / chorus's picks
        new = [d for d in DESIGNS[fam] if d not in prev]
        out = rng.sample(new, min(3, len(new)))
        out += rng.sample([d for d in DESIGNS[fam] if d not in out], 3 - len(out))
        last[(fam, kind)] = out
        return out

    def look(sec):
        if sec not in looks:
            lk = {}
            for fam, pool in POOLS.items():
                lk[fam] = {"chase": rng.sample(pool["chase"], 2), "hit": rng.sample(pool["hit"], 2),
                           "bed": rng.choice(pool["bed"]),
                           "design": pick3(fam, sec[0])}
            looks[sec] = lk
        return looks[sec]

    log, bags = [], {}
    for blk in range((len(bars) - 1 + 1) // 2):
        i0, i1 = blk * 2, min(blk * 2 + 2, len(bars) - 1)
        t0 = bars[i0]
        ch = in_chorus(t0 + 10)
        sec = ("c", ch) if ch is not None else ("v", sum(1 for c0, _ in choruses if c0 <= t0))
        lk = look(sec)
        first = ch is not None and (blk == 0 or in_chorus(bars[i0 - 1] + 10) != ch)
        bag = bags.setdefault(sec, [])
        if not bag:
            opts = CHORUS_STAGES if ch is not None else VERSE_STAGES
            bag.extend(rng.sample(opts, len(opts)))
            if log and bag[0] == log[-1]:
                bag.append(bag.pop(0))
        stage = "burst_together" if first else bag.pop(0)
        log.append(stage)
        used.clear()
        for i in range(i0, i1):
            q = [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(5)]
            beat = q[1] - q[0]
            hit = min(int(beat * 0.9), 600)
            p = pal(q[0])
            alt = i - i0

            def design(key, n=0, name=None):
                fam = PROPS[key][1]
                beats, fxs = DESIGNS[fam][name or lk[fam]["design"][n % 3]]
                for f in fxs:
                    put(key, f.kind, f.sub, f.eff, q[0] + int(f.b0 * 4 / beats * beat),
                        q[0] + int(f.b1 * 4 / beats * beat), p, st=f.settings, pair=False)

            def chase(key, b0, b1, n=0):
                fam = PROPS[key][1]
                put(key, "chase", lk[fam]["chase"][(n + alt) % 2], "SingleStrand", q[b0], q[b1], p)

            def hit_(key, b, n=0):
                fam = PROPS[key][1]
                sub, eff = lk[fam]["hit"][n % 2]
                put(key, "hit", sub, eff, q[b], q[b] + hit, p)

            if stage == "cf_pair":
                design("CL"); design("CR")
            elif stage == "ef_solo":
                design("EF", 1)
            elif stage == "relay":        # one arm at a time round the left flake (bar 1), then the right (bar 2)
                key = "CL" if alt == 0 else "CR"
                for k in range(6):
                    s0 = q[0] + int(k * 4 / 6 * beat)
                    put(key, "hit", f"Arm{k + 1}", "On", s0, s0 + int(0.7 * beat), p,
                        st=DESIGNS["CF"]["arm_clock"][1][0].settings, pair=False)
                if ch is not None:
                    hit_("EF", 0)
            elif stage == "mined":       # the user's own chases
                for key in ("CL", "CR"):
                    chase(key, 0 if key == "CL" else 1, 2 if key == "CL" else 3)
                    hit_(key, 2 if key == "CL" else 3)
                chase("EF", 1, 3); hit_("EF", 0, 1)
                if ch is not None:
                    b, e = lk["EF"]["bed"]
                    if alt == 0:
                        put("EF", "bed", b, e, bars[i0], bars[i1], p)
            elif stage == "call_response":
                chase("CL", 0, 2); hit_("EF", 1); hit_("EF", 2, 1); chase("CR", 2, 4)
            elif stage == "all_design":
                design("CL"); design("CR"); design("EF")
            elif stage == "burst_together":
                design("CL", name="snowburst"); design("CR", name="snowburst"); design("EF", name="burst_out")
                if first and alt == 0:
                    for key, (name, fam) in PROPS.items():
                        w.add(els[key], "(whole)", "Shockwave", q[0], q[0] + min(600, beat),
                              with_fade(mv("ChromaFlake" if fam == "CF" else "EFlake", "(whole)", "Shockwave"),
                                        "hit", 600), p)
        # flakes that sat the block out keep a quiet bed
        for key, (name, fam) in PROPS.items():
            if key not in used:
                sub, eff, st = REST[fam]
                put(key, "bed", sub, eff, bars[i0], bars[i1], pal(bars[i0]), st=st, pair=False)
    w.save()
    print(f"{w.count} effects on {', '.join(n for n, _ in PROPS.values())}")
    print("  stages:", dict(collections.Counter(log)))
    for sec, lk in looks.items():
        print(f"  {sec}: CF {lk['CF']['design']}  EF {lk['EF']['design']}")


if __name__ == "__main__":
    main()
