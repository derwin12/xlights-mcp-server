"""The pixel forest (PixStake-R1..R7: 7 rows of 10 stakes, front R1 to back R7, each stake 5 pixels tall) as the sea
and the snow - user 2026-12-03 (Jason Mraz 'Snow in San Diego': "any other ideas for the pixel forest?" -> waves +
snow). Replaces Group - PixStakes' pipeline effects (Shockwaves / VU Meter) with effects on each stake row's height
submodels (Row 1 - Bottom .. Row 5 - Top: the Cube buffer runs up one face of a stake and down the other, so only the
Row submodels give true height).

    python scripts/add_forest_waves_snow.py SEQ.xsq --chorus "a-b;c-d;..." [--hook snow --title diego,acapulco]

Outside the hooks - WAVES: a dim sea on every stake; on each bar a swell rolls from the back row to the front, the
  water rising through the rows (deep blue, teal, sea glass) and cresting white on top as it reaches the front.
In the hooks - SNOW: a dim night with sparse white twinkle; on each beat flakes drop down one stake row (top to
  bottom), the rows taking turns; on each --hook word every stake's top flashes white; on each --title word a
  shimmer runs from the front row to the back.
Run add_end_fade.py after it (the stake rows are appended below the end-fade group).
"""
import argparse
import random
import xml.etree.ElementTree as ET

from add_nsr_trees import palette_text
from add_spinners_flakes import Writer, timing

ROWS = [f"PixStake-R{k}" for k in range(1, 8)]            # front (R1) to back (R7)
H = ["Row 1 - Bottom", "Row 2", "Row 3 - Mid", "Row 4", "Row 5 - Top"]
GROUP = "Group - PixStakes"
ON = "E_TEXTCTRL_Eff_On_End=0,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadein=0.08"
ON_HOLD = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadein=0.6,T_TEXTCTRL_Fadeout=0.6"
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=12,E_SLIDER_Twinkle_Steps=40,T_TEXTCTRL_Fadein=0.6,T_TEXTCTRL_Fadeout=0.6")
SHIMMER = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=60,E_SLIDER_Twinkle_Steps=8")
WATER = ["#0030C0", "#0060FF", "#00C0B0", "#80F0E0", "#FFFFFF"]     # bottom to top of a swell


def words(r, prefixes):
    tr = next((e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Lyrics"), None)
    if tr is None:
        return []
    L = tr.findall("EffectLayer")
    lay = L[1] if len(L) > 1 else L[0]
    return sorted(int(e.get("startTime")) for e in lay.iter("Effect")
                  if (e.get("label") or "").lower().strip(",.!?'\"").startswith(tuple(prefixes)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True, help="hook spans in seconds 'a-b;c-d' (snow); the rest is waves")
    ap.add_argument("--hook", default="snow", help="word prefix: tops flash white")
    ap.add_argument("--title", default="diego,acapulco", help="word prefixes: shimmer front to back")
    ap.add_argument("--seed", default="forest")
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

    bars = timing(w.r, "Bars")
    beats = timing(w.r, "Beats")
    end = int(float(w.r.findtext("head/sequenceDuration")) * 1000)
    hooks = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    marks = [0] + [t for h in hooks for t in h] + [end]
    spans = [(marks[i], marks[i + 1], i % 2 == 1) for i in range(len(marks) - 1) if marks[i + 1] - marks[i] > 300]
    rng = random.Random(a.seed)

    # the group's own pipeline effects go: the stake rows carry the forest now
    grp = next(e for e in w.eff if e.get("name") == GROUP and e.get("type") == "model")
    for lay in grp.findall("EffectLayer"):
        for f in list(lay):
            lay.remove(f)
    while len(grp.findall("EffectLayer")) < 2:
        grp.insert(len(grp.findall("EffectLayer")), ET.Element("EffectLayer"))
    els = {m: w.reset(m) for m in ROWS}
    hook_words, title_words = words(w.r, [a.hook]), words(w.r, a.title.split(","))
    n0 = w.count
    for s0, s1, snow in spans:
        # the base on the GROUP (an earlier row): a whole-model effect on a stake row would cover its own submodel
        # rows (QA v2: only the base showed). Dim sea / dim night (layer 1), sparse twinkle in the snow (layer 0)
        w.add(grp, "(whole)", "On", s0, s1, ON_HOLD, pal("#0040C0" if not snow else "#203070", brightness=45), layer=1)
        if snow:
            w.add(grp, "(whole)", "Twinkle", s0, s1, TWINKLE, pal("#FFFFFF", "#C0E8FF"), layer=0)
        if not snow:
            # a swell per bar, back row to front; it builds higher as it nears the shore
            for b0, b1 in zip(bars, bars[1:]):
                if b0 < s0 or b0 >= s1 - 200:
                    continue
                d = min(b1, s1) - b0
                for i, m in enumerate(reversed(ROWS)):           # R7 first
                    t = b0 + int(i * d * 0.75 / 6)
                    top = 3 + (1 if i >= 3 else 0) + (1 if i >= 5 else 0)    # crest height 3 -> 5 at the front
                    for h in range(top):
                        th = t + h * 60
                        w.add(els[m], H[h], "On", th, min(th + int(d * 0.55), s1), ON, pal(WATER[h + (5 - top)]))
        else:
            # flakes: on each beat one stake row's flake drops top to bottom
            order = list(range(7))
            for k, bt in enumerate([b for b in beats if s0 <= b < s1 - 600]):
                if k % 7 == 0:
                    rng.shuffle(order)
                m = ROWS[order[k % 7]]
                for j, h in enumerate(reversed(range(5))):
                    th = bt + j * 110
                    w.add(els[m], H[h], "On", th, th + 260, ON, pal("#FFFFFF"))
            for t in [t for t in hook_words if s0 <= t < s1]:
                for m in ROWS:
                    w.add(els[m], H[4], "On", t, t + 450, ON, pal("#FFFFFF"))
            for t in [t for t in title_words if s0 <= t < s1]:
                for i, m in enumerate(ROWS):                     # front to back
                    th = t + i * 90
                    for h in (1, 2, 3):
                        w.add(els[m], H[h], "Twinkle", th, th + 400, SHIMMER, pal("#FFFFFF", "#FFC040"))
    w.save()
    print(f"{w.count - n0} effects on {', '.join(ROWS)} ({len(spans)} spans; {len(hook_words)} '{a.hook}' flashes, "
          f"{len(title_words)} title shimmers); {GROUP} cleared")


if __name__ == "__main__":
    main()
