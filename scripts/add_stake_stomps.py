"""Stomps across the pixel forest for a 'thumpity thump thump' finale - user 2026-12-07 (Gene Autry 'Frosty The
Snowman': "can we do something special for the pixel stakes for the thumpity thumpity thump").

The forest is PixStake-R1..R7 (front to back), 10 stakes each (SubModel-1..10 = one stake), 5 pixels high
(Row 1 - Bottom .. Row 5 - Top), so it is a 7x10 grid of stakes:
  roll word ('thumpity')  a drum roll: three quick pulses climbing the whole forest (1, 2, then 3 rows high)
  each stomp ('thump')    Frosty's foot lands on one stake: it flashes white and a ring of light spreads across the
                          grid stake by stake (white -> ice -> navy); the steps walk the forest diagonally from the back
                          to the front (the other way on the next run); the stomped stake stays lit dimly - a footprint.
                          The very last stomp rings gold.
  after the stomps        snow: a flake drops down one stake row on each beat; every stake top flashes on --snow words
Under it all, from the first roll word to the end, Group - PixStakes is a dim night (its story effects are cut there).

    python scripts/add_stake_stomps.py SEQ.xsq [--roll thumpity --stomp thump --snow snow]

Run after the stakes story (gaf_stakes.py replaces the group row) and before add_end_fade.py (the stake rows are
appended below the end-fade group).
"""
import argparse
import math
import random
import xml.etree.ElementTree as ET

from add_nsr_trees import palette_text
from add_spinners_flakes import Writer, timing

ROWS = [f"PixStake-R{k}" for k in range(1, 8)]            # front (R1) to back (R7)
STAKES = [f"SubModel-{k}" for k in range(1, 11)]
H = ["Row 1 - Bottom", "Row 2", "Row 3 - Mid", "Row 4", "Row 5 - Top"]
GROUP = "Group - PixStakes"
FLASH = "E_TEXTCTRL_Eff_On_End=0,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadein=0.04"
HOLD = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadein=0.15,T_TEXTCTRL_Fadeout=0.6"
BASE = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadein=0.4,T_TEXTCTRL_Fadeout=2.0"
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=10,E_SLIDER_Twinkle_Steps=40,T_TEXTCTRL_Fadein=0.6,T_TEXTCTRL_Fadeout=2.0")
WHITE, ICE, NAVY, GOLD, PRINT, NIGHT = "#FFFFFF", "#7EB6D4", "#24427A", "#D6C230", "#C8E0F0", "#203070"


def words(r):
    tr = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Lyrics")
    L = tr.findall("EffectLayer")
    lay = L[1] if len(L) > 1 else L[0]
    return sorted((int(e.get("startTime")), int(e.get("endTime")), (e.get("label") or "").lower().strip(",.!?'\""))
                  for e in lay.iter("Effect"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--roll", default="thumpity")
    ap.add_argument("--stomp", default="thump")
    ap.add_argument("--snow", default="snow")
    a = ap.parse_args()
    w = Writer(a.xsq)
    pals = w.r.find("ColorPalettes")
    cache = {}

    def pal(*cols, brightness=100):
        key = (cols, brightness)
        if key not in cache:
            ET.SubElement(pals, "ColorPalette").text = palette_text(*cols, brightness=brightness)
            cache[key] = str(len(pals) - 1)
        return cache[key]

    ws = words(w.r)
    end = int(float(w.r.findtext("head/sequenceDuration")) * 1000)
    beats = timing(w.r, "Beats")
    rolls = [i for i, x in enumerate(ws) if x[2] == a.roll]
    if not rolls:
        raise SystemExit(f"no '{a.roll}' in the Lyrics words")
    start = ws[rolls[0]][0] - 100
    rng = random.Random("stomps")

    # Group - PixStakes: cut its story from the first roll word, a dim night (+ sparse twinkle) instead
    grp = next(e for e in w.eff if e.get("name") == GROUP and e.get("type") == "model")
    for lay in grp.findall("EffectLayer"):
        for f in list(lay):
            s0, s1 = int(f.get("startTime")), int(f.get("endTime"))
            if s0 >= start - 50:
                lay.remove(f)
            elif s1 > start:
                f.set("endTime", str(start))
    while len(grp.findall("EffectLayer")) < 2:
        grp.append(ET.Element("EffectLayer"))
    L = grp.findall("EffectLayer")
    w.add(grp, "(whole)", "On", start, end, BASE, pal(NIGHT, brightness=40), layer=len(L) - 1)
    w.add(grp, "(whole)", "Twinkle", start, end, TWINKLE, pal(WHITE, ICE), layer=0)

    ev = {}                                       # (row model, submodel) -> [(t0, t1, prio, settings, palette)]

    def put(m, sub, t0, t1, prio, st, p):
        ev.setdefault((m, sub), []).append((int(t0), int(t1), prio, st, p))

    runs = []
    for j, i in enumerate(rolls):
        k = i + 1
        stomps = []
        while k < len(ws) and ws[k][2] == a.stomp:
            stomps.append(ws[k][0])
            k += 1
        after = ws[k][0] if k < len(ws) else end
        nxt = ws[rolls[j + 1]][0] if j + 1 < len(rolls) else end
        runs.append((ws[i], stomps, after, nxt))

    n_stomps = 0
    for j, ((r0, r1, _), stomps, after, nxt) in enumerate(runs):
        # the drum roll: three pulses, 1 / 2 / 3 rows high, on every stake row
        d = max(120, (r1 - r0) // 3)
        for p in range(3):
            t = r0 + p * d
            for m in ROWS:
                for h in range(p + 1):
                    put(m, H[h], t + h * 30, t + d + 120, 2, FLASH, pal(WHITE if p == 2 else ICE))
        # the stomps: walk back -> front, left -> right (then right -> left)
        n = len(stomps)
        for k, t in enumerate(stomps):
            f = k / max(1, n - 1)
            rr = round(6 - 6 * f)
            cc = round(1 + 7 * f) if j % 2 == 0 else round(8 - 7 * f)
            cc = min(9, max(0, cc + (1 if k % 2 else -1)))           # left foot / right foot
            last = j == len(runs) - 1 and k == n - 1
            for r in range(7):
                for c in range(10):
                    dist = math.hypot(r - rr, c - cc)
                    if dist > 8.5:
                        continue
                    ts = t + int(dist * 55)
                    col = (GOLD if last else WHITE) if dist < 2.6 else (ICE if dist < 5.2 else NAVY)
                    put(ROWS[r], STAKES[c], ts, ts + 300 + (250 if dist < 0.5 else 0), 3, FLASH,
                        pal(col, brightness=100 if dist < 5.2 else 70))
            # the footprint, until the next run starts (or the song ends)
            put(ROWS[rr], STAKES[cc], t + 560, min(nxt, end) - 100, 1, HOLD, pal(PRINT, brightness=45))
            n_stomps += 1
        # snow after the stomps: a flake down one stake row per beat; tops flash on the snow word
        order = list(range(7))
        for k, bt in enumerate([b for b in beats if after <= b < min(nxt, end) - 600]):
            if k % 7 == 0:
                rng.shuffle(order)
            m = ROWS[order[k % 7]]
            for q, h in enumerate(reversed(range(5))):
                th = bt + q * 110
                put(m, H[h], th, th + 260, 2, FLASH, pal(WHITE))
        for t in [x[0] for x in ws if x[2] == a.snow and after <= x[0] < nxt]:
            for m in ROWS:
                put(m, H[4], t, t + 600, 3, FLASH, pal(WHITE))

    # paint each submodel row: higher priority first, lower ones fill the gaps (one effect at a time per row)
    els = {m: w.reset(m) for m in ROWS}
    for (m, sub), items in sorted(ev.items()):
        taken, pieces = [], []
        for t0, t1, prio, st, p in sorted(items, key=lambda x: (-x[2], x[0])):
            segs = [(t0, t1)]
            for u0, u1 in taken:
                segs = [s for a0, a1 in segs for s in ((a0, min(a1, u0)), (max(a0, u1), a1)) if s[1] - s[0] >= 60]
            for s in segs:
                pieces.append((s[0], s[1], st, p))
                taken.append(s)
        for t0, t1, st, p in sorted(pieces):
            w.add(els[m], sub, "On", t0, t1, st, p)
    w.save()
    print(f"{w.count} effects: {len(runs)} drum rolls, {n_stomps} stomps; {GROUP} is a dim night from "
          f"{start / 1000:.2f} s")


if __name__ == "__main__":
    main()
