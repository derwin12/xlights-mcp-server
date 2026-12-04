"""A simple, dim background behind a singing face on a matrix (user 2026-12-04, Text Me Merry Christmas: "are we able to
place simple background on the matrices that are playing a singing face?").

    python scripts/face_backgrounds.py SEQ.xsq --bg "Matrix - 1L=#5A2808,#4A0812:#C08020,#806040" \
                                               --bg "Matrix - 2R=#241C3C,#0E2A40:#8080C0,#606060"

MODEL=WASH1,WASH2[:TWINKLE1,TWINKLE2], or just MODEL with --palette STORY.json (colours from the song). Under every (enabled) Faces effect on MODEL's row it puts, on two NEW bottom
layers of that row: a Color Wash drifting slowly between the two dark wash colours (vertical fade on, so it glows in
the middle and falls off top / bottom) and, above it, a sparse slow Twinkle in the two dim twinkle colours. Both fade
in / out over 0.25 s with the face. The face images are transparent around the face
(ghibli_face.py / face_transparent.py), so the background shows through; the Faces effect's "Transparent Black" stays on as
a backup for older opaque copies (--transparent-black N, default 20; xLights compares N with R+G+B, so 20 only drops
near-pure black - dark hair / suits stay; 0 = off). Keep the colours dark (the face must read). Re-running replaces the
layers it made (marked by their effect settings). Backs up as .prebg. Close the sequence in xLights first. On a row
that plays a story video (story_to_video_layer.py) run --unvideo first, then re-export.
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import Seq, palette_text  # noqa: E402

TAG = "E_TEXTCTRL_Filter=facebg"     # harmless unused key that marks our effects
WASH = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,"
        "E_CHECKBOX_ColorWash_Shimmer=0,E_CHECKBOX_ColorWash_VFade=1,E_TEXTCTRL_ColorWash_Cycles=1.0,"
        "T_TEXTCTRL_Fadein=0.25,T_TEXTCTRL_Fadeout=0.25," + TAG)
TWINKLE = ("B_CHOICE_BufferStyle=Default,E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,"
           "E_CHOICE_Twinkle_Style=New Render Method,E_SLIDER_Twinkle_Count=4,E_SLIDER_Twinkle_Steps=70,"
           "T_TEXTCTRL_Fadein=0.25,T_TEXTCTRL_Fadeout=0.25," + TAG)


def _dim(c, f):
    return "#%02X%02X%02X" % tuple(int(v * f) for v in c)


def song_colours(story):
    """WASH1,WASH2:TW1,TW2 from the song's colour story: its two most saturated verse colours at ~25 % (dark enough
    for the face to read) and a twinkle of its glow + sparkle colour at ~55 %."""
    sys.path.insert(0, str(Path(__file__).resolve().parent / "stories" / "scenes"))
    from song_palette import load
    P = load(story)
    v = P.verse4
    tw = [c for c in P.twinkle("verse") if c != (255, 255, 255)] or [(255, 255, 255)]
    return f"{_dim(v[0], .25)},{_dim(v[1], .25)}:{_dim(P.glow, .55)},{_dim(tw[0], .55)}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--bg", action="append", required=True)
    ap.add_argument("--transparent-black", type=int, default=20)
    ap.add_argument("--palette", type=Path, help="the song's <name>.story.json: a --bg with no colours ('--bg \"Matrix -"
                    " 1L\"') gets a dark wash of the song's two main verse colours and a dim twinkle in its glow /"
                    " sparkle colours")
    a = ap.parse_args()
    shutil.copy2(a.xsq, a.xsq.with_suffix(".xsq.prebg"))
    sq = Seq(a.xsq)
    db = [e.text or "" for e in sq.db]
    for spec in a.bg:
        model, _, cols = spec.partition("=")
        if not cols:
            if not a.palette:
                sys.exit(f"--bg {model}: give colours or --palette STORY.json")
            cols = song_colours(a.palette)
            print(f"{model}: song colours {cols}")
        wash, _, tw = cols.partition(":")
        wash = wash.split(",")
        tw = tw.split(",") if tw else []
        row = next((e for e in sq.eff if e.get("type") == "model" and e.get("name") == model), None)
        if row is None:
            print(f"{model}: no row")
            continue
        for lay in list(row.findall("EffectLayer")):        # drop our earlier layers
            fx = lay.findall("Effect")
            if fx and all(TAG in db[int(x.get("ref"))] for x in fx if x.get("ref")):
                row.remove(lay)
        spans = [(int(x.get("startTime")), int(x.get("endTime"))) for x in row.iter("Effect")
                 if x.get("name") == "Faces" and x.get("X_Effect_RenderDisabled") != "1"
                 and not (x.get("ref") and "X_Effect_RenderDisabled" in db[int(x.get("ref"))])]
        if not spans:
            print(f"{model}: no Faces effects")
            continue
        for x in row.iter("Effect"):                         # Transparent Black on the face (backup)
            if x.get("name") == "Faces" and x.get("ref"):
                st = db[int(x.get("ref"))]
                parts = [q for q in st.split(",") if not q.startswith(("E_CHECKBOX_Faces_TransparentBlack=",
                                                                         "E_TEXTCTRL_Faces_TransparentBlack="))]
                tb = a.transparent_black
                parts += [f"E_CHECKBOX_Faces_TransparentBlack={1 if tb else 0}", f"E_TEXTCTRL_Faces_TransparentBlack={tb}"]
                x.set("ref", str(sq.ref(",".join(parts))))
                db = [e.text or "" for e in sq.db]
        pw = len(sq.pals)
        ET.SubElement(sq.pals, "ColorPalette").text = palette_text(*wash)
        tl = ET.SubElement(row, "EffectLayer") if tw else None
        wl = ET.SubElement(row, "EffectLayer")
        if tw:
            pt = len(sq.pals)
            ET.SubElement(sq.pals, "ColorPalette").text = palette_text(*tw)
        for s, e in sorted(spans):
            ET.SubElement(wl, "Effect", {"name": "Color Wash", "startTime": str(s), "endTime": str(e),
                                         "ref": str(sq.ref(WASH)), "palette": str(pw)})
            if tw:
                ET.SubElement(tl, "Effect", {"name": "Twinkle", "startTime": str(s), "endTime": str(e),
                                             "ref": str(sq.ref(TWINKLE)), "palette": str(pt)})
        print(f"{model}: background under {len(spans)} face spans ({sum(e - s for s, e in spans) / 1000:.1f} s)")
    sq.tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
