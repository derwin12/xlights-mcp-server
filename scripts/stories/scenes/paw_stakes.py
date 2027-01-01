"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - Group - PixStakes, a different move per song part
(user 2026-12-04: "can we add more variety to the pixel stakes ... perhaps a wave or something?" - the pipeline gave
them only Shockwaves and a VU Meter all song).

    python matrix_scenes.py stories/scenes/hlw_stakes.py SEQ --model "Group - PixStakes" --size 10x10 --out SEQ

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
from paw_common import PALETTE as P, VERSE2, WHITE, choruses, times  # noqa: E402

PREFIX = "paw_stakes"
MSG = (40, 200, 90)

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
BOUNCE = ("B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=0,"
          "E_CHECKBOX_Fill_Wrap=0,E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,"
          "E_VALUECURVE_Fill_Position={curve},E_SLIDER_Fill_Skip_Size=0")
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


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    v4 = P.verse4

    # intro drums (user 2026-12-08: "the first 0-7s there are drums - make the pixel stakes bounce up and down to
    # that beat"): every stake jumps up on each drum hit and drops back before the next; louder hits jump higher.
    # Hits = librosa onsets of the percussive part of the song's first 7 s (time, strength).
    b = ch[0]["a"]
    hits = [(0.116, 18.5), (0.720, 4.0), (0.952, 4.5), (1.161, 5.6), (1.370, 4.8), (1.579, 8.2), (1.788, 6.8),
            (1.974, 4.8), (2.206, 8.0), (2.392, 5.1), (2.601, 6.8), (2.810, 8.6), (3.019, 7.2), (3.228, 11.8),
            (3.437, 12.3), (3.669, 4.8), (3.855, 4.1), (4.063, 5.2), (4.481, 9.3), (4.690, 9.3), (4.899, 13.3),
            (5.085, 5.7), (5.294, 6.8), (5.503, 9.0), (5.712, 15.8), (6.130, 3.1), (6.432, 6.0), (6.711, 5.1)]
    hits = [h for h in hits if h[0] < b - 0.15]
    for k, (t, st) in enumerate(hits):
        nxt = hits[k + 1][0] if k + 1 < len(hits) else b
        top = min(100, int(40 + st * 4))
        curve = (f"Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Custom|Min=0.00|Max=100.00|"
                 f"Values=0.00:0.00;0.12:{top / 100:.2f};1.00:0.00|RV=TRUE|")
        fx(s, "Fill", t, nxt, BOUNCE.format(curve=curve), ((64, 216, 255), WHITE) if k % 2 else (WHITE, (64, 216, 255)),
           0)

    # hook 1: chases alternate direction each beat, a ripple per 'thunder'
    h = ch[0]
    beats = c.beats_in(h["a"], h["z"]) + [h["z"]]
    cols = P.chorus_pairs[0]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        fx(s, "SingleStrand", p, q, CHASE.format(dir=("Right-Left", "Left-Right")[k % 2]), (cols[k % 2], WHITE), 0)
    for t in h["thunder"]:
        fx(s, "Ripple", t, t + 0.9, RIPPLE.format(xc=0), (WHITE,), 20)

    # the instrumental: 3D pinwheel, reversing every 2 bars
    a, b = h["z"], (ch[0]["z"] + 7.0)
    bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        fx(s, "Pinwheel", p, q, PINWHEEL.format(flip=("None", "Flip Horizontal")[k % 2]), (P.sig, v4[2]), 0,
           (0.3, 0.3))
    # verse 2: Morph sweeps back -> front every bar
    a, b = (ch[0]["z"] + 7.0), ch[1]["a"]
    for k, t in enumerate(c.bars_in(a, b - 0.5)):
        fx(s, "Morph", t, t + 1.2, MORPH, (v4[k % 2], WHITE), 0)

    # chorus 2: the rolling (rotated) wave, white Morph sweeps on the bars, ripples on 'low' / whiskey / beer
    h = ch[1]
    fx(s, "Wave", h["a"], h["z"], ROLL, P.chorus_pairs[1], 0, (0.3, 0.3))
    for t in c.bars_in(h["a"], h["z"]):
        fx(s, "Morph", t, t + 0.9, MORPH, (WHITE, P.chorus_pairs[1][0]), 10)
    for k, t in enumerate(h["thunder"] + h["strike"]):
        fx(s, "Ripple", t, t + 0.9, RIPPLE.format(xc=(-50, 50, 0)[k % 3]), (WHITE,), 20)

    # the goodbye (between the village run and the reprise): a slow sine wave rolling back the other way
    a, b = ch[1]["z"], ch[2]["a"]
    bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        fx(s, "Wave", p, q, WAVE.format(dir="Left to Right", speed="6.00"), (v4[(k + 2) % 4],), 0, (0.4, 0.4))

    # the reprise + thumpety-thump finale: chases ping-pong per beat over meteors, ripples on 'frosty'
    h = ch[2]
    cols = P.chorus_pairs[0]
    beats = c.beats_in(h["a"], h["z"]) + [h["z"]]
    fx(s, "Meteors", h["a"], h["z"], METEORS, (WHITE, cols[0]), 0, (0.3, 0.3))
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        fx(s, "SingleStrand", p, q, CHASE.format(dir=("Right-Left", "Left-Right")[k % 2]), (cols[k % 2], WHITE), 10)
    for t in h["thunder"]:
        fx(s, "Ripple", t, t + 0.9, RIPPLE.format(xc=0), (WHITE,), 20)

    # outro: rain falling over a soft wash, fading out
    a = h["z"]
    fx(s, "Meteors", a, max(a + 0.3, end - 2), METEORS, (WHITE, v4[0]), 10, (0.5, 3.0))
    fx(s, "Color Wash", a, end, WASH, (dim(P.sig), dim(P.glow)), 0, (0.5, 2.0))
    s.windows = [(0.0, c.duration)]
