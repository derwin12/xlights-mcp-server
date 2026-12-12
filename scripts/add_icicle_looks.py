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
Backup .preicicles. Run check_xsq_refs.py afterwards.
"""
import argparse
import shutil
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--model", default="Eaves - Icicles")
    a = ap.parse_args()
    plan = []
    for part in a.plan.split(";"):
        span, look = part.split("=")
        s0, s1 = (float(v) * 1000 for v in span.split("-"))
        if look not in LOOKS:
            raise SystemExit(f"unknown look {look}: {sorted(LOOKS)}")
        plan.append((s0, s1, look))
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preicicles"))
    w = Writer(a.xsq)
    el = next(e for e in w.eff if e.get("name") == a.model and e.get("type") == "model")
    lay = max(el.findall("EffectLayer"), key=lambda l: sum(1 for e in l if e.get("name") == "On"))
    done, k = {}, 0
    for e in lay:
        if e.get("name") != "On":
            continue
        t = int(e.get("startTime"))
        look = next((lk for s0, s1, lk in plan if s0 <= t < s1), None)
        if look is None:
            continue
        name, st = LOOKS[look]
        if "{dir}" in st:
            st = st.format(dir=("Left-Right", "Right-Left")[k % 2])
            k += 1
        e.set("name", name)
        e.set("ref", w.ref(st))
        done[look] = done.get(look, 0) + 1
    w.save()
    print(f"{a.model}: " + ", ".join(f"{v} {k_}" for k_, v in done.items()))


if __name__ == "__main__":
    main()
