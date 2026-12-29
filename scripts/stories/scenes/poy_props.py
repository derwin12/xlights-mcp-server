"""The Cure 'Pictures of You' - native-effect moves for the props, as per-part PLANS (the plan is picked by --model).

Mix for this song (New Year's Eve): Marquee (the TV set's light boxes), Spirograph, Snowflakes, Meteors rising like
sparklers, Shimmer glitter, Bars, Fireworks at midnight (the last song ran on Plasma / Circles / Shape / Fire / Tendril /
Butterfly / Ripple / Strobe). Gentle verses drift and glitter; the riff, the bridge and the last verse move per beat;
the countdown is one clear pulse per number on every prop, brighter each time; MIDNIGHT is white, then fireworks.

    python matrix_scenes.py stories/scenes/poy_props.py SEQ --model "Group - Candy Canes" --size 51x100 --out SEQ
    ... Group - Presents 11x11 / Group - PixStakes 10x10 / Mega Super Star, Mega Star 30x30 / Group - Pixie Poles 6x50 /
        Group - Pixie Spheres 10x5 / (Md|Lg) 360 Mini Tree Coro 10x10, 10x17 / stars 10x10 /
        "99 Whole House w Matrix (last group)" 1000x400 --overlay
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import poy_common as C  # noqa: E402
from chx_fx import BARS, FIREWORKS, MARQUEE, METEORS, SHIMMER, SNOWFLAKES, TWINKLE  # noqa: E402
from poy_common import (AMY, CHAMP, COLS, COUNT, FROST, INDI, MIDNIGHT, PARTS, ROSE, RUBY, SKY, WHITE)  # noqa: E402
from rob_fx import ON, SPIRO, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "poy_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM = "B_CHOICE_BufferStyle=Per Model Default"
DEF = "B_CHOICE_BufferStyle=Default"
NEON = (ROSE, SKY, CHAMP, AMY, FROST, RUBY)
OFF = 0
LOUD = ("inst2", "bridge", "verse6")


def kind(part):
    return "loud" if part in LOUD else part if part in ("count", "newyear") else "soft"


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
    k2, k = k, k + OFF
    return {"ab": (a, b), "w": (WHITE,), "aw": (a, WHITE), "bw": (b, WHITE), "alt": ((a,), (b,))[k2 % 2],
            "neon": (NEON[k % 6],), "neon2": (NEON[k % 6], NEON[(k + 2) % 6]),
            "neon3": (NEON[k % 6], NEON[(k + 2) % 6], NEON[(k + 4) % 6]), "gold": (CHAMP, WHITE)}[spec]


def marks(s, when, a, b, dur):
    c = s.cues
    if when == "span":
        return [(a, b)]
    if when == "count":
        return list(zip(COUNT, COUNT[1:] + [MIDNIGHT]))
    if when.startswith(("bars", "beats")):
        n = int(when.lstrip("barset") or 1)
        pts = (c.bars_in if when.startswith("bars") else c.beats_in)(a, b - 0.1)[::n]
        pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
        return list(zip(pts, pts[1:] + [b]))
    return [(t, min(b, t + dur)) for t in C.times(s, when, a, b)]


def run(s, plan, buf=PM):
    spans = []
    for part, (a, b) in PARTS:
        if part == "count":                      # the last word's echo, then the countdown proper
            spans += [("verse6", (a, COUNT[0])), (part, (COUNT[0], b))]
        else:
            spans.append((part, (max(a, 0.3), b)))
    for part, (a, b) in spans:
        for mv in plan.get(part, plan[kind(part)]):
            last = -1
            for k, (p, q) in enumerate(marks(s, mv["when"], a, b, mv.get("dur", 1.0))):
                if "dur" in mv:
                    q = min(q, p + mv["dur"])
                if mv.get("every") and k % mv["every"][0] != mv["every"][1]:
                    continue
                p = max(p, last)
                if q - p < 0.08:
                    continue
                last = q
                st = mv["st"](k) if callable(mv["st"]) else mv["st"]
                add(s, mv["fx"], p, q, st, colors(part, mv.get("cols", "ab"), k), mv.get("z", 0), mv.get("buf", buf),
                    mv.get("fade", (0, 0)))


def M(fx, st, when="span", **kw):
    return dict(fx=fx, st=st, when=when, **kw)


SLOW = (1.0, 1.0)
MARQ = MARQUEE.format(alt=0, band=3, skip=2, sp=3, th=1)
MARQ_F = MARQUEE.format(alt=1, band=2, skip=3, sp=10, th=1)
SPI = SPIRO.format(R=63, d=40, r=10, an=-8, ln=25, sp=10)
SPI_F = SPIRO.format(R=100, d=76, r=16, an=-16, ln=18, sp=18)
SNOW = SNOWFLAKES.format(fall="Driving", n=6, sp=6, ty=1)
SPARKLER = METEORS.format(dir="Up", n=6, ln=20, sp=12)
SPARKLER_F = METEORS.format(dir="Up", n=14, ln=30, sp=24)
GLIT = SHIMMER.format(cy="2.0")
BARS_UP = BARS.format(d3=0, grad=1, dir="up", n=2, cy="1.0")
BARS_EX = BARS.format(d3=0, grad=0, dir="H-expand", n=1, cy="1.0")
FW = FIREWORKS.format(n=30, ex=12)
TW = TWINKLE.format(n=10, st=40)
BED = M("On", ON.format(a=40, b=40), "bars2", cols="alt", z=-4, fade=(0.6, 0.6))
GLOW = M("Twinkle", TW, cols="ab", z=6, fade=SLOW)
BEAT = M("On", ON.format(a=90, b=30), "beats", cols="neon")
# the countdown: one pulse per number, a little brighter each time; midnight: white, then fireworks + glitter
COUNTDOWN = [M("On", lambda k: ON.format(a=35 + 7 * k, b=5), "count", cols="gold", fade=(0, 0.3)),
             M("On", ON.format(a=8, b=8), "span", cols=(INDI,), z=-4)]
MIDNIGHT_FX = [M("On", ON.format(a=100, b=100), "span", cols="w", dur=0.5, z=9, fade=(0, 0.45)),
               M("Fireworks", FW, cols=(CHAMP, ROSE, SKY, WHITE), z=4, fade=(0.3, 1.2)),
               M("Shimmer", GLIT, cols=(CHAMP, WHITE), z=-2, fade=(0.5, 1.2))]

# rarely used star moves (user 2026-12-20: "star effects we rarely used"), each with the user's own most-used settings
# from 443 sequences: Candle (42 star effects ever), Kaleidoscope (36), Plasma (on stars in 40 songs), Strobe
CANDLE = ("E_CHECKBOX_PerNode=0,E_CHOICE_Candle_Colors=Palette,E_SLIDER_Candle_Speed=61,E_TEXTCTRL_Candle_FlameAgility=2,"
          "E_TEXTCTRL_Candle_WindBaseline=30,E_TEXTCTRL_Candle_WindCalmness=2,E_TEXTCTRL_Candle_WindVariability=5")
KALEI = ("E_CHOICE_Kaleidoscope_Type={ty},E_SLIDER_Kaleidoscope_Rotation={rot},E_SLIDER_Kaleidoscope_Size={sz},"
         "E_SLIDER_Kaleidoscope_X=50,E_SLIDER_Kaleidoscope_Y=50")
PLASMA = "E_CHOICE_Plasma_Color=Normal,E_SLIDER_Plasma_Line_Density=3,E_SLIDER_Plasma_Speed=10,E_SLIDER_Plasma_Style=1"
STROBE = "E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes=3,E_SLIDER_Strobe_Duration=10,E_SLIDER_Strobe_Type=1"

PLANS = {
    "cane": {"soft": [M("Marquee", MARQ, "bars4", fade=SLOW), GLOW], "inst1": [M("Snowflakes", SNOW, fade=SLOW), BED],
             "loud": [M("Marquee", MARQ_F, "bars", cols="neon2", z=2), BED], "verse6": [M("Bars", BARS_UP, "beats", cols="neon2"), BED],
             "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
    "present": {"soft": [M("Spirograph", SPI, "bars4", fade=SLOW), BED], "verse3": [M("Snowflakes", SNOW, fade=SLOW), BED],
                "loud": [M("Bars", BARS_EX, "beats", cols="neon2", z=2), BED], "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
    "stake": {"soft": [M("Bars", BARS_EX, "bars4", fade=SLOW), BED], "verse2": [M("Meteors", SPARKLER, fade=SLOW), BED],
              "loud": [M("Meteors", SPARKLER_F, "bars", cols="neon2", z=2), BEAT], "bridge": [M("Spirograph", SPI_F, "bars2", cols="neon3"), BED],
              "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
    "megastar": {"soft": [M("Spirograph", SPI, "bars4", fade=SLOW), GLOW], "loud": [M("Spirograph", SPI_F, "bars", cols="neon2", z=2), BEAT],
                 # candlelight over the old pictures in the quiet verses
                 "verse1": [M("Candle", CANDLE, cols=(CHAMP, ROSE), fade=SLOW), GLOW],
                 "verse3": [M("Candle", CANDLE, cols=(CHAMP, RUBY), fade=SLOW), GLOW],
                 "verse5": [M("Candle", CANDLE, cols=(ROSE, AMY), fade=SLOW), GLOW],
                 # a kaleidoscope folding a slow spirograph in the intro and the instrumentals
                 "intro": [M("Spirograph", SPI, "bars4", fade=SLOW), M("Kaleidoscope", KALEI.format(ty="Square", rot=75, sz=24), z=5)],
                 "inst1": [M("Spirograph", SPI, "bars4", cols="neon2"), M("Kaleidoscope", KALEI.format(ty="Square", rot=75, sz=24), z=5)],
                 "inst3": [M("Spirograph", SPI_F, "bars2", cols="neon2"), M("Kaleidoscope", KALEI.format(ty="Triangle", rot=0, sz=60), z=5)],
                 "bridge": [M("Plasma", PLASMA, cols=(AMY, ROSE, SKY), fade=SLOW), BEAT],          # slow neon plasma
                 "count": COUNTDOWN, "newyear": MIDNIGHT_FX + [M("Strobe", STROBE, "span", cols="w", dur=4.0, z=6)]},
    "topper": {"soft": [M("On", ON.format(a=70, b=70), "bars", cols="alt", fade=(0.8, 0.8)), GLOW],
               "loud": [BEAT, M("Shimmer", GLIT, "bars2", cols="w", z=4, dur=0.5)],
               "verse2": [M("Candle", CANDLE, cols=(CHAMP, ROSE), fade=SLOW), GLOW],
               "verse4": [M("Candle", CANDLE, cols=(ROSE, AMY), fade=SLOW), GLOW],
               "bridge": [M("Spirograph", SPI_F, "bars2", cols="neon3"), M("Kaleidoscope", KALEI.format(ty="Triangle", rot=0, sz=60), z=5)],
               "count": COUNTDOWN, "newyear": MIDNIGHT_FX + [M("Strobe", STROBE, "span", cols="w", dur=4.0, z=6)]},
    "pole": {"soft": [M("Meteors", SPARKLER, "bars4", z=2, fade=SLOW), BED], "verse4": [M("Snowflakes", SNOW, fade=SLOW), BED],
             "loud": [M("Meteors", SPARKLER_F, "bars", cols="neon2", z=2), BEAT], "verse6": [M("Marquee", MARQ_F, "bars", cols="neon3"), BED],
             "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
    "sphere": {"soft": [M("Color Wash", WASH.format(hf=0, vf=0), "bars", fade=(0.9, 0.9)), GLOW],
               "loud": [BEAT, M("Shimmer", GLIT, "bars", cols="w", z=4, dur=0.4)], "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
    "minitree": {"soft": [M("Meteors", SPARKLER, fade=SLOW), BED], "verse1": [M("Spirograph", SPI, "bars4", fade=SLOW), GLOW],
                 "loud": [M("Bars", BARS_UP, "beats", cols="neon2", z=2), BED], "inst2": [M("Meteors", SPARKLER_F, cols="neon3"), BEAT],
                 "count": COUNTDOWN, "newyear": MIDNIGHT_FX},
}


def house(s):
    """The countdown on the whole house: a gold ring from the middle on every number, a white flash and three rings
    at midnight (Normal blend, everything else stays lit around them)."""
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius={r},E_SLIDER_Shockwave_End_Width={w1},"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width={w0}")
    for k, t in enumerate(COUNT):
        add(s, "Shockwave", t, t + 0.8, ring.format(r=60 + 8 * k, w0=4, w1=10), (CHAMP, WHITE), 30, DEF)
    add(s, "On", MIDNIGHT, MIDNIGHT + 0.5, ON.format(a=100, b=100), (WHITE,), 34, DEF, fade=(0, 0.45))
    for k, (dt, cols) in enumerate(((0.0, (WHITE, CHAMP)), (0.5, (ROSE, SKY)), (1.0, (CHAMP, AMY)))):
        add(s, "Shockwave", MIDNIGHT + dt, MIDNIGHT + dt + 1.3, ring.format(r=140, w0=8, w1=22), cols, 30 - k, DEF)
    s.windows = [(0.0, 0.0)]


def build(s):
    global OFF
    m = MODEL.lower()
    if "whole house" in m:
        return house(s)
    key = ("cane" if "cane" in m else "present" if "present" in m else "stake" if "stake" in m else "pole" if "poles" in m
           else "sphere" if "sphere" in m else "megastar" if "mega" in m else "topper" if "star" in m else "minitree")
    OFF = {"cane": 0, "present": 1, "stake": 2, "megastar": 3, "topper": 4, "pole": 5, "sphere": 1, "minitree": 3}[key]
    OFF += 2 * ("02" in m)
    run(s, PLANS[key], "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
    _ = RUBY
