"""A word-by-word build across the yard on each title line (user 2026-12-08, Meet Me Next Christmas: "visual cues
for 'meet me next christmas'" -> picked the pixel forest, the house outline, a canes + poles countdown and the floods).

    python scripts/add_title_build.py SEQ.xsq --lines lines.json --colors "#E0240C,#20A818,#36CEEC" --gold "#DCAF0F"

lines.json: [[w1, w2, w3, payoff, payoff_end], ...] - onsets (s) of the three lead-in words, the payoff word's onset and
its end (e.g. meet / me / next / christmas). Per line:

  pixel forest   PixStake-R1+R2, then R3+R4, then R5-R7 light in the word's colour and hold (front to back); on the
                 payoff the whole forest twinkles gold + white and fades
  house outline  Group - House Outline draws in left to right across the three words (Wipe) in gold, a white flash
                 on the payoff, gold hold, fade
  countdown      Cane-1 / Cane-2 / Cane-3+4 and Pixie Pole 1+2 / 3+4 / 5+6 light one slice per word; all flash white
                 on the payoff and fade
  floods         Group - Floods steps up in brightness per word (35 / 60 / 85 %), full gold on the payoff, fade

Model rows (stakes, canes, poles) are added at the END of the sequence so they win over the group rows above them -
they carry only these effects. The two group rows get a new top layer. Backup .pretitlebuild - to re-run, copy the
backup back first (a second run stacks another top layer on the group rows).
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer
from add_star_parts import on, palette

STAKES = [["PixStake-R1", "PixStake-R2"], ["PixStake-R3", "PixStake-R4"], ["PixStake-R5", "PixStake-R6", "PixStake-R7"]]
CANES = [["Cane-1"], ["Cane-2"], ["Cane-3", "Cane-4"]]
POLES = [["Pixie Pole 1", "Pixie Pole 2"], ["Pixie Pole 3", "Pixie Pole 4"], ["Pixie Pole 5", "Pixie Pole 6"]]
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=60,E_SLIDER_Twinkle_Steps=20,T_TEXTCTRL_Fadeout={fo:.2f}")


def top_layer(el):
    lays = el.findall("EffectLayer")
    new = ET.Element("EffectLayer")
    el.insert(list(el).index(lays[0]) if lays else len(el), new)
    return new


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--lines", required=True)
    ap.add_argument("--colors", required=True, help="three hexes, one per lead-in word")
    ap.add_argument("--gold", default="#DCAF0F")
    ap.add_argument("--hold", type=float, default=0.8, help="seconds after the payoff word ends")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".pretitlebuild"))
    lines = json.load(open(a.lines))
    cols = a.colors.split(",")
    w = Writer(a.xsq)
    ms = lambda t: int(round(t * 40)) * 25                  # seconds -> ms on the 25 ms frame grid
    rows = {}

    def row(name):
        if name not in rows:
            rows[name] = w.reset(name)
        return rows[name]

    groups = {g: next(e for e in w.eff if e.get("name") == g and e.get("type") == "model")
              for g in ("Group - House Outline", "Group - Floods")}
    glay = {g: top_layer(el) for g, el in groups.items()}

    def gadd(g, t0, t1, st, pal):
        ET.SubElement(glay[g], "Effect", {"ref": w.ref(st), "name": "Twinkle" if "Twinkle" in st else "On",
                                          "startTime": str(t0), "endTime": str(t1), "palette": pal})

    white = palette(w, "#FFFFFF")
    gold = palette(w, a.gold)
    goldw = palette(w, a.gold, "#FFFFFF")
    n = 0
    for w1, w2, w3, pay, pend in lines:
        T = [ms(w1), ms(w2), ms(w3)]
        P, E = ms(pay), ms(pend + a.hold)
        for k in range(3):
            pk = palette(w, cols[k])
            for m in STAKES[k]:                                      # forest: build front to back, hold
                w.add(row(m), "(whole)", "On", T[k], P, on(fi=0.15, fo=0), pk)
            for m in CANES[k] + POLES[k]:                            # countdown slices
                w.add(row(m), "(whole)", "On", T[k], P, on(fi=0.05, fo=0), pk)
            nxt = T[k + 1] if k < 2 else P                           # floods step up
            lvl = (35, 60, 85)[k]
            gadd("Group - Floods", T[k], nxt, on(fi=0.1 if k == 0 else 0, fo=0, start=lvl, end=lvl), pk)
        for m in sum(STAKES, []):
            w.add(row(m), "(whole)", "Twinkle", P, E, TWINKLE.format(fo=0.5), goldw)
        for m in sum(CANES, []) + sum(POLES, []):
            w.add(row(m), "(whole)", "On", P, E, on(fo=0.5, start=100, end=30), white)
        # outline draws in across the three words, flashes white on the payoff, holds gold
        wipe = (on(fo=0) + f",T_CHOICE_In_Transition_Type=Wipe,T_SLIDER_In_Transition_Adjust=0,"
                f"T_TEXTCTRL_Fadein={(P - T[0]) / 1000:.2f}")
        gadd("Group - House Outline", T[0], P, wipe, gold)
        gadd("Group - House Outline", P, P + 250, on(fo=0), white)
        gadd("Group - House Outline", P + 250, E, on(fo=0.5), gold)
        gadd("Group - Floods", P, E, on(fo=0.5), gold)
        n += 1
    w.save()
    print(f"{n} title lines; model rows {sorted(rows)}")


if __name__ == "__main__":
    main()
