"""Stella Lefty 'Boston' v4 - this song's own plan for the house rows (by --model), instead of the shared scripts' defaults.

THE RAILWAY: the yard borders are the track (lamps running along it), the arches are the tunnel (a long train of light goes
through all of them), the outline is the station (candle-lit windows in the verses, running lamps and spreading ribbons in the
choruses), the floods change colour like signals, the wreath twinkles with berries, the pole flakes light from the bottom up like signal arms.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
import boston_props as B  # noqa: E402
from boston_common import BLUE, GOLD, GREEN, ICE, RED, WHITE  # noqa: E402
from chx_fx import BARS, METEORS, TWINKLE  # noqa: E402
from rob_fx import BUTTERFLY, CANDLE, ON, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "bos_house_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
M, SLOW, SOFT, BED, SWELL, SPARK = B.M, B.SLOW, B.SOFT, B.BED, B.SWELL, B.SPARK
DEF = "B_CHOICE_BufferStyle=Default"
WARM, FROST = (GOLD, (255, 120, 20)), (ICE, WHITE)
GLOW = M("Candle", CANDLE.format(pn=1, ag=3, wb=30) + ",E_CHECKBOX_Candle_UsePalette=1", "bars4", cols=WARM, z=2, fade=SLOW)
LOW = M("On", ON.format(a=30, b=30), "bars4", cols="alt", z=-4, fade=(.7, .7))


def lamps(band, skip, sp, when="bars2", cols="ab"):
    return M("Marquee", B.marq(band, skip, sp), when, cols=cols, z=2, fade=SOFT)


def bars(d, when, cols="bag2", n=2, grad=0):
    return M("Bars", BARS.format(d3=0, grad=grad, dir=d, n=n, cy="1.0"), when, cols=cols, z=2, fade=(.05, .15))


def train(when, sp, ln, cols, d="Right"):
    return M("Meteors", METEORS.format(dir=d, n=3, ln=ln, sp=sp), when, cols=cols, z=2, fade=(.3, .3), buf=DEF)


def tw(n, cols):
    return M("Twinkle", TWINKLE.format(n=n, st=40), cols=cols, z=2, fade=SLOW)


def fly(ch, sp, when, cols, **kw):
    return M("Butterfly", BUTTERFLY.format(dir="Normal", ch=ch, skip=2, sp=sp, sty=1), when, cols=cols, z=2, fade=SLOW, **kw)


LINE = "B_CHOICE_BufferStyle=Single Line"
LEAF = M("On", ON.format(a=45, b=45), "bars4", cols=(GREEN,), z=-4, fade=(.4, .4))
BERRY = M("Twinkle", TWINKLE.format(n=22, st=40), cols=(RED, GOLD), z=2, fade=SLOW, buf=LINE)


def flood(lv, when, cols):
    return M("On", ON.format(a=lv, b=lv), when, cols=cols, z=0, fade=(.15, .15))


def ring(d, cols):
    return M("Bars", BARS.format(d3=0, grad=0, dir=d, n=len(cols), cy="1.0"), "bars", cols=cols, z=2, buf=LINE)


PLANS = {
    "outline": {"intro": [tw(6, FROST)], "v1": [GLOW], "ch1": [lamps(4, 3, 4, "bars", (RED, WHITE)), SWELL], "post1": [bars("H-expand", "beats2"), SWELL],
                "v2": [train("bars4", 8, 40, FROST), LOW], "ch2": [bars("Right", "bars", (RED, GREEN)), SWELL], "post2": [lamps(3, 3, 8, "bars", (RED, GREEN, GOLD)), SWELL],
                "bridge": [tw(18, (WHITE, GOLD)), SWELL], "final": [GLOW, LOW]},
    "arches": {"intro": [train("bars4", 5, 40, FROST), LOW], "soft": [train("bars2", 9, 50, (GOLD, ICE)), LOW], "loud": [train("bars", 18, 60, (GOLD, WHITE)), SWELL],
               "post1": [bars("expand", "beats2"), SWELL], "post2": [bars("expand", "beats"), SWELL], "bridge": [fly(3, 14, "bars2", (GREEN, GOLD)), SWELL], "final": [train("bars4", 5, 40, (GOLD, ICE)), LOW]},
    "track": {"intro": [lamps(2, 6, 2, "bars4", FROST)], "soft": [lamps(2, 6, 3, "bars4", (GOLD, WHITE)), LOW], "loud": [lamps(3, 4, 7, "bars", "bag2"), LOW],
              "bridge": [lamps(4, 2, 10, "bars", (RED, GOLD, GREEN))], "final": [lamps(2, 6, 2, "bars4", FROST), LOW]},
    "spiraltree": {"intro": [tw(8, FROST), LOW], "soft": [GLOW, LOW], "loud": [bars("up", "beats2", "bag2", 3), SWELL], "post1": [fly(2, 12, "bars2", (RED, GOLD)), SWELL],
                   "bridge": [tw(20, (GOLD, WHITE)), SWELL], "final": [GLOW, LOW]},
    # floods: one pure colour at a time (blends of red, green and gold turned brown and olive on the wall in v4)
    "flood": {"intro": [flood(55, "bars4", (BLUE,))], "soft": [flood(60, "bars2", "bag")], "loud": [flood(90, "bars", "bag")], "final": [flood(50, "bars4", "alt")]},
    # the wreath: green with red and gold berries twinkling, the bow ring inside it gold; both run round in the choruses
    "wreathouter": {"soft": [LEAF, BERRY], "loud": [ring("Right", (GREEN, RED, GREEN, WHITE)), LEAF], "bridge": [LEAF, BERRY]},
    "wreathinner": {"soft": [M("Twinkle", TWINKLE.format(n=25, st=50), cols=WARM, z=2, fade=SLOW, buf=LINE), LOW], "loud": [ring("Left", (GOLD, WHITE, RED)), SWELL],
                    "bridge": [M("Twinkle", TWINKLE.format(n=40, st=25), cols=(GOLD, WHITE), z=2, fade=SLOW, buf=LINE), SWELL]},
    "sparkle": {"intro": [], "soft": [], "loud": [SPARK], "final": []},
    "treestar": {"intro": [tw(6, FROST), LOW], "soft": [M("Color Wash", WASH.format(hf=0, vf=0), "bars2", cols=(ICE, GOLD), z=2, fade=SLOW)],
                 "loud": [lamps(2, 2, 6, "bars", "bag2"), SWELL], "bridge": [fly(2, 12, "bars", (GOLD, WHITE)), SWELL], "final": [GLOW, LOW]},
    "poleflake": {"intro": [tw(5, FROST)], "soft": [tw(5, FROST), LOW], "loud": [], "final": [tw(5, (GOLD, WHITE)), LOW]},
}


def climb(s, pole, step):
    """Loud parts: the flakes of a pole light one after another from the bottom to the star; the poles take turns by bar."""
    for nm, (a, b) in C.PARTS:
        if nm not in C.LOUD:
            continue
        bt = s.cues.beats_in(a, b) + [b]
        for i, (p, q) in enumerate(zip(bt, bt[1:])):
            bar, beat = divmod(i, 4)
            on = beat == step if (pole + bar) % 2 else beat == 3 - step
            col = B.XMAS[(pole + bar) % 4]
            B.add(s, "On", p, min(b, q + .3) if on else q, ON.format(a=100 if on else 22, b=25 if on else 22), (col,), 4 if on else 0, B.PM, (0, .1) if on else (0, 0))


def build(s):
    m = MODEL.lower()
    key = (m.replace("-", "") if "wreath" in m else "poleflake" if m.startswith("pole ") else "treestar" if "flat tree stars" in m else "sparkle" if m in ("group - stars", "group - flat trees")
           else "flood" if "flood" in m else "spiraltree" if "spiral" in m else "track" if "boarders" in m else "arches" if "arches" in m else "outline")
    B.OFF = {"outline": 0, "arches": 1, "track": 2, "spiraltree": 3, "flood": 1, "treestar": 2}.get(key, 0)
    B.run(s, PLANS[key], B.PM)
    if key == "poleflake":
        n = [int(x) for x in re.findall(r"\d", m)]
        B.OFF = n[0]
        climb(s, n[0], 3 if "star" in m else 3 - n[1])               # Sflake 1 is the top flake, the star above it
    s.windows = [(0.0, s.cues.duration)]
