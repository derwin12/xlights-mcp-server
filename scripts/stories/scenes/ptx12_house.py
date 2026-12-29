"""Pentatonix 12 Days: the props that are not gifts. Each verse (day N) takes gift N's colours.

    python scripts/stories/scenes/ptx12_house.py SEQ.xsq [--dry]

  House outline       a Marquee in the day's colours on each "On the Nth day" line, then a soft wash
  Yard borders        Marquee bands, direction swaps each day
  Icicles             Meteors dripping down, white + the day's accent
  Flat trees          green flames (Fire, hue 33) + gold / white Garlands per day (user: no red flames)
  Tree stars / Stars  gold twinkle, white flash on each day line
  Pixie Poles         six Candles flickering in the day's colour (per node)
  Pole snowflakes     ice twinkle
  Candy canes         red / white Marquee stripes, reversing each day
  Wreath              a 3D Pinwheel, red / green / gold
  Windows             warm home glow, white flash on each day line
  Mini trees          Tree effect (branches) in the day's colours
  Spiral X NSR trees  green wash with the day's colours twinkling as balls
  Spinners            a Pinwheel with as many arms as the day number
  Matrix 1L           "DAY" + number on each day line over a Plasma in the day's colours
  small matrices      Snowflakes falling in the day's colours
Clears the base build's chases / VU / Shockwave rows on the groups these replace.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Story, write_xsq  # noqa: E402
from ptx12_props import (COL, GOLD, METEORS, ON, PM, TEXT, TWINKLE, WASH, WHITE, Song, add, dim, st)  # noqa: E402

MARQUEE = ("E_CHECKBOX_Marquee_PixelOffsets=0,E_CHECKBOX_Marquee_Reverse={rev},E_CHECKBOX_Marquee_WrapX=0,"
           "E_NOTEBOOK_Marquee=Settings,E_SLIDER_MarqueeXC=0,E_SLIDER_MarqueeYC=0,E_SLIDER_Marquee_Band_Size={band},"
           "E_SLIDER_Marquee_ScaleX=100,E_SLIDER_Marquee_ScaleY=100,E_SLIDER_Marquee_Skip_Size={skip},"
           "E_SLIDER_Marquee_Speed={sp},E_SLIDER_Marquee_Stagger=0,E_SLIDER_Marquee_Start=0,"
           "E_SLIDER_Marquee_Thickness={th}")
GARLANDS = ("E_CHOICE_Garlands_Direction={dir},E_SLIDER_Garlands_Spacing={sp},E_SLIDER_Garlands_Type={ty},"
            "E_TEXTCTRL_Garlands_Cycles={cy}")
CANDLE = ("E_CHECKBOX_PerNode=1,E_CHOICE_Candle_Colors=Palette,E_TEXTCTRL_Candle_FlameAgility={ag},"
          "E_TEXTCTRL_Candle_WindBaseline={wb},E_TEXTCTRL_Candle_WindCalmness=2,E_TEXTCTRL_Candle_WindVariability=5")
PINWHEEL = ("E_CHECKBOX_Pinwheel_Rotation={rot},E_CHOICE_Pinwheel_3D={d3},E_CHOICE_Pinwheel_Style=New Render Method,"
            "E_SLIDER_PinwheelXC=0,E_SLIDER_PinwheelYC=0,E_SLIDER_Pinwheel_ArmSize=100,E_SLIDER_Pinwheel_Arms={arms},"
            "E_SLIDER_Pinwheel_Offset=0,E_SLIDER_Pinwheel_Speed={sp},E_SLIDER_Pinwheel_Thickness={th},"
            "E_SLIDER_Pinwheel_Twist={tw}")
TREE = "E_CHECKBOX_Tree_ShowLights=1,E_SLIDER_Tree_Branches={br},E_SLIDER_Tree_Speed={sp}"
PLASMA = "E_CHOICE_Plasma_Color=Normal,E_SLIDER_Plasma_Line_Density=1,E_SLIDER_Plasma_Style={sty},E_TEXTCTRL_Plasma_Speed={sp}"
FIRE = ("E_CHECKBOX_Fire_GrowWithMusic=0,E_CHOICE_Fire_Location=Bottom,E_SLIDER_Fire_Height={h},"
        "E_SLIDER_Fire_HueShift={hue},E_TEXTCTRL_Fire_GrowthCycles=0.0")
SNOWFLAKES = "E_CHOICE_Falling=Driving,E_SLIDER_Snowflakes_Count={n},E_SLIDER_Snowflakes_Speed={sp},E_SLIDER_Snowflakes_Type={ty}"

GROUPS_CLEAR = ["Group - Arches", "Group - Floods", "Group - Spiral Trees", "Group - Stars", "Group - Flat Trees",
                "Group - Flat Tree Stars", "Group - House Outline", "Group - Yard Boarders", "Eaves - Icicles",
                "Matrix Garage Right"]
RED, GREEN = (220, 20, 35), (0, 160, 70)


def font(size):
    return f"bold arial {size} windows-1252"


def day_spans(S):
    days = sorted(S.days.items())
    out = []
    for i, (n, (a, b)) in enumerate(days):
        nxt = days[i + 1][1][0] if i + 1 < len(days) else S.end
        out.append((n, a, b, nxt))
    return out


def clear_rows(xsq: Path, names):
    tree = ET.parse(xsq)
    r = tree.getroot()
    n = 0
    for e in r.find("ElementEffects"):
        if e.get("type") == "model" and e.get("name") in names:
            for lay in e.findall("EffectLayer"):
                n += len(list(lay))
                e.remove(lay)
            ET.SubElement(e, "EffectLayer")
    ET.indent(tree, space="    ")
    with open(xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(f"cleared {n} effects on {len(names)} rows")


def build(S):
    stories = {}
    D = day_spans(S)
    t0 = max(0.5, S.first_word - 1.0)
    intro_end = D[0][1] if D else S.first_word

    def story(m):
        if m not in stories:
            stories[m] = Story(32, 32, S.cues, "ptx12_house")
        return stories[m]

    # the intro (before day 1): everything comes up gently in warm white / gold
    def intro(s, cols=(dim(GOLD, 0.5), dim(WHITE, 0.4))):
        add(s, "Color Wash", t0, intro_end, st(WASH, vf=0, fade=(1.0, 0)), cols, 0)

    # house outline: marquee on the day line, soft wash after
    s = story("Group - House Outline")
    intro(s)
    for n, a, b, nxt in D:
        m, c = COL[n]
        add(s, "Marquee", a, b, st(MARQUEE, rev=n % 2, band=6, skip=6, sp=8, th=1, fade=(0.1, 0.2)), (m, c), 2)
        add(s, "Color Wash", b, nxt, st(WASH, vf=0, fade=(0.3, 0.3)), (dim(m, 0.55), dim(c, 0.45)), 1)

    s = story("Group - Yard Boarders")
    intro(s)
    for n, a, b, nxt in D:
        m, c = COL[n]
        add(s, "Marquee", a, nxt, st(MARQUEE, rev=n % 2, band=4, skip=8, sp=5, th=1, fade=(0.3, 0.3)), (m, c), 1)

    s = story("Eaves - Icicles")
    add(s, "Meteors", t0, S.end, st(METEORS, dir="Down", n=8, ln=30, sp=8, fade=(1.0, 0)), (WHITE, (180, 220, 255)), 0)
    for n, a, b, nxt in D:
        add(s, "Meteors", a, nxt, st(METEORS, dir="Down", n=5, ln=25, sp=12, fade=(0.3, 0.3)), (COL[n][0],), 1)

    # flat trees: green flames (Fire, hue shifted to green) as the tree, gold / white garlands climbing per day
    s = story("Group - Flat Trees")
    add(s, "Fire", t0, S.end, st(FIRE, h=60, hue=33, fade=(1.0, 0)), (GREEN,), 0)
    for n, a, b, nxt in D:
        add(s, "Garlands", a, nxt, st(GARLANDS, dir="Up", sp=12 + 4 * (n % 3), ty=n % 5, cy=max(1, round((nxt - a) / 4)),
                                      fade=(0.3, 0.3)), (GOLD, WHITE) if n % 2 else (WHITE, GOLD), 1)

    for g in ("Group - Flat Tree Stars", "Group - Stars"):
        s = story(g)
        add(s, "Twinkle", t0, S.end, st(TWINKLE, n=30, st=40, fade=(1.0, 0)), (GOLD, dim(WHITE, 0.8)), 0)
        for n, a, b, nxt in D:
            add(s, "On", a, a + 1.2, st(ON, a=100, b=0, fade=(0, 0.6)), (WHITE,), 2)

    s = story("Group - Pixie Poles")
    add(s, "Candle", t0, intro_end, st(CANDLE, ag=4, wb=60, fade=(1.0, 0)), ((255, 150, 30), (255, 220, 120)), 0)
    for n, a, b, nxt in D:
        m, c = COL[n]
        add(s, "Candle", a, nxt, st(CANDLE, ag=5 + n % 3, wb=70, fade=(0.3, 0.3)), ((255, 160, 40), m), 0)

    s = story("Group - Snowflakes (Small)")
    add(s, "Twinkle", t0, S.end, st(TWINKLE, n=25, st=50, fade=(1.0, 0)), ((180, 220, 255), WHITE), 0)

    for g in ("Group - Candy Canes",):
        s = story(g)
        add(s, "Marquee", t0, intro_end, st(MARQUEE, rev=0, band=3, skip=3, sp=2, th=1, fade=(1.0, 0)), (RED, WHITE), 0)
        for n, a, b, nxt in D:
            add(s, "Marquee", a, nxt, st(MARQUEE, rev=n % 2, band=3, skip=3, sp=3, th=1, fade=(0.2, 0.2)), (RED, WHITE), 0)

    s = story("Group - Wreath")
    add(s, "Pinwheel", t0, S.end, st(PINWHEEL, rot=1, d3="3D", arms=3, sp=6, th=40, tw=20, fade=(1.0, 0)),
        (RED, GREEN, GOLD), 0)

    s = story("Group - Windows")
    add(s, "On", t0, S.end, st(ON, a=55, b=55, fade=(1.0, 0)), ((255, 170, 80),), 0)
    for n, a, b, nxt in D:
        add(s, "On", a, a + 0.9, st(ON, a=100, b=0, fade=(0, 0.5)), (WHITE,), 2)

    for m_ in ("Lg 360 Mini Tree Coro - 01L", "Lg 360 Mini Tree Coro - 02R", "Md 360 Mini Tree Coro - 01L",
               "Md 360 Mini Tree Coro - 02R"):
        s = story(m_)
        intro(s, (dim(GREEN, 0.6), dim(GOLD, 0.4)))
        for n, a, b, nxt in D:
            m, c = COL[n]
            add(s, "Tree", a, nxt, st(TREE, br=3 + n % 4, sp=8, fade=(0.3, 0.3)), (GREEN, m, c), 0)

    s = story("Group - Spiral X NSR (Tree) - ALL")
    add(s, "Color Wash", t0, S.end, st(WASH, vf=0, fade=(1.0, 0)), (dim(GREEN, 0.7),), 0)
    for n, a, b, nxt in D:
        m, c = COL[n]
        add(s, "Twinkle", a, nxt, st(TWINKLE, n=20, st=30, fade=(0.3, 0.3)), (m, c, GOLD), 1)

    for sp_ in ("SS Spinner L", "SS Spinner M", "SS Spinner R", "PC Spinner Left", "PC Spinner Right",
                "Ornament Left", "Ornament Right", "SpinnerStarFlake"):
        s = story(sp_)
        add(s, "Color Wash", t0, intro_end, st(WASH, vf=0, fade=(1.0, 0)), (dim(GOLD, 0.4),), 0)
        rev = 1 if ("R" in sp_.split()[-1] or "Right" in sp_) else 0
        for n, a, b, nxt in D:
            m, c = COL[n]
            add(s, "Pinwheel", a, nxt, st(PINWHEEL, rot=rev, d3="None", arms=n, sp=8, th=max(15, 70 - 4 * n), tw=0,
                                          fade=(0.3, 0.3)), (m, c), 0)

    # Matrix 1L: DAY n over plasma
    s = story("Matrix - 1L")
    for n, a, b, nxt in D:
        m, c = COL[n]
        add(s, "Plasma", a, nxt, st(PLASMA, sty=n % 4 + 1, sp=8, fade=(0.3, 0.3)), (dim(m, 0.45), dim(c, 0.35)), 0)
        add(s, "Text", a, b, {**st(TEXT, txt=f"DAY {n}", fade=(0.1, 0.3)), "E_FONTPICKER_Text_Font": font(12)}, (WHITE,), 2)

    for mx in ("Matrix Seeds", "Window Frame-Upper-1 Matrix", "Window Frame-Upper-3 Matrix"):
        s = story(mx)
        for n, a, b, nxt in D:
            m, c = COL[n]
            add(s, "Snowflakes", a, nxt, st(SNOWFLAKES, n=8, sp=6, ty=n % 5 + 1, fade=(0.3, 0.3)), (m, c, WHITE), 0)

    # the columns: day number big
    return stories


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    S = Song(a.xsq)
    stories = build(S)
    print(len(stories), "rows,", sum(len(s.fx) for s in stories.values()), "effects")
    if a.dry:
        return
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".prehouse"))
    clear_rows(a.xsq, GROUPS_CLEAR)
    print(write_xsq(stories, a.xsq, a.xsq, overlay=False)["models"].keys())


if __name__ == "__main__":
    main()
