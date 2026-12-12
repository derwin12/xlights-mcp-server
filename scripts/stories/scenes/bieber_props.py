"""Justin Bieber 'Megamix' - native-effect moves for the props, a different move per song of the megamix on each
prop (one file; the plan is picked by --model). Effects: Fan, Galaxy, Curtain, Twinkle, Life, Tree, Color Wash, On.

    python matrix_scenes.py stories/scenes/bieber_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... --model "Group - Presents" --size 11x11 / "Group - PixStakes" --size 10x10 / "Mega Super Star" --size 30x30 /
        "Mega Star" --size 30x30 / "Group - Pixie Poles" --size 6x50 / "Group - Pixie Spheres" --size 10x5 /
        "Md 360 Mini Tree Coro - 01L" --size 10x10 (Lg ... 10x17) / "PixTree-1" --size 6x25 / "PixTree-1-Star" 10x10

  canes    hook: Curtains opening from the centre per bar / wdym: a wash ticking left-right on the beats, white on
           'mean' / waun: twinkle, a Fan sweep on 'where' / aatw: Galaxy per bar / bab: 3-blade Fan per 2 bars,
           flash on 'go' / bf: warm twinkle over a breathing wash / stl: Curtains closing in, flash on 'love'
  presents Fan / Curtain / Life / Fan / strobing Twinkle / Galaxy / On beats
  stakes   Life / clock-hand Fan / Galaxy / Curtain / beat-pumped wash / Twinkle / heart-pink Fan
  stars    Galaxy in / a 1-blade clock hand per bar / Twinkle / Galaxy / Fan / Curtain swag / Galaxy out + white 'love'
  poles    climbing wash per beat / Twinkle / Curtains dropping from the top / Life / Life / breathing wash / Twinkle
  spheres  strobing Twinkle / On per beat / breathing wash / Twinkle / Twinkle / wash / On per beat
  mini trees + PixTrees   Tree branches / wash / Twinkle / Tree / beat wash / Twinkle / Tree (no Galaxy / Curtain on
           tree models); their stars Galaxy / On / Twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bieber_fx import (CURTAIN, FAN, GALAXY, LIFE, ON, PM, TREE, TWINKLE, WASH, add, f, run_plan)  # noqa: E402
from bieber_common import WHITE, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
PREFIX = "jb_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]

FADE_OUT = dict(fx="Color Wash", st=f(WASH, hf=0, vf=0, cy="1.0"), cols="ab", fade=(0.3, 3.0))
FLASH = dict(fx="On", st=f(ON, a=100, b=0, sh=0), dur=0.6, cols="w", z=10)
CURT_OPEN = f(CURTAIN, rep=0, edge="center", eff="open", swag=3, sp="1.0")
CURT_CLOSE = f(CURTAIN, rep=0, edge="center", eff="close", swag=3, sp="1.0")
CURT_TOP = f(CURTAIN, rep=0, edge="top", eff="open", swag=0, sp="1.0")
FAN3 = f(FAN, rev="{alt}", ang=90, bw=100, cy=50, er=150, nb=3, rv=720)
HAND = f(FAN, rev=0, ang=6, bw=30, cy=50, er=150, nb=1, rv=360)
HANDS2 = f(FAN, rev=0, ang=6, bw=40, cy=50, er=150, nb=2, rv=360)
GAL_OUT = f(GALAXY, inw=0, rev="{alt}", ew=10, rv=360)
GAL_IN = f(GALAXY, inw=1, rev=0, ew=10, rv=1440)
TW = f(TWINKLE, strobe=0, n=40, steps=30)
TW_FEW = f(TWINKLE, strobe=0, n=12, steps=40)
TW_STROBE = f(TWINKLE, strobe=1, n=30, steps=20)
LIFE_ = f(LIFE, n=50, seed="{k}", sp=10)
TREE3 = f(TREE, lights=0, br=3, sp=10)
TREE10 = f(TREE, lights=0, br=10, sp=14)
WASH_H = f(WASH, hf=1, vf=0, cy="1.0")
WASH_V = f(WASH, hf=0, vf=1, cy="1.0")
WASH_HV = f(WASH, hf=1, vf=1, cy="1.0")
PULSE = f(ON, a=100, b=20, sh=0)

CANES = {
    "intro": [dict(fx="Curtain", st=CURT_OPEN, when="bars2", fade=(0.5, 0))],
    "hook": [dict(fx="Curtain", st=CURT_OPEN, when="bars"), dict(FLASH, when="strong"), dict(FLASH, when="fly")],
    "wdym": [dict(fx="Color Wash", st=WASH_H, when="beats"),
             dict(FLASH, when="mean", dur=0.8)],
    "waun": [dict(fx="Twinkle", st=TW, cols="ab"), dict(fx="Fan", st=FAN3, when="where", dur=1.6, z=6)],
    "aatw": [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "bab": [dict(fx="Fan", st=FAN3, when="bars2"), dict(FLASH, when="go", dur=0.4)],
    "bf": [dict(fx="Color Wash", st=WASH_V, when="bars2", fade=(0.6, 0.6)),
           dict(fx="Twinkle", st=TW_FEW, cols=(WHITE,), z=4)],
    "stl": [dict(fx="Curtain", st=CURT_CLOSE, when="bars"), dict(FLASH, when="love", dur=1.0)],
    "outro": [FADE_OUT],
}
PRESENTS = {
    "intro": [dict(fx="Fan", st=FAN3, when="bars2", fade=(0.5, 0))],
    "hook": [dict(fx="Fan", st=FAN3, when="bars"), dict(FLASH, when="alive", dur=0.5)],
    "wdym": [dict(fx="Curtain", st=CURT_TOP, when="bars"), dict(FLASH, when="mean")],
    "waun": [dict(fx="Life", st=LIFE_, when="bars2")],
    "aatw": [dict(fx="Fan", st=f(FAN, rev=1, ang=90, bw=100, cy=50, er=150, nb=5, rv=360), when="bars")],
    "bab": [dict(fx="Twinkle", st=TW_STROBE, when="bars")],
    "bf": [dict(fx="Galaxy", st=GAL_OUT, when="bars2")],
    "stl": [dict(fx="On", st=PULSE, when="beats", cols="ab")],
    "outro": [FADE_OUT],
}
STAKES = {
    "intro": [dict(fx="Life", st=LIFE_, when="bars2", fade=(0.5, 0))],
    "hook": [dict(fx="Life", st=LIFE_, when="bars"), dict(FLASH, when="second", dur=0.5)],
    "wdym": [dict(fx="Fan", st=HANDS2, when="bars")],
    "waun": [dict(fx="Galaxy", st=GAL_IN, when="bars2")],
    "aatw": [dict(fx="Curtain", st=f(CURTAIN, rep=1, edge="left", eff="open", swag=0, sp="2.0"), when="bars")],
    "bab": [dict(fx="Color Wash", st=WASH_HV, when="beats", fade=(0, 0.25))],
    "bf": [dict(fx="Twinkle", st=TW)],
    "stl": [dict(fx="Fan", st=f(FAN, rev="{alt}", ang=40, bw=60, cy=50, er=150, nb=4, rv=540), when="bars")],
    "outro": [FADE_OUT],
}
STAR = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, when="bars2", fade=(0.8, 0))],
    "hook": [dict(fx="Galaxy", st=GAL_IN, when="bars"), dict(FLASH, when="strong", dur=0.8)],
    "wdym": [dict(fx="Fan", st=HAND, when="bars"), dict(FLASH, when="mean")],
    "waun": [dict(fx="Twinkle", st=TW), dict(FLASH, when="where", dur=0.5)],
    "aatw": [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "bab": [dict(fx="Fan", st=FAN3, when="bars")],
    "bf": [dict(fx="Curtain", st=CURT_OPEN, when="bars2", fade=(0, 0.3))],
    "stl": [dict(fx="Galaxy", st=GAL_OUT, when="bars"), dict(FLASH, when="love", dur=1.0)],
    "outro": [dict(fx="Twinkle", st=TW_FEW, cols=(WHITE,), fade=(0.3, 3.0))],
}
POLES = {
    "intro": [dict(fx="Color Wash", st=WASH_V, when="bars", fade=(0.4, 0))],
    "hook": [dict(fx="Color Wash", st=WASH_V, when="beats", fade=(0, 0.2))],
    "wdym": [dict(fx="Twinkle", st=TW), dict(FLASH, when="mean")],
    "waun": [dict(fx="Curtain", st=CURT_TOP, when="bars")],
    "aatw": [dict(fx="Life", st=LIFE_, when="bars")],
    "bab": [dict(fx="Life", st=f(LIFE, n=70, seed="{k}", sp=20), when="bars")],
    "bf": [dict(fx="Color Wash", st=WASH_V, when="bars2", fade=(0.8, 0.8))],
    "stl": [dict(fx="Twinkle", st=TW_STROBE)],
    "outro": [FADE_OUT],
}
SPHERES = {
    "intro": [dict(fx="Twinkle", st=TW_STROBE, fade=(0.5, 0))],
    "hook": [dict(fx="Twinkle", st=TW_STROBE)],
    "wdym": [dict(fx="On", st=PULSE, when="beats")],
    "waun": [dict(fx="Color Wash", st=WASH_HV, when="bars2", fade=(0.8, 0.8))],
    "aatw": [dict(fx="Twinkle", st=TW)],
    "bab": [dict(fx="Twinkle", st=TW_STROBE), dict(FLASH, when="go", dur=0.4)],
    "bf": [dict(fx="Color Wash", st=WASH_HV, when="bars2", fade=(0.8, 0.8))],
    "stl": [dict(fx="On", st=PULSE, when="beats")],
    "outro": [FADE_OUT],
}
TREES = {
    "intro": [dict(fx="Tree", st=TREE3, fade=(0.6, 0))],
    "hook": [dict(fx="Tree", st=TREE10, when="bars")],
    "wdym": [dict(fx="Color Wash", st=WASH_V, when="beats", fade=(0, 0.25))],
    "waun": [dict(fx="Twinkle", st=TW)],
    "aatw": [dict(fx="Tree", st=TREE3, when="bars2")],
    "bab": [dict(fx="Color Wash", st=WASH_HV, when="beats", fade=(0, 0.25))],
    "bf": [dict(fx="Twinkle", st=TW_FEW)],
    "stl": [dict(fx="Tree", st=TREE10, when="bars"), dict(FLASH, when="love", dur=1.0)],
    "outro": [dict(fx="Tree", st=TREE3, fade=(0, 3.0))],
}
TREE_STARS = {
    "intro": [dict(fx="Galaxy", st=GAL_IN, when="bars2", fade=(0.5, 0))],
    "chorus": [dict(fx="Galaxy", st=GAL_OUT, when="bars")],
    "verse": [dict(fx="Twinkle", st=TW)],
    "bridge": [dict(fx="On", st=PULSE, when="beats")],
    "outro": [FADE_OUT],
}


def plan_for(model, w, h):
    m = model.lower()
    if "cane" in m:
        return CANES
    if "present" in m:
        return PRESENTS
    if "stake" in m:
        return STAKES
    if "mega" in m and "star" in m:
        return STAR
    if "pole" in m:
        return POLES
    if "sphere" in m:
        return SPHERES
    if "star" in m:
        return TREE_STARS
    return TREES


def build(s):
    run_plan(s, plan_for(MODEL, s.W, s.H), buf="" if "mega" in MODEL.lower() else PM)
    # the PixTrees take turns on the hook's big words (one tree per word)
    if MODEL.startswith("PixTree-") and not MODEL.endswith("Star"):
        n = int("".join(ch for ch in MODEL if ch.isdigit())[:1] or 1)
        big = sorted(times(s, "strong") + times(s, "alive") + times(s, "fly") + times(s, "love"))
        for j, t in enumerate(big):
            if j % 3 == n - 1:
                add(s, "On", t, t + 0.6, f(ON, a=100, b=0, sh=0), (WHITE,), 10)
