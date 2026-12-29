"""Chicken Techno (copied from Popcorn, EON remix) - a beat-driven layer on top of the house so the drops feel as fast as the song (user
after v1: "this is a fast energy song, the sequence doesnt really pertray this"). One file, the move picks by model:

    for m in "Group - House Outline" "Group - Spiral Trees" "Eaves - Icicles" "Group - Arches" "Group - Yard Boarders" \
             "Group - Floods" "AAA Mega Super Tree" "AA Mega Tree" "99 Whole House w Matrix (last group)"; do
      python matrix_scenes.py stories/scenes/popcorn_drive.py SEQ --model "$m" --size 10x10 --overlay --out SEQ
    done
    (then re-run add_end_fade.py)

Drops (colour flips every 8 bars like the house: red / blue, the last drop green / red):
  outline + spiral trees  a hit on beats 1 and 3 (white -> drop colour, decays over the beat)
  icicles                 the answer on beats 2 and 4 (ping-pong with the outline)
  arches + yard borders   a chase on every beat, changing direction each beat
  floods                  pulse on every beat
  mega trees              a colour bar shoots up the tree on every bar, a ring from the base on beats 2 and 4
  whole house             a white flash on each drop's first downbeat
Builds: outline + icicles hit on every beat in the last 4 bars, every half-beat in the last 2 (the riser), and the
whole house Strobe-sparkles over the last 2 bars.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
# Chicken Techno: the rave colours - magenta / cyan in the drops, the last drop green / magenta
from chicken_common import BPM, BUILDS, CYAN as BLUE, DROPS, GREEN, MAGENTA as RED, WHITE  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
PREFIX = "chicken_drive_" + "".join(ch for ch in M.lower() if ch.isalnum())
BEAT = 60 / BPM

ON = {"E_TEXTCTRL_Eff_On_Start": "100", "E_TEXTCTRL_Eff_On_End": "0"}
CHASE = ("E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1={dir},E_CHOICE_Fade_Type=From Head,"
         "E_CHOICE_SingleStrand_Colors=Palette,E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1=40,"
         "E_SLIDER_Number_Chases=2,E_TEXTCTRL_Chase_Rotations=1.0")
MORPH_UP = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,"
            "E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=2,E_SLIDER_MorphDuration=40,E_SLIDER_MorphEndLength=1,"
            "E_SLIDER_MorphStartLength=8,E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,"
            "E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0,E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,"
            "E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100,E_SLIDER_Morph_Repeat_Count=0,"
            "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0")
RING = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
        "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=0,E_SLIDER_Shockwave_End_Radius=100,"
        "E_SLIDER_Shockwave_End_Width=20,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=10")
STROBE = "E_SLIDER_Number_Strobes=60,E_SLIDER_Strobe_Duration=3,E_SLIDER_Strobe_Type=1"


def st(text):
    return dict(p.split("=", 1) for p in text.split(","))


def add(s, name, t0, t1, settings, cols, z=40):
    if t1 - t0 >= 0.05:
        s.fx.append(Fx(name, snap(t0), snap(t1), dict(settings), palette(*cols), z, {}))


def drop_beats(s):
    """(time, beat-in-bar 0..3, bar index in the drop, drop index, colour) for every beat in the drops."""
    out = []
    for d, (a, b) in enumerate(DROPS):
        bars = s.cues.bars_in(a - 0.05, b - 0.05)
        lead = [u for u in s.cues.beats_in(a - 0.05, (bars or [b])[0] - 0.05)]
        for j, u in enumerate(lead):   # a drop that lands mid-bar (EON drop 1 at 44.75): hit its beats up to the bar
            col = ((RED, BLUE), (BLUE, RED), (GREEN, RED))[min(d, 2)][0]
            out.append((u, (4 - len(lead) + j) % 4, 0, d, col))
        for k, bar in enumerate(bars):
            col = ((RED, BLUE), (BLUE, RED), (GREEN, RED))[min(d, 2)][(k // 8) % 2]
            for j in range(4):
                t = bar + j * BEAT
                if t < b - 0.05:
                    out.append((t, j, k, d, col))
    return out


def build_hits(s):
    """the riser: every beat in a build's last 4 bars, every half-beat in its last 2"""
    out = []
    for a, b in BUILDS:
        t = b - 4 * 4 * BEAT
        while t < b - 0.05:
            out.append(t)
            t += BEAT if t < b - 2 * 4 * BEAT else BEAT / 2
    return out


def build(s):
    beats = drop_beats(s)
    if M in ("Group - House Outline", "Group - Spiral Trees", "Eaves - Icicles"):
        mine = (0, 2) if M != "Eaves - Icicles" else (1, 3)
        for t, j, k, d, col in beats:
            if j in mine:
                add(s, "On", t, t + BEAT * 0.95, ON, (WHITE if j < 2 else col,), 40)
                add(s, "On", t + BEAT * 0.15, t + BEAT * 0.95, ON, (col,), 41)
        hits = build_hits(s)
        for i, t in enumerate(hits):
            if (i % 2 == 0) == (M != "Eaves - Icicles"):
                nxt = hits[i + 1] if i + 1 < len(hits) else t + BEAT
                add(s, "On", t, t + max(0.1, min(BEAT, nxt - t) * 1.6), ON, (WHITE,), 40)
    elif M in ("Group - Arches", "Group - Yard Boarders"):
        for n, (t, j, k, d, col) in enumerate(beats):
            dirn = "Left-Right" if n % 2 == 0 else "Right-Left"
            add(s, "SingleStrand", t, t + BEAT, st(CHASE.format(dir=dirn)), (col, WHITE), 40)
    elif M == "Group - Floods":
        for t, j, k, d, col in beats:
            add(s, "On", t, t + BEAT * 0.9, ON, (col if j % 2 else WHITE,), 40)
    elif "Mega" in M and "Tree" in M:
        for t, j, k, d, col in beats:
            if j == 0:
                add(s, "Morph", t, t + BEAT * 2, st(MORPH_UP), (col, WHITE), 60)
            elif j in (1, 3):
                add(s, "Shockwave", t, t + BEAT * 1.2, st(RING), (WHITE if j == 1 else col,), 61)
    elif M.startswith("99 Whole House"):
        for a, b in DROPS:
            if not any(abs(a - z) < 0.1 for _, z in DROPS):     # a drop straight after a drop: no flash
                add(s, "On", a, a + 0.6, ON, (WHITE,), 40)
        for a, b in BUILDS:
            add(s, "Strobe", b - 2 * 4 * BEAT, b, st(STROBE), (WHITE,), 41)
    s.windows = [(0.0, 0.0)]
