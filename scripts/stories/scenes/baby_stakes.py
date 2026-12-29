"""Justin Bieber "Baby" (copied from Chicken Techno) - Group - PixStakes, a different move per song part
(user 2026-12-04: "can we add more variety to the pixel stakes ... perhaps a wave or something?" - the pipeline gave
them only Shockwaves and a VU Meter all song).

    python matrix_scenes.py stories/scenes/textme_stakes.py SEQ --model "Group - PixStakes" --size 10x10 --out SEQ

Replaces the row. The settings are the user's own most-used PixStakes moves from the production show (Wave Sine
right-to-left at 29 % thickness, the rotated 'rolling' Wave, the Fireworks-palette SingleStrand chase across the whole
group, Per-Model-Per-Preview Morph sweeps, the 3D one-arm Pinwheel, Ripple explode, Meteors down, Bars H-expand, Fill
up, Curtain close-then-open). Colours from the song's story.json (song_palette.py); her blue / his green in the duet.
  verse 1    a slow sine wave rolls across the yard, its colour turning per 2 bars
  hook 1     chases sweep the group, alternating direction every beat; a Ripple bursts on each 'merry'
  hook 2     the rotated wave rolls (rows rising and falling), white Morph sweeps on the bars
  verse 2    Morph sweeps back -> front every bar, the colour alternating
  together   the 3D Pinwheel turns slowly, reversing every 2 bars
  the break  a Ripple per spoken line in the speaker's colour (her blue, his green)
  bridge     Meteors fall on every stake under a dim wave
  last hook  Bars expand from the middle on the beats, a Curtain closes and opens on each 'merry'
  finale     Fill climbs on each beat, a soft colour wash fading out with the song
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from baby_common import BLUE, PALETTE as P, WHITE, choruses  # noqa: E402

PREFIX = "baby_stakes"
MSG = (40, 200, 90)
BREAK = (82.6, 99.7)
CUES = Path("F:/ShowFolderAI/SongWork/Straight-No-Chaser-Text-Me-Merry-Christmas/cues.json")

WAVE = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Mirror_Wave=0,E_CHOICE_Fill_Colors=Palette,"
        "E_CHOICE_Wave_Direction={dir},E_CHOICE_Wave_Type=Sine,E_SLIDER_Number_Waves=1920,"
        "E_SLIDER_Thickness_Percentage=29,E_SLIDER_Wave_Height=70,E_SLIDER_Wave_YOffset=0,E_TEXTCTRL_Wave_Speed={speed}")
ROLL = ("B_CHOICE_BufferStyle=Per Model Default,B_CHOICE_BufferTransform=Rotate CC 90,E_CHECKBOX_Mirror_Wave=0,"
        "E_CHOICE_Fill_Colors=None,E_CHOICE_Wave_Direction=Right to Left,E_CHOICE_Wave_Type=Sine,"
        "E_SLIDER_Number_Waves=216,E_SLIDER_Thickness_Percentage=45,E_SLIDER_Wave_Height=50,E_SLIDER_Wave_YOffset=15,"
        "E_TEXTCTRL_Wave_Speed=25.00")
CHASE = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Chase_Group_All=1,E_CHOICE_Chase_Type1={dir},"
         "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
         "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
         "E_SLIDER_Color_Mix1=50,E_SLIDER_FX_Intensity=128,E_SLIDER_FX_Speed=128,E_SLIDER_Number_Chases=1,"
         "E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,"
         "E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations=1.0")
MORPH = ("B_CHOICE_BufferStyle=Per Model Per Preview,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
         "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=End,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=54,"
         "E_SLIDER_MorphEndLength=5,E_SLIDER_MorphStartLength=5,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
         "E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,"
         "E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=0,"
         "E_SLIDER_Morph_Start_Y2=0")
# a seesaw line (user, the rap): Start '/' -> End '\\' across the whole yard, the head with a short trail
ROCK = ("B_CHOICE_BufferStyle=Per Model Per Preview,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
        "E_CHECKBOX_ShowHeadAtStart=1,E_NOTEBOOK_Morph=End,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=100,"
        "E_SLIDER_MorphEndLength=12,E_SLIDER_MorphStartLength=12,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
        "E_SLIDER_Morph_End_Y1={y1b},E_SLIDER_Morph_End_Y2={y2b},E_SLIDER_Morph_Repeat_Count=0,"
        "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,"
        "E_SLIDER_Morph_Start_Y1={y1a},E_SLIDER_Morph_Start_Y2={y2a}")
PINWHEEL = ("B_CHOICE_BufferStyle=Default,B_CHOICE_BufferTransform={flip},E_CHECKBOX_Pinwheel_Rotation=1,"
            "E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,E_SLIDER_PinwheelXC=0,"
            "E_SLIDER_PinwheelYC=100,E_SLIDER_Pinwheel_ArmSize=164,E_SLIDER_Pinwheel_Arms=1,E_SLIDER_Pinwheel_Offset=0,"
            "E_SLIDER_Pinwheel_Speed=21,E_SLIDER_Pinwheel_Thickness=12,E_SLIDER_Pinwheel_Twist=-53")
RIPPLE = ("B_CHOICE_BufferStyle=Per Preview,B_CHOICE_PerPreviewCamera=2D,E_CHECKBOX_Ripple3D=0,"
          "E_CHOICE_Ripple_Movement=Explode,E_CHOICE_Ripple_Object_To_Draw=Circle,E_SLIDER_Ripple_Thickness=3,"
          "E_SLIDER_Ripple_XC={xc},E_SLIDER_Ripple_YC=0,E_TEXTCTRL_Ripple_Cycles=1.0")
METEORS = ("B_CHOICE_BufferStyle=Per Model Single Line,E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,"
           "E_CHOICE_Meteors_Type=Palette,E_SLIDER_Meteors_Count=10,E_SLIDER_Meteors_Length=25,"
           "E_SLIDER_Meteors_Speed=13,E_SLIDER_Meteors_Swirl_Intensity=0")
BARS = ("B_CHOICE_BufferStyle=Per Model Single Line,E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,"
        "E_CHECKBOX_Bars_Highlight=1,E_CHOICE_Bars_Direction=H-expand,E_SLIDER_Bars_BarCount=1,E_TEXTCTRL_Bars_Center=-20,"
        "E_TEXTCTRL_Bars_Cycles=0.3")
FILL = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,"
        "E_CHECKBOX_Fill_Wrap=1,E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp|Min=0.00|Max=100.00|"
        "P1=0.00|P2=100.00|RV=TRUE|,E_SLIDER_Fill_Skip_Size=0")
CURTAIN = ("B_CHOICE_BufferStyle=Per Model Per Preview,E_CHECKBOX_Curtain_Repeat=0,E_CHOICE_Curtain_Edge=bottom,"
           "E_CHOICE_Curtain_Effect=close then open,E_SLIDER_Curtain_Swag=3,E_TEXTCTRL_Curtain_Speed=1.0")
WASH = "B_CHOICE_BufferStyle=Default,E_CHECKBOX_ColorWash_HFade=1,E_CHECKBOX_ColorWash_VFade=1"
FADE = "T_TEXTCTRL_Fadein={i},T_TEXTCTRL_Fadeout={o}"


def fx(s, name, t0, t1, settings, colors, z, fade=None):
    if t1 - t0 < 0.1:
        return
    full = settings + ("," + FADE.format(i=fade[0], o=fade[1]) if fade else "")
    st = dict(p.split("=", 1) for p in full.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def dim(c, k=0.35):
    return tuple(int(v * k) for v in c)


def voice_at(cues, t):
    v = "all"
    for t0, who in cues:
        if t >= t0:
            v = who
    return v


def lines(c, a, b, gap=0.9):
    out = []
    for w, t, _ in c.words:
        if a <= t < b and (not out or t - out[-1] > gap):
            out.append(t)
    return out


def build(s):
    """A move per part of 'Baby' (baby_common.PARTS), from the user's most-used stake settings."""
    import baby_common as BB
    c = s.cues
    end = c.duration - 0.2
    v4 = P.verse4
    babies = BB.babies(s)
    for name, (a, b) in BB.PARTS:
        a, b = max(a, 0.4), min(b, end)
        if b - a < 0.5:
            continue
        if name == "intro":                    # a slow sine wave across the yard, a colour per 2 bars
            bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                fx(s, "Wave", p, q, WAVE.format(dir="Right to Left", speed="10.00"), (v4[k % 4],), 0, (0.4, 0.4))
        elif name == "v1":                     # Morph sweeps back -> front every bar
            for k, t in enumerate(c.bars_in(a, b - 0.5)):
                fx(s, "Morph", t, t + 1.2, MORPH, (v4[k % 2], WHITE), 0)
        elif name in ("pre1", "pre2"):         # 3D pinwheel, reversing every 2 bars
            bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                fx(s, "Pinwheel", p, q, PINWHEEL.format(flip=("None", "Flip Horizontal")[k % 2]), (P.sig, v4[2]), 0,
                   (0.3, 0.3))
        elif name == "ch1":                    # chases alternate direction each beat, a ripple per 'baby' run
            beats = c.beats_in(a, b) + [b]
            cols = P.chorus_pairs[0]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                fx(s, "SingleStrand", p, q, CHASE.format(dir=("Right-Left", "Left-Right")[k % 2]), (cols[k % 2], WHITE), 0)
            for t in [x for x in babies if a <= x < b][::3]:
                fx(s, "Ripple", t, t + 0.9, RIPPLE.format(xc=0), (WHITE,), 20)
        elif name == "v2":                     # meteors over a dim wave
            fx(s, "Wave", a, b, WAVE.format(dir="Left to Right", speed="6.00"), (dim(v4[3]),), 0, (0.5, 0.5))
            fx(s, "Meteors", a, b, METEORS, (WHITE, v4[0]), 10, (0.5, 0.5))
        elif name == "ch2":                    # the rolling (rotated) wave, white Morph sweeps on the bars
            fx(s, "Wave", a, b, ROLL, P.chorus_pairs[1], 0, (0.3, 0.3))
            for t in c.bars_in(a, b):
                fx(s, "Morph", t, t + 0.9, MORPH, (WHITE, P.chorus_pairs[1][0]), 10)
        elif name == "rap":                    # the yard rocks back and forth (user 2026-12-17): a tilted line swings
            fx(s, "Color Wash", a, b, WASH, (dim(v4[0]), dim(v4[1])), 0, (0.5, 0.5))   # '/' <-> '\' each beat
            beats = c.beats_in(a, b) + [b]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                lo, hi = (20, 80) if k % 2 == 0 else (80, 20)
                bar = k // 4
                fx(s, "Morph", p, q, ROCK.format(y1a=lo, y2a=hi, y1b=hi, y2b=lo), (v4[bar % 4], WHITE), 10)
        elif name == "ch3":                    # fill climbs each beat, a curtain on each 'baby' run
            beats = c.beats_in(a, b) + [b]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                fx(s, "Fill", p, q, FILL, (P.chorus_sets[k % 3][0] if P.chorus_sets[k % 3][0] != WHITE else P.glow,), 10)
            for t in [x for x in babies if a <= x < b][::3]:
                fx(s, "Curtain", t, t + 1.2, CURTAIN, (P.glow,), 20)
        elif name == "outro":                  # a soft wash fading out
            fx(s, "Color Wash", a, end, WASH, (dim(P.sig), dim(P.glow)), 0, (0.5, 2.0))
    s.windows = [(0.0, c.duration)]
