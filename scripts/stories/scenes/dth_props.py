"""There I Ruined It 'Deck the Halls (War Pigs)' - native-effect moves for the props, a different move per part on
each prop (one file; the plan is picked by --model). A heavy-metal mix, not the last songs' (Bieber: Fan / Galaxy /
Curtain / Twinkle / Life / Tree): Fire, Lightning, Strobe, Bars, Meteors, Shimmer, Marquee, On pulses, Color Wash.

    python matrix_scenes.py stories/scenes/dth_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... --model "Group - Presents" --size 11x11 / "Group - PixStakes" --size 10x10 / "Mega Super Star" --size 30x30 /
        "Mega Star" --size 30x30 / "Group - Pixie Poles" --size 6x50 / "Group - Pixie Spheres" --size 10x5 /
        "PixTree-1" --size 6x25 / "PixTree-1-Star" --size 10x10

  part   intro (riff) / v1 (the stanza) / hey (the shout) / fala / xs (The Christmas Song) / outro
  canes    Marquee crawl / Bars up per bar / Strobe / Meteors down per bar + flash on 'fa' / Fire / fade
  presents Lightning per riff hit / Shimmer / Strobe / Bars expand per beat / Fire / fade
  stakes   Meteors / Marquee / Lightning / Bars per beat / Fire low / fade
  stars    Strobe on the riff / Shimmer breathing / white flash / On per beat / Meteors explode per bar / fade
  poles    Lightning down / Bars climbing per bar / Strobe / Meteors up / Fire up the pole / fade
  spheres  On per beat / Shimmer / Strobe / On per syllable / Fire / fade
  PixTrees Marquee / Meteors up / Strobe / Bars per beat / Fire / fade (+ a white hit per tree on the hook words)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import dth_common as DC  # noqa: E402
from dth_common import WHITE, times  # noqa: E402
from chx_fx import BARS, FIRE, MARQUEE, METEORS, SHIMMER, STROBE  # noqa: E402
from rob_fx import LIGHTNING  # noqa: E402

PM = "B_CHOICE_BufferStyle=Per Model Default"
ON = "E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b},E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_On_Cycles=1.0"
WASH = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0,"
        "E_TEXTCTRL_ColorWash_Cycles=1.0")


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
PREFIX = "dth_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]


def f(template, **kw):
    return template.format(k="{k}", alt="{alt}", **kw)


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = DC.COLS[part]
    return {"a": (a,), "b": (b,), "ab": (a, b), "ba": (b, a), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE),
            "fire": (DC.RED, DC.FLAME, DC.YELLOW)}[spec]


def add(s, name, t0, t1, settings, colors, z, buf=PM, fade=(0, 0)):
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def run_plan(s, plan, buf=PM):
    c = s.cues
    end = c.duration - 0.2
    for part, (a, b) in DC.PARTS:
        b = min(b, end)
        a = max(a, 0.15)
        for move in plan.get(part, []):
            when = move.get("when", "span")
            if when == "span":
                marks = [(a, b)]
            elif when == "riff":
                marks = [(t, t + move.get("dur", 0.8)) for t in DC.RIFF + DC.FILL if a <= t < b]
            elif when in ("bars", "beats", "beats2"):
                pts = c.bars_in(a, b) if when == "bars" else c.beats_in(a, b)
                if when == "beats2":
                    pts = pts[::2]
                pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
                marks = list(zip(pts, pts[1:] + [b]))
            elif when == "syl":
                ts = sorted(times(s, "fa", a, b) + times(s, "la", a, b))
                marks = list(zip(ts, ts[1:] + [b]))
            else:
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in times(s, when, a, b)]
            for k, (p, q) in enumerate(marks):
                if "dur" in move and when not in ("span",):
                    q = min(q, p + move["dur"])
                if q - p < 0.08:
                    continue
                st = move["st"].format(k=k, alt=k % 2)
                add(s, move["fx"], p, q, st, _cols(part, move.get("cols", "ab")), move.get("z", 0),
                    move.get("buf", buf), move.get("fade", (0, 0)))


FADE_OUT = dict(fx="Color Wash", st=WASH, cols="ab", fade=(0.2, 2.5))
FLASH = dict(fx="On", st=f(ON, a=100, b=0), dur=0.5, cols="w", z=10)
PULSE = f(ON, a=100, b=15)
STROBE_ = f(STROBE, n=12, d=3)
STROBE_FAST = f(STROBE, n=30, d=2)
SHIM = f(SHIMMER, cy="4.0")
MARQ = f(MARQUEE, band=3, skip=3, sp=3, th=1)
MET_DOWN = f(METEORS, dir="Down", n=12, ln=25, sp=18)
MET_UP = f(METEORS, dir="Up", n=10, ln=30, sp=16)
MET_EXPL = f(METEORS, dir="Explode", n=15, ln=20, sp=20)
BARS_UP = f(BARS, d3=0, grad=1, dir="up", n=3, cy="1.0")
BARS_EXP = f(BARS, d3=0, grad=0, dir="expand", n=2, cy="1.0")
BARS_LEFT = f(BARS, d3=1, grad=1, dir="Left", n=4, cy="2.0")
FIRE_UP = f(FIRE, loc="Bottom", h=60, hue=0)
FIRE_LOW = f(FIRE, loc="Bottom", h=35, hue=0)
LIGHT = f(LIGHTNING, fork=1, dir="Down", n=6, seg=8)

CANES = {
    "intro": [dict(fx="Marquee", st=MARQ, fade=(0.4, 0))],
    "v1": [dict(fx="Bars", st=BARS_UP, when="bars")],
    "hey": [dict(fx="Strobe", st=STROBE_FAST, cols="w")],
    "fala": [dict(fx="Meteors", st=MET_DOWN, when="bars"), dict(FLASH, when="fa", dur=0.6)],
    "xs": [dict(fx="Fire", st=FIRE_UP, cols="fire"), dict(FLASH, when="frost", dur=0.8)],
    "outro": [FADE_OUT],
}
PRESENTS = {
    "intro": [dict(fx="Lightning", st=LIGHT, when="riff", cols="aw")],
    "v1": [dict(fx="Shimmer", st=SHIM, when="bars")],
    "hey": [dict(fx="Strobe", st=STROBE_, cols="w")],
    "fala": [dict(fx="Bars", st=BARS_EXP, when="beats")],
    "xs": [dict(fx="Fire", st=FIRE_LOW, cols="fire")],
    "outro": [FADE_OUT],
}
STAKES = {
    "intro": [dict(fx="Meteors", st=MET_DOWN, fade=(0.4, 0))],
    "v1": [dict(fx="Marquee", st=MARQ, when="bars")],
    "hey": [dict(fx="Lightning", st=LIGHT, cols="aw")],
    "fala": [dict(fx="Bars", st=BARS_LEFT, when="beats")],
    "xs": [dict(fx="Fire", st=FIRE_LOW, cols="fire"), dict(fx="Strobe", st=STROBE_, when="choir", dur=1.5, cols="w",
                                                              z=6)],
    "outro": [FADE_OUT],
}
STAR = {
    "intro": [dict(fx="Strobe", st=STROBE_, when="riff", dur=0.6, cols="aw")],
    "v1": [dict(fx="Shimmer", st=f(SHIMMER, cy="2.0"), fade=(0.5, 0.3)), dict(FLASH, when="holly", dur=0.8)],
    "hey": [dict(fx="On", st=f(ON, a=100, b=30), cols="w")],
    "fala": [dict(fx="On", st=PULSE, when="syl")],
    "xs": [dict(fx="Meteors", st=MET_EXPL, when="bars"), dict(FLASH, when="fire", dur=0.6)],
    "outro": [dict(fx="Strobe", st=STROBE_, cols="aw", fade=(0, 2.5))],
}
POLES = {
    "intro": [dict(fx="Lightning", st=LIGHT, when="riff", cols="aw")],
    "v1": [dict(fx="Bars", st=BARS_UP, when="bars")],
    "hey": [dict(fx="Strobe", st=STROBE_FAST, cols="w")],
    "fala": [dict(fx="Meteors", st=MET_UP, when="bars")],
    "xs": [dict(fx="Fire", st=FIRE_UP, cols="fire")],
    "outro": [FADE_OUT],
}
SPHERES = {
    "intro": [dict(fx="On", st=PULSE, when="beats")],
    "v1": [dict(fx="Shimmer", st=SHIM)],
    "hey": [dict(fx="Strobe", st=STROBE_FAST, cols="w")],
    "fala": [dict(fx="On", st=PULSE, when="syl")],
    "xs": [dict(fx="Fire", st=FIRE_LOW, cols="fire")],
    "outro": [FADE_OUT],
}
TREES = {
    "intro": [dict(fx="Marquee", st=MARQ, fade=(0.4, 0))],
    "v1": [dict(fx="Meteors", st=MET_UP, when="bars")],
    "hey": [dict(fx="Strobe", st=STROBE_FAST, cols="w")],
    "fala": [dict(fx="Bars", st=BARS_UP, when="beats")],
    "xs": [dict(fx="Fire", st=FIRE_UP, cols="fire")],
    "outro": [FADE_OUT],
}
TREE_STARS = {
    "intro": [dict(fx="Strobe", st=STROBE_, when="riff", dur=0.6, cols="aw")],
    "v1": [dict(fx="Shimmer", st=SHIM)],
    "hey": [dict(fx="On", st=f(ON, a=100, b=30), cols="w")],
    "fala": [dict(fx="On", st=PULSE, when="syl")],
    "xs": [dict(fx="On", st=PULSE, when="beats2")],
    "outro": [FADE_OUT],
}


def plan_for(model):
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
    run_plan(s, plan_for(MODEL), buf="" if "mega" in MODEL.lower() else PM)
    if MODEL.startswith("PixTree-") and not MODEL.endswith("Star"):      # the PixTrees take turns on the hook words
        n = int("".join(ch for ch in MODEL if ch.isdigit())[:1] or 1)
        big = sorted(times(s, "deck") + times(s, "holly") + times(s, "lord") + times(s, "fire") + times(s, "frost")
                     + times(s, "choir") + times(s, "yeah"))
        for j, t in enumerate(big):
            if j % 3 == n - 1:
                add(s, "On", t, t + 0.6, f(ON, a=100, b=0), (WHITE,), 10)
    s.windows = [(0.0, s.cues.duration)]
