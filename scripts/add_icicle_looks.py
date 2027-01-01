"""Give Eaves - Icicles a look per song part instead of the pipeline's solid white base (user 2026-12-08, Meet Me
Next Christmas: "seems like we always have a solid white icicles as the default - can we change that up").

    python scripts/add_icicle_looks.py SEQ.xsq --plan "0-9.5=twinkle;9.5-23.2=drip;23.2-34.2=wave;34.2-54.6=fireworks;..."

The base row's 'On' effects (one per 2-bar block, palette = white + the section colour - On only ever showed the
white) are turned into the look of the part they start in; timing and palettes stay. Chases alternate direction
block by block. The looks are the user's own most-used icicle settings from the production show:

  twinkle    slow re-randomised twinkle          sparkle    quick twinkle (30 count, 5 steps)
  drip       Meteors in Icicles mode (10)        drip2      Meteors in Icicles mode (20)
  wave       sine wave rolling along the eaves   wave2      mirrored thin sine wave (both lengthwise)
             (user 2026-12-11: waves look wrong on the icicles - rather not use them; prefer the other looks)
  fireworks  SingleStrand Fireworks 1D chase     chase      plain SingleStrand chase, no fade (a blob on the icicles - prefer comets)
  garlands   Garlands up then down               marquee    single-line Marquee band
More looks (user 2026-12-23, Ordinary: "do we have more options for the icicles?"), from the user's older sequences;
these split each 2-bar block into shorter moves, neighbouring moves in the block's two colours in turn:
  curtain    closes and opens from the left, the right, below (4 a block)     grow   the drops fill downwards, a bar each
  fall       a line of light falls down the drops, every half bar             shock  rings from the middle of the eaves (4)
  expand     bars run out from the middle to both ends                        candy  slanted 3D stripes roll along
Backup .preicicles. Run check_xsq_refs.py afterwards.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer

SS = ("B_CHOICE_BufferStyle=Per Preview,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1={dir},"
      "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
      "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
      "E_SLIDER_Color_Mix1=75,E_SLIDER_FX_Intensity=128,E_SLIDER_FX_Speed=128,E_SLIDER_Number_Chases=1,"
      "E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,"
      "E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations=1.0")
CHASE = ("B_CHOICE_BufferStyle=Per Preview,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1={dir},"
         "E_CHOICE_Fade_Type=None,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_Skips_Direction=Left,"
         "E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=20,E_SLIDER_Number_Chases=1,E_SLIDER_Skips_Advance=0,"
         "E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Rotations=1.0")
# comets (user 2026-12-08, Jackson 5 at 0:33: the one-band Per Preview chase "is a blob" on the icicles - it lights
# several whole drops at once): four comets with fading tails run along the strand as a single line
COMETS = ("B_CHOICE_BufferStyle=Single Line,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1={dir},"
          "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_Skips_Direction=Left,"
          "E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=30,E_SLIDER_Number_Chases=4,E_SLIDER_Skips_Advance=0,"
          "E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,E_TEXTCTRL_Chase_Rotations=1.0")
METEORS = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Icicles,"
           "E_CHOICE_Meteors_Type=Palette,E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length=1,E_SLIDER_Meteors_Speed=5,"
           "E_SLIDER_Meteors_Swirl_Intensity=0,E_SLIDER_Meteors_WamupFrames=0")
# Wave: NOT rotated (user 2026-12-11, Rivers of Babylon at 3:10: the mined Rotate CC 90 setting made "that squiggle" -
# the wave ran up and down the 16-row icicles; it must roll lengthwise along the eaves). 3 sine cycles across the row.
WAVE = ("B_CHOICE_BufferStyle=Default,B_CHOICE_BufferTransform=None,E_CHECKBOX_Mirror_Wave={m},"
        "E_CHOICE_Fill_Colors=None,E_CHOICE_Wave_Direction=Left to Right,E_CHOICE_Wave_Type=Sine,"
        "E_SLIDER_Number_Waves=1080,E_SLIDER_Thickness_Percentage={t},E_SLIDER_Wave_Height=70,E_SLIDER_Wave_YOffset={y},"
        "E_TEXTCTRL_Wave_Speed=20.00")
LOOKS = {
    "twinkle": ("Twinkle", "E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render "
                           "Method,E_SLIDER_Twinkle_Count=25,E_SLIDER_Twinkle_Steps=20,T_TEXTCTRL_Fadein=0.30,"
                           "T_TEXTCTRL_Fadeout=0.30"),
    "sparkle": ("Twinkle", "E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render "
                           "Method,E_SLIDER_Twinkle_Count=30,E_SLIDER_Twinkle_Steps=5,T_TEXTCTRL_Fadein=0.25,"
                           "T_TEXTCTRL_Fadeout=0.25"),
    "drip": ("Meteors", METEORS.format(n=10)),
    "drip2": ("Meteors", METEORS.format(n=20)),
    "wave": ("Wave", WAVE.format(m=0, t=25, y=0)),
    "wave2": ("Wave", WAVE.format(m=1, t=15, y=0)),
    "fireworks": ("SingleStrand", SS),
    "chase": ("SingleStrand", CHASE),
    "comets": ("SingleStrand", COMETS),
    "garlands": ("Garlands", "B_CHOICE_BufferStyle=Default,E_CHOICE_Garlands_Direction=Up then Down,"
                             "E_SLIDER_Garlands_Spacing=60,E_SLIDER_Garlands_Type=2,E_TEXTCTRL_Garlands_Cycles=1"),
    "marquee": ("Marquee", "B_CHOICE_BufferStyle=Single Line,E_CHECKBOX_Marquee_PixelOffsets=0,E_CHECKBOX_Marquee_Reverse=0,"
                           "E_CHECKBOX_Marquee_WrapX=0,E_CHECKBOX_Marquee_WrapY=0,E_NOTEBOOK_Marquee=Settings,"
                           "E_SLIDER_MarqueeXC=0,E_SLIDER_MarqueeYC=0,E_SLIDER_Marquee_Band_Size=3,"
                           "E_SLIDER_Marquee_ScaleX=100,E_SLIDER_Marquee_ScaleY=100,E_SLIDER_Marquee_Skip_Size=4,"
                           "E_SLIDER_Marquee_Speed=3,E_SLIDER_Marquee_Stagger=0,E_SLIDER_Marquee_Start=0,"
                           "E_SLIDER_Marquee_Thickness=1"),
}
_CURTAIN = ("Curtain", "B_CHOICE_BufferStyle=Default,E_CHECKBOX_Curtain_Repeat=0,E_CHOICE_Curtain_Edge={e},"
                       "E_CHOICE_Curtain_Effect=close then open,E_SLIDER_Curtain_Swag=0,E_TEXTCTRL_Curtain_Speed=1")
# look -> the moves one 2-bar block is cut into (equal lengths; the blocks start on bars, so the cuts land on beats)
SPLITS = {
    "curtain": [(_CURTAIN[0], _CURTAIN[1].format(e=e)) for e in ("left", "right", "bottom", "center")],
    "grow": [("Fill", "B_CHOICE_BufferStyle=Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,"
                      "E_CHECKBOX_Fill_Wrap=1,E_CHOICE_Fill_Direction=Down,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
                      "E_SLIDER_Fill_Position=100,E_SLIDER_Fill_Skip_Size=0,E_VALUECURVE_Fill_Position=Active=TRUE|"
                      "Id=ID_VALUECURVE_Fill_Position|Type=Ramp|Min=0.00|Max=100.00|P1=0.00|P2=100.00|RV=TRUE|,"
                      "T_TEXTCTRL_Fadeout=0.40")] * 2,
    "fall": [("Morph", "B_CHOICE_BufferStyle=Default,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
                       "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Options,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=20,"
                       "E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
                       "E_SLIDER_Morph_End_Y1=0,E_SLIDER_Morph_End_Y2=0,E_SLIDER_Morph_Repeat_Count=0,"
                       "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,"
                       "E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=100,E_SLIDER_Morph_Start_Y2=100")] * 4,
    "shock": [("Shockwave", "B_CHOICE_BufferStyle=Per Preview,E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,"
                            "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
                            "E_CHECKBOX_Shockwave_Scale=1,E_SLIDER_Shockwave_End_Radius=100,E_SLIDER_Shockwave_End_Width=40,"
                            "E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=8")] * 4,
    "expand": [("Bars", "B_CHOICE_BufferStyle=Default,E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,"
                        "E_CHOICE_Bars_Direction=H-expand,E_SLIDER_Bars_BarCount=2,E_TEXTCTRL_Bars_Center=0,"
                        "E_TEXTCTRL_Bars_Cycles=4,T_TEXTCTRL_Fadeout=0.30")],
    "candy": [("Spirals", "B_CHOICE_BufferStyle=Default,E_CHECKBOX_Spirals_3D=1,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,"
                          "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=3,E_SLIDER_Spirals_Rotation=-5,"
                          "E_SLIDER_Spirals_Thickness=50,E_TEXTCTRL_Spirals_Movement=1.0")],
}


def one_colour(pals, i, k):
    """Palette i with only its k-th switched-on colour left on (moves take turns; one-colour palettes stay)."""
    t = pals[i].text or ""
    on = re.findall(r"C_CHECKBOX_Palette(\d)=1", t)
    if len(on) < 2:
        return i
    for n in on:
        if n != on[k % len(on)]:
            t = t.replace(f"C_CHECKBOX_Palette{n}=1", f"C_CHECKBOX_Palette{n}=0")
    j = next((j for j, p in enumerate(pals) if (p.text or "") == t), None)
    if j is None:
        ET.SubElement(pals, "ColorPalette").text = t
        j = len(pals) - 1
    return j


def recolour(lay, pals, colours):
    """Grow / fall / shock moves in white or cream get the song's colours in turn (user 2026-12-08: not white all the time)."""
    n = 0
    for e in lay:
        if e.get("name") not in ("Fill", "Morph", "Shockwave") or e.get("palette") is None:
            continue
        t = pals[int(e.get("palette"))].text or ""
        new = t
        for k in re.findall(r"C_CHECKBOX_Palette(\d)=1", t):
            m = re.search(rf"C_BUTTON_Palette{k}=#(\w{{6}})", t)
            if m and min(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)) >= 190:
                new = new.replace(m.group(0), f"C_BUTTON_Palette{k}={colours[n % len(colours)]}")
        if new == t:
            continue
        n += 1
        j = next((j for j, p in enumerate(pals) if (p.text or "") == new), None)
        if j is None:
            ET.SubElement(pals, "ColorPalette").text = new
            j = len(pals) - 1
        e.set("palette", str(j))
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--plan", default="", help="leave out to only recolour a finished song")
    ap.add_argument("--colours", default="", help="#hex,#hex: replaces white / cream in the grow, fall and shock looks")
    ap.add_argument("--model", default="Eaves - Icicles")
    a = ap.parse_args()
    plan = []
    for part in filter(None, a.plan.split(";")):
        span, look = part.split("=")
        s0, s1 = (float(v) * 1000 for v in span.split("-"))
        if look not in LOOKS and look not in SPLITS:
            raise SystemExit(f"unknown look {look}: {sorted([*LOOKS, *SPLITS])}")
        plan.append((s0, s1, look))
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preicicles"))
    w = Writer(a.xsq)
    el = next(e for e in w.eff if e.get("name") == a.model and e.get("type") == "model")
    lays = el.findall("EffectLayer")
    lay = max(lays, key=lambda l: sum(1 for e in l if e.get("name") == "On")) if plan else lays[0]
    done, k = {}, 0
    for e in list(lay):
        if e.get("name") != "On":
            continue
        t = int(e.get("startTime"))
        look = next((lk for s0, s1, lk in plan if s0 <= t < s1), None)
        if look is None:
            continue
        if look in SPLITS:
            mv, t1, at = SPLITS[look], int(e.get("endTime")), list(lay).index(e)
            cut = [round((t + (t1 - t) * i / len(mv)) / 25) * 25 for i in range(len(mv) + 1)]
            pals, pal = w.r.find("ColorPalettes"), e.get("palette")
            lay.remove(e)
            for i, (name, st) in enumerate(mv):
                at_ = dict(e.attrib, name=name, ref=str(w.ref(st)), startTime=str(cut[i]), endTime=str(cut[i + 1]))
                if pal is not None and len(mv) > 1 and look != "shock":
                    at_["palette"] = str(one_colour(pals, int(pal), i))
                lay.insert(at + i, ET.Element("Effect", at_))
            done[look] = done.get(look, 0) + 1
            continue
        name, st = LOOKS[look]
        if "{dir}" in st:
            st = st.format(dir=("Left-Right", "Right-Left")[k % 2])
            k += 1
        e.set("name", name)
        e.set("ref", w.ref(st))
        done[look] = done.get(look, 0) + 1
    if a.colours:
        print(recolour(lay, w.r.find("ColorPalettes"), a.colours.split(",")), "white moves recoloured")
    w.save()
    print(f"{a.model}: " + ", ".join(f"{v} {k_}" for k_, v in done.items()))


if __name__ == "__main__":
    main()
