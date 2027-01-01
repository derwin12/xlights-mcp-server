"""I Gotta Feeling (2026) - back-and-forth intro (user 2026-12-19: "can we get the intro to be more back n forth").

    python scripts/stories/scenes/igf_intro.py SEQ

One short pass per beat, and the next beat answers it. Every bar has two colour families, one for the call (beats
1 + 3) and one for the answer (2 + 4), and each prop takes its own two-tone shade of them (user 2026-12-19: "I dont like
the one color ... perhaps shades or something a bit less monotonic"; the first try was one colour per bar):
  guitar only (0 - 13.6 s): house horizontals sweep on beats 1 + 3 (left-right, then right-left), the verticals answer
      on 2 + 4; arches / yard borders / spiral + pixel trees rock left-right, right-left every beat; left mini trees
      and odd flat trees on 1 + 3, right / even ones on 2 + 4; a bar of light swings across the mega trees.
      Everything else on these rows is dark, so the swing reads.
  vocal (13.6 - 32.2 s): the same, plus two teams trading beats: floods, icicles, stakes, presents, odd poles' flakes on
      1 + 3; spheres, pixie poles, canes, stars, columns, even poles' flakes on 2 + 4.
Pictures, faces and text are left alone, and so is the mega trees' night sky from 24.9 s. Re-runnable; run it after
the last script that writes these rows (add_house_hv.py).
"""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_house_hv import timing  # noqa: E402
from enhance_layout import Seq, palette_text  # noqa: E402

END, VOCAL, SKY = 32200, 13630, 24890
GREENS = ("#39FF14", "#D8FF20", "#00D070")
PINKS = ("#FF1FB4", "#FF70D0", "#FF2060")
BLUES = ("#00E5FF", "#1E64FF", "#40FFC8")
VIOLETS = ("#6A20FF", "#C040FF", "#3C50FF")
GOLDS = ("#FFC83C", "#FF7A1E", "#FFE070")
BARS = [(GREENS, BLUES), (PINKS, GOLDS), (BLUES, VIOLETS), (VIOLETS, PINKS)]      # (call, answer), bar by bar
TREES = ("AA Mega Super Tree", "AA Mega Tree")


def chase(direction, mix=30, buf="Per Model Default", group_all=0):
    return "SingleStrand", (
        f"B_CHOICE_BufferStyle={buf},E_CHECKBOX_Chase_Group_All={group_all},E_CHOICE_Chase_Type1={direction},"
        "E_CHOICE_Fade_Type=From Head,E_CHOICE_SingleStrand_Colors=Palette,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
        f"E_SLIDER_Color_Mix1={mix},E_SLIDER_Number_Chases=1,E_TEXTCTRL_Chase_Offset=0.0,"
        "E_TEXTCTRL_Chase_Rotations=1.0")


def on():
    return "On", ("E_TEXTCTRL_Eff_On_Start=100,E_TEXTCTRL_Eff_On_End=0,E_CHECKBOX_On_Shimmer=0,"
                  "E_TEXTCTRL_On_Cycles=1.0")


def wave():
    return "Shockwave", (
        "B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,"
        "E_NOTEBOOK_Shockwave=Position,E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,"
        "E_SLIDER_Shockwave_CenterY=50,E_SLIDER_Shockwave_Cycles=1,E_SLIDER_Shockwave_End_Radius=100,"
        "E_SLIDER_Shockwave_End_Width=40,E_SLIDER_Shockwave_Start_Radius=1,E_SLIDER_Shockwave_Start_Width=10")


def sweep(x0, x1, y0, y1, length=12):
    """A line travelling from (x0, y0) to (x1, y1), each a (start, end) pair of line ends in percent."""
    return "Morph", (
        "B_CHOICE_BufferStyle=Per Model Default,E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
        "E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=90,"
        f"E_SLIDER_MorphEndLength={length},E_SLIDER_MorphStartLength={length},"
        f"E_SLIDER_Morph_Start_X1={x0[0]},E_SLIDER_Morph_Start_X2={x0[1]},E_SLIDER_Morph_Start_Y1={y0[0]},"
        f"E_SLIDER_Morph_Start_Y2={y0[1]},E_SLIDER_Morph_End_X1={x1[0]},E_SLIDER_Morph_End_X2={x1[1]},"
        f"E_SLIDER_Morph_End_Y1={y1[0]},E_SLIDER_Morph_End_Y2={y1[1]},E_SLIDER_Morph_Repeat_Count=0,"
        "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0")


def up_down(i):
    """Up the prop on one of its turns, down on the next."""
    a, b = ((0, 0), (100, 100)) if i % 4 < 2 else ((100, 100), (0, 0))
    return sweep((0, 100), (0, 100), a, b, 8)


def across(i):
    """Across the front half of a 360 tree, there and back."""
    a, b = ((22, 22), (78, 78)) if i % 2 == 0 else ((78, 78), (22, 22))
    return sweep(a, b, (0, 100), (0, 100), 3)


def rock(i):
    return chase("Left-Right" if i % 2 == 0 else "Right-Left")


# row: (which beats: 0 = 1 + 3, 1 = 2 + 4, None = every beat; first ms; effect for beat number i)
ROWS = {
    "Group - House Horizontals": (0, 0, lambda i: chase("Left-Right" if i % 4 == 0 else "Right-Left")),
    "Group - House Verticals": (1, 0, lambda i: chase("Left-Right" if i % 4 == 1 else "Right-Left", 14, group_all=1)),
    "Group - Arches": (None, 0, rock),
    "Group - Triple Arches": (None, 0, rock),
    "Group - Yard Boarders": (None, 0, rock),
    "Group - Spiral Trees": (None, 0, lambda i: chase("Left-Right" if i % 2 == 0 else "Right-Left", 30, "Per Model Single Line")),
    "Group - Pixel Tree": (None, 0, lambda i: up_down(i * 2)),
    "Md 360 Mini Tree Coro - 01L": (0, 0, up_down),
    "Lg 360 Mini Tree Coro - 01L": (0, 0, up_down),
    "Md 360 Mini Tree Coro - 02R": (1, 0, up_down),
    "Lg 360 Mini Tree Coro - 02R": (1, 0, up_down),
    "Group - Floods": (0, VOCAL, lambda i: on()),
    "Eaves - Icicles": (0, VOCAL, lambda i: chase("Left-Right" if i % 4 == 0 else "Right-Left")),
    "Group - PixStakes": (0, VOCAL, lambda i: wave()),
    "Group - Presents": (0, VOCAL, lambda i: wave()),
    "Group - Pixie Spheres": (1, VOCAL, lambda i: on()),
    "Group - Pixie Poles": (1, VOCAL, up_down),
    "Group - Candy Canes": (1, VOCAL, lambda i: chase("Left-Right" if i % 4 == 1 else "Right-Left")),
    "Group - Column Matrices": (1, VOCAL, up_down),
    "Group - Flat Tree Stars": (1, VOCAL, lambda i: wave()),
    "Mega Super Star": (1, VOCAL, lambda i: wave()),
    "Mega Star": (1, VOCAL, lambda i: wave()),
    "Group - House Outline": (None, END, None),       # dark: the horizontals + verticals cover the same lights
}
for _n in range(1, 7):
    ROWS[f"FlatTree-{_n}"] = ((_n + 1) % 2, 0, up_down)
for _n in range(1, 6):
    for _p in ("Sflake 1", "Sflake 2", "Sflake 3", "Star"):
        ROWS[f"Pole {_n} {_p}"] = ((_n + 1) % 2, VOCAL, lambda i: wave())


def main():
    path = Path(sys.argv[1])
    sq = Seq(path)
    beats = [b for b in timing(sq, "Beats") if 500 <= b < END]       # the track's first bar is squeezed into 0.5 s
    beats = [beats[0] - 470] + beats                                 # so the pickup beat is counted back from beat 1
    beats.append(END)
    idx, pals = {}, {}

    def ref(text):
        if text not in idx:
            idx[text] = len(sq.db)
            ET.SubElement(sq.db, "Effect").text = text
        return str(idx[text])

    def pal(i, shade):
        """Beat number i (4 = the first '1'), shade = which two of the family's three tones this prop wears."""
        fam = BARS[max(0, (i - 4) // 4) % len(BARS)][i % 2]
        c = (fam[shade % 3], fam[(shade + 1) % 3])
        if c not in pals:
            pals[c] = len(sq.pals)
            ET.SubElement(sq.pals, "ColorPalette").text = palette_text(*c)
        return str(pals[c])

    def clear(layers, until=END):
        for lay in layers:
            for e in list(lay):
                if int(e.get("startTime")) < until:
                    if int(e.get("endTime")) > END + 300:
                        e.set("startTime", str(END))
                    else:
                        lay.remove(e)

    def fill(lay, side, first, make, shade):
        new = []
        for k in range(len(beats) - 1):
            i = k + 3                        # beat 1 of bar 1 is i = 4, so i % 4 = 0 on every '1'; the pickup is a '4'
            t0, t1 = (round(beats[j] / 25) * 25 for j in (k, k + 1))
            if t0 < first - 30 or (side is not None and i % 2 != side) or t1 - t0 < 60:
                continue
            name, st = make(i)
            new.append(ET.Element("Effect", ref=ref(st), name=name, startTime=str(t0), endTime=str(t1),
                                  palette=pal(i, shade)))
        lay[:] = sorted(new + list(lay), key=lambda e: int(e.get("startTime")))
        return len(new)

    els = {e.get("name"): e for e in sq.eff if e.get("type") == "model"}
    total = 0
    for shade, (row, (side, first, make)) in enumerate(ROWS.items()):
        layers = els[row].findall("EffectLayer")
        clear(layers)
        if make:
            total += fill(layers[0], side, first, make, shade)
    for shade, row in enumerate(TREES):                        # the swinging bar goes over the wash + snow, until the night sky
        layers = els[row].findall("EffectLayer")
        for lay in layers:
            for e in list(lay):
                if e.get("name") in ("Spirals", "Morph") and int(e.get("startTime")) < SKY:
                    lay.remove(e)
        n = fill(layers[2], None, 0, across, shade)
        for e in list(layers[2]):
            if e.get("name") == "Morph" and SKY <= int(e.get("endTime")) and int(e.get("startTime")) < END:
                layers[2].remove(e)
                n -= 1
        total += n
    for el in sq.eff:                        # no overlaps in a layer we touched
        if el.get("name") in ROWS or el.get("name") in TREES:
            for lay in el.findall("EffectLayer"):
                for a, b in zip(list(lay), list(lay)[1:]):
                    if int(a.get("endTime")) > int(b.get("startTime")):
                        sys.exit(f"overlap on {el.get('name')}: {a.attrib} / {b.attrib}")
    ET.ElementTree(sq.eff if not hasattr(sq, "root") else sq.root).write(path, encoding="UTF-8", xml_declaration=True)
    print(f"intro: {total} one-beat effects on {len(ROWS) + len(TREES) - 1} rows")


if __name__ == "__main__":
    main()
