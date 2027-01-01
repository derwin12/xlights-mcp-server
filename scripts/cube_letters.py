"""Spell a word across the 3D cubes, one letter per cube, on the side faces that face the street (user 2026-12-17,
Justin Bieber 'Baby': "can we put BABY on the 3d presents? perhaps the faces of them?").

    python scripts/cube_letters.py SEQ --word BABY --prefix baby --spans "43.49-73.0;102.56-133.93;163.4-193.0"

3D Cube-1..4 (production layout) are 11x11x11 Custom models with three 10x10 face submodels: Top, Left (the cube's
front plane, wired as columns bottom -> top: its buffer is upright) and Right (the side plane, wired as rows that run
UP the cube: its buffer is turned on its side, so right_face() places the letter by the lights' real positions). Both side
faces show the same letter.

Inside each span, every run of the hook word (words < 1.6 s apart) lights the word: the letters pop in cube by cube
(left to right, 0.12 s apart) on the run's first word and change colour on each sung word; dark between runs.
The pictures are 10x10 PNGs embedded in <SequenceMedia> under CubeLetters/ (fit_story_pictures leaves them alone).
A re-run replaces its own rows; --add keeps them and adds another word between the runs already there. A two-letter word
goes on cubes 1+2 and again on 3+4, both pairs together ("U P" on every sung 'up', user 2026-12-19). '@' is a heart: --word "YOU@" (user
2026-12-21, Pictures of You). Run add_end_fade afterwards (rows were added).
"""

import argparse
import base64
import io
import shutil
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

from PIL import Image

FONT = {
    "B": ["#######.", "########", "##....##", "##...##.", "######..", "########", "##....##", "##....##",
          "########", "#######."],
    "A": ["...##...", "..####..", ".##..##.", "##....##", "##....##", "########", "########", "##....##",
          "##....##", "##....##"],
    "T": ["########", "########", "...##...", "...##...", "...##...", "...##...", "...##...", "...##...",
          "...##...", "...##..."],
    "I": [".######.", ".######.", "...##...", "...##...", "...##...", "...##...", "...##...", "...##...",
          ".######.", ".######."],
    "M": ["##....##", "###..###", "########", "##.##.##", "##.##.##", "##....##", "##....##", "##....##",
          "##....##", "##....##"],
    "E": ["########", "########", "##......", "##......", "######..", "######..", "##......", "##......",
          "########", "########"],
    "U": ["##....##", "##....##", "##....##", "##....##", "##....##", "##....##", "##....##", "##....##",
          "########", ".######."],
    "P": ["#######.", "########", "##....##", "##....##", "########", "#######.", "##......", "##......",
          "##......", "##......"],
    "Y": ["##....##", "##....##", ".##..##.", "..####..", "...##...", "...##...", "...##...", "...##...",
          "...##...", "...##..."],
    "N": ["##....##", "###...##", "####..##", "##.#..##", "##.##.##", "##..#.##", "##..####", "##...###",
          "##....##", "##....##"],
    "S": [".######.", "########", "##....##", "##......", "#######.", ".#######", "......##", "##....##",
          "########", ".######."],
    "G": [".######.", "########", "##....##", "##......", "##......", "##..####", "##..####", "##....##",
          "########", ".######."],
    "D": ["#######.", "########", "##....##", "##....##", "##....##", "##....##", "##....##", "##....##",
          "########", "#######."],
    "O": [".######.", "########", "##....##", "##....##", "##....##", "##....##", "##....##", "##....##",
          "########", ".######."],
    "W": ["##....##", "##....##", "##....##", "##....##", "##.##.##", "##.##.##", "########", "###..###",
          "##....##", "#......#"],
    "}": ["...##...", "...###..", "...####.", "########", "########", "########", "...####.", "...###..", "...##...", "........"],     # an arrow to the right
    "L": ["##......"] * 8 + ["########"] * 2,
    "F": ["########", "########", "##......", "##......", "######..", "######..", "##......", "##......", "##......", "##......"],
    "K": ["##....##", "##...##.", "##..##..", "##.##...", "####....", "####....", "##.##...", "##..##..", "##...##.", "##....##"],
    "C": [".######.", "########", "##....##", "##......", "##......", "##......", "##......", "##....##", "########", ".######."],
    "R": ["#######.", "########", "##....##", "##....##", "########", "#######.", "##.##...", "##..##..", "##...##.", "##....##"],
    "H": ["##....##"] * 4 + ["########"] * 2 + ["##....##"] * 4,
    "@": ["........", ".##..##.", "########", "########", "########", "########", ".######.", "..####..",     # a heart
          "...##...", "........"],
    "2": [".######.", "########", "##....##", "....###.", "..###...", ".##.....", "########", "########"],
    "0": [".######.", "########", "##....##", "##...###", "##.##.##", "###...##", "########", ".######."],
    "7": ["########", "########", ".....##.", "....##..", "...##...", "..##....", "..##....", "..##...."],
}
COLOURS = [(255, 60, 160), (224, 16, 42), (24, 184, 72), (255, 255, 255)]
CUBES = ["3D Cube-1", "3D Cube-2", "3D Cube-3", "3D Cube-4"]
HEART = (232, 0, 60)                                      # '@' = a heart, always this red
FACES = (("Left", False), ("Right", True))                # (submodel, turned: see right_face)


def right_face(layout, model=CUBES[0]):
    """{picture pixel: pixel of the upright letter} for the Right face, from where its lights really are.

    The layout's Right submodel runs every line the same way although the wiring zigzags, so every other column of a
    simply turned letter came out upside down (Y, N, P and 2 unreadable, user's Pictures of You 2026-12-21)."""
    m = next(m for m in ET.parse(layout).getroot().iter("model") if m.get("name") == model)
    at = {}
    if m.get("CustomModelCompressed"):
        for item in m.get("CustomModelCompressed").split(";"):
            n, y, x, z = ([int(v) for v in item.split(",")] + [0])[:4]
            at[n] = (z, y)
    else:
        for z, plane in enumerate(m.get("CustomModel").split("|")):
            for y, row in enumerate(plane.split(";")):
                for v in row.split(","):
                    if v.strip():
                        at[int(v)] = (z, y)
    s = next(s for s in m.findall("subModel") if s.get("name") == "Right")
    lines = []
    for i in range(10):
        a, b = (int(v) for v in s.get(f"line{i}").split("-"))
        lines.append(range(a, b + 1) if a <= b else range(a, b - 1, -1))
    z0, y0 = (min(at[n][k] for ln in lines for n in ln) for k in (0, 1))
    return {(j, 9 - i): (at[n][0] - z0, at[n][1] - y0) for i, ln in enumerate(lines) for j, n in enumerate(ln)}


def letter_png(ch, col, right=None, edge=False):
    im = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    col = HEART if ch == "@" else col
    if edge:                                              # a near-black rim, so the letter reads over a busy pattern
        for y, row in enumerate(FONT[ch]):
            for x, c in enumerate(row):
                for dx in (-1, 0, 1) if c == "#" else ():
                    for dy in (-1, 0, 1):
                        if 0 <= x + 1 + dx < 10 and 0 <= y + dy < 10:
                            im.putpixel((x + 1 + dx, y + dy), (1, 1, 1, 255))
    for y, row in enumerate(FONT[ch]):
        for x, c in enumerate(row):
            if c == "#":
                im.putpixel((x + 1, y), col + (255,))
    if right:
        up, im = im, Image.new("RGBA", (10, 10), (0, 0, 0, 0))
        for p, q in right.items():
            im.putpixel(p, up.getpixel(q))
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def pic_settings(path):
    return ",".join([
        "E_CHECKBOX_Pictures_PixelOffsets=1", "E_CHECKBOX_Pictures_WrapX=0", "E_CHOICE_Pictures_Direction=none",
        "E_CHOICE_Scaling=No Scaling", "E_SLIDER_PicturesXC=0", "E_SLIDER_PicturesYC=0",
        "E_SLIDER_Pictures_StartScale=100", "E_SLIDER_Pictures_EndScale=100", f"E_TEXTCTRL_Pictures_Filename={path}",
        "E_TEXTCTRL_Pictures_FrameRateAdj=1.0", "E_TEXTCTRL_Pictures_Speed=1.0"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--word", default="BABY")
    ap.add_argument("--prefix", default="baby", help="the hook word in the Lyrics track (startswith)")
    ap.add_argument("--track", default="Lyrics")
    ap.add_argument("--spans", required=True, help="a-b;c-d seconds")
    ap.add_argument("--after", default="Group - Presents", help="put the cube rows after this row")
    ap.add_argument("--order", default=",".join(CUBES),
                    help="the cubes left -> right as seen from the street (default the layout's 1-2-3-4)")
    ap.add_argument("--add", action="store_true", help="keep the words already on the cubes (run it last)")
    ap.add_argument("--keep", action="store_true", help="with --add: the new word shares a letter on a cube with a word already "
                                                         "there (KICK / WALK), so keep that letter's earlier effects")
    ap.add_argument("--colours", default="", help="letter colours in turn, '#FFFFFF,#FFC83C' (default pink/red/green/white)")
    ap.add_argument("--times", default="", help="light the word at these times (seconds, comma-separated: one run, "
                    "a colour change on each; ';' starts a new run) instead of on a sung hook word; --spans is then ignored")
    ap.add_argument("--hold", type=float, default=0.9, help="how long the word stays after a run's last time (s)")
    ap.add_argument("--layout", default="", help="the show's xlights_rgbeffects.xml (default: beside the sequence)")
    ap.add_argument("--edge", action="store_true", help="dark rim round the letters, over a busy pattern")
    a = ap.parse_args()
    colours = [tuple(int(h.strip()[i:i + 2], 16) for i in (1, 3, 5)) for h in a.colours.split(",") if h] or COLOURS
    word = a.word.upper()
    size = len(word)                                      # letters per copy of the word
    if size == 2:
        word *= 2
    assert len(word) == len(CUBES) and all(ch in FONT for ch in word), "one known letter per cube"
    spans = [tuple(float(v) for v in p.split("-")) for p in a.spans.split(";") if p]
    if not a.add:
        shutil.copyfile(a.xsq, a.xsq + ".precubes")
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff, disp = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects"), r.find("DisplayElements")
    media = r.find("SequenceMedia")
    if media is None:
        media = ET.SubElement(r, "SequenceMedia")
    end_ms = int(round(float(r.findtext("head/sequenceDuration")) * 1000))

    # the hook word's times (word layer = the track's 2nd layer)
    tr = next(e for e in eff if e.get("type") == "timing" and e.get("name") == a.track)
    layers = tr.findall("EffectLayer")
    words = sorted(int(e.get("startTime")) for e in (layers[1] if len(layers) > 1 else layers[0]).findall("Effect")
                   if (e.get("label") or "").lower().strip(",.!?'\"()").startswith(a.prefix))
    runs = [[int(round(float(x) * 1000)) for x in g.split(",") if x] for g in a.times.split(";") if g]
    for t in words if not a.times else []:
        if not any(s0 * 1000 <= t < s1 * 1000 for s0, s1 in spans):
            continue
        if runs and t - runs[-1][-1] < 1600:
            runs[-1].append(t)
        else:
            runs.append([t])

    # pictures
    right = right_face(a.layout or Path(a.xsq).parent / "xlights_rgbeffects.xml")
    for n in [n for n in media.findall("Image") if (n.get("path") or "").startswith("CubeLetters/")]:
        if not a.add or n.get("path").split("/")[1][0] in word:
            media.remove(n)
    paths = {}
    for ch in set(word):
        for k, col in enumerate(colours):
            for flip in (False, True):
                p = f"CubeLetters/{ch}_{k}{'_r' if flip else ''}.png"
                node = ET.SubElement(media, "Image", path=p)
                ET.SubElement(node, "Data").text = letter_png(ch, col, right if flip else None, a.edge)
                paths[ch, k, flip] = p

    pal_ref = None
    for i, p in enumerate(pals):
        if p.text and p.text.startswith("C_BUTTON_Palette1=#FFFFFF,"):
            pal_ref = str(i)
            break
    if pal_ref is None:
        ET.SubElement(pals, "ColorPalette").text = "C_BUTTON_Palette1=#FFFFFF,C_CHECKBOX_Palette1=1"
        pal_ref = str(len(pals) - 1)
    db_idx = {}

    def ref(text):
        if text not in db_idx:
            ET.SubElement(db, "Effect").text = text
            db_idx[text] = str(len(db) - 1)
        return db_idx[text]

    # rows: drop our old ones, add one per cube after --after (effects + display order)
    old = {e.get("name"): e for e in eff if e.get("name") in CUBES} if a.add else {}
    for el in [e for e in eff if e.get("name") in CUBES and e.get("name") not in old]:
        eff.remove(el)
    for el in [e for e in disp if e.get("name") in CUBES and e.get("name") not in old]:
        disp.remove(el)
    kids = list(eff)
    at = next((i for i, e in enumerate(kids) if e.get("name") == a.after), len(kids) - 1) + 1
    dkids = list(disp)
    dat = next((i for i, e in enumerate(dkids) if e.get("name") == a.after), len(dkids) - 1) + 1
    n = 0
    order = [c.strip() for c in a.order.split(",")]
    assert sorted(order) == sorted(CUBES), f"--order must name {CUBES}"
    for j, (cube, ch) in enumerate(zip(order, word)):
        el = old.get(cube)
        if el is None:
            el = ET.Element("Element", type="model", name=cube)
            ET.SubElement(el, "EffectLayer")
        for face, flip in FACES:
            lay = next((x for x in el.findall("SubModelEffectLayer") if x.get("name") == face), None)
            if lay is None:
                lay = ET.SubElement(el, "SubModelEffectLayer", name=face)
            for e in [e for e in lay if f"=CubeLetters/{ch}_" in (db[int(e.get("ref"))].text or "")] if a.add and not a.keep else []:
                lay.remove(e)                             # this word's earlier run
            for run in runs:
                start = run[0] + j % size * 120
                for e in lay:                             # the word before gives way to this one
                    if int(e.get("startTime")) < start < int(e.get("endTime")):
                        e.set("endTime", str(round(start / 25) * 25))
                stops = [max(start, t) for t in run[1:]] + [min(run[-1] + round(a.hold * 1000), end_ms)]
                t0 = start
                for k, t1 in enumerate(stops):
                    if t1 - t0 < 50:
                        continue
                    col = (len(runs[:runs.index(run)]) * 3 + k) % len(colours)
                    st = pic_settings(paths[ch, col, flip])
                    if k == 0:
                        st += ",T_TEXTCTRL_Fadein=0.10"
                    if k == len(stops) - 1:
                        st += ",T_TEXTCTRL_Fadeout=0.30"
                    t0r, t1r = round(t0 / 25) * 25, round(t1 / 25) * 25
                    ET.SubElement(lay, "Effect", ref=ref(st), name="Pictures", startTime=str(t0r), endTime=str(t1r),
                                  palette=pal_ref)
                    n += 1
                    t0 = t1
            lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
            for x, y in zip(list(lay), list(lay)[1:]):
                assert int(x.get("endTime")) <= int(y.get("startTime")), f"overlap on {cube} at {y.get('startTime')} ms"
        if cube in old:
            continue
        eff.insert(at + j, el)
        disp.insert(dat + j, ET.Element("Element", collapsed="0", type="model", name=cube, visible="1", active="0"))
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"{word} on {', '.join(CUBES)}: {len(runs)} runs, {n} effects on the Left/Right faces")


if __name__ == "__main__":
    sys.exit(main())
