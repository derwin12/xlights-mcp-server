"""Storm passes for a rain / thunder song (user 2026-12-06, Garth Brooks 'The Thunder Rolls').

    python scripts/storm_passes.py SEQ.xsq [--spirals-down] [--icicle-rain] \
        [--crackle "2.55:1.2,107.7:3.0,..."] [--crackle-words thunder] [--story STORY.json]

--spirals-down   "make the spiral trees always spiral downward .. like rain": every chase on Group - Spiral Trees
                 runs top -> bottom (the trees are wired from the bottom - StartSide B - so Right-Left on a
                 Per Model Single Line buffer runs down), and the Spiral X NSR climbs (Morph y 0 -> 100) become falls.
--icicle-rain    "add some effect on the icicles that too looks like rain coming down": a new top layer on
                 Eaves - Icicles with drips falling (Meteors Down, white / ice), layer blend Max so the base effects
                 still show under them.
--crackle        "snowflakes should crackle/flash during the thunder sections .. and in the thunder in the music":
                 a white Strobe crackle on a new top layer of every snowflake prop (ChromaFlakes, EFlake46, the
                 pixel-pole flakes) at each TIME:SECS (recorded thunder) and from each sung --crackle-words word to
                 the end of its phrase's next word ('thunder' -> 'rolls').
Backs up as .prestorm. Run check_xsq_refs.py and add_end_fade.py afterwards.
"""

import argparse
import json
import re
import shutil
from pathlib import Path

from add_spinners_flakes import Writer

ICE_PAL = ("C_BUTTON_Palette1=#FFFFFF,C_BUTTON_Palette2=#C8DCFF,C_BUTTON_Palette3=#FFFFFF,C_BUTTON_Palette4=#FFFFFF,"
           "C_BUTTON_Palette5=#FFFFFF,C_BUTTON_Palette6=#FFFFFF,C_BUTTON_Palette7=#FFFFFF,C_BUTTON_Palette8=#FFFFFF,"
           "C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=1")
WHITE_PAL = ICE_PAL.replace("C_CHECKBOX_Palette2=1", "C_CHECKBOX_Palette2=0")
DRIPS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,E_CHOICE_Meteors_Type=Palette,"
         "E_SLIDER_Meteors_Count=12,E_SLIDER_Meteors_Length=30,E_SLIDER_Meteors_Speed=10,"
         "E_SLIDER_Meteors_Swirl_Intensity=0,T_CHOICE_LayerMethod=Max,T_TEXTCTRL_Fadein=1.00,T_TEXTCTRL_Fadeout=2.00")
CRACKLE = ("E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes=6,E_SLIDER_Strobe_Duration=4,E_SLIDER_Strobe_Type=1,"
           "T_TEXTCTRL_Fadeout=0.30")
FLAKES = ["ChromaFlake 36 3 Prong - 01L", "ChromaFlake 36 3 Prong - 02R", "EFlake46"] + \
         [f"Pole {n} Sflake {k}" for n in range(1, 6) for k in (1, 2, 3)]


def palette_index(w, text):
    pals = w.r.find("ColorPalettes")
    for i, p in enumerate(pals):
        if (p.text or "") == text:
            return i
    import xml.etree.ElementTree as ET
    ET.SubElement(pals, "ColorPalette").text = text
    return len(pals) - 1


def repoint(w, el, fn):
    """Give each effect in el (and its submodel layers) a new EffectDB entry fn(settings) when that changes it."""
    n = 0
    for e in el.iter("Effect"):
        if not e.get("ref"):
            continue
        st = w.db[int(e.get("ref"))].text or ""
        new = fn(e.get("name"), st)
        if new != st:
            e.set("ref", w.ref(new))
            n += 1
    return n


def top_layer(el):
    import xml.etree.ElementTree as ET
    lay = ET.Element("EffectLayer")
    subs = [i for i, c in enumerate(el) if c.tag == "SubModelEffectLayer"]
    el.insert(subs[0] if subs else len(el), lay)
    return lay


def add_on(w, lay, name, t0, t1, settings, pal):
    import xml.etree.ElementTree as ET
    if len(lay) and int(lay[-1].get("endTime")) > t0:
        t0 = int(lay[-1].get("endTime"))
    if t1 - t0 < 50:
        return 0
    ET.SubElement(lay, "Effect", {"ref": w.ref(settings), "name": name, "startTime": str(int(t0)),
                                  "endTime": str(int(t1)), "palette": str(pal)})
    return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--spirals-down", action="store_true")
    ap.add_argument("--icicle-rain", action="store_true")
    ap.add_argument("--icicle-twinkle", default="",
                    help="A-B,C-D seconds: in these instrumentals the icicles' solid On is cut and only sparkles fall "
                         "down them (user 2026-12-06: 'during the instrumentals lets turn off the solid icicles and just "
                         "have the lights twinkling downward')")
    ap.add_argument("--crackle", default="")
    ap.add_argument("--crackle-words", default="")
    ap.add_argument("--flashes", default="",
                    help="seconds: a quick double white flash of the whole show at each (user: 'a couple of quick "
                         "whole show flashes' around 2:31)")
    ap.add_argument("--roll-sweep", default="",
                    help="WORD: on each sung WORD a white / steel band rolls across the whole yard (Per Preview "
                         "Morph on the last group), alternating left -> right and right -> left (user: the thunder "
                         "'roll' through the props - 'yes .. lets add the yard sweep')")
    ap.add_argument("--hue", default="",
                    help="SHADER=ADJ: hue-shift every Shader block using that shader file (user: 'the green shader "
                         "at 2:20 should have a hue change to make it blue' - SSL Fog=28 turns its green blue)")
    ap.add_argument("--sirens", default="",
                    help="A-B seconds: police beacons on the ChromaFlakes - a red whirl on 01L, a blue whirl on 02R "
                         "(a fast 1-arm 3D Pinwheel on a new top layer) - user 2026-12-06: 'at 3:30 or so there are "
                         "sirens in the music. can we make the chromaflakes like police sirens'")
    ap.add_argument("--hex-vortex", default="",
                    help="seconds: the Shader block playing at each time becomes Hex Vortex in dark blue (user: 'at "
                         "2:15 lets swap out the green shader for the hex vortex shader - perhaps in a dark blue "
                         "mask'); motion from the user's own Hex Vortex blocks (rotation / shape ramps, speed 51)")
    a = ap.parse_args()
    bak = Path(a.xsq + ".prestorm")
    if not bak.exists():
        shutil.copy2(a.xsq, bak)
    w = Writer(a.xsq)
    rows = {e.get("name"): e for e in w.eff if e.get("type") == "model"}
    dur = int(float(w.r.find("head").findtext("sequenceDuration")) * 1000)

    if a.spirals_down:
        def chase_down(name, st):
            return st.replace("Chase_Type1=Left-Right", "Chase_Type1=Right-Left") if name == "SingleStrand" else st
        n = repoint(w, rows["Group - Spiral Trees"], chase_down)

        def fall(name, st):
            if name != "Morph":
                return st
            ys = {f"{se}_Y{k}": int(v) for se, k, v in re.findall(r"E_SLIDER_Morph_(Start|End)_Y([12])=(\d+)", st)}
            if ys.get("Start_Y1", 0) >= ys.get("End_Y1", 0):
                return st                    # already falls (or flat)

            def swap(m):
                other = "End" if m.group(1) == "Start" else "Start"
                return f"E_SLIDER_Morph_{m.group(1)}_Y{m.group(2)}={ys.get(f'{other}_Y{m.group(2)}', 0)}"
            return re.sub(r"E_SLIDER_Morph_(Start|End)_Y([12])=\d+", swap, st)
        m = sum(repoint(w, rows[r], fall) for r in rows if r.startswith("Spiral X NSR"))
        print(f"spirals down: {n} spiral-tree chases now run top -> bottom, {m} NSR climbs now fall")

    if a.icicle_rain:
        el = rows["Eaves - Icicles"]
        lay = top_layer(el)
        add_on(w, lay, "Meteors", 300, dur - 700, DRIPS, palette_index(w, ICE_PAL))
        print("icicles: drips falling all song (top layer, blend Max)")

    if a.icicle_twinkle:
        import copy
        spans = [tuple(int(float(v) * 1000) for v in sp.split("-")) for sp in a.icicle_twinkle.split(",")]
        el = rows["Eaves - Icicles"]
        base = el.findall("EffectLayer")[0]
        cut = 0
        for s0, s1 in spans:
            for e in list(base):
                if e.get("name") != "On":
                    continue
                e0, e1 = int(e.get("startTime")), int(e.get("endTime"))
                if e1 <= s0 or e0 >= s1:
                    continue
                cut += 1
                idx = list(base).index(e)
                base.remove(e)
                if e1 > s1:                              # the part after the span stays solid
                    tail = copy.deepcopy(e)
                    tail.set("startTime", str(s1))
                    base.insert(idx, tail)
                if e0 < s0:                              # and the part before it
                    head = copy.deepcopy(e)
                    head.set("endTime", str(s0))
                    base.insert(idx, head)
        sparkle = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,E_CHOICE_Meteors_Type=Palette,"
                   "E_SLIDER_Meteors_Count=28,E_SLIDER_Meteors_Length=12,E_SLIDER_Meteors_Speed=14,"
                   "E_SLIDER_Meteors_Swirl_Intensity=0,T_CHOICE_LayerMethod=Max,"
                   "T_TEXTCTRL_Fadein=0.50,T_TEXTCTRL_Fadeout=0.50")
        lay = top_layer(el)
        pal = palette_index(w, ICE_PAL)
        n = sum(add_on(w, lay, "Meteors", s0, s1, sparkle, pal) for s0, s1 in spans)
        print(f"icicles: solid On cut in {len(spans)} instrumentals ({cut} On blocks trimmed), {n} falling sparkles")

    spans = []
    for part in [p for p in a.crackle.split(",") if p]:
        t, s = (float(v) for v in part.split(":"))
        spans.append((int(t * 1000), int((t + s) * 1000)))
    if a.crackle_words:
        lyr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == "Lyrics")
        words = [(int(e.get("startTime")), int(e.get("endTime")), (e.get("label") or "").lower())
                 for e in lyr.findall("EffectLayer")[1]]
        for i, (s0, s1, lab) in enumerate(words):
            if lab.startswith(tuple(a.crackle_words.split(","))):
                end = words[i + 1][1] if i + 1 < len(words) and words[i + 1][0] - s1 < 1500 else s1 + 600
                spans.append((s0, end))
    if spans:
        spans.sort()
        merged = []
        for s0, s1 in spans:
            if merged and s0 <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], s1))
            else:
                merged.append((s0, s1))
        pal = palette_index(w, WHITE_PAL)
        n = 0
        for f in FLAKES:
            if f not in rows:
                continue
            lay = top_layer(rows[f])
            for s0, s1 in merged:
                n += add_on(w, lay, "Strobe", s0, s1, CRACKLE, pal)
        print(f"crackle: {len(merged)} spans on {sum(f in rows for f in FLAKES)} flake rows ({n} effects)")
    if a.flashes:
        grp = next(r for r in rows if "(last group)" in r)
        lay = top_layer(rows[grp])
        pal = palette_index(w, WHITE_PAL)
        on = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_TEXTCTRL_Fadeout=0.08"
        ts = [float(v) for v in a.flashes.split(",") if v]
        for t in ts:
            t0 = int(t * 1000) - 20
            add_on(w, lay, "On", t0, t0 + 110, on, pal)
            add_on(w, lay, "On", t0 + 210, t0 + 320, on, pal)
        print(f"flashes: {len(ts)} double whole-show flashes on {grp}")

    if a.roll_sweep:
        grp = next(r for r in rows if "(last group)" in r)
        lay = top_layer(rows[grp])
        pal = palette_index(w, ICE_PAL.replace("#C8DCFF", "#5C8EE0"))
        lyr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == "Lyrics")
        ts = [int(e.get("startTime")) for e in lyr.findall("EffectLayer")[1]
              if (e.get("label") or "").lower().startswith(a.roll_sweep.lower())]
        for k, t in enumerate(ts):
            x0, x1 = (0, 100) if k % 2 == 0 else (100, 0)
            st = ("B_CHOICE_BufferStyle=Per Preview,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
                  "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=End,E_SLIDER_MorphAccel=0,"
                  "E_SLIDER_MorphDuration=80,E_SLIDER_MorphEndLength=8,E_SLIDER_MorphStartLength=8,"  # user: "too wide" at 35
                  f"E_SLIDER_Morph_End_X1={x1},E_SLIDER_Morph_End_X2={x1},E_SLIDER_Morph_End_Y1=0,"
                  "E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,"
                  f"E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1={x0},E_SLIDER_Morph_Start_X2={x0},"
                  "E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=100,T_CHOICE_LayerMethod=Max,"
                  "T_TEXTCTRL_Fadeout=0.30")
            add_on(w, lay, "Morph", t, t + 1600, st, pal)
        print(f"roll sweep: {len(ts)} yard sweeps on '{a.roll_sweep}' ({grp})")

    if a.sirens:
        s0, s1 = (int(float(v) * 1000) for v in a.sirens.split("-"))
        whirl = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Pinwheel_Rotation=0,E_CHOICE_Pinwheel_3D=3D,"
                 "E_CHOICE_Pinwheel_Style=New Render Method,E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,"
                 "E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms=1,E_SLIDER_Pinwheel_Offset=0,"
                 "E_SLIDER_Pinwheel_Speed=40,E_SLIDER_Pinwheel_Thickness=60,E_SLIDER_Pinwheel_Twist=0,"
                 "T_CHECKBOX_Canvas=0,T_CHOICE_LayerMethod=Normal,T_TEXTCTRL_Fadein=0.40,T_TEXTCTRL_Fadeout=0.60")
        n = 0
        for row, col in (("ChromaFlake 36 3 Prong - 01L", "#FF0010"), ("ChromaFlake 36 3 Prong - 02R", "#0030FF")):
            if row not in rows:
                continue
            pal = palette_index(w, ICE_PAL.replace("C_BUTTON_Palette1=#FFFFFF", f"C_BUTTON_Palette1={col}")
                                .replace("C_CHECKBOX_Palette2=1", "C_CHECKBOX_Palette2=0"))
            n += add_on(w, top_layer(rows[row]), "Pinwheel", s0, s1, whirl, pal)
        print(f"sirens: {n} police whirls {s0 / 1000:.1f}-{s1 / 1000:.1f} s (red 01L, blue 02R)")

    if a.hex_vortex:
        fs = str(Path(a.xsq).resolve().parent / "Shaders" / "Hex Vortex.fs").replace("\\", "/")
        hexv = (f"E_0FILEPICKERCTRL_IFS={fs},E_SLIDER_SHADERXYZZY_B=28,E_SLIDER_SHADERXYZZY_G=4,"
                "E_SLIDER_SHADERXYZZY_R=0,E_SLIDER_SHADERXYZZY_centerX=50,E_SLIDER_SHADERXYZZY_centerY=50,"
                "E_SLIDER_SHADERXYZZY_speed=51,E_SLIDER_Shader_Speed=100,E_TEXTCTRL_Shader_LeadIn=0,"
                "E_TEXTCTRL_Shader_Offset_X=0,E_TEXTCTRL_Shader_Offset_Y=0,E_TEXTCTRL_Shader_Zoom=0,"
                "E_VALUECURVE_SHADERXYZZY_rotation=Active=TRUE|Id=ID_VALUECURVE_rotation|Type=Ramp|Min=0.50|"
                "Max=50.00|P1=0.50|P2=50.00|RV=TRUE|,"
                "E_VALUECURVE_SHADERXYZZY_shapeX=Active=TRUE|Id=ID_VALUECURVE_shapeX|Type=Ramp Up/Down|Min=50.00|"
                "Max=1000.00|P1=363.50|P2=677.00|P3=363.50|RV=TRUE|,"
                "E_VALUECURVE_SHADERXYZZY_shapeY=Active=TRUE|Id=ID_VALUECURVE_shapeY|Type=Ramp Up/Down|Min=50.00|"
                "Max=1000.00|P1=686.50|P2=363.50|P3=686.50|RV=TRUE|,T_TEXTCTRL_Fadein=0.5,T_TEXTCTRL_Fadeout=0.5")
        pals = w.r.find("ColorPalettes")
        n = 0
        for t in [int(float(v) * 1000) for v in a.hex_vortex.split(",") if v]:
            for e in w.eff.iter("Effect"):
                if e.get("name") == "Shader" and int(e.get("startTime")) <= t < int(e.get("endTime")):
                    e.set("ref", w.ref(hexv))
                    old = pals[int(e.get("palette"))].text or ""        # drop any hue shift the old shader had
                    e.set("palette", str(palette_index(w, re.sub(r",?C_SLIDER_Color_HueAdjust=-?\d+", "", old))))
                    n += 1
        print(f"hex vortex: {n} shader blocks swapped to dark-blue Hex Vortex")

    if a.hue:
        shader, adj = a.hue.split("=")
        pals = w.r.find("ColorPalettes")
        n = 0
        for e in w.eff.iter("Effect"):
            if e.get("name") != "Shader" or shader not in (w.db[int(e.get("ref"))].text or ""):
                continue
            old = pals[int(e.get("palette"))].text or ""
            new = re.sub(r",?C_SLIDER_Color_HueAdjust=-?\d+", "", old) + f",C_SLIDER_Color_HueAdjust={adj}"
            if new != old:
                e.set("palette", str(palette_index(w, new)))
                n += 1
        print(f"hue: {n} '{shader}' blocks shifted by {adj}")
    w.save()


if __name__ == "__main__":
    main()
