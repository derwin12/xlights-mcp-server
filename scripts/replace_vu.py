"""Replace the VU Meter blocks on tree-like groups with the user's own moves (user 2026-11-30: "are there other choices
for the flat trees besides repeating the vu meter so much").

    python scripts/replace_vu.py SEQ.xsq [--rows "Group - Flat Trees"] [--style flat|stakes]

enhance_layout puts one VU Meter per Trees block on the tree groups (the chorus Shockwaves sit on the layer above).
In his own 53 flat-tree sequences (E:/2023/ShowFolder3D, flat_tree_moves.json) the user mostly chases (SingleStrand
1482), Shockwaves 650, Spirals 416, Morph 314, Bars 234, Pinwheel 130 - VU Meter only 110. Each VU block keeps its
time span and palette and is refilled:
  verse blocks   per 2 bars, rotating: Spirals (each tree its own, slow turn) -> Wave (sine, right to left) -> Bars
                 (gradient, falling); a Morph rising on each bar's downbeat between them on the beat-3 half
  chorus blocks  (the shockwave layer has effects inside): a chase climbing each tree (Rotate CC 90) on beats 2 and 4,
                 a Fill up on beats 1 and 3, and a Pinwheel over the first bar of the block
--style stakes swaps the order (Wave first, chases on 1 and 3) so a second group looks different.
--style columns (user 2026-12-18, I Gotta Feeling: "change up the use of vu meters on the pixel trees and col matrices")
is for small matrices: verses per 2 bars Meteors rising -> Curtain (centre, open then close) -> Bars H-expanding;
chorus blocks Bars on every beat, up on 1 and 3 and down on 2 and 4, with an exploding Meteors burst over the
block's first bar.
Backs up as .prevu. Run check_xsq_refs.py and add_end_fade.py is not needed (no rows are added).
"""
import argparse
import shutil
import xml.etree.ElementTree as ET

PM = "B_CHOICE_BufferStyle=Per Model Default"
CHASE_UP = ("B_CHOICE_BufferStyle=Per Model Default,B_CHOICE_BufferTransform=Rotate CC 90,E_CHECKBOX_Chase_Group_All=0,"
            "E_CHOICE_Chase_Type1=Left-Right,E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,"
            "E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=60,E_SLIDER_Number_Chases=1,"
            "E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,"
            "E_TEXTCTRL_Chase_Rotations=1.0")
FILL_UP = (PM + ",E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,"
           "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Position=100,"
           "E_SLIDER_Fill_Skip_Size=0")
SPIRALS = (PM + ",E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
           "E_SLIDER_Spirals_Count=1,E_SLIDER_Spirals_Rotation=10,E_SLIDER_Spirals_Thickness=50,"
           "E_TEXTCTRL_Spirals_Movement=1.0,T_TEXTCTRL_Fadein=0.25,T_TEXTCTRL_Fadeout=0.25")
WAVE = (PM + ",E_CHECKBOX_Mirror_Wave=0,E_CHOICE_Fill_Colors=None,E_CHOICE_Wave_Direction=Right to Left,"
        "E_CHOICE_Wave_Type=Sine,E_SLIDER_Number_Waves=180,E_SLIDER_Thickness_Percentage=13,E_SLIDER_Wave_Height=50,"
        "E_SLIDER_Wave_YOffset=0,E_TEXTCTRL_Wave_Speed=10.00,T_TEXTCTRL_Fadeout=0.25")
BARS = ("B_CHOICE_BufferStyle=Overlay - Centered,E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=1,"
        "E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=down,E_SLIDER_Bars_BarCount=1,E_TEXTCTRL_Bars_Cycles=2")
PINWHEEL = (PM + ",E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=100,E_SLIDER_Pinwheel_ArmSize=319,E_SLIDER_Pinwheel_Arms=9,"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed=1,E_SLIDER_Pinwheel_Thickness=12,"
            "E_SLIDER_Pinwheel_Twist=0")
MORPH_UP = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
            "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=60,"
            "E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,"
            "E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
            "E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,"
            "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0")

METEORS_UP = (PM + ",E_CHECKBOX_FadeWithDistance=1,E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Up,"
              "E_CHOICE_Meteors_Type=Palette,E_SLIDER_Meteors_Count=10,E_SLIDER_Meteors_Length=30,"
              "E_SLIDER_Meteors_Speed=12,E_SLIDER_Meteors_Swirl_Intensity=0,E_SLIDER_Meteors_XOffset=0,"
              "E_SLIDER_Meteors_YOffset=0,T_TEXTCTRL_Fadein=0.25,T_TEXTCTRL_Fadeout=0.25")
METEORS_BURST = METEORS_UP.replace("Meteors_Effect=Up", "Meteors_Effect=Explode").replace("Count=10", "Count=20")
CURTAIN = (PM + ",E_CHECKBOX_Curtain_Repeat=0,E_CHOICE_Curtain_Edge=center,E_CHOICE_Curtain_Effect=open then close,"
           "E_SLIDER_Curtain_Swag=3,E_TEXTCTRL_Curtain_Speed=1.0")
BARS_HX = (PM + ",E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=1,"
           "E_CHOICE_Bars_Direction=H-expand,E_SLIDER_Bars_BarCount=2,E_TEXTCTRL_Bars_Cycles=1.0")
BARS_BEAT = (PM + ",E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=1,"
             "E_CHOICE_Bars_Direction={d},E_SLIDER_Bars_BarCount=2,E_TEXTCTRL_Bars_Cycles=1.0")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--rows", nargs="+", default=["Group - Flat Trees"])
    ap.add_argument("--style", nargs="+", default=None, help="flat, stakes or columns per row (default flat)")
    a = ap.parse_args()
    shutil.copyfile(a.xsq, a.xsq + ".prevu")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db = r.find("EffectDB")
    idx = {}
    for i, e in enumerate(db):
        idx.setdefault(e.text or "", i)

    def ref(s):
        if s not in idx:
            ET.SubElement(db, "Effect").text = s
            idx[s] = len(db) - 1
        return str(idx[s])

    bars_el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Bars")
    bars = sorted(int(e.get("startTime")) for e in bars_el.find("EffectLayer"))
    styles = a.style or ["flat"] * len(a.rows)
    for row, style in zip(a.rows, styles):
        el = next((e for e in r.find("ElementEffects") if e.get("name") == row), None)
        if el is None:
            print(f"{row}: not in the sequence")
            continue
        layers = el.findall("EffectLayer")
        shock = [(int(e.get("startTime")), int(e.get("endTime"))) for l in layers for e in l.findall("Effect")
                 if e.get("name") == "Shockwave"]
        n = 0
        for lay in layers:
            vus = [e for e in lay.findall("Effect") if e.get("name") == "VU Meter"]
            if not vus:
                continue
            extra = ET.SubElement(el, "EffectLayer")       # Morph / Pinwheel accents go on a new lowest layer
            for vu in vus:
                t0, t1, pal = int(vu.get("startTime")), int(vu.get("endTime")), vu.get("palette")
                lay.remove(vu)
                chorus = any(t0 <= s < t1 for s, _ in shock)
                bl = [b for b in bars if t0 <= b < t1]
                if not bl or bl[0] > t0 + 50:
                    bl = [t0] + bl
                bl.append(t1)

                def put(layer, name, a0, a1, st):
                    nonlocal n
                    if a1 - a0 >= 60:
                        ET.SubElement(layer, "Effect", {"ref": ref(st), "name": name, "startTime": str(a0),
                                                        "endTime": str(a1), "palette": pal})
                        n += 1
                if chorus and style == "columns":
                    put(extra, "Meteors", bl[0], bl[1], METEORS_BURST)
                    for b0, b1 in zip(bl, bl[1:]):
                        q = [b0 + (b1 - b0) * k // 4 for k in range(5)]
                        for k in range(4):
                            put(lay, "Bars", q[k], q[k + 1], BARS_BEAT.format(d=("up", "down")[k % 2]))
                elif chorus:
                    put(extra, "Pinwheel", bl[0], bl[1], PINWHEEL)
                    for b0, b1 in zip(bl, bl[1:]):
                        q = [b0 + (b1 - b0) * k // 4 for k in range(5)]
                        for k in range(4):
                            chase_beat = (k % 2 == 1) if style == "flat" else (k % 2 == 0)
                            put(lay, "SingleStrand" if chase_beat else "Fill", q[k], q[k + 1],
                                CHASE_UP if chase_beat else FILL_UP)
                else:
                    moves = [("Spirals", SPIRALS), ("Wave", WAVE), ("Bars", BARS)]
                    if style == "stakes":
                        moves = moves[1:] + moves[:1]
                    elif style == "columns":
                        moves = [("Meteors", METEORS_UP), ("Curtain", CURTAIN), ("Bars", BARS_HX)]
                    pairs = list(zip(bl[::2], bl[2::2] + ([bl[-1]] if len(bl) % 2 == 0 else [])))
                    for k, (b0, b1) in enumerate(pairs):
                        name, st = moves[(k + t0 // 1000) % 3]
                        put(lay, name, b0, b1, st)
                    for b0, b1 in zip(bl, bl[1:]) if style != "columns" else ():
                        put(extra, "Morph", b0 + (b1 - b0) // 2, b0 + (b1 - b0) // 2 + min(900, (b1 - b0) // 2), MORPH_UP)
        print(f"{row}: {n} effects replace the VU Meters ({style})")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
