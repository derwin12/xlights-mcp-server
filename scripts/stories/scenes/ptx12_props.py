"""Pentatonix 12 Days: one prop per gift, the count matching the gift, lit each time its gift is sung.

    python scripts/stories/scenes/ptx12_props.py SEQ.xsq [--only 1,5,9] [--dry]

  1 partridge in a pear tree  AA Mega Super Tree + AA Mega Tree (over the shaders): a green pear tree with golden
                              pears twinkling, the Mega Stars glow gold (the partridge on top)
  2 turtle doves              the 2 ChromaFlakes: a heart Shape bursts on 'two' (left) and 'doves' (right)
  3 French hens               the 3 PixTrees + stars: Fill up red -> white, one tree after another
  4 calling birds             the 4 Triple Arches: blue Meteors fly over each arch in turn (call... and answer)
  5 golden rings              the 5 HSpinners: Circles ring out gold one by one; the 5 BigBulbs light 1..5 in gold
  6 geese a-laying            the 6 Pixie Spheres: eggs - each sphere pops on cream-white in turn and stays
  7 swans a-swimming          the 7 Arches: a white Wave swims across on blue water; the 7 PixStakes ripple (Butterfly)
  8 maids a-milking           the 8 Presents: milk-white Fill pours in, present by present
  9 drummers drumming         the Floods + EFlake46 backlights: Strobe hits on the beats, red / gold
 10 pipers piping             the 10 MickeyStakes: a tune of notes - stake by stake, up and down like a melody
 11 ladies dancing            the 11 rails / verticals of the porch: odd / even swap on the beats (pink Twinkle steps)
 12 lords a-leaping           the 6 Spiral Trees + NSR front spirals: leapfrog - Fill up and drop, tree to tree

Every gift prop has a soft glow in its colours from the first sung word (user: "keep props lit early") and a
brighter Twinkle once its own day has come. On each "On the Nth day" line the Column matrices show the day number.
Effects new to this song: Shape hearts, Circles, Butterfly, Strobe, Wave, Fill, Meteors, Twinkle, Text - no
SingleStrand, VU Meter, Spirals or Shockwave props passes.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Cues, Fx, Story, palette, snap, write_xsq  # noqa: E402
from ptx12_gifts import ORD, schedule  # noqa: E402
from ptx12_singers import read_lyrics  # noqa: E402

PM = "B_CHOICE_BufferStyle=Per Model Default"
WASH = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade={vf},"
        "E_TEXTCTRL_ColorWash_Cycles=1.0")
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count={n},E_SLIDER_Twinkle_Steps={st}")
ON = "E_TEXTCTRL_Eff_On_Start={a},E_TEXTCTRL_Eff_On_End={b},E_CHECKBOX_On_Shimmer=0,E_TEXTCTRL_On_Cycles=1.0"
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_HoldColour=1,"
         "E_CHECKBOX_Shape_RandomInitial=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHECKBOX_Shapes_RandomMovement=0,E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,"
         "E_SLIDER_Shape_CentreY=50,E_SLIDER_Shape_Growth={g},E_SLIDER_Shape_Lifetime={life},"
         "E_SLIDER_Shape_Rotation=0,E_SLIDER_Shape_StartSize={size},E_SLIDER_Shape_Thickness={th},"
         "E_SLIDER_Shapes_Direction=90,E_SLIDER_Shapes_Velocity=0,E_TEXTCTRL_Shape_Count={n},"
         "E_TEXTCTRL_Shapes_Direction=90,E_TEXTCTRL_Shapes_Velocity=0")
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=0,"
        "E_CHOICE_Fill_Direction={dir},E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Skip_Size=0,"
        "E_VALUECURVE_Fill_Position=Active=TRUE|Id=ID_VALUECURVE_Fill_Position|Type={curve}|Min=0.00|Max=100.00|"
        "P1=0.00|P2=100.00|RV=TRUE|")
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={dir},E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length={ln},E_SLIDER_Meteors_Speed={sp},"
           "E_SLIDER_Meteors_Swirl_Intensity=0")
CIRCLES = ("E_CHECKBOX_Circles_Bounce=0,E_CHECKBOX_Circles_Bubbles=0,E_CHECKBOX_Circles_Collide=0,"
           "E_CHECKBOX_Circles_Linear_Fade=0,E_CHECKBOX_Circles_Plasma=0,E_CHECKBOX_Circles_Radial=1,"
           "E_CHECKBOX_Circles_Radial_3D=0,E_CHECKBOX_Circles_Random_m=0,E_SLIDER_Circles_Count={n},"
           "E_SLIDER_Circles_Size={size},E_SLIDER_Circles_Speed={sp}")
WAVE = ("E_CHECKBOX_Mirror_Wave=0,E_CHOICE_Fill_Colors=None,E_CHOICE_Wave_Direction={dir},"
        "E_CHOICE_Wave_Type=Sine,E_SLIDER_Number_Waves={n},E_SLIDER_Thickness_Percentage={th},"
        "E_SLIDER_Wave_Height={h},E_SLIDER_Wave_YOffset=0,E_TEXTCTRL_Wave_Speed={sp}")
BUTTERFLY = ("E_CHOICE_Butterfly_Colors=Palette,E_CHOICE_Butterfly_Direction={dir},E_SLIDER_Butterfly_Chunks=4,"
             "E_SLIDER_Butterfly_Skip=5,E_SLIDER_Butterfly_Speed={sp},E_SLIDER_Butterfly_Style={st}")
STROBE = "E_CHECKBOX_Strobe_Music=0,E_SLIDER_Number_Strobes={n},E_SLIDER_Strobe_Duration={d},E_SLIDER_Strobe_Type=1"
TEXT = ("E_CHECKBOX_TextToCenter=1,E_CHECKBOX_Text_PixelOffsets=0,E_CHOICE_Text_Count=none,E_CHOICE_Text_Dir=none,"
        "E_CHOICE_Text_Effect=normal,E_FONTPICKER_Text_Font=bold arial 23 windows-1252,E_SLIDER_Text_XStart=0,"
        "E_SLIDER_Text_YStart=0,E_TEXTCTRL_Text={txt},E_TEXTCTRL_Text_Speed=10")

WHITE = (255, 255, 255)
GOLD = (255, 190, 30)
COL = {  # gift -> (main, accent)
    1: ((0, 150, 60), (230, 210, 60)), 2: ((190, 170, 255), WHITE), 3: ((220, 25, 40), WHITE),
    4: ((40, 90, 255), (0, 220, 255)), 5: (GOLD, (255, 240, 160)), 6: ((255, 220, 160), WHITE),
    7: (WHITE, (20, 110, 255)), 8: (WHITE, (230, 30, 40)), 9: ((230, 20, 20), GOLD),
    10: ((0, 190, 80), GOLD), 11: ((255, 70, 160), WHITE), 12: ((150, 40, 255), GOLD),
}
MODELS = {
    1: ["Mega Super Star", "Mega Star"],          # the trees get the pear-tree picture (ptx12_pictures)
    2: ["ChromaFlake 36 3 Prong - 01L", "ChromaFlake 36 3 Prong - 02R"],
    3: ["PixTree-1", "PixTree-2", "PixTree-3", "PixTree-1-Star", "PixTree-2-Star", "PixTree-3-Star"],
    4: [f"Triple Arches-{i}" for i in range(1, 5)],
    5: [f"HSpinner{i}" for i in range(1, 6)] + [f"BigBulb - {i}" for i in range(1, 6)],
    6: [f"Sphere {i}" for i in range(1, 7)],
    7: ["Arches-1-Left", "Arches-2-Left", "Arches-3-LL", "Arches-4-L", "Arches-5-M", "Arches-6-R", "Arches-7-RR",
        "Group - PixStakes"],
    8: [f"MediumPresent-{i}" for i in range(1, 5)] + [f"3D Cube-{i}" for i in range(1, 5)],
    9: ["Flood1", "Flood2", "Flood3", "EFlake46"],
    10: [f"MickeyStake-{i:02d}" for i in range(1, 11)],
    11: [f"Rail - {i}" for i in range(1, 6)] + [f"Vertical - {i}" for i in range(1, 7)],
    12: ["Spiral Tree-1BL", "Spiral Tree-1L", "Spiral Tree-2R", "Spiral Tree-3R", "Spiral Tree-4R", "Spiral Tree-5R"],
}
DAY_MODELS = ["Matrix - ColL", "Matrix - ColR"]


def dim(c, k):
    return tuple(int(v * k) for v in c)


def st(tpl, buf=PM, fade=(0, 0), **kw):
    d = dict(p.split("=", 1) for p in (buf + "," + tpl.format(**kw)).split(",") if "=" in p) if buf else \
        dict(p.split("=", 1) for p in tpl.format(**kw).split(",") if "=" in p)
    if fade[0]:
        d["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        d["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    return d


class Song:
    def __init__(self, xsq):
        self.cues = Cues.from_xsq(xsq)
        phrases, words, _ = read_lyrics(xsq)
        self.phrases, self.words = phrases, words
        raw = schedule(phrases, words, hold=False)
        self.days = {n: (a, b) for a, b, k, n in raw if k == "day"}
        self.marks = {n: [(a, max(b, a + 0.6)) for a, b, k, m in raw if k == "gift" and m == n] for n in range(1, 13)}
        self.first_word = words[0][0] if words else 5.0
        self.end = self.cues.duration - 0.7          # the end fade takes over

    def day_of(self, n):
        """When gift n arrives: its day line, else its first sung mark."""
        if n in self.days:
            return self.days[n][0]
        return self.marks[n][0][0] if self.marks[n] else self.end

    def beats(self, a, b):
        return self.cues.beats_in(a, b)


def add(story, name, a, b, settings, cols, z):
    if snap(b) > snap(a):
        story.fx.append(Fx(name, snap(a), snap(b), settings, palette(*cols), z, {}))


def base_glow(story, S, n, idx=0, count=1):
    """Soft glow from the first word; brighter twinkle from the gift's own day on."""
    main, acc = COL[n]
    t0, tday = max(0.5, S.first_word - 1.0), S.day_of(n)
    add(story, "Color Wash", t0, min(tday, S.end), st(WASH, vf=0, fade=(1.0, 0.5)), (dim(main, 0.22), dim(acc, 0.18)), 0)
    if tday < S.end:
        add(story, "Color Wash", tday, S.end, st(WASH, vf=1, fade=(0.5, 0)), (dim(main, 0.35), dim(acc, 0.25)), 0)
        add(story, "Twinkle", tday, S.end, st(TWINKLE, n=12, st=40), (dim(acc, 0.7), dim(main, 0.6)), 1)


def stagger(a, b, i, count, hold=1.0):
    """The i-th of `count` props takes its turn inside a..b (stays lit `hold` of the rest)."""
    span = max(0.3, b - a)
    s = a + span * i / count
    return s, max(s + 0.35, b + 0.25 * hold)


def build(S: Song, only=None):
    stories, overlay = {}, {}

    def story(m, over=False):
        target = overlay if over else stories
        if m not in target:
            target[m] = Story(32, 32, S.cues, "ptx12_props")
        return target[m]

    def want(n):
        return only is None or n in only

    # 1 partridge in a pear tree - over the tree shaders
    if want(1):
        main, acc = COL[1]
        for m in MODELS[1]:
            s = story(m, over="Star" not in m)
            if "Star" in m:                   # the stars are plain rows: twinkle all song, day colour on each day
                tw0 = max(0.5, S.first_word - 1.0)
                add(s, "Twinkle", tw0, S.end, st(TWINKLE, n=40, st=30, buf="", fade=(1.0, 0)), (GOLD, WHITE), 0)
                for n, (da, db) in S.days.items():
                    add(s, "On", da, da + 1.5, st(ON, a=100, b=0, buf="", fade=(0, 0.8)), (COL[n][0],), 2)
            for k, (a, b) in enumerate(S.marks[1]):
                b2 = b + 0.6
                if "Star" in m:
                    add(s, "On", a, b2, st(ON, a=100, b=30, buf="", fade=(0.15, 0.4)), ((150, 95, 40) if k % 2 else GOLD,), 8)
                else:
                    add(s, "Color Wash", a, b2, st(WASH, vf=1, buf="", fade=(0.2, 0.4)), (main, dim(main, 0.5)), 6)
                    add(s, "Twinkle", a, b2, st(TWINKLE, buf="", n=18, st=30, fade=(0.2, 0.4)), (acc, GOLD), 7)

    # 2 turtle doves - hearts burst, left on 'two', right on 'doves'
    if want(2):
        main, acc = COL[2]
        for i, m in enumerate(MODELS[2]):
            s = story(m)
            base_glow(s, S, 2)
            for k, (a, b) in enumerate(S.marks[2]):
                t = a + (b - a) * (0.0 if i == 0 else 0.45)
                add(s, "Shape", t, t + 1.4, st(SHAPE, obj="Heart", g=40, life=60, size=5, th=25, n=3, fade=(0, 0.3)),
                    (main, acc), 4)

    # 3 French hens - Fill up, one tree after another
    if want(3):
        main, acc = COL[3]
        for i, m in enumerate(MODELS[3]):
            s = story(m)
            base_glow(s, S, 3)
            j = i % 3
            for a, b in S.marks[3]:
                p, q = stagger(a, b, j, 3)
                if "Star" in m:
                    add(s, "On", q - 0.3, q + 0.5, st(ON, a=100, b=0, fade=(0, 0.3)), (WHITE,), 4)
                else:
                    add(s, "Fill", p, q, st(FILL, dir="Up", curve="Ramp", fade=(0, 0.25)), (main, acc), 4)

    # 4 calling birds - meteors over each triple arch in turn (1,2 call ... 3,4 answer)
    if want(4):
        main, acc = COL[4]
        for i, m in enumerate(MODELS[4]):
            s = story(m)
            base_glow(s, S, 4)
            for k, (a, b) in enumerate(S.marks[4]):
                p, q = stagger(a, b + 0.5, i, 4, hold=0.4)
                add(s, "Meteors", p, q + 0.4, st(METEORS, dir="Left" if (i + k) % 2 else "Right", n=4, ln=35, sp=22,
                                                   fade=(0, 0.3)), (main, acc), 4)

    # 5 golden rings - each HSpinner rings out in turn, BigBulbs count 1..5
    if want(5):
        main, acc = COL[5]
        for i, m in enumerate(MODELS[5]):
            s = story(m)
            j = i % 5
            base_glow(s, S, 5)
            for a, b in S.marks[5]:
                p, q = stagger(a, b, j, 5)
                if m.startswith("BigBulb"):
                    add(s, "On", p, q + 0.3, st(ON, a=100, b=40, fade=(0.05, 0.4)), (main,), 4)
                else:
                    add(s, "Circles", p, q + 0.4, st(CIRCLES, n=2, size=12, sp=12, fade=(0.05, 0.4)), (main, acc), 4)

    # 6 geese a-laying - eggs pop on one by one and stay to the end of the line
    if want(6):
        main, acc = COL[6]
        for i, m in enumerate(MODELS[6]):
            s = story(m)
            base_glow(s, S, 6)
            for a, b in S.marks[6]:
                p = a + max(0.3, b - a) * i / 6
                add(s, "On", p, b + 0.5, st(ON, a=100, b=60, fade=(0.08, 0.35)), (main,), 4)
                add(s, "Twinkle", p, p + 0.4, st(TWINKLE, n=60, st=8), (acc,), 5)

    # 7 swans a-swimming - white waves glide across the arches on blue; stakes ripple like water
    if want(7):
        main, acc = COL[7]
        for i, m in enumerate(MODELS[7]):
            s = story(m)
            base_glow(s, S, 7)
            for k, (a, b) in enumerate(S.marks[7]):
                if m.startswith("Group"):
                    add(s, "Butterfly", a, b + 0.8, st(BUTTERFLY, dir="Normal" if k % 2 else "Reverse", sp=20, st=1,
                                                       fade=(0.2, 0.5)), (acc, main), 4)
                else:
                    p, q = stagger(a, b + 0.4, i, 7, hold=0.8)
                    add(s, "Color Wash", p, q + 0.6, st(WASH, vf=0, fade=(0.15, 0.4)), (dim(acc, 0.7),), 3)
                    add(s, "Wave", p, q + 0.6, st(WAVE, dir="Left to Right", n=360, th=30, h=60, sp=12,
                                                  fade=(0.15, 0.4)), (main,), 4)

    # 8 maids a-milking - milk-white Fill pours into each present
    if want(8):
        main, acc = COL[8]
        for i, m in enumerate(MODELS[8]):
            s = story(m)
            base_glow(s, S, 8)
            for a, b in S.marks[8]:
                p, q = stagger(a, b, i, 8, hold=0.6)
                add(s, "Fill", p, q + 0.3, st(FILL, dir="Up", curve="Ramp", fade=(0, 0.3)), (main,), 4)

    # 9 drummers drumming - strobe hits on the beats
    if want(9):
        main, acc = COL[9]
        for i, m in enumerate(MODELS[9]):
            s = story(m)
            base_glow(s, S, 9)
            for k, (a, b) in enumerate(S.marks[9]):
                bts = S.beats(a - 0.1, b + 0.6) or [a]
                for j, t in enumerate(bts):
                    if (j + i) % 2 == 0 or m == "EFlake46":
                        add(s, "On", t, t + 0.22, st(ON, a=100, b=0), (main if j % 2 else acc,), 4)
                add(s, "Strobe", a, b + 0.3, st(STROBE, n=6, d=4), (WHITE,), 5)

    # 10 pipers piping - a little tune, stake to stake
    if want(10):
        main, acc = COL[10]
        tune = [0, 2, 4, 5, 7, 9, 7, 5, 4, 2, 4, 7, 9, 8, 6, 3, 1, 0]
        for i, m in enumerate(MODELS[10]):
            s = story(m)
            base_glow(s, S, 10)
            for k, (a, b) in enumerate(S.marks[10]):
                step = max(0.12, (b - a + 0.4) / 10)
                for j in range(10):
                    if tune[(j + k * 3) % len(tune)] == i:
                        t = a + j * step
                        add(s, "On", t, t + step * 1.6, st(ON, a=100, b=20, fade=(0, step)), (acc if j % 3 else main,), 4)

    # 11 ladies dancing - odd / even swap on the beats with pink twinkle steps
    if want(11):
        main, acc = COL[11]
        for i, m in enumerate(MODELS[11]):
            s = story(m)
            base_glow(s, S, 11)
            for a, b in S.marks[11]:
                bts = S.beats(a - 0.1, b + 0.6) or [a]
                for j, t in enumerate(bts):
                    if (i + j) % 2 == 0:
                        nxt = bts[j + 1] if j + 1 < len(bts) else t + 0.5
                        add(s, "Twinkle", t, nxt, st(TWINKLE, n=70, st=6, fade=(0, 0.15)), (main, acc), 4)

    # 12 lords a-leaping - leapfrog: each spiral tree jumps (Fill up then drops) in turn
    if want(12):
        main, acc = COL[12]
        for i, m in enumerate(MODELS[12]):
            s = story(m)
            base_glow(s, S, 12)
            for a, b in S.marks[12]:
                span = max(0.6, b - a + 0.4)
                for hop in range(2):
                    p = a + span * (hop * 6 + i) / 12
                    add(s, "Fill", p, p + span / 4, st(FILL, dir="Up", curve="Ramp Up/Down", fade=(0, 0.1)),
                        (main, acc), 4)

    # the day number on the column matrices
    if only is None or 0 in only:
        for m in DAY_MODELS:
            s = story(m)
            for n, (a, b) in S.days.items():
                add(s, "Text", a, b, {**st(TEXT, txt=str(n), fade=(0.1, 0.3)),
                                      "E_FONTPICKER_Text_Font": "bold arial 12 windows-1252"},
                    (GOLD if n % 2 else (230, 30, 40),), 4)
                add(s, "Twinkle", a, b, st(TWINKLE, n=20, st=20, fade=(0.3, 0.3)), (dim(GOLD, 0.4), dim(WHITE, 0.4)), 0)
    return stories, overlay


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--only", default="", help="gift numbers (0 = the day numbers on the columns)")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    only = {int(v) for v in a.only.split(",") if v.strip()} or None
    S = Song(a.xsq)
    print("days:", {n: round(t[0], 1) for n, t in sorted(S.days.items())})
    for n in range(1, 13):
        print(f"gift {n:2d}: {len(S.marks[n])} lines, first {S.marks[n][0][0]:.1f}" if S.marks[n] else f"gift {n}: none")
    stories, overlay = build(S, only)
    print(len(stories), "rows +", len(overlay), "overlay rows,", sum(len(s.fx) for s in stories.values())
          + sum(len(s.fx) for s in overlay.values()), "effects")
    if a.dry:
        return
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preprops"))
    if stories:
        print(write_xsq(stories, a.xsq, a.xsq, overlay=False))
    if overlay:
        print(write_xsq(overlay, a.xsq, a.xsq, overlay=True))


if __name__ == "__main__":
    main()
