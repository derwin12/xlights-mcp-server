"""Show a gnome's eyes while it sings (user 2026-12-03: "when he is singing you can change the state so the eyes show").

    python scripts/add_gnome_eyes.py SEQ.xsq [--model "Nellis Gnome"] [--state eyes] [--track Lyrics] [--gap 4]
           [--closed "cant look" ...]

The user's own set-up (A Bar Song Tipsy, Back In Black, ...): a State effect with the model's eyes state definition
(Color Graduate, State <ALL>) on a NEW top layer of the gnome's row, over each sung stretch; the Faces effect stays
below it. Sung stretches = the phrases of --track merged when less than --gap seconds apart. Re-running replaces
the layer. Re-run add_end_fade.py after (its fade must stay the top layer).
--closed WORDS (user 2026-12-03, Mr. Brightside): keep the eyes shut through every phrase of --track whose words
contain these words in a row (letters only: "cant look" matches can't / can&apos;t look).
"""
import argparse
import re
import xml.etree.ElementTree as ET

from add_spinners_flakes import Writer

# the palette the user's Nellis Gnome State effects use (A Bar Song Tipsy)
PALETTE = ("C_BUTTON_Palette1=#FFFFFF,C_BUTTON_Palette2=#FF0000,C_BUTTON_Palette3=#953D2D,C_BUTTON_Palette4=#C17C57,"
           "C_BUTTON_Palette5=#248080,C_BUTTON_Palette6=#24626F,C_BUTTON_Palette7=#1352E6,C_BUTTON_Palette8=#FFFFFF,"
           "C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=1,C_CHECKBOX_Palette3=1,C_CHECKBOX_Palette4=1,"
           "C_CHECKBOX_Palette5=1,C_CHECKBOX_Palette6=1,C_CHECKBOX_Palette7=1,C_CHECKBOX_Palette8=0")
MARK = "X_Effect_Description=Gnome eyes while singing"


def letters(label):
    return re.sub(r"[^a-z]", "", (label or "").lower().replace("apos", ""))


def closed_phrases(track, wanted):
    """Phrase spans (layer 0) holding any of the wanted word runs (words on layer 1)."""
    lays = track.findall("EffectLayer")
    if not wanted or len(lays) < 2:
        return []
    words = sorted((int(e.get("startTime")), letters(e.get("label"))) for e in lays[1])
    out = []
    for want in wanted:
        run = [letters(w) for w in want.split()]
        for i in range(len(words) - len(run) + 1):
            if [w for _, w in words[i:i + len(run)]] == run:
                t = words[i][0]
                p = next(((int(e.get("startTime")), int(e.get("endTime"))) for e in lays[0]
                          if int(e.get("startTime")) <= t < int(e.get("endTime"))), None)
                if p and p not in out:
                    out.append(p)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--model", default="Nellis Gnome")
    ap.add_argument("--state", default="eyes", help="the model's state definition holding the eyes")
    ap.add_argument("--track", default="Lyrics")
    ap.add_argument("--gap", type=float, default=4.0)
    ap.add_argument("--closed", nargs="*", default=[], help="eyes shut through phrases containing these words")
    a = ap.parse_args()
    w = Writer(a.xsq)
    tr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == a.track)
    phrases = sorted((int(e.get("startTime")), int(e.get("endTime"))) for e in tr.find("EffectLayer"))
    spans = []
    for s0, s1 in phrases:
        if spans and s0 - spans[-1][1] < a.gap * 1000:
            spans[-1][1] = max(spans[-1][1], s1)
        else:
            spans.append([s0, s1])
    shut = closed_phrases(tr, a.closed)
    for c0, c1 in shut:                                  # cut the eyes out of those phrases
        cut = []
        for s0, s1 in spans:
            for p, q in ((s0, min(s1, c0 - 100)), (max(s0, c1 + 100), s1)):
                if q - p >= 400:
                    cut.append([p, q])
        spans = cut
    el = next(e for e in w.eff if e.get("type") == "model" and e.get("name") == a.model)
    db = w.db
    for lay in list(el.findall("EffectLayer")):          # an earlier run's layer
        if len(lay) and all(MARK in (db[int(x.get("ref"))].text or "") for x in lay):
            el.remove(lay)
    pals = w.r.find("ColorPalettes")
    pal = next((str(i) for i, p in enumerate(pals) if (p.text or "") == PALETTE), None)
    if pal is None:
        ET.SubElement(pals, "ColorPalette").text = PALETTE
        pal = str(len(pals) - 1)
    lay = ET.Element("EffectLayer")
    ref = w.ref(f"E_CHOICE_State_Color=Graduate,E_CHOICE_State_State=<ALL>,E_CHOICE_State_StateDefinition={a.state},"
                f"T_TEXTCTRL_Fadein=0.20,T_TEXTCTRL_Fadeout=0.30,{MARK}")
    for s0, s1 in spans:
        ET.SubElement(lay, "Effect", {"ref": ref, "name": "State", "startTime": str(max(0, s0 - 100)),
                                      "endTime": str(s1 + 200), "palette": pal})
    el.insert(0, lay)
    w.save()
    print(f"{a.model}: eyes state '{a.state}' on a new top layer over {len(spans)} sung stretches "
          f"({sum(s1 - s0 for s0, s1 in spans) / 1000:.0f} s)"
          + (f"; shut through {len(shut)} phrases: " + ", ".join(f"{p / 1000:.1f}-{q / 1000:.1f}" for p, q in shut)
             if a.closed else ""))


if __name__ == "__main__":
    main()
