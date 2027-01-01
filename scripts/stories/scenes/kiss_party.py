"""KISS 'Rock And Roll All Nite' - the hook's 'party every day' across the whole house (user 2026-12-14: "lets make the
party everyday more enthusiastic"). PARKED - not in the sequence: in xLights 2026.22 a Max/Additive layer blanks
everything under it, so on the whole-house row it blacked out the house; retry with Normal blend. Targets --group
(default "99 Whole House w Matrix (last group)"):

    python scripts/add_house_shockwaves.py SEQ --hits "<each 'party'>" --colors "#FFFFFF,#FFC020"   (the ring)
    python stories/scenes/kiss_party.py SEQ

  confetti a dense red / green / gold / white Twinkle over the whole house from 'party' to the end of 'day'
           (it must start with the 'party' ring: the TOP layer of the last group decides how the row blends onto the
           house - v9 had it start on 'every', so under the ring the top layer was empty, blended Normal, and the
           ring's black blanked every prop for half a second)
  'day'    a gold flash over the whole house, 100 -> 0 in 0.6 s
Re-running replaces what it added (tagged). Run add_end_fade.py afterwards (the fade must stay the last row's job).
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from enhance_layout import palette_text  # noqa: E402

TAG = "X_Effect_Description=kiss party every day"
CONFETTI = ",".join(["B_CHOICE_BufferStyle=Default", "E_CHECKBOX_Twinkle_ReRandom=1", "E_CHECKBOX_Twinkle_Strobe=0",
                     "E_CHOICE_Twinkle_Style=New Render Method", "E_SLIDER_Twinkle_Count=45",
                     "E_SLIDER_Twinkle_Steps=8", "T_CHOICE_LayerMethod=Max", "T_TEXTCTRL_Fadeout=0.25", TAG])
FLASH = ",".join(["B_CHOICE_BufferStyle=Default", "E_CHECKBOX_On_Shimmer=0", "E_TEXTCTRL_Eff_On_End=0",
                  "E_TEXTCTRL_Eff_On_Start=100", "E_TEXTCTRL_On_Cycles=1.0", "T_CHOICE_LayerMethod=Max", TAG])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--group", default="99 Whole House w Matrix (last group)")
    a = ap.parse_args()
    shutil.copy2(a.xsq, a.xsq.with_suffix(".xsq.preparty"))
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    edb, pals, eff = root.find("EffectDB"), root.find("ColorPalettes"), root.find("ElementEffects")
    # by name: there can be two "(last group)" rows (e.g. "98 All Override (last group)"), and add_end_fade reorders
    row = next(el for el in eff.findall("Element") if el.get("type") == "model" and el.get("name") == a.group)
    for other in eff.findall("Element"):            # take this script's effects off any other row (an old run)
        if other is row or other.get("type") != "model":
            continue
        for lay in other.findall("EffectLayer"):
            for e in list(lay.findall("Effect")):
                if TAG in (edb[int(e.get("ref", 0))].text or ""):
                    lay.remove(e)

    def ref(s):
        texts = [e.text for e in edb]
        if s in texts:
            return str(texts.index(s))
        ET.SubElement(edb, "Effect").text = s
        return str(len(edb) - 1)

    def pal(*cols):
        t = palette_text(*cols)
        texts = [p.text for p in pals]
        if t in texts:
            return str(texts.index(t))
        ET.SubElement(pals, "ColorPalette").text = t
        return str(len(pals) - 1)

    tagged = {i for i, e in enumerate(edb) if e.text and TAG in e.text}
    for lay in row.findall("EffectLayer"):
        for e in lay.findall("Effect"):
            if int(e.get("ref", -1)) in tagged:
                lay.remove(e)
        if not len(lay):
            row.remove(lay)

    words = next(el for el in eff if el.get("type") == "timing" and el.get("name") == "Lyrics").findall("EffectLayer")[1]
    w = [(e.get("label", "").lower(), int(e.get("startTime")), int(e.get("endTime"))) for e in words.findall("Effect")]
    snap = lambda ms: int(round(ms / 25)) * 25                  # noqa: E731
    conf_l, flash_l = ET.Element("EffectLayer"), ET.Element("EffectLayer")
    row.insert(0, flash_l)
    row.insert(0, conf_l)
    n = 0
    for i, (word, s, e) in enumerate(w):
        if word != "party" or i + 2 >= len(w) or w[i + 1][0] != "every" or w[i + 2][0] != "day":
            continue
        ev, day0, day1 = w[i + 1][1], w[i + 2][1], w[i + 2][2]
        ET.SubElement(conf_l, "Effect", {"ref": ref(CONFETTI), "name": "Twinkle", "startTime": str(snap(s - 50)),
                                         "endTime": str(snap(day1 + 350)),
                                         "palette": pal("#FF1020", "#00E040", "#FFC020", "#FFFFFF")})
        ET.SubElement(flash_l, "Effect", {"ref": ref(FLASH), "name": "On", "startTime": str(snap(day0 - 50)),
                                          "endTime": str(snap(day0 + 600)), "palette": pal("#FFC020")})
        n += 1
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{row.get('name')}: confetti + gold flash on {n} 'party every day's")


if __name__ == "__main__":
    main()
