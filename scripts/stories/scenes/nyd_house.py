"""U2 'New Year's Day' - this song's own plan for the house rows (by --model).

The outline is the HORIZON: a snow line fills it in verse 1, the red sky burns along it in verse 2, cracks in verse 3, it fills
once a bar while the counter stands at 2026, and the sun climbs it at the end. The arches are the northern lights, then the
rockets' paths; the yard borders carry the riders (three lamps running); the floods hold one pure colour at a time.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
import nyd_props as B  # noqa: E402
from chx_fx import BARS, FIREWORKS, METEORS, TWINKLE  # noqa: E402
from nyd_common import CORAL, CRIM, FROST, GOLD, TEAL, VIOLET, WHITE  # noqa: E402
from rob_fx import ON, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "nyd_house_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
M, DEF, PM, SLOW, SOFT, fill = B.M, B.DEF, B.PM, B.SLOW, B.SOFT, B.fill
LINE = "B_CHOICE_BufferStyle=Single Line"
PUMP, DIM, STARS, FLAMES, BOLTS, BOOM, FLASH, GLOW = B.PUMP, B.DIM, B.STARS, B.FLAMES, B.BOLTS, B.BOOM, B.FLASH, B.GLOW
WAVE = M("Color Wash", WASH.format(hf=0, vf=0), "bars2", cols=(TEAL, VIOLET), z=0, fade=B.JOIN)
FLAMES_W = dict(FLAMES, buf=DEF)
AURORA_W = dict(B.AURORA, buf=DEF)


def riders(when, n, sp, cols, d="Right"):
    return M("Meteors", METEORS.format(dir=d, n=n, ln=14, sp=sp), when, cols=cols, z=2, fade=(.2, .2), buf=DEF)


def flood(lv, when, cols):
    return M("On", ON.format(a=lv, b=lv), when, cols=cols, z=0, fade=(.05, .05))


def tw(n, cols, st=45, buf=PM):
    return M("Twinkle", TWINKLE.format(n=n, st=st), cols=cols, z=3, fade=SLOW, buf=buf)


def ring(d, cols, when="bars"):
    return M("Bars", BARS.format(d3=0, grad=1, dir=d, n=len(cols), cy="1.0"), when, cols=cols, z=2, buf=LINE)


SUNUP = [fill("Up", "span", (CORAL, GOLD), fade=(.4, 1.5), buf=DEF), M("On", ON.format(a=22, b=22), cols=(VIOLET,), z=-4, fade=(.5, 1.5))]
PLANS = {
    "outline": {"quiet": [tw(6, (WHITE, FROST)), DIM], "tour": [WAVE], "v1": [fill("Up", "bars4", (WHITE, FROST), buf=DEF), DIM], "ch1": [fill("Right", "bars", "bag2", band=8, skip=8, buf=DEF), PUMP],
                "v2": [FLAMES_W, DIM], "v3": [dict(BOLTS, buf=DEF), PUMP], "ch2": [fill("Up", "bars", "bag", buf=DEF), DIM], "midnight": [FLASH, PUMP],
                "solo": [B.meteors("Up", "bars2", "bag3", 14, 20, 18, buf=DEF), WAVE], "final": [M("Fireworks", FIREWORKS.format(n=40, ex=16), "bars2", cols="bag3", z=3, buf=DEF), PUMP], "dawn": SUNUP},
    "arches": {"quiet": [AURORA_W], "soft": [AURORA_W, tw(4, (WHITE,))], "v2": [FLAMES, DIM], "v3": [M("Bars", BARS.format(d3=0, grad=1, dir="compress", n=2, cy="1.0"), "bars", cols="bag2", z=2), PUMP],
               "loud": [fill("Right", "beats2", "bag"), DIM], "midnight": [FLASH, PUMP], "solo": [fill("Left", "bars", "bag", buf=DEF), WAVE], "final": [fill("Right", "beats", "bag"), PUMP], "dawn": SUNUP},
    "track": {"quiet": [riders("bars4", 2, 6, (WHITE, FROST)), DIM], "soft": [riders("bars2", 3, 8, (WHITE, TEAL)), DIM], "v2": [riders("bars2", 4, 10, (GOLD, CORAL)), dict(DIM, cols=(CRIM,))],
              "loud": [riders("bars", 5, 20, "bag2"), DIM], "midnight": [FLASH, PUMP], "solo": [riders("bars", 5, 18, "bag2", "Left"), DIM], "final": [riders("bars", 6, 24, "bag3"), PUMP], "dawn": SUNUP},
    "spiraltree": {"quiet": [AURORA_W], "soft": [B.AURORA], "v2": [FLAMES, DIM], "v3": [BOLTS, PUMP], "loud": [fill("Up", "beats2", "bag"), DIM], "midnight": [FLASH, BOOM, PUMP],
                   "solo": [B.meteors("Up", "bars", "bag2", 8, 35, 20), DIM], "final": [B.BALLS, PUMP], "dawn": SUNUP},
    "flood": {"quiet": [flood(40, "bars4", (VIOLET,))], "soft": [flood(50, "bars4", "alt")], "v2": [flood(80, "bars4", (CRIM,))], "v3": [flood(80, "bars2", (CRIM,))],
              "loud": [flood(80, "bars", "bag")], "dawn": [M("On", ON.format(a=10, b=80), cols=(CORAL,), z=0, fade=(0, 1.5))]},
    "wreathouter": {"quiet": [tw(14, (WHITE, TEAL), buf=LINE), DIM], "soft": [tw(20, (WHITE, TEAL), buf=LINE), DIM], "loud": [ring("Left", (GOLD, VIOLET, TEAL)), DIM]},
    "wreathinner": {"quiet": [tw(16, (FROST, VIOLET), buf=LINE), DIM], "soft": [tw(24, (FROST, VIOLET), buf=LINE), DIM], "loud": [ring("Right", (WHITE, GOLD)), PUMP]},
    "sparkle": {"quiet": [], "soft": [], "loud": [B.SPARK], "dawn": []},
    "treestar": {"quiet": [tw(5, (WHITE, FROST)), DIM], "soft": [GLOW], "loud": [B.shape("Star"), PUMP], "dawn": SUNUP},
    "poleflake": {"quiet": [tw(6, (WHITE, FROST)), DIM], "soft": [tw(8, (WHITE, FROST)), DIM], "loud": [], "dawn": SUNUP},
}


def rocket(s, pole, step):
    """Loud parts: light runs up a pole in half beats, then its star bursts white; the poles go off one after another."""
    for nm, (a, b) in C.PARTS:
        if nm not in C.LOUD:
            continue
        bars = s.cues.bars_in(a - .1, b)
        for i, t in enumerate(bars):
            e = bars[i + 1] if i + 1 < len(bars) else b
            q = (e - t) / 8
            at = t + ((pole + i) % 4) * q + step * q
            col = B.bag_of(nm)[(pole + i) % 4]
            B.add(s, "On", t, max(t + .05, at), ON.format(a=20, b=20), (col,), 0, PM)
            if at < e - .05:
                star = step >= 3
                B.add(s, "On", at, e, ON.format(a=100, b=20), (WHITE,) if star else (col,), 4, PM, (0, .1))


def build(s):
    m = MODEL.lower()
    key = (m.replace("-", "") if "wreath" in m else "poleflake" if m.startswith("pole ") else "treestar" if "flat tree stars" in m else "sparkle" if m in ("group - stars", "group - flat trees")
           else "flood" if "flood" in m else "spiraltree" if "spiral" in m else "track" if "boarders" in m else "arches" if "arches" in m else "outline")
    B.OFF = {"outline": 0, "arches": 1, "track": 2, "spiraltree": 3, "flood": 1, "treestar": 2}.get(key, 0)
    B.run(s, PLANS[key], PM)
    if key == "poleflake":
        n = [int(x) for x in re.findall(r"\d", m)]
        rocket(s, n[0], 3 if "star" in m else 3 - n[1])                # Sflake 1 is the top flake, the star above it
    s.windows = [(0.0, s.cues.duration)]
