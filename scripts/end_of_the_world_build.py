"""SIENNA SPIRO - The End Of The World: prop effects for MyShowFolder on top of create_base_sequence's timing tracks.

    python scripts/end_of_the_world_build.py ANALYSIS.json SEQ.xsq

Look, from the video: a moonlit round stage on a midnight-blue backdrop. Verses blue / violet / teal with a different
hue per prop, title lines add rose, the key change brings gold, the last swell is moon white + gold. Slow moves, soft fades.
"""
import bisect
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import RADIO_TEXT, Seq, palette_text  # noqa: E402

an, OUT = json.load(open(sys.argv[1])), Path(sys.argv[2])
q = lambda t: int(round(t * 1000 / 25)) * 25
END = 169500
B = [q(x) for x in an["beats"]["downbeat_times"]]
BEATS = [q(x) for x in an["beats"]["beat_times"]]
# bar index -> section (from the phrase times and the harmony; bar 50 = key change)
SEC = [(0, "intro", "Intro"), (2, "v1", "Verse 1"), (9, "h1", "Title line 1"), (14, "v2", "Verse 2"),
       (21, "h2", "Title line 2"), (26, "br", "Bridge"), (38, "v3", "Verse 3"), (45, "h3", "Title line 3"),
       (50, "key", "Key change - strings"), (56, "h4", "Title line 4"), (60, "hush", "Hush"),
       (64, "swell", "Swell"), (68, "outro", "Outro")]
ST = [0] + [B[i] for i, _, _ in SEC[1:]] + [END]
SPAN = {k: (ST[n], ST[n + 1]) for n, (_, k, _) in enumerate(SEC)}


def sec(t):
    return SEC[bisect.bisect_right(ST, t) - 1][1] if t < END else "outro"


NAVY, BLUE, SLATE, MOON, SILVER = "#0818A0", "#1040FF", "#4078D8", "#F0F4FF", "#90B0F0"
VIOLET, LAV, TEAL, AQUA = "#5818D0", "#A070FF", "#008C90", "#20C8D8"
ROSE, BLUSH, GOLD, AMBER = "#E02868", "#FF80A0", "#FFB830", "#FF8010"
MOOD = dict(intro="dim", v1="v1", h1="hook", v2="v2", h2="hook2", br="bridge", v3="v3", h3="hook", key="gold", h4="gold2",
            hush="dim", swell="finale", outro="out")
C = {  # outline          trees            arches           stars            ice              flood
    "dim":    [(SLATE, NAVY),   (NAVY, VIOLET), (TEAL, NAVY),  (MOON, SILVER), (SILVER, BLUE),  (NAVY, VIOLET)],
    "v1":     [(BLUE, SILVER),  (VIOLET, LAV),  (TEAL, AQUA),  (MOON, SILVER), (SILVER, BLUE),  (NAVY, VIOLET)],
    "hook":   [(MOON, SLATE),   (ROSE, VIOLET), (LAV, BLUE),   (MOON, BLUSH),  (AQUA, SILVER),  (VIOLET, ROSE)],
    "v2":     [(LAV, VIOLET),   (TEAL, BLUE),   (SLATE, MOON), (MOON, GOLD),   (SILVER, LAV),   (BLUE, TEAL)],
    "hook2":  [(BLUSH, VIOLET), (BLUE, MOON),   (ROSE, LAV),   (MOON, AQUA),   (SILVER, BLUE),  (ROSE, NAVY)],
    "bridge": [(AQUA, BLUE),    (LAV, ROSE),    (BLUE, MOON),  (MOON, BLUSH),  (LAV, SILVER),   (TEAL, VIOLET)],
    "v3":     [(SLATE, MOON),   (BLUE, VIOLET), (ROSE, BLUSH), (SILVER, MOON), (AQUA, BLUE),    (ROSE, "#400818")],
    "gold":   [(GOLD, MOON),    (VIOLET, GOLD), (AMBER, ROSE), (MOON, GOLD),   (MOON, SILVER),  (AMBER, VIOLET)],
    "gold2":  [(MOON, BLUE),    (GOLD, ROSE),   (LAV, MOON),   (GOLD, MOON),   (AQUA, MOON),    (VIOLET, AMBER)],
    "finale": [(MOON, GOLD),    (GOLD, BLUSH),  (AQUA, MOON),  (MOON, GOLD),   (MOON, LAV),     (GOLD, BLUE)],
    "out":    [(SLATE, NAVY),   (VIOLET, NAVY), (TEAL, BLUE),  (MOON, SILVER), (SILVER, SLATE), (NAVY, VIOLET)],
}
RI = dict(outline=0, trees=1, arches=2, stars=3, ice=4, flood=5)
HOT, QUIET = {"h1", "h2", "h3", "key", "h4", "swell"}, {"intro", "hush", "outro"}


def cols(role, t):
    return C[MOOD[sec(t)]][RI[role]]


sq = Seq(OUT)
_p = {}


def pal(cs, br=100):
    k = (tuple(cs), int(br))
    if k not in _p:
        ET.SubElement(sq.pals, "ColorPalette").text = palette_text(*cs, brightness=int(br))
        _p[k] = len(sq.pals) - 1
    return _p[k]


def put(row, layer, name, s, e, st, cs, br=100, fi=0.4, fo=0.4):
    s, e = int(s), int(min(e, END))
    if e - s < 100:
        return
    d = (e - s) / 1000
    st = ",".join(sorted([x for x in st.split(",") if x] + [f"T_TEXTCTRL_Fadein={min(fi, d * .45):.2f}",
                                                             f"T_TEXTCTRL_Fadeout={min(fo, d * .45):.2f}"]))
    el = sq.layers(row)
    while len(el.findall("EffectLayer")) <= layer:
        ET.SubElement(el, "EffectLayer")
    ET.SubElement(el.findall("EffectLayer")[layer], "Effect", {
        "name": name, "startTime": str(s), "endTime": str(e), "ref": str(sq.ref(st)), "palette": str(pal(cs, br))})


# ---- effect settings
def on(a=100, b=100):
    return f"E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b}"


def chase(d, n=1, mix=45, rot=1.0, fade="Head and Tail"):
    return ("B_CHOICE_BufferStyle=Per Model Single Line,E_CHECKBOX_Chase_Group_All=0,"
            f"E_CHOICE_Chase_Type1={d},E_CHOICE_Fade_Type={fade},E_CHOICE_SingleStrand_Colors=Palette,"
            f"E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1={mix},E_SLIDER_Number_Chases={n},"
            f"E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations={rot}")


def twinkle(n=6, steps=80):
    return ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
            f"E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={steps}")


def spiral(n=2, rot=30, th=45, mv=0.5, d3=0):
    return (f"E_CHECKBOX_Spirals_3D={d3},E_CHECKBOX_Spirals_Blend=1,E_CHECKBOX_Spirals_Grow=0,E_CHECKBOX_Spirals_Shrink=0,"
            f"E_SLIDER_Spirals_Count={n},E_SLIDER_Spirals_Rotation={rot},E_SLIDER_Spirals_Thickness={th},E_TEXTCTRL_Spirals_Movement={mv}")


def wave(d="Right to Left", h=60, n=1.0, th=30, y=0, sp=8):
    return (f"E_CHECKBOX_Mirror_Wave=0,E_CHOICE_Wave_Direction={d},E_CHOICE_Wave_Type=Sine,E_SLIDER_Thickness_Percentage={th},"
            f"E_SLIDER_Wave_Height={h},E_SLIDER_Wave_YOffset={y},E_TEXTCTRL_Number_Waves={n:.2f},E_TEXTCTRL_Wave_Speed={sp:.2f}")


def ripple(mv="Explode", th=6, cyc=1):
    return (f"E_CHECKBOX_Ripple3D=0,E_CHOICE_Ripple_Draw_Style=Old,E_CHOICE_Ripple_Movement={mv},E_CHOICE_Ripple_Object_To_Draw=Circle,"
            f"E_SLIDER_Ripple_Thickness={th},E_SLIDER_Ripple_XC=0,E_SLIDER_Ripple_YC=0,E_TEXTCTRL_Ripple_Cycles={cyc}")


def shock(r0=1, r1=110, w0=5, w1=45, style="Default"):
    return (f"B_CHOICE_BufferStyle={style},E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,"
            "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_Cycles=1,"
            f"E_SLIDER_Shockwave_End_Radius={r1},E_SLIDER_Shockwave_End_Width={w1},E_SLIDER_Shockwave_Start_Radius={r0},"
            f"E_SLIDER_Shockwave_Start_Width={w0}")


def bars(d="up", n=1, cyc=1.0):
    return ("E_CHECKBOX_Bars_3D=0,E_CHECKBOX_Bars_Gradient=1,E_CHECKBOX_Bars_Highlight=0,"
            f"E_CHOICE_Bars_Direction={d},E_SLIDER_Bars_BarCount={n},E_TEXTCTRL_Bars_Cycles={cyc}")


def butterfly(st=1, sp=6):
    return ("E_CHOICE_Butterfly_Colors=Palette,E_CHOICE_Butterfly_Direction=Normal,E_SLIDER_Butterfly_Chunks=1,"
            f"E_SLIDER_Butterfly_Skip=2,E_SLIDER_Butterfly_Speed={sp},E_SLIDER_Butterfly_Style={st}")


def morph(up=True, ln=25):
    a, b = (0, 100) if up else (100, 0)
    return ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,"
            f"E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=60,E_SLIDER_MorphEndLength={ln},E_SLIDER_MorphStartLength={ln},"
            f"E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1={a},E_SLIDER_Morph_Start_Y2={a},"
            f"E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,E_SLIDER_Morph_End_Y1={b},E_SLIDER_Morph_End_Y2={b},"
            "E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0")


def snow(n=5, sp=8):
    return f"E_CHOICE_Snowflakes_Falling=Driving,E_SLIDER_Snowflakes_Count={n},E_SLIDER_Snowflakes_Speed={sp},E_SLIDER_Snowflakes_Type=1"


def meteors(n=8, ln=30, sp=8, d="Down"):
    return (f"E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={d},E_CHOICE_Meteors_Type=Palette,E_SLIDER_Meteors_Count={n},"
            f"E_SLIDER_Meteors_Length={ln},E_SLIDER_Meteors_Speed={sp},E_SLIDER_Meteors_Swirl_Intensity=0")


WASH = "E_CHECKBOX_ColorWash_CircularPalette=1,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0,E_TEXTCTRL_ColorWash_Cycles=1.0"

# ---- the bar grid
grid = [0] + B[1:] + [END]          # bar 0 starts at 0 so the intro is covered
N = len(grid) - 1


def bar(i):
    return grid[i], grid[i + 1]


def blocks(n):
    """n-bar blocks that never cross a section boundary and leave no one-bar scraps."""
    for (a, k, _), nx in zip(SEC, [x[0] for x in SEC[1:]] + [N]):
        i = a
        while i < nx:
            j = min(i + n, nx)
            if nx - j == 1 and n > 1:
                j = nx
            yield k, i, j, grid[i], grid[j]
            i = j


def glow(rows, role, br=28, flip=False, layer=3):
    """A slow dim wash under a row for the whole song: no prop sits dark while it rests."""
    for r in rows:
        for k, (a, b) in SPAN.items():
            c = cols(role, a)
            put(r, layer, "Color Wash", a, b, WASH, c[::-1] if flip else c, br * (0.7 if k in QUIET else 1), 0.8, 0.8)


D = ["Left-Right", "From Middle", "Right-Left", "Bounce from Left", "To Middle", "Bounce from Left"]

# ---- house lines: horizontals and verticals trade, the chase type changes with each block
H, V, UP, RAIL = "Group - House Horizontals", "Group - House Verticals", "Eaves - Upper - C9 Lights", "Group - Railings"
glow([H, UP], "outline", 55)
glow([V, RAIL], "outline", 50, True)
for n, (k, i, j, a, b) in enumerate(blocks(2)):
    c = cols("outline", a)
    if k in QUIET:
        put(UP, 1, "Twinkle", a, b, twinkle(5, 90), c[:1], 70, 0.8, 0.8)
    elif k in HOT:
        for m in range(i, j):
            x, y = bar(m)
            put((H, V)[m % 2 == 0], 1, "SingleStrand", x, y, chase(D[(n + m) % 5], 1, 55), c, 100, 0.3, 0.5)
            put(UP, 1, "SingleStrand", x, y, chase("From Middle" if m % 2 else "To Middle", 1, 50), c[::-1], 100, 0.3, 0.5)
            put(RAIL, 1, "SingleStrand", x, y, chase("Left-Right" if m % 2 else "Right-Left", 1, 50), c, 100, 0.3, 0.5)
    else:
        put(H if n % 2 else UP, 1, "SingleStrand", a, b, chase(D[n % 6], 1, 35), c, 90, 0.6, 0.8)
        put(RAIL if n % 2 else V, 1, "SingleStrand", a, b, chase(D[(n + 2) % 6], 1, 35), c[::-1], 90, 0.6, 0.8)

# ---- icicles: slow tears, heavier in the title lines
for k, i, j, a, b in blocks(4):
    name, st = (("Twinkle", twinkle(4, 100)) if k in QUIET else ("Meteors", meteors(14, 35, 10)) if k in HOT
                else ("Snowflakes", snow(6, 10)) if k == "br" else ("Meteors", meteors(5, 30, 6)))
    put("Eaves - Icicles", 0, name, a, b, st, cols("ice", a), 80 if k in QUIET else 95, .6, .8)

# ---- mega trees: a different move on each, with swapped colours
for r, fl in (("AAA Mega Super Tree", False), ("AA Mega Tree", True)):
    for k, i, j, a, b in blocks(4):
        c, s = cols("trees", a), cols("stars", a)
        c = c[::-1] if fl else c
        name, st = {
            "v1": ("Wave", wave("Left to Right" if fl else "Right to Left", 70, 1.0, 45, 0, 6)),       # the sea
            "v2": ("Twinkle", twinkle(9, 90)),                                                          # the stars
            "v3": ("Butterfly", butterfly(1, 5)), "br": ("Spirals", spiral(3, -25 if fl else 25, 50, 0.6)),
            "h1": ("Butterfly", butterfly(1, 8)), "h2": ("Bars", bars("down" if fl else "up", 2, 1.0)),
            "h3": ("Spirals", spiral(2, -35 if fl else 35, 55, 0.8)), "key": ("Spirals", spiral(4, -40 if fl else 40, 45, 1.2, 1)),
            "h4": ("Wave", wave("Left to Right" if fl else "Right to Left", 85, 1.5, 60, 0, 9)),
            "swell": ("Spirals", spiral(2, 60 if fl else -60, 40, 1.5, 1))}.get(k, ("Twinkle", twinkle(5, 100)))
        put(r, 1, name, a, b, st, s if name == "Twinkle" else c, 70 if k in QUIET else 90, 0.8, 0.8)
        put(r, 2, "Color Wash", a, b, WASH, c, 55 if k in HOT else 24 if k in QUIET else 38, 0.8, 0.8)
        if k in HOT or k == "br":                       # a moon ring or a slow sweep every other bar
            for m in range(i, j):
                if (m + fl) % 2 == 0:
                    x, y = bar(m)
                    if k in ("br", "h2"):
                        put(r, 0, "Morph", x, y, morph(not fl, 18), s, 90, .4, .7)
                    else:
                        put(r, 0, "Shockwave", x, y, shock(1, 120, 5, 30), s, 90, .2, .8)

# ---- mega stars and the other tree stars
for k, i, j, a, b in blocks(2):
    c = cols("stars", a)
    put("Group - Mega Stars", 1, "Color Wash", a, b, WASH, cols("trees", a), 35, .6, .6)
    if k in HOT:
        for m in range(i, j):
            x, y = bar(m)
            put("Group - Mega Stars", 0, "Shockwave", x, y, shock(1, 110, 10, 40, "Per Model Default"), c, 100, .15, .9)
    else:
        put("Group - Mega Stars", 0, "Twinkle", a, b, twinkle(7, 80), c, 90, .7, .7)


def turn_star(r, x, y, mine, k):
    if mine and k not in QUIET:
        put(r, 0, "On", x, y, on(100, 25), cols("stars", x)[:1], 100, .3, .6)
    else:
        put(r, 0, "Twinkle", x, y, twinkle(8, 70), cols("stars" if mine else "trees", x), 55, .3, .6)


for n, r in enumerate(["Lg Star - 01", "Lg Star - 02", "Md Star - 02", "Md Star - 01", "PixTree-1-Star", "PixTree-2-Star", "PixTree-3-Star"]):
    for m in range(N):
        turn_star(r, *bar(m), (m + n) % 2 == 0, sec(grid[m]))

# ---- arches
GA = "Group - Arches"
glow([GA], "arches", 40, layer=1)
for n, (k, i, j, a, b) in enumerate(blocks(2)):
    c = cols("arches", a)
    if k in QUIET:
        put(GA, 0, "Twinkle", a, b, twinkle(5, 90), c, 60, .8, .8)
        continue
    for m in range(i, j):
        x, y = bar(m)
        if k in HOT:
            put(GA, 0, "SingleStrand", x, y, chase(D[m % 5], 1, 55), c if m % 2 else c[::-1], 100, .25, .5)
        else:
            put(GA, 0, "SingleStrand", x, y, chase(("Left-Right", "Right-Left", "Bounce from Left")[(n + m) % 3], 1, 35), c, 90, .5, .7)

# ---- flat trees in neighbour pairs (1+2, 3+4, 5+6) pass one move along
for t in range(1, 7):
    p, r = (t - 1) // 2, f"FlatTree-{t}"
    glow([r], "trees", 24, layer=1)
    for m in range(N):
        x, y = bar(m)
        k, c = sec(x), cols("trees", x)
        turn = m % 3 == p or (k in HOT and (m + 1) % 3 == p)
        turn_star(f"FlatTreeStar-{t}", x, y, turn, k)
        if turn and k not in QUIET:
            mv = [("Morph", morph(True, 30)), ("Spirals", spiral(2, 20 if t % 2 else -20, 40, .7)), ("Bars", bars("up", 1, 1.0))]
            name, st = mv[{"v1": 0, "v2": 1, "v3": 2, "br": 1}.get(k, (m // 3) % 3)]
            put(r, 0, name, x, y, st, c if t % 2 else c[::-1], 100, .4, .7)

# ---- pixel trees, mini trees, spiral trees: slow climbs
for n, r in enumerate(["PixTree-1", "PixTree-2", "PixTree-3", "Lg 360 Mini Tree Coro - 01L", "Lg 360 Mini Tree Coro - 02R",
                       "Md 360 Mini Tree Coro - 01L", "Md 360 Mini Tree Coro - 02R"]):
    for g, (k, i, j, a, b) in enumerate(blocks(4)):
        c = cols(("arches", "trees")[n % 2], a)
        put(r, 1, "Color Wash", a, b, WASH, c, 24, .8, .8)
        if k in QUIET:
            put(r, 0, "Twinkle", a, b, twinkle(6, 90), cols("stars", a), 65, .8, .8)
        else:
            name, st = [("Spirals", spiral(2, 30 if n % 2 else -30, 35, .8)), ("Wave", wave(h=60, n=1, th=35, sp=7)),
                        ("Butterfly", butterfly(2, 5)), ("Meteors", meteors(8, 35, 7, "Up"))][(g + n) % 4]
            put(r, 0, name, a, b, st, c, 100 if k in HOT else 85, .7, .7)
ST_ROW = "Group - Spiral Trees"
glow([ST_ROW], "arches", 26, True, layer=1)
for n, (k, i, j, a, b) in enumerate(blocks(2)):
    if k not in QUIET:
        put(ST_ROW, 0, "SingleStrand", a, b, chase(D[(n + 3) % 5], 1, 40, 2.0 if k in HOT else 1.0), cols("arches", a)[::-1], 90, .6, .7)

# ---- pixel forest: the sea in verse 1, snow and rings later
for k, i, j, a, b in blocks(4):
    c = tuple({NAVY: BLUE}.get(x, x) for x in cols("ice" if k == "v3" else "flood", a))
    put("Group - PixStakes", 1, "Color Wash", a, b, WASH, c, 22, .8, .8)
    name, st = {"v1": ("Wave", wave("Left to Right", 55, 1.5, 35, -10, 6)), "v2": ("Twinkle", twinkle(8, 90)), "v3": ("Snowflakes", snow(8, 8)),
                "br": ("Butterfly", butterfly(1, 5)), "h1": ("Ripple", ripple("Explode", 8, 4)), "h2": ("Bars", bars("H-expand", 2, 2.0)),
                "h3": ("Meteors", meteors(18, 30, 9)), "key": ("Morph", morph(True, 30)), "h4": ("Ripple", ripple("Implode", 8, 4)),
                "swell": ("Spirals", spiral(3, 30, 40, 1.5))}.get(k, ("Twinkle", twinkle(4, 100)))
    put("Group - PixStakes", 0, name, a, b, st, cols("stars", a) if name == "Twinkle" else c, 65 if k in QUIET else 95, .8, .8)

# ---- pixie poles and spheres
for n, (k, i, j, a, b) in enumerate(blocks(2)):
    c = cols("ice", a)
    name, st = ("Twinkle", twinkle(5, 100)) if k in QUIET else [
        ("Spirals", spiral(2, 30, 40, 1.0)), ("SingleStrand", chase("Left-Right", 2, 40)), ("Morph", morph(True, 35)),
        ("SingleStrand", chase("Bounce from Left", 1, 40))][n % 4]
    put("Group - Pixie Poles", 0, name, a, b, st, c, 65 if k in QUIET else 95, .6, .7)
    for s in range(1, 7):
        put(f"Sphere {s}", 1, "Color Wash", a, b, WASH, cols("flood", a) if s % 2 else c, 35, .7, .7)
        if k not in QUIET:
            x, y = bar(i + (s - 1) % (j - i))
            put(f"Sphere {s}", 0, "Shockwave", x, y, shock(), cols("stars", x), 95, .3, .9)

# ---- cubes, presents, canes, 3D star: a move per section, pairs taking turns over a soft two-tone glow
# (user 2026-12-26: one On ramp per bar all song was "repeating on effects")
MOVES = {
    "cube": dict(v1=("Spirals", spiral(1, 20, 50, 1.0)), h1=("Bars", bars("up", 1, 2.0)), v2=("Butterfly", butterfly(1, 5)),
                 h2=("Spirals", spiral(2, -30, 40, 1.5)), br=("Wave", wave("Left to Right", 80, 1.0, 45, 0, 6)), v3=("Ripple", ripple("Implode", 14, 3)),
                 h3=("Bars", bars("down", 1, 2.0)), key=("Spirals", spiral(3, 40, 35, 2.0)), h4=("Ripple", ripple("Explode", 14, 4)),
                 swell=("Bars", bars("expand", 1, 3.0))),
    "gift": dict(v1=("Morph", morph(True, 40)), h1=("Butterfly", butterfly(2, 6)), v2=("Bars", bars("expand", 1, 1.5)),
                 h2=("Morph", morph(False, 40)), br=("Spirals", spiral(1, -20, 50, 1.0)), v3=("Bars", bars("compress", 1, 1.5)),
                 h3=("Ripple", ripple("Explode", 14, 3)), key=("Bars", bars("up", 1, 3.0)), h4=("Butterfly", butterfly(3, 6)),
                 swell=("Spirals", spiral(2, 30, 40, 2.0))),
    "cane": dict(v1=("SingleStrand", chase("Left-Right", 1, 40, 2.0)), h1=("SingleStrand", chase("Bounce from Left", 1, 35, 2.0)),
                 v2=("SingleStrand", chase("Right-Left", 1, 40, 2.0)), h2=("SingleStrand", chase("From Middle", 1, 45, 3.0)),
                 br=("Bars", bars("up", 2, 2.0)), v3=("SingleStrand", chase("To Middle", 1, 45, 2.0)),
                 h3=("SingleStrand", chase("Left-Right", 2, 30, 3.0)), key=("Bars", bars("up", 2, 4.0)),
                 h4=("SingleStrand", chase("From Middle", 1, 45, 3.0)), swell=("SingleStrand", chase("Bounce from Left", 1, 40, 3.0)))}
for kind, names, pair, role in (("cube", [f"3D Cube-{x}" for x in range(1, 5)], (0, 0, 1, 1), "arches"),
                                ("gift", [f"MediumPresent-{x}" for x in range(1, 5)], (1, 1, 0, 0), "trees"),
                                ("cane", [f"Cane-{x}" for x in range(1, 5)], (0, 1, 0, 1), "outline")):
    for g, r in zip(pair, names):
        for k, i, j, a, b in blocks(100):                       # the glow: one wash per section, colours swapped by pair
            c = cols(role, a)
            put(r, 2, "Color Wash", a, b, WASH, c if g else c[::-1], 30 if k in QUIET else 45, .8, .8)
        for n, (k, i, j, a, b) in enumerate(blocks(4)):
            if (n + g) % 2:
                continue                                        # this pair rests on its glow
            if k in QUIET:
                put(r, 1, "Twinkle", a, b, twinkle(5, 90), cols("ice", a), 60, 1.0, 1.0)
            else:
                name, st = MOVES[kind][k]
                put(r, 1, name, a, b, st, cols(role, a), 90 if k in HOT else 75, .6, .6)
        if kind == "cube":                                      # a single burst where the big sections start
            for n, (i, k, _) in enumerate(SEC):
                if k in ("key", "swell"):
                    put(r, 0, "Shockwave", *bar(i), shock(1, 110, 8, 40), cols("stars", grid[i]), 100, .1, .9)
for k, i, j, a, b in blocks(100):
    put("3D Star", 2, "Color Wash", a, b, WASH, cols("stars", a), 35 if k in QUIET else 50, .8, .8)
    put("3D Star", 1, "Twinkle", a, b, twinkle(4 if k in QUIET else 8, 80), cols("ice", a), 60 if k in QUIET else 90, .8, .8)
    if k in HOT:
        put("3D Star", 0, "Shockwave", *bar(i), shock(1, 110, 8, 40), cols("stars", a), 100, .1, .9)

# ---- floods: breathe per block; a double heartbeat over the first lines of verse 3
FL = "Group - Floods"
for n, (k, i, j, a, b) in enumerate(blocks(2)):
    c = cols("flood", a)
    if k == "v3" and i < 42:
        for t in [t for t in BEATS if a - 50 <= t < b - 100][::2]:
            put(FL, 0, "On", t, t + 250, on(100, 20), c[:1], 100, 0, .1)
            put(FL, 0, "On", t + 300, min(t + 1000, b), on(80, 0), c[:1], 90, 0, .2)
        continue
    mid = (a + b) // 50 * 25
    for x, y, st in ((a, mid, on(20, 100)), (mid, b, on(100, 20))):
        put(FL, 0, "On", x, y, st, c[n % 2:n % 2 + 1], 45 if k in QUIET else 90, 0, 0)


# ---- matrices: each has its own scene
def scene(r, pick, n=4, bed="flood"):
    for g, (k, i, j, a, b) in enumerate(blocks(n)):
        name, st, role = pick(k, g)
        put(r, 0, name, a, b, st, cols(role, a), 60 if k in QUIET else 95, .8, .8)
        put(r, 1, "Color Wash", a, b, WASH, cols(bed, a), 20, .8, .8)


REST = ("Twinkle", twinkle(3, 100), "stars")
scene("Matrix - 1L", lambda k, g: REST if k in QUIET else      # moon on water
      ("Ripple", ripple("Explode" if g % 2 else "Implode", 6, 4 if k in HOT else 2), "stars"))
scene("Matrix - 2R", lambda k, g: REST if k in QUIET else
      ("Snowflakes", snow(12 if k in HOT else 6, 8), "stars") if g % 2 else ("Wave", wave(h=70, n=1.5, th=20, sp=6), "arches"))
scene("Matrix Seeds", lambda k, g: ("Wave", wave("Left to Right", 45 if k in QUIET else 70, 1.0, 40, -20, 5), "arches"))
scene("Matrix Garage Right", lambda k, g: REST if k in QUIET else
      ("Butterfly", butterfly(1, 5), "trees") if g % 2 else ("Ripple", ripple("Explode", 12, 4 if k in HOT else 2), "outline"))
for k, i, j, a, b in blocks(8):                         # soft and dim: it is the biggest block of light on the house
    put("TV-Right", 0, "Snowflakes", a, b, snow(10 if k in HOT else 5, 5), cols("stars", a), 55 if k in QUIET else 75, .8, .8)
    put("TV-Right", 1, "Color Wash", a, b, WASH, cols("trees", a), 18 if k in QUIET else 32, .8, .8)
for r, dd in (("Matrix-mini-left", "Left to Right"), ("Matrix-mini-right", "Right to Left")):
    scene(r, lambda k, g, dd=dd: REST if k in QUIET else
          [("Wave", wave(dd, 80, 1.0, 25, 0, 7), "outline"), ("Bars", bars("H-expand", 1, 2.0), "trees")][g % 2])
for r in ("Matrix - ColL", "Matrix - ColR"):
    scene(r, lambda k, g, r=r: REST if k in QUIET else ("Meteors", meteors(10, 40, 7, "Up" if (g % 2 == 0) == (r[-1] == "L") else "Down"), "ice"))
scene("Window Frame-Upper-1 Matrix", lambda k, g: ("Snowflakes", snow(3, 5), "stars"), 8, "trees")
scene("Window Frame-Upper-3 Matrix", lambda k, g: ("Twinkle", twinkle(4, 100), "stars"), 8, "arches")

# ---- the music video on the left garage door (48x27, so 3:2 video loses a little top and bottom); radio text
put("Matrix Garage Left", 0, "Video", 0, END,
    "E_CHECKBOX_SynchroniseWithAudio=0,E_CHECKBOX_Video_AspectRatio=0,E_CHECKBOX_Video_TransparentBlack=0,"
    "E_CHOICE_Video_DurationTreatment=Normal,E_FILEPICKERCTRL_Video_Filename=Videos\\SIENNA SPIRO - The End Of The World (2026).mp4,"
    "E_TEXTCTRL_SampleSpacing=0,E_TEXTCTRL_Video_CropBottom=8,E_TEXTCTRL_Video_CropLeft=0,E_TEXTCTRL_Video_CropRight=100,"
    "E_TEXTCTRL_Video_CropTop=92,E_TEXTCTRL_Video_Starttime=0.00,E_TEXTCTRL_Video_TransparentBlack=0,T_CHOICE_LayerMethod=Normal",
    ("#FFFFFF",), 150, .5, 1)
put("Radio_EFL", 0, "Text", 0, END, RADIO_TEXT.replace(",T_TEXTCTRL_Fadeout=3.00", "").format(
    t="NOW PLAYING  THE END OF THE WORLD - SIENNA SPIRO"), (AQUA,), 100, .5, 3)


# ---- the smaller props: quiet looks so nothing stays dark
for n, r in enumerate(["Driveway - 01L", "Driveway - 02R", "FrontYard - Left", "FrontYard - Right", "Icicles Single String",
                       "Triple Arches-1", "Triple Arches-2", "Triple Arches-3", "Triple Arches-4"]):
    role = "ice" if n < 5 else "arches"
    glow([r], role, 26, n % 2 == 1, layer=1)
    for g, (k, i, j, a, b) in enumerate(blocks(2)):
        if k in QUIET:
            put(r, 0, "Twinkle", a, b, twinkle(5, 90), cols(role, a), 55, .8, .8)
        elif (g + n) % 2 == 0 or k in HOT:
            put(r, 0, "SingleStrand", a, b, chase(D[(g + n) % 5], 1, 40, 2.0 if k in HOT else 1.0), cols(role, a), 90, .5, .7)
for n, r in enumerate([f"HFlake{x}" for x in range(1, 6)] + [f"HSpinner{x}" for x in range(1, 6)]
                      + ["PC Spinner Left", "PC Spinner Right", "SpinnerStarFlake", "Wreath-Outer", "Wreath-Inner"]):
    glow([r], "stars" if n < 5 else "trees", 24, n % 2 == 1, layer=1)
    for m in range(N):                                  # one in three plays, the turn walks along the row
        x, y = bar(m)
        if sec(x) not in QUIET and (m + n) % (2 if sec(x) in HOT else 3) == 0:
            put(r, 0, "Shockwave", x, y, shock(1, 105, 8, 35), cols("stars" if n % 2 else "ice", x), 95, .25, .9)
for n in range(10):
    glow([f"MickeyStake-{n + 1:02d}"], "arches" if n % 2 else "ice", 40, layer=0)
put("Tree Trunk", 0, "Color Wash", 0, END, WASH, (VIOLET, NAVY), 35, .8, .8)
for k, i, j, a, b in blocks(4):
    put("Tree Branches", 0, "Twinkle", a, b, twinkle(5, 90), cols("trees", a), 55 if k in QUIET else 80, .8, .8)
sq.layers("99 Whole House w Matrix (last group)").append(ET.Element("EffectLayer"))   # rings and the end fade go here


# ---- timing tracks: relabel Sections, add Bars
def track(name, marks):
    for par in (sq.disp, sq.eff):
        for e in [x for x in par if x.get("type") == "timing" and x.get("name") == name]:
            par.remove(e)
    ET.SubElement(sq.disp, "Element", {"collapsed": "0", "type": "timing", "name": name, "visible": "1", "views": "", "active": "0"})
    lay = ET.SubElement(ET.SubElement(sq.eff, "Element", {"type": "timing", "name": name}), "EffectLayer")
    for a, b, lab in marks:
        ET.SubElement(lay, "Effect", {"label": lab, "startTime": str(a), "endTime": str(b)})


track("Sections", [(ST[n], ST[n + 1], s[2]) for n, s in enumerate(SEC)])
track("Bars", [(a, b, str(n + 1)) for n, (a, b) in enumerate(zip(B, B[1:] + [END]))])
for t, v in (("song", "The End Of The World"), ("artist", "SIENNA SPIRO")):
    if sq.root.find("head/" + t) is not None:
        sq.root.find("head/" + t).text = v
sq.tree.write(OUT, encoding="UTF-8", xml_declaration=True)
rows = [e for e in sq.eff if e.get("type") == "model"]
print(f"{sum(len(list(e.iter('Effect'))) for e in rows)} effects on {len(rows)} rows")
