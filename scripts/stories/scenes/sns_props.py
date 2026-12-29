"""Silent Night Shift - native-effect moves for the props, as per-carol PLANS (the plan is picked by --model).

Mix for this song: Marquee, Ripple, Candle, Meteors, Bars, Butterfly, Snowflakes, Wave, Shimmer, Twinkle, Color Wash, On
(the last songs used Spirals / Fill / SingleStrand / Pinwheel / Fan / Galaxy / Curtain). Carols stay calm (bars, fades);
the drops run on the beat. Settings from rob_fx.py / chx_fx.py (mined from the user's own sequences).

    python matrix_scenes.py stories/scenes/sns_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... Group - Presents 11x11 / Group - PixStakes 10x10 / Mega Super Star, Mega Star 30x30 / Group - Pixie Poles 6x50 /
        Group - Pixie Spheres 10x5 / (Md|Lg) 360 Mini Tree Coro 10x10, 10x17 / Eaves - Icicles 172x16 --overlay /
        "99 Whole House w Matrix (last group)" 1000x400 --overlay

A plan is {part or kind: [move, ...]}; kinds: drop / soft (silent, rest, jolly, auld, wenc) / carol / outro.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import sns_common as C  # noqa: E402
from chx_fx import BARS, MARQUEE, METEORS, SHIMMER, SNOWFLAKES, TWINKLE  # noqa: E402
from rob_fx import BUTTERFLY, CANDLE, ON, RIPPLE, WASH, WAVE  # noqa: E402
from sns_common import COLS, GOLD, HOLLY, LAMP, LILAC, P, PARTS, RASP, WHITE, art, times  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "sns_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM = "B_CHOICE_BufferStyle=Per Model Default"
KICKS = (76.115, 128.713, 156.896, 193.306, 264.846, 386.24, 411.857)     # where the bass really lands in each drop
SOFT = {"rest", "silent", "silent2", "jolly", "auld", "wenc"}


def kind(part):
    return "drop" if part.startswith("drop") else "outro" if part == "outro" else "soft" if part in SOFT else "carol"


def f(t, **kw):
    return t.format(k="{k}", alt="{alt}", **kw)


def add(s, name, t0, t1, settings, colors, z, buf=PM, fade=(0, 0)):
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def colors(part, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[part]
    return {"a": (a,), "b": (b,), "ab": (a, b), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE),
            "alt": ((a,), (b,))[k % 2], "altw": ((a, WHITE), (b, WHITE))[k % 2]}[spec]


def marks(s, when, a, b, dur):
    c = s.cues
    if when == "span":
        return [(a, b)]
    if when.startswith("bars") or when.startswith("beats"):
        n = int(when.lstrip("barset") or 1)
        pts = (c.bars_in if when.startswith("bars") else c.beats_in)(a, b - 0.1)[::n]
        pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
        return list(zip(pts, pts[1:] + [b]))
    return [(t, min(b, t + dur)) for t in times(s, when, a, b)]


def run(s, plan, buf=PM):
    for part, (a, b) in PARTS:
        a, b = max(a, 0.3), min(b, C.END)
        moves = plan.get(part, plan.get(kind(part), []))
        for mv in moves:
            dur = mv.get("dur", 1.0)
            last = -1
            for k, (p, q) in enumerate(marks(s, mv.get("when", "span"), a, b, dur)):
                if "dur" in mv:
                    q = min(q, p + dur)
                if mv.get("every") and k % mv["every"][0] != mv["every"][1]:
                    continue
                p = max(p, last)
                if q - p < 0.08:
                    continue
                last = q
                add(s, mv["fx"], p, q, mv["st"].format(k=k, alt=k % 2), colors(part, mv.get("cols", "ab"), k), mv.get("z", 0),
                    mv.get("buf", buf), mv.get("fade", (0, 0)))


def M(fx, st, when="span", **kw):
    return dict(fx=fx, st=st, when=when, **kw)


MARQ = f(MARQUEE, band=6, skip=6, sp=4, th=4)
MARQ_F = f(MARQUEE, band=5, skip=9, sp=12, th=6)
SLOWF = (0.6, 0.6)
BREATHE = M("Color Wash", f(WASH, hf=0, vf=0), "bars2", cols="ab", fade=(1.2, 1.2))
GLOW = M("On", f(ON, a=45, b=45), "bars4", cols="alt", fade=(1.0, 1.0))
SPARK = M("Twinkle", f(TWINKLE, n=6, st=40), cols="w", z=6, fade=SLOWF)
PUMP = M("On", f(ON, a=100, b=25), "beats", cols="alt")
OFFB = M("Shimmer", f(SHIMMER, cy="1.0"), "beats2", cols="bw", z=8, dur=0.28)
END_ = [M("Twinkle", f(TWINKLE, n=10, st=50), cols="aw", fade=(0.5, 6.0))]
BAR_UP = f(BARS, d3=0, grad=1, dir="up", n=1, cy="1.0")
BAR_DN = f(BARS, d3=0, grad=1, dir="down", n=1, cy="1.0")
BAR_EX = f(BARS, d3=1, grad=0, dir="expand", n=2, cy="1.0")
RIP = f(RIPPLE, d3=0, mv="Explode", obj="Circle", th=4, cy="1.0")
RIP_S = f(RIPPLE, d3=0, mv="Explode", obj="Star", th=4, cy="1.0")
RIP_IN = f(RIPPLE, d3=0, mv="Implode", obj="Circle", th=5, cy="1.0")
BUTT = f(BUTTERFLY, dir="Normal", ch=2, skip=2, sp=12, sty=1)
BUTT_F = f(BUTTERFLY, dir="Reverse", ch=3, skip=2, sp=40, sty=3)
FLAME = f(CANDLE, pn=0, ag=2, wb=10)
WAV = f(WAVE, mir=1, fill="Palette", dir="Right to Left", ty="Sine", n=700, th=35, h=70, sp="6.00")
WAV_F = f(WAVE, mir=0, fill="Palette", dir="Left to Right", ty="Sine", n=900, th=45, h=90, sp="18.00")
MET_D = f(METEORS, dir="Down", n=8, ln=25, sp=12)
MET_U = f(METEORS, dir="Up", n=12, ln=20, sp=22)
FLAKE = f(SNOWFLAKES, fall="Falling", n=5, sp=8, ty=0)
RED_WHITE = (RASP, WHITE)
TSPARK = M("Twinkle", f(TWINKLE, n=8, st=12), cols="w", z=8)

PLANS = {
    "cane": {"drop": [M("Marquee", MARQ_F, "bars2", cols=RED_WHITE), dict(PUMP, every=(4, 3), z=6, cols="w")],
             "carol": [M("Marquee", MARQ, "bars4", cols=RED_WHITE, fade=SLOWF), SPARK],
             "soft": [M("Color Wash", f(WASH, hf=0, vf=1), "bars2", cols=RED_WHITE, fade=(1.0, 1.0)), SPARK],
             "outro": [M("Marquee", MARQ_F, "bars2", cols=RED_WHITE, fade=(0.1, 0.1))]},
    "present": {"drop": [M("Bars", BAR_EX, "bars", cols="ab"), OFFB], "twelve": [M("Ripple", RIP, "bars", cols="altw"), SPARK],
                "carol": [M("Butterfly", BUTT, "bars4", fade=SLOWF), SPARK], "soft": [BREATHE],
                "ho": [M("Bars", BAR_UP, "bars"), M("Shimmer", f(SHIMMER, cy="1.0"), "click", cols="w", z=9, dur=0.25),
                       M("Shimmer", f(SHIMMER, cy="1.0"), "ho", cols="w", z=9, dur=0.3)],
                "outro": [M("Bars", BAR_EX, "bars", cols="ab")]},
    "stake": {"drop": [M("Wave", WAV_F, "bars2", buf="B_CHOICE_BufferStyle=Default"), dict(PUMP, every=(4, 0), cols="w", z=6, dur=0.3)],
              "silent": [M("Snowflakes", FLAKE, cols=(WHITE, LILAC)), GLOW], "silent2": [M("Snowflakes", FLAKE, cols=(WHITE, LILAC)), GLOW],
              "wenc": [M("Snowflakes", FLAKE, cols=(WHITE, LILAC)), GLOW], "auld": [M("Candle", FLAME, "bars4", fade=SLOWF)],
              "star": [M("Meteors", MET_D, cols="ab", fade=SLOWF)], "angels": [M("Meteors", MET_D, cols="ab", fade=SLOWF)],
              "carol": [M("Wave", WAV, "bars4", buf="B_CHOICE_BufferStyle=Default", fade=SLOWF)], "soft": [M("Candle", FLAME, "bars4", fade=SLOWF)],
              "outro": [M("Meteors", MET_U, "bars4", fade=(0.2, 0.2))]},
    "megastar": {"merry": [M("Ripple", RIP_S, "beats2", cols=(GOLD, WHITE)), M("On", f(ON, a=80, b=80), cols=(GOLD,), z=-2)],
                 "drop": [M("Ripple", RIP_S, "beats2", cols="altw"), M("Twinkle", f(TWINKLE, n=20, st=12), cols="w", z=-2)],
                 "star": [M("Ripple", RIP_S, "bars", cols=(GOLD, WHITE)), SPARK], "carol": [M("Butterfly", BUTT, "bars4", fade=SLOWF), SPARK],
                 "hark": [M("Ripple", RIP_IN, "bars", cols="altw"), SPARK], "soft": [BREATHE, SPARK],
                 "outro": [M("Ripple", RIP_S, "beats2", cols="altw")]},
    "topper": {"drop": [M("Shimmer", f(SHIMMER, cy="1.0"), "beats2", cols="bw", dur=0.5), M("On", f(ON, a=45, b=45), "bars4", cols="alt", z=-2)],
               "star": [M("Ripple", RIP_S, "bars2", cols=(GOLD, WHITE))], "carol": [M("Twinkle", f(TWINKLE, n=25, st=30), cols="bw", fade=SLOWF)],
               "soft": [M("On", f(ON, a=70, b=70), "bars2", cols="alt", fade=(1.2, 1.2))],
               "outro": [M("Ripple", RIP_S, "bars", cols="altw")]},
    # the mega trees in the drops: the WHOLE tree lit, another move each time (v3's thin ripples / fireworks read as a
    # black tree); run --overlay before sns_tree.py, which puts its scenes on top
    "megatree": {"drop1": [M("Bars", f(BARS, d3=1, grad=0, dir="up", n=3, cy="1.0"), "bars", cols="ab"), TSPARK],
                 "drop2": [M("Butterfly", BUTT_F, "bars4", cols=(HOLLY, RASP)), TSPARK],
                 "drop3": [M("Bars", f(BARS, d3=0, grad=1, dir="expand", n=2, cy="2.0"), "bars", cols="ab"), TSPARK],
                 "drop4": [M("Wave", f(WAVE, mir=1, fill="Palette", dir="Left to Right", ty="Sine", n=720, th=70, h=90, sp="20.00"), "bars4", z=2),
                           M("On", f(ON, a=45, b=45), "bars", cols="alt", z=0), TSPARK],
                 "drop5": [M("Bars", f(BARS, d3=1, grad=0, dir="down", n=4, cy="1.0"), "bars", cols="ab", every=(4, 0)),
                           M("Bars", f(BARS, d3=1, grad=0, dir="up", n=4, cy="1.0"), "bars", cols="ab", every=(4, 1)),
                           M("Bars", f(BARS, d3=0, grad=1, dir="expand", n=2, cy="2.0"), "bars", cols="altw", every=(4, 2)),
                           M("Bars", f(BARS, d3=0, grad=1, dir="compress", n=2, cy="2.0"), "bars", cols="altw", every=(4, 3)), TSPARK],
                 "drop6": [M("Bars", f(BARS, d3=1, grad=0, dir="compress", n=3, cy="1.0"), "beats2", cols="altw"), TSPARK],
                 "outro": [M("Bars", f(BARS, d3=0, grad=1, dir="expand", n=3, cy="1.0"), "bars", cols="altw", every=(2, 0)),
                           M("Bars", f(BARS, d3=1, grad=0, dir="up", n=4, cy="1.0"), "bars", cols="ab", every=(2, 1)), TSPARK]},
    "pole": {"drop": [M("Bars", BAR_UP, "beats", cols="alt", every=(2, 0)), M("Bars", BAR_DN, "beats", cols="altw", every=(2, 1)), ],
             "drop3": [M("Meteors", MET_U, "bars2", cols="ab")], "drop5": [M("Butterfly", BUTT_F, "bars2"), dict(PUMP, every=(4, 0), z=6, cols="w", dur=0.25)],
             "carol": [M("Ripple", RIP, "bars2", cols="ab", fade=(0.4, 0.4)), SPARK], "soft": [M("Candle", FLAME, "bars4", fade=SLOWF)],
             "silent": [M("Snowflakes", FLAKE, cols=(WHITE, LILAC))], "silent2": [M("Snowflakes", FLAKE, cols=(WHITE, LILAC))],
             "outro": [M("Meteors", MET_U, "bars2", cols="ab", fade=(0.2, 0.2))]},
    "sphere": {"drop": [M("Shimmer", f(SHIMMER, cy="2.0"), "beats", cols="altw", dur=0.35), M("On", f(ON, a=40, b=40), "bars4", cols="alt", z=-2)],
               "carol": [M("Twinkle", f(TWINKLE, n=20, st=30), cols="ab", fade=SLOWF)], "soft": [BREATHE],
               "outro": [M("Shimmer", f(SHIMMER, cy="2.0"), "beats", cols="altw", dur=0.35)]},
    "minitree": {"drop": [M("Bars", BAR_UP, "beats2", cols="ab"), OFFB], "drop2": [M("Ripple", RIP_IN, "beats2", cols="altw")],
                 "drop4": [M("Meteors", MET_U, "bars2")], "drop5": [M("Butterfly", BUTT_F, "bars2"), OFFB],
                 "carol": [M("Marquee", MARQ, "bars4", fade=SLOWF), SPARK], "soft": [M("Candle", FLAME, "bars4", fade=SLOWF)],
                 "silent": [GLOW, SPARK], "silent2": [GLOW, SPARK], "outro": [M("Bars", BAR_UP, "beats2", cols="ab")]},
}


def icicles(s):
    """Things crossing the eaves: the sleigh on each jingle run, the star, falling gifts, GLORIA, the clicks."""
    c = s.cues
    W, H = s.W, s.H
    wins = []

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins)
    sl = art(s, "j5:santasleigh", 1.0)
    sw, sh = s.size(sl)
    for nm, off in (("jing", 2.0), ("ho", 12.6), ("jing2", 8.0)):
        a = P[nm][0] + off
        s.pic(sl, a, a + 5, -sw / 2, sh / 2, to=(W + sw / 2, sh / 2), z=20)
        s.twinkle(a, a + 5, (WHITE, LAMP), count=8, z=3)
        wins.append((a, a + 5))
    st = art(s, "j5:star", 1.0)
    a, b = P["star"]
    s.pic(st, a + 0.3, b, 4, 6, to=(W - 8, 6), fade_in=0.5, fade_out=0.5, z=20)
    dot = s.drawn("sns_trail", 1, 1, lambda d, im: d.point((0, 0), fill=GOLD + (255,)))
    n = 60
    for i in range(n):
        u = i / n
        t = a + 0.3 + (b - a - 0.3) * u
        x = 4 + (W - 12) * u - 5
        s.pic(dot, t, t + 1.4, x, 6 + i % 4, to=(x, H), fade_out=0.6, z=18)
    wins.append((a + 0.3, b))
    gl = s.word("GLORIA", GOLD, font=6, shade=LILAC)
    for t in times(s, "gloria"):
        if free(t, t + 3.4):
            for j, x in enumerate((28, W / 2, W - 28)):
                s.show(gl, t + 0.25 * j, t + 3.4, x, 6, enter="top", exit="fade", z=20)
            wins.append((t, t + 3.4))
    gk = [art(s, g, 0.7) for g in ("j5:gift", "j5:gift2", "j5:gift3")]
    for nm in ("drop1", "drop5"):
        bt = c.beats_in(P[nm][0] + 4.4, P[nm][0] + 13.2)
        for k, t in enumerate(bt):
            x = 8 + (k * 47) % (W - 16)
            s.pic(gk[k % 3], t, t + 1.1, x, -4, to=(x, H + 4), z=20)
        wins.append((bt[0], bt[-1] + 1.1))
    s.windows = wins


def house(s):
    """One white-gold ring per single big hit: the first beat of each drop (Normal blend; everything stays lit round it)."""
    buf = "B_CHOICE_BufferStyle=Default"
    st = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,"
          "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=135,"
          "E_SLIDER_Shockwave_End_Width=16,E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=6")
    for t in KICKS:
        add(s, "Shockwave", t, t + 1.1, st, (WHITE, GOLD), 30, buf)
    s.windows = [(0.0, 0.0)]


def build(s):
    m = MODEL.lower()
    if "icicles" in m:
        return icicles(s)
    if "whole house" in m:
        return house(s)
    if "tree" in m and "mega" in m:
        run(s, PLANS["megatree"], "")
        s.windows = [(P[k][0], 436.0 if k == "outro" else P[k][1]) for k in PLANS["megatree"]]
        s.fx[:] = [x for x in s.fx if x.t0 < 436000]                   # the outro's last bars are the sleeping moon
        for x in s.fx:
            x.t1 = min(x.t1, 436000)
        return
    key = ("cane" if "cane" in m else "present" if "present" in m else "stake" if "stake" in m else "pole" if "poles" in m
           else "sphere" if "sphere" in m else "megastar" if "mega" in m else "topper" if "star" in m else "minitree")
    run(s, PLANS[key], "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
