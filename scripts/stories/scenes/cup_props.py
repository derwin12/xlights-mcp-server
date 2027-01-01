"""'Cupid Shuffle' V2 - native-effect plans for the props (by --model). Mix for this song: Marquee bulbs, Plasma, Bars that run the CALLED
way in the refrains, Shape kicks, Shimmer footsteps, bouncing Waves in the hooks. Whole house: see cup_dance.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from chx_fx import BARS, MARQUEE, PLASMA, SHAPE, SHIMMER, TWINKLE  # noqa: E402
from cup_common import BEAT, BLUE, COLS, GREEN, LAMP, LOUD, MAGENTA, MUSTARD, PARTS, RED, STAGE, VIOLET, WHITE  # noqa: E402
from rob_fx import ON, WASH, WAVE  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "cup_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
STREET_BAG, STAGE_BAG = (GREEN, BLUE, RED, MUSTARD), (MAGENTA, VIOLET, LAMP, BLUE, MUSTARD)
KEYS = {"cane": 0, "present": 1, "stake": 2, "mega": 3, "star": 1, "pole": 2, "sphere": 0, "tree": 3}


def build(s):
    c = s.cues
    m = MODEL.lower()
    key = next(k for k in KEYS if k in m)
    off = KEYS[key] + 2 * ("02" in m)
    buf = "" if key == "mega" else R.PM

    def fx(name, a, b, st, cols, z=2, fade=(0, 0)):
        R.add(s, name, a, b, st, cols, z, buf, fade)
    for nm, (a, b) in PARTS:
        a, b = max(a, .5), min(b, c.duration)
        bag = STAGE_BAG if nm in STAGE else STREET_BAG
        n = len(bag)
        if nm not in LOUD:                                     # verses, bridge: slow and coloured, never dark
            bars = [a] + c.bars_in(a + .5, b - .5)[1::2] + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                x, y = bag[(k + off) % n], bag[(k + off + 1) % n]
                fade = (1.2 if nm == "intro" and k == 0 else .4, .4)
                fx("Color Wash", p, q, WASH.format(hf=0, vf=0), (C.dim(x, .55), C.dim(y, .55)), -4, fade)
                if key in ("cane", "stake", "tree"):
                    fx("Marquee", p, q, MARQUEE.format(alt=k % 2, band=2, skip=4, sp=3, th=1), (x, WHITE), 2, fade)
                elif key in ("present", "mega"):
                    fx("Plasma", p, q, PLASMA.format(dens=2, sty=1 + k % 3, sp=10), (x, y), 2, fade)
                else:
                    fx("Twinkle", p, q, TWINKLE.format(n=8, st=40), (WHITE, y), 2, fade)
            continue
        beats = c.beats_in(a, b - .1)
        for k, (p, q) in enumerate(zip(beats, beats[1:] + [b])):       # the pulse under everything
            fx("On", p, q, ON.format(a=70 if k % 2 == 0 else 48, b=38), (bag[(k // 2 + off) % n],), -4)
        if nm.startswith("ref"):
            for t, kind, i in [v for v in C.CALLS if a - .05 <= v[0] < b - .05]:
                e = min(t + 2 * BEAT, b)
                x, y = bag[(i + off) % n], bag[(i + off + 2) % n]
                if kind in ("right", "left"):
                    fx("Bars", t, e, BARS.format(d3=0, grad=0, dir=kind.capitalize(), n=2, cy="1.0"), (x, WHITE), 4)
                elif kind == "kick":
                    fx("Shape", t, t + .6, SHAPE.format(obj=("Circle", "Star")[i % 2], cy=50, g=70, life=35, size=1, th=3, n=1), (WHITE, x), 6)
                else:                                          # two footsteps
                    for j in (0, 1):
                        if (i + j + off) % 2 == 0:
                            fx("Shimmer", t + j * BEAT, t + (j + 1) * BEAT, SHIMMER.format(cy="4.0"), (y, WHITE), 4)
        else:
            for k, p in enumerate(c.bars_in(a, b - .1)):
                q = min(b, p + 4 * BEAT)
                h = min(b, p + 2 * BEAT)
                x, y = bag[(k + off) % n], bag[(k + off + 1) % n]
                fx("Bars", p, h, BARS.format(d3=0, grad=1, dir="down", n=2, cy="2.0"), (x, y), 4)      # down, down
                if q > h:
                    fx("Wave", h, q, WAVE.format(mir=0, fill="Palette", dir=("Right to Left", "Left to Right")[k % 2], ty="Sine", n=720, th=45, h=80, sp="24"), (y, WHITE), 4)
    s.windows = [(0.0, c.duration)]
