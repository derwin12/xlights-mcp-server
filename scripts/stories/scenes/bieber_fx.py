"""Justin Bieber 'Megamix' - native effect moves for the props, written as per-song PLANS.

New mix for this song (user 2026-12-10: "dont simply reuse the ones we have used previously"): Boney M used Wave /
Ripple / Tendril / Kaleidoscope / Butterfly / Candle / Spirograph / Warp / Lightning; the songs before it Strobe /
Shape / Shimmer / Snowflakes / Marquee / Plasma / Meteors / Fireworks / Circles / Fire / Bars / Snowstorm / Liquid.
This one uses Fan, Galaxy, Curtain, Twinkle, Life, Tree and Color Wash sweeps (settings = the user's most-used ones
in E:/2023/ShowFolder3D, radii as % with Scale on), plus On pulses. No Galaxy / Curtain on tree models.

A plan is {key: [move, ...]}; a part looks up its own name first (intro, ch3b), then its song id (hook / wdym / waun /
aatw / bab / bf / stl / outro), then its kind (chorus / verse / bridge). A move is a dict:
  fx      effect name;  st  settings string (may use {k} = the move's running index, {alt} = k % 2,
          {partn} = the part number among its key, {partalt} = partn % 2)
  when    "span" / "bars" / "bars2" / "beats" / "beats2" / "first" / a word prefix ("mean", "where", "world", ...)
  dur     seconds for word / beat moves (default: to the next mark)
  cols    "a" / "b" / "ab" / "ba" / "w" / "aw" / "bw" (the part's colour pair, white) or a tuple of RGB
  z       layer (higher in front);  fade  (in, out) seconds;  only  [n, ...] = only in those numbered parts
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import bieber_common as BC  # noqa: E402
from bieber_common import WHITE, times  # noqa: E402

PM = "B_CHOICE_BufferStyle=Per Model Default"
FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_CHECKBOX_Fan_Scale=1,E_NOTEBOOK_Fan=Position,"
       "E_SLIDER_Fan_Accel=0,E_SLIDER_Fan_Blade_Angle={ang},E_SLIDER_Fan_Blade_Width={bw},E_SLIDER_Fan_CenterX=50,"
       "E_SLIDER_Fan_CenterY={cy},E_SLIDER_Fan_Duration=80,E_SLIDER_Fan_Element_Width=100,"
       "E_SLIDER_Fan_End_Radius={er},E_SLIDER_Fan_Num_Blades={nb},E_SLIDER_Fan_Num_Elements=1,"
       "E_SLIDER_Fan_Revolutions={rv},E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=1")
GALAXY = ("E_CHECKBOX_Galaxy_Blend_Edges=1,E_CHECKBOX_Galaxy_Inward={inw},E_CHECKBOX_Galaxy_Reverse={rev},"
          "E_CHECKBOX_Galaxy_Scale=1,E_NOTEBOOK_Galaxy=End,E_SLIDER_Galaxy_Accel=0,E_SLIDER_Galaxy_CenterX=50,"
          "E_SLIDER_Galaxy_CenterY=50,E_SLIDER_Galaxy_Duration=20,E_SLIDER_Galaxy_End_Radius=110,"
          "E_SLIDER_Galaxy_End_Width={ew},E_SLIDER_Galaxy_Revolutions={rv},E_SLIDER_Galaxy_Start_Angle=0,"
          "E_SLIDER_Galaxy_Start_Radius=1,E_SLIDER_Galaxy_Start_Width=5")
CURTAIN = ("E_CHECKBOX_Curtain_Repeat={rep},E_CHOICE_Curtain_Edge={edge},E_CHOICE_Curtain_Effect={eff},"
           "E_SLIDER_Curtain_Swag={swag},E_TEXTCTRL_Curtain_Speed={sp}")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe={strobe},E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={steps}")
LIFE = "E_SLIDER_Life_Count={n},E_SLIDER_Life_Seed={seed},E_SLIDER_Life_Speed={sp}"
TREE = "E_CHECKBOX_Tree_ShowLights={lights},E_SLIDER_Tree_Branches={br},E_SLIDER_Tree_Speed={sp}"
WASH = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade={hf},E_CHECKBOX_ColorWash_VFade={vf},"
        "E_TEXTCTRL_ColorWash_Cycles={cy}")
ON = "E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b},E_CHECKBOX_On_Shimmer={sh},E_TEXTCTRL_On_Cycles=1.0"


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


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = BC.COLS[part]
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
    for part, (a, b) in BC.PARTS:
        song = BC.SONG[part]
        key = part if part in plan else song if song in plan else kind_of(part)
        moves = plan.get(key, [])
        seen[key] = seen.get(key, 0) + 1
        n = seen[key]
        b = min(b, end)
        if b - a < 0.2:
            continue
        if part == "intro":
            a = max(a, 0.3)
        for move in moves:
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
