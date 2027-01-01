"""Alex Warren 'Ordinary' - native-effect moves for the props, as per-part PLANS (by --model).

Mix for this song: Candle flames (the altar), Marquee frames (leading round the glass), Shape stars, Spirograph
(rose-window tracery), Tendril (the vine), Butterfly - not the last song's Circles / Bars / Wave / Kaleidoscope / Liquid.
Verses breathe slowly; the choruses move on the bar and the half bar (a ballad: no flashing on every beat).

Whole house (--overlay): one gold ring on each chorus's first downbeat, white on the final drop (Normal blend).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
import rawm_props as R  # noqa: E402
from chx_fx import MARQUEE, SHAPE, TWINKLE  # noqa: E402
from ord_common import COLS, CREAM, GOLD, LOUD, NOTE0, NOTE_COL, NOTE_GAP, PARTS, PERI, PITCHES, RIFF, ROSE, TEAL, WHITE, WINE  # noqa: E402
from rob_fx import BUTTERFLY, CANDLE, ON, SPIRO, TENDRIL, WASH  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "ord_props_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())[:24]
PM, DEF, M, add = R.PM, R.DEF, R.M, R.add
JEWEL = (GOLD, PERI, ROSE, TEAL, CREAM, WINE)
OFF = 0


def kind(nm):
    return "loud" if nm in LOUD else nm if nm in ("hush", "outro") else "soft"


def colors(nm, spec, k):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[nm]
    k += OFF
    return {"ab": (a, b), "w": (WHITE,), "c": (CREAM,), "aw": (a, WHITE), "alt": ((a,), (b,))[k % 2],
            "jewel": (JEWEL[k % 5],), "jewel2": (JEWEL[k % 5], JEWEL[(k + 2) % 5]),
            "jewel3": (JEWEL[k % 5], JEWEL[(k + 1) % 5], JEWEL[(k + 3) % 5]), "flame": (GOLD, (255, 110, 40), CREAM)}[spec]


def run(s, plan, buf):
    for nm, (a, b) in PARTS:
        a = max(a, .3)
        for mv in plan.get(nm, plan[kind(nm)]):
            last = -1
            for k, (p, q) in enumerate(R.marks(s, mv["when"], a, b, mv.get("dur", 1.0))):
                if "dur" in mv:
                    q = min(q, p + mv["dur"])
                p = max(p, last)
                if q - p < .08:
                    continue
                last = q
                add(s, mv["fx"], p, q, mv["st"], colors(nm, mv.get("cols", "ab"), k), mv.get("z", 0), mv.get("buf", buf), mv.get("fade", (0, 0)))


SLOW, SOFT = (.8, .8), (.25, .3)
TW = TWINKLE.format(n=6, st=40)
FLAME = CANDLE.format(pn=0, ag=2, wb=20)
FLAMES = CANDLE.format(pn=1, ag=3, wb=30)
FRAME = MARQUEE.format(alt=0, band=4, skip=3, sp=3, th=2)
FRAME_R = MARQUEE.format(alt=1, band=6, skip=2, sp=5, th=3)
STARS = SHAPE.format(obj="Star", cy=50, g=20, life=25, size=2, th=2, n=2)
STAR1 = SHAPE.format(obj="Star", cy=50, g=40, life=30, size=1, th=3, n=1)
TRACE = SPIRO.format(R=60, r=25, d=40, an=20, ln=30, sp="8.0")
VINE = TENDRIL.format(mv="Random", ln=50, sp=8, th=2, tr=1)
WING = BUTTERFLY.format(dir="Normal", ch=1, skip=2, sp=12, sty=1)
WING2 = BUTTERFLY.format(dir="Reverse", ch=1, skip=2, sp=30, sty=3)
BREATHE = M("Color Wash", WASH.format(hf=0, vf=0), "bars2", fade=(1.0, 1.0))
SPARK = M("Twinkle", TW, cols="c", z=6, fade=SLOW)
BED = M("On", ON.format(a=40, b=40), "bars4", cols="alt", z=-4, fade=(.7, .7))
GLOW = M("On", ON.format(a=95, b=45), "beats2", cols="jewel", z=-4, fade=(0, .15))
SWELL = M("On", ON.format(a=95, b=40), "bars", cols="jewel", z=-4, fade=(.1, .3))
HUSH = [M("Candle", FLAME, cols="flame", z=2, fade=SLOW), M("On", ON.format(a=22, b=22), cols=(WINE,), z=-4, fade=SLOW)]
OUT = [M("Twinkle", TWINKLE.format(n=10, st=45), cols="ab", fade=(.2, 1.4)), M("On", ON.format(a=45, b=0), cols="alt", z=-4)]

PLANS = {
    "cane": {"soft": [M("Marquee", FRAME, "bars4", fade=SLOW), BED], "loud": [M("Marquee", FRAME_R, "bars", cols="jewel2", z=2, fade=SOFT), GLOW],
             "bridge": [M("Butterfly", WING, "bars2", cols="jewel3", fade=SOFT), SPARK], "hush": HUSH, "outro": OUT},
    "present": {"soft": [BREATHE, SPARK], "loud": [M("Marquee", FRAME, "bars", cols="jewel2", z=2, fade=SOFT), GLOW],
                "final": [M("Shape", STARS, "bars", cols="jewel3", z=2), GLOW], "hush": HUSH, "outro": OUT},
    "stake": {"soft": [M("Tendril", VINE, "bars4", cols=((96, 190, 110), TEAL), z=2, fade=SLOW), BED],
              "loud": [M("Butterfly", WING2, "bars", cols="jewel3", fade=SOFT), SPARK],
              "final": [M("Shape", STARS, "bars", cols="jewel3", z=2), GLOW], "hush": HUSH, "outro": OUT},
    "megastar": {"soft": [M("Spirograph", TRACE, "bars4", z=2, fade=SLOW), BED], "loud": [M("Shape", STAR1, "bars", cols="jewel2", z=2), GLOW],
                 "bridge": [M("Spirograph", TRACE, "bars2", cols="jewel3", z=2, fade=SOFT), SWELL], "hush": HUSH, "outro": OUT},
    "topper": {"soft": [BREATHE, SPARK], "loud": [GLOW, SPARK], "hush": [M("Twinkle", TW, cols="flame", fade=SLOW)], "outro": OUT},
    "pole": {"soft": [M("Candle", FLAME, "bars4", cols="ab", z=2, fade=SLOW), BED],
             "loud": [M("Tendril", VINE, "bars", cols="jewel2", z=2, fade=SOFT), SWELL],
             "bridge": [M("Butterfly", WING, "bars2", cols="jewel3", fade=SOFT)], "hush": HUSH, "outro": OUT,
             "intro": []},                                              # the intro belongs to the single poles, see notes()
    "sphere": {"soft": [BREATHE, SPARK], "loud": [SWELL, SPARK], "hush": [M("Candle", FLAMES, cols="flame", fade=SLOW)], "outro": OUT},
    "minitree": {"soft": [M("Butterfly", WING, "bars4", fade=SLOW), SPARK], "loud": [M("Spirograph", TRACE, "bars", cols="jewel2", z=2, fade=SOFT), GLOW],
                 "ch1b": [M("Marquee", FRAME_R, "bars", cols="jewel2", z=2, fade=SOFT), GLOW], "ch2b": [M("Marquee", FRAME_R, "bars", cols="jewel2", z=2, fade=SOFT), GLOW],
                 "final": [M("Shape", STAR1, "bars", cols="jewel2", z=2), GLOW], "hush": HUSH, "outro": OUT},
}


def house(s):
    ring = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=2,"
            "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=40,E_SLIDER_Shockwave_End_Radius=140,E_SLIDER_Shockwave_End_Width=18,"
            "E_SLIDER_Shockwave_Start_Radius=0,E_SLIDER_Shockwave_Start_Width=8")
    for t, cols in ((C.P["ch1a"][0], (GOLD, CREAM)), (C.P["ch2a"][0], (PERI, GOLD)), (C.P["bridge"][0], (CREAM, PERI)),
                    (C.P["final"][0], (WHITE, GOLD))):
        add(s, "Shockwave", t, t + 1.2, ring, cols, 30, DEF)
    s.windows = [(0.0, 0.0)]


def notes(s, n):
    """Pole n (1-6) strikes when its note is played: a white flash, then its colour rings until the note comes round
    again. Higher notes light more of the pole, so the pattern can be read as a tune."""
    i = n - 1
    top = 50 + 10 * i
    box = f"B_CHOICE_BufferStyle=Default,B_CUSTOM_SubBuffer=0.00x0.00x100.00x{top}.00x0.00x0.00"
    for k, p in enumerate(RIFF):
        if p != PITCHES[i]:
            continue
        t = NOTE0 + k * NOTE_GAP
        add(s, "On", t, t + .075, ON.format(a=100, b=100), (WHITE,), 5, box)
        add(s, "On", t, min(t + 3 * NOTE_GAP, PARTS[0][1][1]), ON.format(a=100, b=12), (NOTE_COL[i],), 0, box)
    s.windows = [(0.0, PARTS[0][1][1])]


def build(s):
    global OFF
    m = MODEL.lower()
    if m.startswith("pixie pole "):
        return notes(s, int(m.split()[-1]))
    if "whole house" in m:
        return house(s)
    key = ("cane" if "cane" in m else "present" if "present" in m else "stake" if "stake" in m else "pole" if "poles" in m
           else "sphere" if "sphere" in m else "megastar" if "mega" in m else "topper" if "star" in m else "minitree")
    OFF = {"cane": 0, "present": 1, "stake": 2, "megastar": 3, "topper": 4, "pole": 1, "sphere": 2, "minitree": 3}[key] + 2 * ("02" in m)
    run(s, PLANS[key], "" if key == "megastar" else PM)
    s.windows = [(0.0, s.cues.duration)]
