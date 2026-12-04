"""The four 360 coro mini trees (Md / Lg 360 Mini Tree Coro - 01L / 02R) for any song - generalised from
textme_minitrees.py (user 2026-12-04: "do we sequence the mini trees?" - dark in every pipeline song before).

Not run directly: a per-song wrapper builds it from that song's choruses() and story.json, e.g.
brightside_minitrees.py:

    from minitrees_generic import make_build
    build = make_build(choruses, load(STORY), pins=lambda h: [h["bright"]], rings=lambda h: h["pretty"])

    for m in "Md 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R" \
             "Md 360 Mini Tree Coro - 02R"; do
        python matrix_scenes.py stories/scenes/<song>_minitrees.py SEQ --model "$m" --out SEQ; done

On the models themselves, never Group - Mini Trees Left/Right (those groups also hold the FlatTrees). Moves are the
user's own mini-tree settings (Spirals 1 arm thickness 50, Fill with a Ramp Up/Down position, Morph up, 3-arm
Pinwheel, small Shockwave rings, Garlands). Paired by size (user): the two Md trees are one pair, the two Lg trees the
other; both trees of a pair do the same thing, the right one mirrored.
  verses  per 2 bars one pair spirals and the other climbs a soft Garland - call and response between the pairs.
          With a duet cues file ([[t, "female"|"male"|"all"], ...]) the Md pair sings with her, the Lg pair with him,
          all four spiral on the shared lines.
  hooks   a Fill ping-pongs between the pairs beat by beat, a Morph climbs all four every 2nd bar, a Pinwheel on each
          pins() time, a ring on each rings() time.
Colours come from the song's story.json (song_palette.load) - never hard-coded.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from song_palette import WHITE  # noqa: E402

BUF = "B_CHOICE_BufferStyle=Per Model Default"
SPIRALS = ("E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
           "E_SLIDER_Spirals_Count=1,E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=50,"
           "E_TEXTCTRL_Spirals_Movement=2")
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,"
        "E_CHOICE_Fill_Direction=Up,E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Skip_Size=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type=Ramp Up/Down|Min=0.00|"
        "Max=100.00|P2=100.00|RV=TRUE|")
MORPH = ("E_CHECKBOX_Morph_AutoRepeat=0,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
         "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=60,"
         "E_SLIDER_MorphEndLength=1,E_SLIDER_MorphStartLength=1,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
         "E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,"
         "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,"
         "E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=None,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms=3,"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed=14,E_SLIDER_Pinwheel_Thickness=11,"
            "E_SLIDER_Pinwheel_Twist=0")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_End_Radius=17,"
         "E_SLIDER_Shockwave_End_Width=30,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=5")
GARLANDS = ("E_CHOICE_Garlands_Direction=Up,E_SLIDER_Garlands_Spacing=10,E_SLIDER_Garlands_Type=0,"
            "E_TEXTCTRL_Garlands_Cycles=1.0")


def _model():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Md 360 Mini Tree Coro - 01L"


def _fx(s, name, t0, t1, settings, colors, z, extra=""):
    if t1 - t0 < 0.1:
        return
    st = dict(p.split("=", 1) for p in (BUF + "," + settings + ("," + extra if extra else "")).split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def _voice_at(cues, t):
    v = "all"
    for t0, who in cues:
        if t >= t0:
            v = who
    return v


def make_build(choruses, P, pins=lambda h: [], rings=lambda h: [], cues_path=None):
    """choruses(s) -> [{a, z, ...}]; P = song_palette.load(story.json); pins / rings map a chorus dict to times."""
    model = _model()
    left = model.endswith("01L")
    big = model.startswith("Lg")
    duet = [list(x) for x in json.loads(Path(cues_path).read_text())] if cues_path and Path(cues_path).exists() \
        else None
    mine = "male" if big else "female"
    own = P.verse_pairs[1] if big else P.verse_pairs[0]          # each pair has its own colours
    garland = P.verse4[2] if big else WHITE

    def build(s):
        c = s.cues
        end = c.duration - 0.3
        ch = choruses(s)
        rot = (20 if left else -20) * (1 if big else -1)           # mirrored within a pair
        marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
        for i, (a, b) in enumerate(zip(marks, marks[1:])):
            if b - a < 0.3:
                continue
            if i % 2 == 1:                                         # hook run
                h = ch[i // 2]
                sets = P.chorus_sets[min(i // 2, len(P.chorus_sets) - 1)]
                cols = list(sets) + [WHITE]
                beats = c.beats_in(a, b) + [b]
                for k, (p, q) in enumerate(zip(beats, beats[1:])):  # ping-pong: Md pair, Lg pair, Md pair...
                    if k % 2 == int(big):
                        _fx(s, "Fill", p, q, FILL, (cols[(k // 4) % len(cols)],), 0)
                for t in c.bars_in(a, b)[::2]:
                    _fx(s, "Morph", t, t + 1.0, MORPH, (WHITE, P.glow if big else P.sig), 10)
                for t in [t for t in pins(h) if t is not None and a <= t < b]:
                    _fx(s, "Pinwheel", t, min(t + 1.2, b), PINWHEEL, P.burst[:3], 20)
                for t in [t for t in rings(h) if t is not None and a <= t < b]:
                    _fx(s, "Shockwave", t, min(t + 0.5, b), SHOCK, (own[0],), 25)
                continue
            bars = [a] + c.bars_in(a + 0.3, b)[1::2] + [b]           # 2-bar blocks
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                if duet:
                    who = _voice_at(duet, (p + q) / 2)
                    sing = who in (mine, "all")
                    cols = (P.sig, WHITE) if who == "all" else own
                else:                                              # solo: the pairs answer each other
                    sing = (k % 2) == int(big)
                    cols = own
                if sing:
                    _fx(s, "Spirals", p, q, SPIRALS.format(rot=rot if k % 2 else -rot), cols, 0,
                        "T_TEXTCTRL_Fadein=0.3,T_TEXTCTRL_Fadeout=0.3")
                else:
                    _fx(s, "Garlands", p, min(q, p + 1.5), GARLANDS, (garland,), 0)
        s.windows = [(0.0, c.duration)]

    return build
