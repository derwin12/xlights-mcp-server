"""Fast Car - effects layered ON TOP of the mega tree shaders (user 2026-11-30: "try layering a couple effects on top
of the shaders used on the mega trees").

    python matrix_scenes.py stories/scenes/fastcar_tree_layers.py F:/ShowFolderQA/Luke Combs - Fast Car.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

Run AFTER fastcar_tree.py (the storybook scenes): it adds new top layers and cuts nothing (windows = an empty span),
and it stays out of the storybook scenes' time windows so the pictures keep a dark tree.

What the user does over shaders in his own sequences (109 of the E:/2023/ShowFolder3D sequences, counted 2026-11-30):
Morph 1384, Shockwave 864, Warp 492 (mirror / wavy, Canvas on), Pinwheel 481, Spirals 264. Settings below are his
most-used ones on the mega trees:
  verses   a pair of thin blurred spirals (one flipped) every other 2 bars - a light swirl over the shader
  choruses a Morph sweep up the tree per bar, Shockwaves from the bottom on beats 2 and 4, and a Warp (mirror) over
           the second half (from the second 'sky' to the end) that folds the shader into a kaleidoscope
  bridge   Warp 'wavy' over the shader, a 1-arm twisted Pinwheel per bar
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fastcar_tree as fastcar_tree  # noqa: E402
from matrix_scenes import Fx, Story, palette, snap  # noqa: E402
from fastcar_common import AQUA, GOLD, GREEN, LAV, PINK, RED, TEAL, WHITE, choruses  # noqa: E402

PREFIX = "fc_tree_layers"
SPIRAL = ("B_SLIDER_Blur=5,E_CHECKBOX_Spirals_3D=0,E_CHECKBOX_Spirals_Blend=0,E_CHECKBOX_Spirals_Grow=0,"
          "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count=1,E_SLIDER_Spirals_Rotation=20,"
          "E_SLIDER_Spirals_Thickness=10,E_TEXTCTRL_Spirals_Movement=1.0,T_TEXTCTRL_Fadein=0.15,T_TEXTCTRL_Fadeout=0.15")
WARP_MIRROR = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=mirror,E_SLIDER_Warp_X=50,"
               "E_SLIDER_Warp_Y=50,E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y=50,T_CHECKBOX_Canvas=1")
WARP_WAVY = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=wavy,E_SLIDER_Warp_Speed=20,"
             "E_TEXTCTRL_Warp_Speed=20,T_CHECKBOX_Canvas=1")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=65,E_SLIDER_Pinwheel_Arms=1,"
            "E_SLIDER_Pinwheel_Speed=0,E_SLIDER_Pinwheel_Thickness=10,E_SLIDER_Pinwheel_Twist=-56,T_TEXTCTRL_Fadeout=0.25")
CHORUS_COLS = [(RED, WHITE), (GREEN, PINK), (WHITE, TEAL)]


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
    fastcar_tree.build(probe)
    scenes = [(a - 0.3, b + 0.3) for a, b in probe.windows]
    s.windows = [(0.0, 0.0)]        # --overlay: cut nothing, just add the layers on top

    ch = choruses(s)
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
                w0 = max(fa, h["sky2"])
                raw(s, "Warp", w0, fb, WARP_MIRROR, (WHITE,), 40)
            elif bridge:
                raw(s, "Warp", fa, fb, WARP_WAVY, (WHITE,), 40)
                for k, t in enumerate(bars):
                    raw(s, "Pinwheel", t, min(t + 1.8, fb), PINWHEEL, ((PINK, TEAL, LAV)[k % 3],), 22)
            else:
                pairs = bars[::4]
                for k, t in enumerate(pairs):
                    t1 = min(t + 4 * (60 / 123) * 2, fb)      # about 2 bars
                    col = (AQUA, PINK, LAV, GOLD)[k % 4]
                    raw(s, "Spirals", t, t1, SPIRAL, (col,), 20)
                    raw(s, "Spirals", t, t1, "B_CHOICE_BufferTransform=Flip Horizontal," + SPIRAL, (WHITE,), 21)
