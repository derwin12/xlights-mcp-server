"""Jonas Brothers 'Coming Home This Christmas' - native effect moves for the props, written as per-part PLANS.

User 2026-12-10: "be sure to add some variety to the effects .. dont simply reuse the ones we have used previously"
and "use minimal shaders". Earlier songs' prop scripts were Spirals / Fill / SingleStrand / Morph / Shockwave /
Pinwheel / Garlands copies; these plans use effects those scripts never used - Fire, Marquee, Strobe, Shape, Circles,
Plasma, Liquid, Lines, Snowflakes, Snowstorm, Kaleidoscope, Shimmer, Fireworks, Meteors Up - with settings mined from
the user's own production sequences (E:/2023/ShowFolder3D).

A plan is {part: [move, ...]} (parts from chx_common.PARTS); a move is a dict:
  fx      effect name;  st  settings string (may use {k} = the move's running index, {alt} = k % 2)
  when    "span" (the whole part) / "bars" / "bars2" (every 2 bars) / "beats" / "beats2" / "home" / "coming" /
          "christmas" (on the word) / "first" (the part's first bar only)
  dur     seconds for word / beat moves (default: to the next mark)
  cols    "a" / "b" / "ab" / "ba" / "w" / "aw" (the part's colour pair, white) or a tuple of RGB
  z       layer (higher in front);  fade  (in, out) seconds
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from chx_common import BRASS, CAMEL, PARTS, PEPPER, PINE, SRED, TRAIN, WHITE, times  # noqa: E402

COLS = {"intro": (TRAIN, WHITE), "verse": (TRAIN, CAMEL), "pre": (PINE, BRASS), "ch1": (PEPPER, PINE),
        "ch2": (SRED, BRASS), "sax": (BRASS, SRED), "ch3": (BRASS, TRAIN), "outro": (TRAIN, WHITE)}

PM = "B_CHOICE_BufferStyle=Per Model Default"
FIRE = "E_CHECKBOX_Fire_GrowWithMusic=0,E_CHOICE_Fire_Location={loc},E_SLIDER_Fire_Height={h},E_SLIDER_Fire_HueShift={hue},E_TEXTCTRL_Fire_GrowthCycles=0.0"
MARQUEE = ("E_CHECKBOX_Marquee_PixelOffsets=0,E_CHECKBOX_Marquee_Reverse={alt},E_CHECKBOX_Marquee_WrapX=0,"
           "E_NOTEBOOK_Marquee=Settings,E_SLIDER_MarqueeXC=0,E_SLIDER_MarqueeYC=0,E_SLIDER_Marquee_Band_Size={band},"
           "E_SLIDER_Marquee_ScaleX=100,E_SLIDER_Marquee_ScaleY=100,E_SLIDER_Marquee_Skip_Size={skip},"
           "E_SLIDER_Marquee_Speed={sp},E_SLIDER_Marquee_Stagger=0,E_SLIDER_Marquee_Start=0,"
           "E_SLIDER_Marquee_Thickness={th}")
STROBE = "E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes={n},E_SLIDER_Strobe_Duration={d},E_SLIDER_Strobe_Type=1"
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
         "E_CHECKBOX_Shape_RandomInitial=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHECKBOX_Shapes_RandomMovement=0,E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,"
         "E_SLIDER_Shape_CentreY={cy},E_SLIDER_Shape_Growth={g},E_SLIDER_Shape_Lifetime={life},"
         "E_SLIDER_Shape_Rotation=0,E_SLIDER_Shape_StartSize={size},E_SLIDER_Shape_Thickness={th},"
         "E_SLIDER_Shapes_Direction=90,E_SLIDER_Shapes_Velocity=0,E_TEXTCTRL_Shape_Count={n},"
         "E_TEXTCTRL_Shapes_Direction=90,E_TEXTCTRL_Shapes_Velocity=0")
CIRCLES = ("E_CHECKBOX_Circles_Bounce={bounce},E_CHECKBOX_Circles_Bubbles={bub},E_CHECKBOX_Circles_Collide=0,"
           "E_CHECKBOX_Circles_Linear_Fade=0,E_CHECKBOX_Circles_Plasma=0,E_CHECKBOX_Circles_Radial={rad},"
           "E_CHECKBOX_Circles_Radial_3D=0,E_CHECKBOX_Circles_Random_m=0,E_SLIDER_Circles_Count={n},"
           "E_SLIDER_Circles_Size={size},E_SLIDER_Circles_Speed={sp}")
PLASMA = "E_CHOICE_Plasma_Color=Normal,E_SLIDER_Plasma_Line_Density={dens},E_SLIDER_Plasma_Style={sty},E_TEXTCTRL_Plasma_Speed={sp}"
SNOWFLAKES = "E_CHOICE_Falling={fall},E_SLIDER_Snowflakes_Count={n},E_SLIDER_Snowflakes_Speed={sp},E_SLIDER_Snowflakes_Type={ty}"
SNOWSTORM = "E_SLIDER_Snowstorm_Count={n},E_SLIDER_Snowstorm_Length={ln},E_SLIDER_Snowstorm_Speed={sp}"
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={dir},E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length={ln},E_SLIDER_Meteors_Speed={sp},"
           "E_SLIDER_Meteors_Swirl_Intensity=0")
BARS = ("E_CHECKBOX_Bars_3D={d3},E_CHECKBOX_Bars_Gradient={grad},E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Colors=Palette,"
        "E_CHOICE_Bars_Direction={dir},E_SLIDER_Bars_BarCount={n},E_TEXTCTRL_Bars_Center=0,E_TEXTCTRL_Bars_Cycles={cy}")
SHIMMER = "E_CHECKBOX_PRE_2017_7=0,E_CHECKBOX_Shimmer_Use_All_Colors=1,E_SLIDER_Shimmer_Duty_Factor=50,E_TEXTCTRL_Shimmer_Cycles={cy}"
FIREWORKS = ("E_CHECKBOX_FIRETIMING=0,E_CHECKBOX_Fireworks_Gravity=1,E_CHECKBOX_Fireworks_HoldColour=1,"
             "E_CHECKBOX_Fireworks_UseMusic=0,E_SLIDER_Fireworks_Count={n},E_SLIDER_Fireworks_Explosions={ex},"
             "E_SLIDER_Fireworks_Fade=50,E_SLIDER_Fireworks_Velocity=2,E_SLIDER_Fireworks_XLocation=-1,"
             "E_SLIDER_Fireworks_XVelocity=0,E_SLIDER_Fireworks_YLocation=-1,E_SLIDER_Fireworks_YVelocity=0")
LIQUID = ("E_CHECKBOX_BottomBarrier=1,E_CHECKBOX_Enabled2=0,E_CHECKBOX_Enabled3=0,E_CHECKBOX_Enabled4=0,"
          "E_CHECKBOX_FlowMusic1=0,E_CHECKBOX_HoldColor=1,E_CHECKBOX_LeftBarrier=0,E_CHECKBOX_MixColors=0,"
          "E_CHECKBOX_RightBarrier=0,E_CHECKBOX_TopBarrier=0,E_CHOICE_ParticleType=Elastic,E_NOTEBOOK1=1,"
          "E_TEXTCTRL_Despeckle=0,E_TEXTCTRL_Direction1=270,E_TEXTCTRL_Flow1=100,E_TEXTCTRL_LifeTime=1000,"
          "E_TEXTCTRL_Liquid_Gravity=10.0,E_TEXTCTRL_Liquid_SourceSize1=0,E_TEXTCTRL_Size=500,"
          "E_TEXTCTRL_Velocity1=100,E_TEXTCTRL_WarmUpFrames=0,E_TEXTCTRL_X1=50,E_TEXTCTRL_Y1=100")
WASH = "E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0,E_TEXTCTRL_ColorWash_Cycles=1.0"
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={st}")


def f(template, **kw):
    """Fill a settings template, leaving {k} / {alt} for run_plan."""
    return template.format(k="{k}", alt="{alt}", **kw)


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = COLS[part]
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
    for part, (a, b) in PARTS:
        b = min(b, end)
        if part == "intro":
            a = max(a, 0.3)
        for move in plan.get(part, []):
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
                st = move["st"].format(k=k, alt=k % 2)
                add(s, move["fx"], p, q, st, _cols(part, move.get("cols", "ab")), move.get("z", 0),
                    move.get("buf", buf), move.get("fade", (0, 0)))
