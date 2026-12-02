"""All I Want for Christmas Is You (from Not Christmas Till Somebody Cries) (copied from Fireball) - effects layered ON TOP of the mega tree shaders (user 2026-11-30: "try layering a couple effects on top
of the shaders used on the mega trees").

    python matrix_scenes.py stories/scenes/pretty_tree_layers.py F:/ShowFolderQA/Mariah-Carey-All-I-Want-For-Christmas-Is-You.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

All I Want for Christmas Is You: each chorus twists toy-soldier red / white stripes (chorus 2 silver / white, the last
gold / red - the gold stage) up the tree from 'wish' to the last 'christmas' (outside the story scenes).

Run AFTER pretty_tree.py (the storybook scenes): it adds new top layers and cuts nothing (windows = an empty span),
and it stays out of the storybook scenes' time windows so the pictures keep a dark tree.

What the user does over shaders in his own sequences (109 of the E:/2023/ShowFolder3D sequences, counted 2026-11-30):
Morph 1384, Shockwave 864, Warp 492 (mirror / wavy, Canvas on), Pinwheel 481, Spirals 264. Settings below are his
most-used ones on the mega trees:
  verses   a pair of blurred spirals every other 2 bars - each pair a different variant (arms, twist, thickness,
           speed/direction, blur, 3D, grow/shrink), its partner mirrored a different way
  choruses a Morph sweep up the tree per bar, Shockwaves from the bottom on beats 2 and 4, and a Warp (mirror) over
           the second half (from the second 'sky' to the end) - a different Warp each chorus (mirror, ripple, circular
           swirl, banded swirl)
  bridge   Warp 'wavy' over the shader, a twisted Pinwheel per bar (arms / twist / thickness change each bar)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aiwfc_tree as fireball_tree  # noqa: E402
from matrix_scenes import Fx, Story, palette, snap  # noqa: E402
from aiwfc_common import SILVER, AQUA, GOLD, GREEN, ICE, LAV, PINK, RED, ROSE, TEAL, WHITE, choruses  # noqa: E402

PREFIX = "aw_tree_layers"
SPIRAL = ("B_SLIDER_Blur=5,E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,"
          "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=1,E_SLIDER_Spirals_Rotation=20,"
          "E_SLIDER_Spirals_Thickness=10,E_TEXTCTRL_Spirals_Movement=1.0,T_TEXTCTRL_Fadein=0.30,T_TEXTCTRL_Fadeout=0.30")
WARP_MIRROR = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=mirror,E_SLIDER_Warp_X=50,"
               "E_SLIDER_Warp_Y=50,E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y=50,T_CHECKBOX_Canvas=1")
WARP_WAVY = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=wavy,E_SLIDER_Warp_Speed=20,"
             "E_TEXTCTRL_Warp_Speed=20,T_CHECKBOX_Canvas=1")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=65,E_SLIDER_Pinwheel_Arms=1,"
            "E_SLIDER_Pinwheel_Speed=0,E_SLIDER_Pinwheel_Thickness=10,E_SLIDER_Pinwheel_Twist=-56,T_TEXTCTRL_Fadeout=0.25")
CHORUS_COLS = [(RED, WHITE), (SILVER, WHITE), (GOLD, RED)]
CANDY = ("E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
         "E_SLIDER_Spirals_Count=3,E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness=50,"
         "E_TEXTCTRL_Spirals_Movement={move},T_TEXTCTRL_Fadein=0.30,T_TEXTCTRL_Fadeout=0.30")
CANDY_TURNS = [(40, "0.6"), (-40, "-0.6"), (60, "1.0")]

# user (Fireball v5): "the same spiral can be tweaked for each sequence" - every spiral pair is a variant
# (count, rotation = twist, thickness, movement = speed/direction, blur, 3D, grow/shrink) and its partner is mirrored a
# different way; the bridge pinwheel and the chorus warp change too.
SPIRAL_VARIANTS = [
    dict(Count=1, Rotation=20, Thickness=10, Movement="1.0", Blur=5, D3=0, Grow=0, Shrink=0),
    dict(Count=2, Rotation=-35, Thickness=18, Movement="-1.5", Blur=3, D3=0, Grow=0, Shrink=0),
    dict(Count=3, Rotation=60, Thickness=6, Movement="2.0", Blur=0, D3=1, Grow=0, Shrink=0),
    dict(Count=1, Rotation=-80, Thickness=30, Movement="-0.7", Blur=8, D3=0, Grow=1, Shrink=0),
    dict(Count=2, Rotation=45, Thickness=8, Movement="1.2", Blur=2, D3=1, Grow=0, Shrink=1),
    dict(Count=4, Rotation=-15, Thickness=5, Movement="-2.5", Blur=4, D3=0, Grow=0, Shrink=0),
]
PARTNER = ["Flip Horizontal", "Flip Vertical", "Rotate 180", "Flip Horizontal", "Rotate CC 90", "Flip Vertical"]
PINWHEEL_VARIANTS = [dict(Arms=1, Twist=-56, Thickness=10), dict(Arms=2, Twist=40, Thickness=20),
                     dict(Arms=3, Twist=-20, Thickness=30), dict(Arms=5, Twist=80, Thickness=12)]
WARP_CHORUS = ["mirror", "ripple", "circular swirl", "banded swirl"]


def spiral(v):
    return (f"B_SLIDER_Blur={v['Blur']},E_CHECKBOX_Spirals_3D={v['D3']},E_CHECKBOX_Spirals_Blend=0,"
            f"E_CHECKBOX_Spirals_Grow={v['Grow']},E_CHECKBOX_Spirals_Shrink={v['Shrink']},"
            f"E_SLIDER_Spirals_Count={v['Count']},E_SLIDER_Spirals_Rotation={v['Rotation']},"
            f"E_SLIDER_Spirals_Thickness={v['Thickness']},E_TEXTCTRL_Spirals_Movement={v['Movement']},"
            "T_TEXTCTRL_Fadein=0.30,T_TEXTCTRL_Fadeout=0.30")   # user: spirals fade in / out over 0.3 s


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
                rot, move = CANDY_TURNS[(i // 2) % 3]
                c0, c1 = max(fa, h["kiss"]), min(fb, h["stars"])
                raw(s, "Spirals", c0, c1, CANDY.format(rot=rot, move=move), ((RED, WHITE), (SILVER, WHITE), (GOLD, RED))[min(i // 2, 2)], 30)   # the candy-cane tree
                w0 = max(fa, h["stars"] + 1.5)
                raw(s, "Warp", w0, fb, warp(WARP_CHORUS[(i // 2) % len(WARP_CHORUS)]), (WHITE,), 40)
            elif bridge:
                raw(s, "Warp", fa, fb, WARP_WAVY, (WHITE,), 40)
                for k, t in enumerate(bars):
                    raw(s, "Pinwheel", t, min(t + 1.8, fb), pinwheel(PINWHEEL_VARIANTS[k % len(PINWHEEL_VARIANTS)]),
                        ((GOLD, WHITE, RED)[k % 3],), 22)
            else:
                pairs = bars[::4]
                for k, t in enumerate(pairs):
                    t1 = min(t + 4 * (60 / 109) * 2, fb)      # about 2 bars
                    col = (RED, GOLD, PINK, GREEN)[k % 4]
                    n = spiral_no[0]
                    spiral_no[0] += 1
                    st = spiral(SPIRAL_VARIANTS[n % len(SPIRAL_VARIANTS)])
                    raw(s, "Spirals", t, t1, st, (col,), 20)
                    raw(s, "Spirals", t, t1, f"B_CHOICE_BufferTransform={PARTNER[n % len(PARTNER)]}," + st,
                        ((WHITE, GOLD, RED)[n % 3],), 21)
