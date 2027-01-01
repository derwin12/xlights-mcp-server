"""Per-sphere moves on the six Pixie Spheres instead of the all-song group twinkle (user 2026-12-08, Jackson 5 'Santa
Claus Is Coming To Town': "what do we place on the spheres? any options there?" -> "go with your sphere
recommendations"). Settings are the user's own most-used sphere moves (production: Shockwave #1, SingleStrand-style
hops, 3D Spirals, On).

    python scripts/add_sphere_moves.py SEQ.xsq --chorus "a-b;c-d" --bells town --bridge 51.5-64.3 \
        --sleep sleeping --wake awake [--verse "#C0DCFF,#FFFFFF,#50A8FF"] [--hops "#FF2840,#40D8FF,#FFFFFF"]

  verses   slow 3D Spirals turning on every sphere (neighbours turn opposite ways), ice / white
  choruses a dim bed, one sphere lit per beat hopping 1 -> 6 -> 1 (the reindeer crossing), a middle-out burst
           (3+4, 2+5, 1+6) on every bar's downbeat; the colour changes each bar
  bells    on each --bells word a white Shockwave rings out of one sphere, walking 1 -> 6 through a chorus and
           back 6 -> 1 in the next (sleigh bells)
  bridge   the spheres glow ice blue, go out one by one from the --sleep word, all pop back white on the --wake word,
           then violet / ice to the bridge's end
Rows Sphere 1..6 go at the end of the sequence (they win over the group row); Group - Pixie Spheres is emptied.
Backup .prespheres. Re-run add_end_fade.py afterwards, then check_xsq_refs.py.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer, timing
from add_star_parts import on, palette

SPHERES = [f"Sphere {k}" for k in range(1, 7)]
SPIRAL = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Spirals_3D=1,E_CHECKBOX_Spirals_Blend=1,"
          "E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=2,E_SLIDER_Spirals_Rotation=20,"
          "E_SLIDER_Spirals_Thickness=50,E_TEXTCTRL_Spirals_Movement={mv},T_TEXTCTRL_Fadein=0.50,T_TEXTCTRL_Fadeout=0.50")
BELL = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=0,E_NOTEBOOK_Shockwave=Position,"
        "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
        "E_SLIDER_Shockwave_Cycles=1,E_SLIDER_Shockwave_End_Radius=50,E_SLIDER_Shockwave_End_Width=30,"
        "E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=5")


def spans(txt):
    return [tuple(int(float(v) * 1000) for v in p.split("-")) for p in (txt or "").split(";") if p]


def words(r, prefix, track="Lyrics"):
    el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == track)
    lay = el.findall("EffectLayer")[1]
    return [int(w.get("startTime")) for w in lay if (w.get("label") or "").lower().startswith(prefix)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--bells", default="town")
    ap.add_argument("--bridge", default="")
    ap.add_argument("--sleep", default="sleeping")
    ap.add_argument("--wake", default="awake")
    ap.add_argument("--verse", default="#C0DCFF,#FFFFFF,#50A8FF")
    ap.add_argument("--hops", default="#FF2840,#40D8FF,#FFFFFF")
    ap.add_argument("--bridge-colors", default="#A860FF,#C0DCFF")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prespheres"))
    w = Writer(a.xsq)
    r = w.r
    end = int(float(r.findtext("head/sequenceDuration")) * 1000) - 700
    beats = timing(r, "Beats")
    bars = set(timing(r, "Bars"))
    chorus = spans(a.chorus)
    bridge = spans(a.bridge)
    g = w.reset("Group - Pixie Spheres")                     # empty the group row
    rows = {}
    for m in SPHERES:
        el = w.reset(m)
        ET.SubElement(el, "EffectLayer")                    # 3 layers: 0 bells, 1 hops, 2 base
        rows[m] = el
    plan = {(m, k): [] for m in SPHERES for k in range(3)}

    def put(m, layer, name, t0, t1, st, pal):
        plan[(m, layer)].append((int(t0), int(t1), name, st, pal))

    vpal = palette(w, *a.verse.split(","))
    hop_cols = a.hops.split(",")
    # base: verses (spirals), choruses (dim bed), bridge (ice -> out one by one -> white -> violet / ice)
    marks = sorted({300, end} | {x for s in chorus + bridge for x in s})
    for t0, t1 in zip(marks, marks[1:]):
        if t1 - t0 < 400:
            continue
        if any(x <= t0 < y for x, y in chorus):
            for m in SPHERES:
                put(m, 2, "On", t0, t1, on(fi=0.2, fo=0.2, start=22, end=22), palette(w, hop_cols[1]))
        elif any(x <= t0 < y for x, y in bridge):
            sl = [t for t in words(r, a.sleep) if t0 <= t < t1]
            wk = [t for t in words(r, a.wake) if t0 <= t < t1]
            sl = sl[0] if sl else t0 + 1000
            wk = wk[0] if wk and wk[0] > sl else min(t1, sl + 3000)
            ice = palette(w, a.bridge_colors.split(",")[1])
            for k, m in enumerate(SPHERES):
                out = sl + k * (wk - sl - 300) // 6
                put(m, 2, "On", t0, out + 300, on(fi=0.4, fo=0.4, start=60, end=60), ice)
                put(m, 2, "On", wk, wk + 350, on(fo=0.15), palette(w, "#FFFFFF"))
                put(m, 2, "Spirals", wk + 350, t1, SPIRAL.format(mv=(1.0, -1.0)[k % 2]),
                    palette(w, *a.bridge_colors.split(",")))
        else:
            for k, m in enumerate(SPHERES):
                put(m, 2, "Spirals", t0, t1, SPIRAL.format(mv=(1.0, -1.0)[k % 2]), vpal)
    # choruses: one sphere per beat hopping 1 -> 6 -> 1, middle-out bursts on the downbeats
    order = list(range(6)) + list(range(4, 0, -1))
    for ci, (x, y) in enumerate(chorus):
        bb = [b for b in beats if x <= b < y]
        bar_k = 0
        for k, (b0, b1) in enumerate(zip(bb, bb[1:] + [y])):
            if b0 in bars:
                bar_k += 1
            pal = palette(w, hop_cols[bar_k % len(hop_cols)])
            if b0 in bars:
                for j, pair in enumerate(((2, 3), (1, 4), (0, 5))):
                    for i in pair:
                        put(SPHERES[i], 1, "On", b0 + j * 80, b0 + j * 80 + 380, on(fo=0.25), pal)
            else:
                i = order[k % len(order)]
                put(SPHERES[i], 1, "On", b0, b0 + int((b1 - b0) * 0.9), on(fo=0.2), pal)
    # bells: a white ring out of one sphere per hook word, walking across and back
    bell_pal = palette(w, "#FFFFFF", hop_cols[1])
    for ci, (x, y) in enumerate(chorus):
        for k, t in enumerate(t for t in words(r, a.bells) if x <= t < y):
            i = k % 6 if ci % 2 == 0 else 5 - k % 6
            put(SPHERES[i], 0, "Shockwave", t, t + 600, BELL, bell_pal)
    n = 0
    for (m, layer), items in plan.items():
        for t0, t1, name, st, pal in sorted(items):
            w.add(rows[m], "(whole)", name, t0, min(t1, end + 650), st, pal, layer=layer)
            n += 1
    w.save()
    print(f"{n} effects on {', '.join(SPHERES)}; Group - Pixie Spheres emptied")
    _ = g


if __name__ == "__main__":
    main()
