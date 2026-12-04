"""Mr. Brightside (from Pretty Baby) (copied from Fireball) - effects layered ON TOP of the mega tree shaders (user 2026-11-30: "try layering a couple effects on top
of the shaders used on the mega trees").

    python matrix_scenes.py stories/scenes/pretty_tree_layers.py F:/ShowFolderQA/The-Killers-Mr-Brightside.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

Mr. Brightside: each chorus turns red-and-gold Fan blades from the top of the tree from 'kiss' to 'stars'
(outside the story scenes), the other way each chorus; the outro's between its 'never' fireworks.

Run AFTER pretty_tree.py (the storybook scenes): it adds new top layers and cuts nothing (windows = an empty span),
and it stays out of the storybook scenes' time windows so the pictures keep a dark tree.

What the user does over shaders in his own sequences (109 of the E:/2023/ShowFolder3D sequences, counted 2026-11-30):
Morph 1384, Shockwave 864, Warp 492 (mirror / wavy, Canvas on), Pinwheel 481, Spirals 264. Settings below are his
most-used ones on the mega trees:
  verses   one effect every other 2 bars, a different one each time (VERSE_FX: cage bars, curtain opening, galaxy,
           meteors, star ripples, fireworks, butterfly, 3D bars - user 2026-12-03: change up the plain spirals)
  choruses a Morph sweep up the tree per bar, Shockwaves from the bottom on beats 2 and 4, and a Warp (mirror) over
           the second half (from the second 'sky' to the end) - a different Warp each chorus (mirror, ripple, circular
           swirl, banded swirl)
  bridge   Warp 'wavy' over the shader, a twisted Pinwheel per bar (arms / twist / thickness change each bar)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brightside_tree as fireball_tree  # noqa: E402
from matrix_scenes import Fx, Story, palette, snap  # noqa: E402
from brightside_common import AQUA, GOLD, GREEN, LAV, PINK, RED, ROSE, TEAL, WHITE, choruses  # noqa: E402

PREFIX = "mb_tree_layers"
WARP_MIRROR = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=mirror,E_SLIDER_Warp_X=50,"
               "E_SLIDER_Warp_Y=50,E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y=50,T_CHECKBOX_Canvas=1")
WARP_WAVY = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=wavy,E_SLIDER_Warp_Speed=20,"
             "E_TEXTCTRL_Warp_Speed=20,T_CHECKBOX_Canvas=1")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=65,E_SLIDER_Pinwheel_Arms=1,"
            "E_SLIDER_Pinwheel_Speed=0,E_SLIDER_Pinwheel_Thickness=10,E_SLIDER_Pinwheel_Twist=-56,T_TEXTCTRL_Fadeout=0.25")
CHORUS_COLS = [(RED, GOLD), (GREEN, WHITE), (GOLD, RED)]
BLACK = (0, 0, 0)
FADE = ",T_TEXTCTRL_Fadein=0.30,T_TEXTCTRL_Fadeout=0.30"   # user (Hit The Road Jack): tree overlays fade 0.3 s
# user 2026-12-03 ("change up the simple spiral effects"): each verse slot gets its own effect instead of a spiral pair,
# settings from the user's most-used ones on mega trees in E:/2023/ShowFolder3D, resized for a 28x50 / 32x75 tree
# (older files render Galaxy / Fan radii in pixels; current xLights scales them as % of the tree). Wave and Spirograph
# were tried first and dropped: on a 28-wide tree they read as vertical slats / a faint dot. (effect, settings, colours)
VERSE_FX = [
    ("Bars", "E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=Left,"
             "E_SLIDER_Bars_BarCount=4,E_TEXTCTRL_Bars_Cycles=1" + FADE, (GOLD, BLACK)),           # cage bars circling
    ("Curtain", "E_CHECKBOX_Curtain_Repeat=0,E_CHOICE_Curtain_Edge=center,E_CHOICE_Curtain_Effect=open,"
                "E_SLIDER_Curtain_Swag=3,E_TEXTCTRL_Curtain_Speed=1.0,T_TEXTCTRL_Fadeout=0.30", (GOLD,)),  # out of the cage
    ("Galaxy", "E_CHECKBOX_Galaxy_Blend_Edges=1,E_CHECKBOX_Galaxy_Inward=0,E_CHECKBOX_Galaxy_Reverse=0,"
               "E_NOTEBOOK_Galaxy=Start,E_SLIDER_Galaxy_Accel=0,E_SLIDER_Galaxy_CenterX=50,E_SLIDER_Galaxy_CenterY=50,"
               "E_SLIDER_Galaxy_Duration=60,E_SLIDER_Galaxy_End_Radius=110,E_SLIDER_Galaxy_End_Width=40,"
               "E_SLIDER_Galaxy_Revolutions=1440,E_SLIDER_Galaxy_Start_Angle=0,E_SLIDER_Galaxy_Start_Radius=1,"
               "E_SLIDER_Galaxy_Start_Width=10,E_CHECKBOX_Galaxy_Scale=1" + FADE, (GREEN, WHITE)),  # jealousy green
    ("Meteors", "E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Up,E_CHOICE_Meteors_Type=Palette,"
                "E_SLIDER_Meteors_Count=20,E_SLIDER_Meteors_Length=20,E_SLIDER_Meteors_Speed=25,"
                "E_SLIDER_Meteors_Swirl_Intensity=0" + FADE, (GOLD, RED)),
    ("Ripple", "E_CHECKBOX_Ripple3D=0,E_CHOICE_Ripple_Draw_Style=Old,E_CHOICE_Ripple_Movement=Explode,"   # the user's
               "E_CHOICE_Ripple_Object_To_Draw=Star,E_SLIDER_Ripple_Thickness=3,E_SLIDER_Ripple_XC=0,"  # #1 tree effect
               "E_SLIDER_Ripple_YC=0,E_TEXTCTRL_Ripple_Cycles=3" + FADE, (GOLD, WHITE)),
    ("Fireworks", "E_CHECKBOX_FIRETIMING=0,E_CHECKBOX_Fireworks_Gravity=1,E_CHECKBOX_Fireworks_HoldColour=1,"
                  "E_CHECKBOX_Fireworks_UseMusic=0,E_SLIDER_Fireworks_Count=50,E_SLIDER_Fireworks_Explosions=16,"
                  "E_SLIDER_Fireworks_Fade=50,E_SLIDER_Fireworks_Velocity=2,E_SLIDER_Fireworks_XLocation=-1,"
                  "E_SLIDER_Fireworks_XVelocity=0,E_SLIDER_Fireworks_YLocation=-1,E_SLIDER_Fireworks_YVelocity=0",
     (GOLD, RED, WHITE)),
    ("Butterfly", "E_CHOICE_Butterfly_Colors=Palette,E_CHOICE_Butterfly_Direction=Reverse,E_SLIDER_Butterfly_Chunks=4,"
                  "E_SLIDER_Butterfly_Skip=5,E_SLIDER_Butterfly_Speed=52,E_SLIDER_Butterfly_Style=1" + FADE, (RED, GOLD)),
    ("Bars", "E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=0,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction=expand,"
             "E_SLIDER_Bars_BarCount=2,E_TEXTCTRL_Bars_Center=0,E_TEXTCTRL_Bars_Cycles=2" + FADE, (RED, GOLD)),
]
# choruses ('kiss' -> 'stars'): Fan blades from the top of the tree (the user's own Fan), turning the other way each time
FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_NOTEBOOK_Fan=Blades,E_SLIDER_Fan_Accel=0,"
       "E_SLIDER_Fan_Blade_Angle={angle},E_SLIDER_Fan_Blade_Width=45,E_SLIDER_Fan_CenterX=50,E_SLIDER_Fan_CenterY=100,"
       "E_SLIDER_Fan_Duration=100,E_SLIDER_Fan_Element_Width=100,E_SLIDER_Fan_End_Radius=220,E_CHECKBOX_Fan_Scale=1,E_SLIDER_Fan_Num_Blades=3,"
       "E_SLIDER_Fan_Num_Elements=1,E_SLIDER_Fan_Revolutions=36,E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=1"
       + FADE)
# red / gold blades: the chorus shaders and Morph sweeps are already green (green blades vanished in the first try)
CHORUS_FX = [("Fan", FAN.format(rev=1, angle=45), (RED, GOLD)),
             ("Fan", FAN.format(rev=0, angle=-45), (GOLD, RED)),
             ("Fan", FAN.format(rev=1, angle=45), (RED, WHITE))]
PINWHEEL_VARIANTS = [dict(Arms=1, Twist=-56, Thickness=10), dict(Arms=2, Twist=40, Thickness=20),
                     dict(Arms=3, Twist=-20, Thickness=30), dict(Arms=5, Twist=80, Thickness=12)]
WARP_CHORUS = ["mirror", "ripple", "circular swirl", "banded swirl"]


def pinwheel(v):
    return PINWHEEL.replace("E_SLIDER_Pinwheel_Arms=1", f"E_SLIDER_Pinwheel_Arms={v['Arms']}")                    .replace("E_SLIDER_Pinwheel_Twist=-56", f"E_SLIDER_Pinwheel_Twist={v['Twist']}")                    .replace("E_SLIDER_Pinwheel_Thickness=10", f"E_SLIDER_Pinwheel_Thickness={v['Thickness']}")


def warp(kind):
    if kind == "mirror":
        return WARP_MIRROR
    return (f"E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type={kind},E_SLIDER_Warp_X=50,"
            "E_SLIDER_Warp_Y=50,E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y=50,E_SLIDER_Warp_Speed=20,"
            "E_TEXTCTRL_Warp_Speed=20,T_CHECKBOX_Canvas=1")


def raw(s, name, t0, t1, settings, colors, z):
    if t1 - t0 < 0.1:
        return
    st = dict(p.split("=", 1) for p in settings.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def free(spans, a, b):
    """[a, b] minus the storybook scenes' spans."""
    out = [(a, b)]
    for p, q in spans:
        nxt = []
        for x, y in out:
            if q <= x or p >= y:
                nxt.append((x, y))
                continue
            if p > x:
                nxt.append((x, p))
            if q < y:
                nxt.append((q, y))
        out = nxt
    return [(x, y) for x, y in out if y - x >= 0.4]


def build(s):
    c = s.cues
    end = c.duration - 0.2
    # where the storybook scenes are (they need the tree dark): build them on a scratch story
    probe = Story(s.W, s.H, c, "probe")
    fireball_tree.build(probe)
    scenes = [(a - 0.3, b + 0.3) for a, b in probe.windows]
    s.windows = [(0.0, 0.0)]        # --overlay: cut nothing, just add the layers on top

    ch = choruses(s)
    spiral_no = [0]          # running count: each spiral pair in the song gets the next variant
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        chorus = i % 2 == 1
        h = ch[i // 2] if chorus else None
        bridge = i == 4
        for fa, fb in free(scenes, a, b):
            bars = c.bars_in(fa, fb)
            if chorus:
                cols = CHORUS_COLS[min(i // 2, 2)]
                for k, t in enumerate(bars):
                    s.sweep(t, min(t + 0.8, fb), cols[k % 2], "bottom", z=20)
                for k, t in enumerate(c.beats_in(fa, fb)):
                    if k % 2 == 1:
                        s.ring(t, s.W / 2, s.H, WHITE, r=s.H * 0.9, width=4, dur=0.5, z=22)
                c0, c1 = max(fa, h["kiss"]), min(fb, h["stars"])
                name, st, cols = CHORUS_FX[min(i // 2, len(CHORUS_FX) - 1)]
                raw(s, name, c0, c1, st, cols, 30)
                w0 = max(fa, h["stars"] + 1.5)
                raw(s, "Warp", w0, fb, warp(WARP_CHORUS[(i // 2) % len(WARP_CHORUS)]), (WHITE,), 40)
            elif bridge:
                raw(s, "Warp", fa, fb, WARP_WAVY, (WHITE,), 40)
                for k, t in enumerate(bars):
                    raw(s, "Pinwheel", t, min(t + 1.8, fb), pinwheel(PINWHEEL_VARIANTS[k % len(PINWHEEL_VARIANTS)]),
                        ((GOLD, RED, GREEN)[k % 3],), 22)
            else:
                pairs = bars[::4]
                for k, t in enumerate(pairs):
                    t1 = min(t + 4 * (60 / 109) * 2, fb)      # about 2 bars
                    n = spiral_no[0]
                    spiral_no[0] += 1
                    name, st, cols = VERSE_FX[n % len(VERSE_FX)]
                    raw(s, name, t, t1, st, cols, 20)
