"""Boney M. 'Rivers of Babylon' - native effect moves for the props, written as per-part PLANS.

User 2026-12-10: "add some variety to the effects .. dont simply reuse the ones we have used previously". The last two
songs' plans (chx_fx / paw) used Strobe, Shape, Shimmer, Snowflakes, Marquee, Plasma, Meteors, Fireworks, Circles,
Fire, Bars, Snowstorm, Liquid. This song is water and song: its plans use what those never did - Wave, Ripple,
Tendril, Kaleidoscope, Butterfly, Candle, Spirograph, Warp (water drops), Lightning, Sparkle-free On pulses - with the
most-used settings mined from the user's own production sequences (E:/2023/ShowFolder3D).

A plan is {kind: [move, ...]}; kinds: intro / chorus / verse / bridge / outro (a part's kind is its name without the
number: ch2 -> chorus, v1 -> verse, br -> bridge). A move is a dict:
  fx      effect name;  st  settings string (may use {k} = the move's running index, {alt} = k % 2,
          {partn} = the part number among its kind, {partalt} = partn % 2)
  when    "span" / "bars" / "bars2" / "beats" / "beats2" / "first" / a word prefix ("river", "babylon", "zion",
          "sing", "song", "wept", "heart") - on the word
  dur     seconds for word / beat moves (default: to the next mark)
  cols    "a" / "b" / "ab" / "ba" / "w" / "aw" / "bw" (the part's colour pair, white) or a tuple of RGB
  z       layer (higher in front);  fade  (in, out) seconds;  only  [n, ...] = only in those numbered parts
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import rob_common as RC  # noqa: E402
from rob_common import HIB, PALM, RIVER, SEA, SUN, VERM, WHITE, times  # noqa: E402

# colour pair per part kind (and per chorus number, so the hooks don't all look alike)
COLS = {"intro": (RIVER, SEA), "verse": (SEA, PALM), "bridge": (SUN, PALM), "outro": (RIVER, WHITE)}
CHORUS_COLS = [(VERM, SUN), (HIB, SEA), (SUN, PALM), (SEA, HIB), (VERM, WHITE), (HIB, SUN)]

PM = "B_CHOICE_BufferStyle=Per Model Default"
WAVE = ("E_CHECKBOX_Mirror_Wave={mir},E_CHOICE_Fill_Colors={fill},E_CHOICE_Wave_Direction={dir},"
        "E_CHOICE_Wave_Type={ty},E_SLIDER_Number_Waves={n},E_SLIDER_Thickness_Percentage={th},"
        "E_SLIDER_Wave_Height={h},E_SLIDER_Wave_YOffset=0,E_TEXTCTRL_Wave_Speed={sp}")
RIPPLE = ("E_CHECKBOX_Ripple3D={d3},E_CHOICE_Ripple_Movement={mv},E_CHOICE_Ripple_Object_To_Draw={obj},"
          "E_SLIDER_Ripple_Thickness={th},E_SLIDER_Ripple_XC=0,E_SLIDER_Ripple_YC=0,E_TEXTCTRL_Ripple_Cycles={cy}")
TENDRIL = ("E_CHOICE_Tendril_Movement={mv},E_TEXTCTRL_Tendril_Dampening=10,E_TEXTCTRL_Tendril_Friction=10,"
           "E_TEXTCTRL_Tendril_Length={ln},E_TEXTCTRL_Tendril_Speed={sp},E_TEXTCTRL_Tendril_Tension=20,"
           "E_TEXTCTRL_Tendril_Thickness={th},E_TEXTCTRL_Tendril_Trails={tr},E_TEXTCTRL_Tendril_TuneMovement=15,"
           "E_TEXTCTRL_Tendril_XOffset=0,E_TEXTCTRL_Tendril_YOffset=0")
KALEIDO = ("E_CHOICE_Kaleidoscope_Type={ty},E_SLIDER_Kaleidoscope_Rotation={rot},E_SLIDER_Kaleidoscope_Size={size},"
           "E_SLIDER_Kaleidoscope_X=50,E_SLIDER_Kaleidoscope_Y=50")
BUTTERFLY = ("E_CHOICE_Butterfly_Colors=Palette,E_CHOICE_Butterfly_Direction={dir},E_SLIDER_Butterfly_Chunks={ch},"
             "E_SLIDER_Butterfly_Skip={skip},E_SLIDER_Butterfly_Speed={sp},E_SLIDER_Butterfly_Style={sty}")
CANDLE = ("E_CHECKBOX_PerNode={pn},E_CHOICE_Candle_Colors=Palette,E_TEXTCTRL_Candle_FlameAgility={ag},"
          "E_TEXTCTRL_Candle_WindBaseline={wb},E_TEXTCTRL_Candle_WindCalmness=2,E_TEXTCTRL_Candle_WindVariability=5")
SPIRO = ("E_SLIDER_Spirograph_R={R},E_SLIDER_Spirograph_d={d},E_SLIDER_Spirograph_r={r},"
         "E_TEXTCTRL_Spirograph_Animate={an},E_TEXTCTRL_Spirograph_Length={ln},E_TEXTCTRL_Spirograph_Speed={sp}")
WARP = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type={ty},E_SLIDER_Warp_Speed={sp},"
        "E_SLIDER_Warp_X=50,E_SLIDER_Warp_Y=50,E_TEXTCTRL_Warp_Speed={sp},E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y=50")
LIGHTNING = ("E_CHECKBOX_ForkedLightning={fork},E_CHOICE_Lightning_Direction={dir},E_SLIDER_Lightning_BOTX=0,"
             "E_SLIDER_Lightning_TopX=0,E_SLIDER_Lightning_TopY=0,E_SLIDER_Number_Bolts={n},"
             "E_SLIDER_Number_Segments={seg}")
ON = "E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b},E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_On_Cycles=1.0"
WASH = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade={hf},E_CHECKBOX_ColorWash_VFade={vf},"
        "E_TEXTCTRL_ColorWash_Cycles=1.0")
CANVAS = "T_CHECKBOX_Canvas=1"


def f(template, **kw):
    """Fill a settings template, leaving {k} / {alt} / {partn} / {partalt} for run_plan."""
    return template.format(k="{k}", alt="{alt}", partn="{partn}", partalt="{partalt}", **kw)


def kind_of(part):
    if part.startswith("ch"):
        return "chorus"
    if part.startswith("v"):
        return "verse"
    if part.startswith("br"):
        return "bridge"
    return part


def cols_of(part):
    if part.startswith("ch"):
        n = int("".join(ch for ch in part if ch.isdigit()) or 1)
        return CHORUS_COLS[(n - 1) % len(CHORUS_COLS)]
    return COLS[kind_of(part)]


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = cols_of(part)
    return {"a": (a,), "b": (b,), "ab": (a, b), "ba": (b, a), "w": (WHITE,), "aw": (a, WHITE),
            "bw": (b, WHITE)}[spec]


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
    seen = {}
    for part, (a, b) in RC.PARTS:
        kind = kind_of(part)
        seen[kind] = seen.get(kind, 0) + 1
        n = seen[kind]
        b = min(b, end)
        if b - a < 0.2:
            continue
        if part == "intro":
            a = max(a, 0.3)
        for move in plan.get(part, plan.get(kind, [])):
            if "only" in move and n not in move["only"]:
                continue
            when = move.get("when", "span")
            if when == "span":
                marks = [(a, b)]
            elif when in ("bars", "bars2", "beats", "beats2", "first"):
                pts = c.bars_in(a, b) if when.startswith("bars") or when == "first" else c.beats_in(a, b)
                if when.endswith("2"):
                    pts = pts[::2]
                pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
                marks = list(zip(pts, pts[1:] + [b]))
                if when == "first":
                    marks = marks[:1]
            else:
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in times(s, when, a, b)]
            for k, (p, q) in enumerate(marks):
                if "dur" in move and when != "span":
                    q = min(q, p + move["dur"])
                if q - p < 0.08:
                    continue
                st = move["st"].format(k=k, alt=k % 2, partn=n, partalt=n % 2)
                add(s, move["fx"], p, q, st, _cols(part, move.get("cols", "ab")), move.get("z", 0),
                    move.get("buf", buf), move.get("fade", (0, 0)))
