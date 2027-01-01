"""Replace the Shader blocks on the mega trees / tree-look matrices with layered native xLights effects (user
2026-12-04, Frozen: "we seem to be favoring certain shaders ... do we always need to use shaders or can you arrive at a
good layering of effects instead?").

    python scripts/replace_shaders.py SEQ.xsq --rows "AAA Mega Super Tree" "AA Mega Tree" "Matrix Garage Left" \
        --story F:/ShowFolderAI/<name>.story.json --sections SongWork/<name>/sections.json [--seed <song>]

Each Shader effect keeps its time span and is refilled with a RECIPE: a base effect on the shader's own layer plus an
accent on a new layer just above it (so the story pictures and the over-shader layers stay on top). The settings are
the user's own most-used mega-tree settings (mined from 368 production sequences: Spirals, Galaxy, Wave, Pinwheel,
Fan, Bars, Ripple, Snowflakes, Twinkle, Meteors, Lightning, Color Wash). The recipe follows the song part of the block
(--sections: verse / pre / chorus / peak / outro); a row never repeats its previous recipe and each row starts the
rotation at its own place (--seed), so no look gets favoured. Shaders are not banned either (user: "we should not
favor one technique over the other, variety is good if it suits the music, mood, song, lyrics"): --shaders names pool
shaders (shader_pool.json) that suit the song, per part - e.g. "verse=Wisps;chorus=Blue Streaks" - each joins that
part's rotation and is used at most once per row. Colours: the colour story's "megatree" role for that
part (base = its two colours, accents in its third / white).
Backs up as .preshader. Run check_xsq_refs.py afterwards.
"""
import argparse
import json
import random
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import palette  # noqa: E402

FADE = "T_TEXTCTRL_Fadein=0.40,T_TEXTCTRL_Fadeout=0.40"
WASH = "E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=1," + FADE
SNOW = "E_CHOICE_Falling=Driving,E_SLIDER_Snowflakes_Count=5,E_SLIDER_Snowflakes_Speed=10,E_SLIDER_Snowflakes_Type=2"
GALAXY = ("E_CHECKBOX_Galaxy_Blend_Edges=1,E_CHECKBOX_Galaxy_Inward=0,E_CHECKBOX_Galaxy_Reverse=0,"
          "E_CHECKBOX_Galaxy_Scale=1,E_NOTEBOOK_Galaxy=Start,E_SLIDER_Galaxy_Accel=0,E_SLIDER_Galaxy_CenterX=50,"
          "E_SLIDER_Galaxy_CenterY=50,E_SLIDER_Galaxy_Duration=20,E_SLIDER_Galaxy_End_Radius=110,"
          "E_SLIDER_Galaxy_End_Width=10,E_SLIDER_Galaxy_Revolutions=450,E_SLIDER_Galaxy_Start_Angle=0,"
          "E_SLIDER_Galaxy_Start_Radius=10,E_SLIDER_Galaxy_Start_Width=5," + FADE)
SPIRALS = ("B_SLIDER_Blur=5,E_CHECKBOX_Spirals_3D={d3},E_CHECKBOX_Spirals_Blend=1,E_CHECKBOX_Spirals_Grow=0,"
           "E_CHECKBOX_Spirals_Shrink=0,E_SLIDER_Spirals_Count={n},E_SLIDER_Spirals_Rotation={rot},"
           "E_SLIDER_Spirals_Thickness={th},E_TEXTCTRL_Spirals_Movement={mv}," + FADE)
WAVE = ("B_SLIDER_Blur=6,E_CHECKBOX_Mirror_Wave=1,E_CHOICE_Fill_Colors=Palette,E_CHOICE_Wave_Direction={dir},"
        "E_CHOICE_Wave_Type=Sine,E_SLIDER_Number_Waves={n},E_SLIDER_Thickness_Percentage={th},"
        "E_SLIDER_Wave_Height={h},E_SLIDER_Wave_YOffset=0,E_TEXTCTRL_Wave_Speed={sp}," + FADE)
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation=1,E_CHOICE_Pinwheel_3D=3D,E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms={arms},"
            "E_SLIDER_Pinwheel_Speed={sp},E_SLIDER_Pinwheel_Thickness=30,E_SLIDER_Pinwheel_Twist={tw}," + FADE)
FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_NOTEBOOK_Fan=Blades,E_SLIDER_Fan_Accel=0,"
       "E_SLIDER_Fan_Blade_Angle=90,E_SLIDER_Fan_Blade_Width=30,E_SLIDER_Fan_CenterX=50,E_SLIDER_Fan_CenterY=0,"
       "E_SLIDER_Fan_Duration=100,E_SLIDER_Fan_Element_Width=100,E_SLIDER_Fan_End_Radius=220,"
       "E_SLIDER_Fan_Num_Blades=3,E_SLIDER_Fan_Num_Elements=1,E_SLIDER_Fan_Revolutions=36,E_SLIDER_Fan_Start_Angle=0,"
       "E_SLIDER_Fan_Start_Radius=1,E_CHECKBOX_Fan_Scale=1," + FADE)
BARS = ("E_CHECKBOX_Bars_3D=1,E_CHECKBOX_Bars_Gradient=1,E_CHECKBOX_Bars_Highlight=0,E_CHOICE_Bars_Direction={dir},"
        "E_SLIDER_Bars_BarCount={n},E_TEXTCTRL_Bars_Cycles={cy}," + FADE)
RIPPLE = ("E_CHECKBOX_Ripple3D=1,E_CHOICE_Ripple_Draw_Style=Old,E_CHOICE_Ripple_Movement={mv},"
          "E_CHOICE_Ripple_Object_To_Draw={obj},E_SLIDER_Ripple_Thickness=3,E_SLIDER_Ripple_XC=0,E_SLIDER_Ripple_YC=0,"
          "E_TEXTCTRL_Ripple_Cycles=1,T_TEXTCTRL_Fadeout=0.10")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps=40," + FADE)
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length=25,E_SLIDER_Meteors_Speed={sp},"
           "E_SLIDER_Meteors_Swirl_Intensity=0," + FADE)
LIGHTNING = ("B_SLIDER_Blur=1,E_CHECKBOX_ForkedLightning=1,E_CHOICE_Lightning_Direction=Down,E_SLIDER_Lightning_BOTX=0,"
             "E_SLIDER_Lightning_TopX=0,E_SLIDER_Lightning_TopY=0,E_SLIDER_Number_Bolts=10,"
             "E_SLIDER_Number_Segments=5,T_CHOICE_LayerMethod=Layered")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_SLIDER_Shockwave_Accel=0,"
         "E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=20,E_SLIDER_Shockwave_End_Radius=120,"
         "E_SLIDER_Shockwave_End_Width=4,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=8")

# a recipe: (name, kinds it suits, base(t0, t1, bars) -> [(name, a, b, settings, colour slot)], accent(...) -> [...])
# colour slots: "base" = the part's two megatree colours, "acc" = its third colour + white, "white"


def r_snowwash(t0, t1, bars, k):
    return ([("Color Wash", t0, t1, WASH, "base")],
            [("Snowflakes", t0, t1, SNOW, "white")])


def r_galaxy(t0, t1, bars, k):
    return ([("Galaxy", t0, t1, GALAXY, "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=8), "acc")])


def r_spirals(t0, t1, bars, k):
    return ([("Spirals", t0, t1, SPIRALS.format(d3=1, n=3, rot=(10, -10)[k % 2], th=30, mv="1.0"), "base")],
            [("Meteors", t0, t1, METEORS.format(n=6, sp=8), "white")])


def r_wave(t0, t1, bars, k):
    return ([("Wave", t0, t1, WAVE.format(dir=("Right to Left", "Left to Right")[k % 2], n=720, th=40, h=60,
                                          sp="8.00"), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=12), "white")])


def r_bars(t0, t1, bars, k):
    return ([("Bars", t0, t1, BARS.format(dir=("up", "down")[k % 2], n=2, cy=max(1, round((t1 - t0) / 8000, 1))),
              "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=8), "white")])


def r_pinwheel(t0, t1, bars, k):
    acc = [("Shockwave", b, b + min(900, b1 - b), SHOCK, "white") for b, b1 in zip(bars, bars[1:])]
    return ([("Pinwheel", t0, t1, PINWHEEL.format(arms=6, sp=10, tw=(40, -40)[k % 2]), "base")], acc)


def r_fan(t0, t1, bars, k):
    acc = [("Ripple", b, b + min(1000, b1 - b), RIPPLE.format(mv="Explode", obj=("Circle", "Star")[i % 2]), "acc")
           for i, (b, b1) in enumerate(zip(bars, bars[1:]))]
    return ([("Fan", t0, t1, FAN.format(rev=k % 2), "base")], acc)


def r_spirals_fast(t0, t1, bars, k):
    return ([("Spirals", t0, t1, SPIRALS.format(d3=0, n=2, rot=(30, -30)[k % 2], th=45, mv="2.0"), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=20), "white")])


def r_storm(t0, t1, bars, k):
    acc = [("Lightning", b, b + min(700, b1 - b), LIGHTNING, "white") for b, b1 in zip(bars, bars[1:])]
    return ([("Wave", t0, t1, WAVE.format(dir="Right to Left", n=1080, th=70, h=90, sp="20.00"), "base")], acc)


def r_dim(t0, t1, bars, k):
    return ([("Color Wash", t0, t1, WASH, "base")],
            [("Meteors", t0, t1, METEORS.format(n=4, sp=4), "acc")])


GARLANDS = ("E_CHOICE_Garlands_Direction={dir},E_SLIDER_Garlands_Spacing={sp},E_SLIDER_Garlands_Type={ty},"
            "E_TEXTCTRL_Garlands_Cycles={cy}," + FADE)
BUTTERFLY = ("E_CHOICE_Butterfly_Colors=Palette,E_CHOICE_Butterfly_Direction={dir},E_SLIDER_Butterfly_Chunks=4,"
             "E_SLIDER_Butterfly_Skip=5,E_SLIDER_Butterfly_Speed={sp},E_SLIDER_Butterfly_Style={st}," + FADE)
PLASMA = ("E_CHOICE_Plasma_Color=Normal,E_SLIDER_Plasma_Line_Density=1,E_SLIDER_Plasma_Style={st},"
          "E_TEXTCTRL_Plasma_Speed={sp}," + FADE)
FIREWORKS = ("E_CHECKBOX_FIRETIMING=0,E_CHECKBOX_Fireworks_Gravity=1,E_CHECKBOX_Fireworks_HoldColour=1,"
             "E_CHECKBOX_Fireworks_UseMusic=0,E_SLIDER_Fireworks_Count=50,E_SLIDER_Fireworks_Explosions={n},"
             "E_SLIDER_Fireworks_Fade=50,E_SLIDER_Fireworks_Velocity=2,E_SLIDER_Fireworks_XLocation=-1,"
             "E_SLIDER_Fireworks_XVelocity=0,E_SLIDER_Fireworks_YLocation=-1,E_SLIDER_Fireworks_YVelocity=0")
METEORS_UP = METEORS.replace("Meteors_Effect=Down", "Meteors_Effect=Up")


def r_garlands(t0, t1, bars, k):
    """Garlands draped down the tree (Christmas decorating), white twinkle over them (no falling snow: user 2026-12-20)."""
    return ([("Garlands", t0, t1, GARLANDS.format(dir=("Down", "Up")[k % 2], sp=12, ty=(1, 3)[k % 2],
                                                  cy=max(1.0, round((t1 - t0) / 6000, 1))), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=8), "white")])


def r_butterfly(t0, t1, bars, k):
    return ([("Butterfly", t0, t1, BUTTERFLY.format(dir=("Reverse", "Normal")[k % 2], sp=30, st=(1, 3)[k % 2]),
              "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=10), "white")])


def r_plasma(t0, t1, bars, k):
    return ([("Plasma", t0, t1, PLASMA.format(st=(1, 2)[k % 2], sp=8), "base")],
            [("Meteors", t0, t1, METEORS_UP.format(n=5, sp=6), "white")])


def r_fireworks(t0, t1, bars, k):
    acc = [("Shockwave", b, b + min(900, b1 - b), SHOCK, "white") for b, b1 in list(zip(bars, bars[1:]))[::2]]
    return ([("Fireworks", t0, t1, FIREWORKS.format(n=12), "base")], acc)


# user 2026-12-10 (Jonas Brothers): "add some variety ... dont simply reuse the ones we have used previously" -
# recipes from effects the earlier songs never used on the trees, settings mined from the user's own sequences
LIQUID = ("E_CHECKBOX_BottomBarrier=1,E_CHECKBOX_Enabled2=1,E_CHECKBOX_Enabled3=0,E_CHECKBOX_Enabled4=0,"
          "E_CHECKBOX_FlowMusic1=0,E_CHECKBOX_HoldColor=1,E_CHECKBOX_LeftBarrier=0,E_CHECKBOX_MixColors=0,"
          "E_CHECKBOX_RightBarrier=0,E_CHECKBOX_TopBarrier=0,E_CHOICE_ParticleType=Elastic,E_NOTEBOOK1=1,"
          "E_TEXTCTRL_Despeckle=0,E_TEXTCTRL_Direction1=270,E_TEXTCTRL_Flow1=60,E_TEXTCTRL_LifeTime=600,"
          "E_TEXTCTRL_Liquid_Gravity=10.0,E_TEXTCTRL_Liquid_SourceSize1=0,E_TEXTCTRL_Size=500,"
          "E_TEXTCTRL_Velocity1=100,E_TEXTCTRL_WarmUpFrames=0,E_TEXTCTRL_X1={x1},E_TEXTCTRL_Y1=100,"
          "E_TEXTCTRL_Direction2=270,E_TEXTCTRL_Flow2=60,E_TEXTCTRL_Velocity2=100,E_TEXTCTRL_X2={x2},"
          "E_TEXTCTRL_Y2=100," + FADE)
LINES = ("E_CHECKBOX_Lines_FadeTrails=1,E_SLIDER_Lines_Objects={n},E_SLIDER_Lines_Segments={seg},"
         "E_SLIDER_Lines_Speed={sp},E_SLIDER_Lines_Thickness=1,E_SLIDER_Lines_Trails=6," + FADE)
CIRCLES = ("E_CHECKBOX_Circles_Bounce=0,E_CHECKBOX_Circles_Bubbles=0,E_CHECKBOX_Circles_Collide=0,"
           "E_CHECKBOX_Circles_Linear_Fade=0,E_CHECKBOX_Circles_Plasma=0,E_CHECKBOX_Circles_Radial=1,"
           "E_CHECKBOX_Circles_Radial_3D={d3},E_CHECKBOX_Circles_Random_m=0,E_SLIDER_Circles_Count={n},"
           "E_SLIDER_Circles_Size=6,E_SLIDER_Circles_Speed={sp}," + FADE)
SNOWSTORM = "E_SLIDER_Snowstorm_Count={n},E_SLIDER_Snowstorm_Length={ln},E_SLIDER_Snowstorm_Speed={sp}," + FADE
STROBE = "E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes={n},E_SLIDER_Strobe_Duration=8,E_SLIDER_Strobe_Type=1"


def r_liquid(t0, t1, bars, k):
    """Coloured liquid pouring down from two points at the top and pooling at the base."""
    return ([("Liquid", t0, t1, LIQUID.format(x1=(30, 20)[k % 2], x2=(70, 80)[k % 2]), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=8), "white")])


def r_lines(t0, t1, bars, k):
    """Bouncing lines with fading trails (a string-art web) under a light twinkle."""
    return ([("Lines", t0, t1, LINES.format(n=(3, 5)[k % 2], seg=(3, 4)[k % 2], sp=(3, 5)[k % 2]), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=8), "white")])


def r_circles(t0, t1, bars, k):
    """Radial rings pulsing out from the middle; a white strobe sparkle on every 2nd bar."""
    acc = [("Strobe", b, b + min(600, b1 - b), STROBE.format(n=6), "white")
           for b, b1 in list(zip(bars, bars[1:]))[1::2]]
    return ([("Circles", t0, t1, CIRCLES.format(d3=k % 2, n=(2, 3)[k % 2], sp=(6, 10)[k % 2]), "base")], acc)


def r_snowstorm(t0, t1, bars, k):
    """A soft snowstorm of comet-tailed flakes in the part's colours, white twinkle over it."""
    return ([("Snowstorm", t0, t1, SNOWSTORM.format(n=(30, 45)[k % 2], ln=(10, 6)[k % 2], sp=(8, 12)[k % 2]),
              "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=10), "white")])


TENDRIL = ("E_CHOICE_Tendril_Movement={mv},E_TEXTCTRL_Tendril_Dampening=10,E_TEXTCTRL_Tendril_Friction=10,"
           "E_TEXTCTRL_Tendril_Length={ln},E_TEXTCTRL_Tendril_Speed={sp},E_TEXTCTRL_Tendril_Tension=20,"
           "E_TEXTCTRL_Tendril_Thickness=2,E_TEXTCTRL_Tendril_Trails={tr},E_TEXTCTRL_Tendril_TuneMovement=15,"
           "E_TEXTCTRL_Tendril_XOffset=0,E_TEXTCTRL_Tendril_YOffset=0," + FADE)
SPIRO = ("E_SLIDER_Spirograph_R={R},E_SLIDER_Spirograph_d={d},E_SLIDER_Spirograph_r={r},"
         "E_TEXTCTRL_Spirograph_Animate={an},E_TEXTCTRL_Spirograph_Length={ln},E_TEXTCTRL_Spirograph_Speed={sp},"
         + FADE)


def r_ripple(t0, t1, bars, k):
    """Water rings: a 3D Ripple circle opening on every bar (rain on a river), a light twinkle over it."""
    base = [("Ripple", b, b1, RIPPLE.format(mv=("Explode", "Implode")[k % 2], obj="Circle"), "base")
            for b, b1 in zip([t0] + [x for x in bars if t0 < x < t1], [x for x in bars if t0 < x < t1] + [t1])
            if b1 - b >= 300]
    return base, [("Twinkle", t0, t1, TWINKLE.format(n=8), "white")]


def r_tendril(t0, t1, bars, k):
    """A tendril winding round the tree (reeds in a current), a second, thinner one in the accent colour."""
    return ([("Tendril", t0, t1, TENDRIL.format(mv=("Horizontal Zig Zag", "Vertical Zig Zag")[k % 2], ln=60,
                                                 sp=(10, 14)[k % 2], tr=1), "base")],
            [("Tendril", t0, t1, TENDRIL.format(mv="Circle", ln=30, sp=8, tr=2), "acc")])


def r_spirograph(t0, t1, bars, k):
    """A turning Spirograph flower (the user's own settings), white twinkle over it."""
    st = (dict(R=63, d=40, r=10, an=-8, ln=25, sp=10), dict(R=100, d=76, r=16, an=-16, ln=18, sp=18))[k % 2]
    return ([("Spirograph", t0, t1, SPIRO.format(**st), "base")],
            [("Twinkle", t0, t1, TWINKLE.format(n=6), "white")])


# snowwash (plain falling snow over a wash) is out of the defaults (user 2026-12-20, Pictures of You: "the simple
# falling snow on the trees is overused from the previous sequences"); it can still be asked for with --extra.
RECIPES = {
    "verse": [r_garlands, r_galaxy, r_spirals, r_wave, r_bars],
    "pre": [r_galaxy, r_wave, r_garlands, r_bars],
    "chorus": [r_pinwheel, r_fan, r_spirals_fast],
    "peak": [r_storm],
    "outro": [r_dim, r_garlands],
    "intro": [r_garlands, r_galaxy],
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--rows", nargs="+", required=True)
    ap.add_argument("--story", required=True)
    ap.add_argument("--sections", required=True)
    ap.add_argument("--seed", default=None)
    ap.add_argument("--avoid", default="", help="recipe names to leave out, e.g. galaxy,pinwheel (user 2026-12-07: "
                    "Galaxy / Pinwheels overused)")
    ap.add_argument("--extra", default="", help='more native recipes per part: "verse=garlands,plasma;chorus=fireworks"')
    ap.add_argument("--shaders", default="", help='pool shaders that suit the song per part: "verse=A,B;chorus=C"')
    a = ap.parse_args()
    story = json.loads(Path(a.story).read_text())
    secs = json.loads(Path(a.sections).read_text())
    shutil.copyfile(a.xsq, a.xsq + ".preshader")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals = r.find("EffectDB"), r.find("ColorPalettes")
    idx, pidx = {}, {}
    for i, e in enumerate(db):
        idx.setdefault(e.text or "", i)
    for i, e in enumerate(pals):
        pidx.setdefault(e.text or "", i)

    def ref(s):
        if s not in idx:
            ET.SubElement(db, "Effect").text = s
            idx[s] = len(db) - 1
        return str(idx[s])

    def pref(cols):
        s = palette(*cols)
        if s not in pidx:
            ET.SubElement(pals, "ColorPalette").text = s
            pidx[s] = len(pals) - 1
        return str(pidx[s])

    def hexrgb(h):
        return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

    def part(t_ms):
        t = t_ms / 1000
        chorus_n = 0
        for s0, s1, kind, _ in secs:
            if s0 <= t < s1:
                if kind == "drive":     # a high-energy non-hook part (sections.json 'drive'): chorus effects
                    return "chorus", chorus_n
                return kind, chorus_n
            if kind == "chorus":
                chorus_n += 1
        return "outro", 0

    def colours(kind, n, slot):
        key = {"chorus": ("chorusA", "chorusB")[n % 2], "intro": "verse"}.get(kind, kind)
        mt = [hexrgb(h) for h in story.get(key, story["verse"])["megatree"]]
        non_white = [c for c in mt if c != (255, 255, 255)] or mt
        if slot == "base":
            return non_white[:2]
        if slot == "acc":
            return [non_white[-1], (255, 255, 255)]
        return [(255, 255, 255)]

    bars_el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == "Bars")
    bars = sorted(int(e.get("startTime")) for e in bars_el.find("EffectLayer"))
    rnd = random.Random(a.seed or Path(a.xsq).stem)
    pool_def = json.loads((Path(__file__).with_name("shader_pool.json")).read_text())["shaders"]
    shader_dir = Path(a.xsq).parent / "Shaders"

    def shader_recipe(name):
        st = (f"E_0FILEPICKERCTRL_IFS={(shader_dir / (name + '.fs')).as_posix()},"
              + pool_def[name]["settings"] + ",T_TEXTCTRL_Fadein=0.5,T_TEXTCTRL_Fadeout=0.5")

        def r_shader(t0, t1, bars, k):
            return [("Shader", t0, t1, st, "base")], []
        r_shader.__name__ = "r_shader " + name
        r_shader.is_shader = True
        return r_shader

    wanted = {}
    for part_spec in filter(None, a.shaders.split(";")):
        kind, names = part_spec.split("=", 1)
        for nm in [x.strip() for x in names.split(",") if x.strip()]:
            if nm not in pool_def or not (shader_dir / (nm + ".fs")).exists():
                print(f"shader {nm!r}: not in shader_pool.json / {shader_dir}")
                continue
            wanted.setdefault(kind.strip(), []).append(nm)
    for ri, row in enumerate(a.rows):
        el = next((e for e in r.find("ElementEffects") if e.get("name") == row), None)
        if el is None:
            print(f"{row}: not in the sequence")
            continue
        avoid = {x.strip() for x in a.avoid.split(",") if x.strip()}
        extra = {}
        for part_ in filter(None, a.extra.split(";")):
            kind_, names_ = part_.split("=")
            extra[kind_.strip()] = [globals()["r_" + x.strip()] for x in names_.split(",") if x.strip()]
        pools = {k: [f for f in list(v) + extra.get(k, []) if f.__name__[2:] not in avoid]
                 + [shader_recipe(nm) for nm in wanted.get(k, [])] for k, v in RECIPES.items()}
        start = {k: rnd.randrange(len(v)) for k, v in pools.items()}
        used = {k: 0 for k in RECIPES}
        last = None
        n = 0
        names = []
        for lay in list(el.findall("EffectLayer")):
            shaders = [e for e in lay.findall("Effect") if e.get("name") == "Shader"]
            if not shaders:
                continue
            accent = ET.Element("EffectLayer")
            el.insert(list(el).index(lay), accent)           # just above the shader layer
            for k, sh in enumerate(sorted(shaders, key=lambda e: int(e.get("startTime")))):
                t0, t1 = int(sh.get("startTime")), int(sh.get("endTime"))
                lay.remove(sh)
                if t1 - t0 < 300:                               # slivers around the story windows: leave dark
                    continue
                kind, cn = part((t0 + t1) // 2)
                pool = pools.get(kind, pools["verse"])
                pick = pool[(start[kind] + used[kind]) % len(pool)]
                if pick is last and len(pool) > 1:
                    used[kind] += 1
                    pick = pool[(start[kind] + used[kind]) % len(pool)]
                used[kind] += 1
                last = pick
                if getattr(pick, "is_shader", False):          # each shader once per row
                    pool.remove(pick)
                bl = [b for b in bars if t0 <= b < t1]
                bl = ([t0] if not bl or bl[0] > t0 + 50 else []) + bl + [t1]
                base, acc = pick(t0, t1, bl, k + ri)
                for layer, items in ((lay, base), (accent, acc)):
                    for name, b0, b1, st, slot in items:
                        if b1 - b0 < 60:
                            continue
                        ET.SubElement(layer, "Effect", {"ref": ref(st), "name": name, "startTime": str(b0),
                                                        "endTime": str(b1),
                                                        "palette": pref(colours(kind, cn, slot))})
                        n += 1
                names.append(f"{t0 / 1000:.1f} {kind}:{pick.__name__[2:]}")
            # keep the layers' effects in time order
            for L in (lay, accent):
                eff = sorted(L.findall("Effect"), key=lambda e: int(e.get("startTime")))
                for e in list(L):
                    L.remove(e)
                L.extend(eff)
        print(f"{row}: {n} effects replace the shaders - " + ", ".join(names))
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
