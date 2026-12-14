"""KISS 'Rock And Roll All Nite' - a power intro on the mega trees instead of the SSL Fog shader (user 2026-12-14: "i dont
like the use of a shader to start .. can we do some power looking effects there"; SSL Fog is a vendor shader - not
used at all, pre-chorus 1 gets Sleepy Rays like pre-chorus 2).

    python stories/scenes/kiss_tree_intro.py SEQ [--rows "AA Mega Super Tree" "AA Mega Tree"]

On each row's two bottom layers (the shader layer and the On layer above it), 0 -> the verse's Hex Vortex (15.023 s),
under kiss_tree's lightning bolts and gold guitar. Settings are the user's own most-used mega-tree ones:
  riff (first bar -> 6.7 s)   each bar a big red Shockwave from the base (with the gold bolts - a white flash there
                              hid them); the other beats a white ring from the middle
  guitar (6.7 -> 13.4 s)      Fire from the base, a gold Shockwave rising from the base each bar
  lead-in (13.4 -> 15.0 s)    a red/white 6-arm Pinwheel, white Strobe over the last beats
Every SSL Fog block left in the rows is repointed to the Sleepy Rays settings. Backs up as .preintro.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET

RED, WHITE, GOLD, SILVER = "#FF1020", "#FFFFFF", "#FFC020", "#C0C8D8"
BIG_RING = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,"
            "E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,"
            "E_SLIDER_Shockwave_CenterY=0,E_SLIDER_Shockwave_Cycles=1,E_SLIDER_Shockwave_End_Radius=104,"
            "E_SLIDER_Shockwave_End_Width=62,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=5")
SMALL_RING = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,"
              "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
              "E_SLIDER_Shockwave_End_Radius=70,E_SLIDER_Shockwave_End_Width=10,E_SLIDER_Shockwave_Start_Radius=1,"
              "E_SLIDER_Shockwave_Start_Width=4")
FIRE = ("E_CHECKBOX_Fire_GrowWithMusic=0,E_CHOICE_Fire_Location=Bottom,E_SLIDER_Fire_Height=50,"
        "E_SLIDER_Fire_HueShift=0,E_TEXTCTRL_Fire_GrowthCycles=0.0,T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.2")
PINWHEEL = ("B_SLIDER_Blur=6,E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=None,"
            "E_CHOICE_Pinwheel_Style=New Render Method,E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=100,"
            "E_SLIDER_Pinwheel_ArmSize=191,E_SLIDER_Pinwheel_Arms=6,E_SLIDER_Pinwheel_Speed=10,"
            "E_SLIDER_Pinwheel_Thickness=49,E_SLIDER_Pinwheel_Twist=132")
STROBE = ("E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes=50,E_SLIDER_Strobe_Duration=3,E_SLIDER_Strobe_Type=1,"
          "T_TEXTCTRL_Fadein=0.20")
END = 15023          # Hex Vortex starts the verse here


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--rows", nargs="+", default=["AA Mega Super Tree", "AA Mega Tree"])
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".preintro")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, cp = r.find("EffectDB"), r.find("ColorPalettes")
    didx, pidx = {}, {}
    for i, e in enumerate(db):
        didx.setdefault(e.text or "", i)
    for i, e in enumerate(cp):
        pidx.setdefault(e.text or "", i)
    template = cp[0].text

    def ref(s):
        if s not in didx:
            ET.SubElement(db, "Effect").text = s
            didx[s] = len(db) - 1
        return str(didx[s])

    def pal(*cols):
        s = template
        for k in range(1, 9):
            s = re.sub(rf"C_BUTTON_Palette{k}=#[0-9A-Fa-f]{{6}}", f"C_BUTTON_Palette{k}={cols[k - 1] if k <= len(cols) else WHITE}", s)
            s = re.sub(rf"C_CHECKBOX_Palette{k}=\d", f"C_CHECKBOX_Palette{k}={1 if k <= len(cols) else 0}", s)
        if s not in pidx:
            ET.SubElement(cp, "ColorPalette").text = s
            pidx[s] = len(cp) - 1
        return str(pidx[s])

    fog = {i for i, t in enumerate(db) if "SSL Fog.fs" in (t.text or "")}
    rays = next(i for i, t in enumerate(db) if "Sleepy Rays.fs" in (t.text or ""))

    def timing(name):
        el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == name)
        return sorted(int(e.get("startTime")) for e in el.find("EffectLayer"))
    bars = [b for b in timing("Bars") if 150 < b <= END]
    beats = [b for b in timing("Beats") if 150 < b <= END]

    for row in a.rows:
        el = next(e for e in r.find("ElementEffects") if e.get("type") == "model" and e.get("name") == row)
        layers = el.findall("EffectLayer")
        shader_l, on_l = layers[-1], layers[-2]
        for lay in (shader_l, on_l):          # clear the intro block (fog shader + its On)
            for e in list(lay.findall("Effect")):
                if int(e.get("startTime")) < END - 50:
                    lay.remove(e)
        n_fog = 0
        for lay in layers:
            for e in lay.findall("Effect"):
                if int(e.get("ref") or -1) in fog:
                    e.set("ref", str(rays))
                    n_fog += 1

        placed = {id(shader_l): [], id(on_l): []}

        def put(lay, name, t0, t1, st, p):
            t0, t1 = int(t0), int(min(t1, END))
            if t1 - t0 < 50 or any(t0 < q and p_ < t1 for p_, q in placed[id(lay)]):
                return
            placed[id(lay)].append((t0, t1))
            ET.SubElement(lay, "Effect", {"ref": ref(st), "name": name, "startTime": str(t0), "endTime": str(t1),
                                          "palette": p})

        riff_end, lead = 6733, 13374
        for b in [x for x in bars if x < riff_end]:
            put(shader_l, "Shockwave", b, b + 700, BIG_RING, pal(RED))
        for t in [x for x in beats if x < riff_end and x not in bars]:
            put(on_l, "Shockwave", t, t + 380, SMALL_RING, pal(WHITE))
        put(shader_l, "Fire", riff_end, lead, FIRE, pal(RED, GOLD))
        for b in [x for x in bars if riff_end <= x < lead]:
            put(on_l, "Shockwave", b, b + 800, BIG_RING, pal(GOLD))
        put(shader_l, "Pinwheel", lead, END, PINWHEEL, pal(RED, WHITE))
        last = [x for x in beats if lead < x < END]
        if last:
            put(on_l, "Strobe", last[max(0, len(last) - 3)], END, STROBE, pal(WHITE, SILVER))
        for lay in (shader_l, on_l):          # keep the effects in time order
            effs = sorted(lay.findall("Effect"), key=lambda e: int(e.get("startTime")))
            for e in effs:
                lay.remove(e)
            lay.extend(effs)
        print(f"{row}: intro {sum(len(v) for v in placed.values())} effects, {n_fog} SSL Fog block(s) -> Sleepy Rays")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
