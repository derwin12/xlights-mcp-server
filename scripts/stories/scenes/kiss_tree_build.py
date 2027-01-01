"""KISS 'Rock And Roll All Nite' - the build out of pre-chorus 2 into chorus 2 on the mega trees (user 2026-12-14: "the
tree at 1:48 is kind of plain .. perhaps kaleidoscope or hex vortex and some images or spirals"). --overlay, cuts
nothing; the shader under it is switched to Hex Vortex by hand (Sleepy Rays blocks 106.5-109.4 repointed):

    python matrix_scenes.py stories/scenes/kiss_tree_build.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_build.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  from the last Santa beat to the chorus: a pair of blurred spirals winding up (one flipped), a new colour pair on
  every beat, faster each bar; a gold star rises up the middle over the last two bars and bursts on the chorus downbeat
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, RED, WHITE, fit, part  # noqa: E402
from matrix_scenes import Fx, palette, snap  # noqa: E402

PREFIX = "kiss_tree_build"


def spiral(speed, flip):
    return ",".join((["B_CHOICE_BufferTransform=Flip Horizontal"] if flip else []) + [
        "B_SLIDER_Blur=4", "E_CHECKBOX_Spirals_3D=0", "E_CHECKBOX_Spirals_Blend=0", "E_CHECKBOX_Spirals_Grow=0",
        "E_CHECKBOX_Spirals_Shrink=0", "E_SLIDER_Spirals_Count=2", "E_SLIDER_Spirals_Rotation=25",
        "E_SLIDER_Spirals_Thickness=14", f"E_TEXTCTRL_Spirals_Movement={speed:.1f}"])


def raw(s, name, t0, t1, settings, colors, z):
    if t1 - t0 < 0.1:
        return
    st = dict(x.split("=", 1) for x in settings.split(","))
    s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    a, b = part("pre2")
    t0, t1 = b - 2.4, b                       # after guitar Santa (kiss_tree_extras ends him at b - 2.4)
    s.windows = [(0.0, 0.0)]                  # cut nothing: the Hex Vortex runs underneath

    pairs = [(RED, WHITE), (GOLD, GREEN), (WHITE, RED), (GREEN, GOLD)]
    beats = [t for t in c.beats_in(t0, t1)]
    marks = [t0] + [t for t in beats if t > t0 + 0.1] + [t1]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        c1, c2 = pairs[k % len(pairs)]
        speed = 1.5 + 1.0 * k / max(1, len(marks) - 2)    # faster towards the chorus
        raw(s, "Spirals", p, q, spiral(speed, False), (c1,), 14)
        raw(s, "Spirals", p, q, spiral(speed, True), (c2,), 15)

    # the star rises up the middle over the last two bars and bursts on the chorus downbeat
    star = fit(s, "star", FW * 0.7, fmax=3.0, fy=FY)
    sh = s.size(star)[1]
    rise = max(t0, (c.bars_in(t0, t1) or [t0])[0])
    s.pic(star, rise, t1, X, H + sh / 2, to=(X, H * 0.25), z=22)
    s.burst(t1, t1 + 1.1, [GOLD, WHITE, RED], n=10, at=(X, H * 0.25), duration=70, z=22)
    s.ring(t1, X, H * 0.25, GOLD, r=W * 1.2, width=2, dur=0.6, z=23)
    _ = (C,)
