"""Carry a song's house show through the outro when its beat tracks stop early (user 2026-12-03, Mr. Brightside: the
Beats / Bars tracks ended at 3:32 with 15 s of music left, so almost every prop went dark while the band still played).

    python scripts/extend_outro.py SEQ.xsq --story-rows "Matrix - 2R" "AA Mega Tree" ... [--title "MR. BRIGHTSIDE"]
           [--bars 4] [--title-colour #FFC020]

T = the end of the Beats track. Afterwards:
  Beats / Bars   - marks carry on at their last spacing (labels keep counting) to the song's end.
  house rows     - on every layer (submodels and strands too) with an effect ending at T (on a busy prop: in the last bar): the effects that start in
                   the last --bars bars AND repeat a pattern (the same effect --bars bars earlier), or all of them on a busy
                   prop (3+ in those bars), carry on bar-for-bar - except a short effect that starts on a sung word
                   of the Lyrics track (a lyric hit like Brightside's white flash on the last 'never') when the singing has
                   ended - copied into a tail with no words it would hit nothing
                   to the song's end (the last one cut at the end), and a longer
                   effect that ends at T (a VU Meter across the whole outro) is stretched to the end.
  story rows     - left alone unless --sparkle: then gold sparkle from T to the end on a new top layer (and with
                   --title, that text scrolling left in the 5x5 font above it).
                   Put them on story rows that are NOT under a video (story_to_video_layer.py --unvideo first), then
                   export and re-video.
Run add_end_fade.py after it with --secs to fade with the music. Backs up as .preoutro.
"""
import argparse
import copy
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import palette  # noqa: E402

FRAME = 25
TEXT = ("E_CHECKBOX_Text_Color_PerWord=0,E_CHECKBOX_Text_PixelOffsets=0,E_CHOICE_Text_Count=none,E_CHOICE_Text_Dir=left,"
        "E_CHOICE_Text_Effect=normal,E_CHOICE_Text_Font=5-5x5 Mono,E_FILEPICKERCTRL_Text_File=,"
        "E_FONTPICKER_Text_Font='segoe ui',E_NOTEBOOK=Start Position,E_SLIDER_Text_XEnd=0,E_SLIDER_Text_XStart=0,"
        "E_SLIDER_Text_YEnd=0,E_SLIDER_Text_YStart=0,E_TEXTCTRL_Text={title},E_TEXTCTRL_Text_Speed=12,"
        "T_TEXTCTRL_Fadein=0.50,X_Effect_Description=Outro title")
SPARKLE = ("E_CHECKBOX_Twinkle_ReRandom=1,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=20,E_SLIDER_Twinkle_Steps=60,T_TEXTCTRL_Fadein=0.80,C_SLIDER_Brightness=60,"
           "X_Effect_Description=Outro sparkle")


def snap(t):
    return int(round(t / FRAME)) * FRAME


def extend_timing(el, end):
    lay = el.find("EffectLayer")
    fx = lay.findall("Effect")
    step = (int(fx[-1].get("endTime")) - int(fx[-9].get("endTime"))) / 8
    k, t, labels = 0, int(fx[-1].get("endTime")), [e.get("label") for e in fx[-8:]]
    numeric = all((x or "").isdigit() for x in labels)
    last = int(fx[-1].get("label") or 0) if numeric else 0
    while t + step / 2 <= end:
        t2 = min(end, snap(t + step))
        lab = str(last + k + 1) if el.get("name") == "Bars" else labels[k % len(labels)]
        ET.SubElement(lay, "Effect", {"label": lab, "startTime": str(t), "endTime": str(t2)})
        t, k = t2, k + 1
    return k


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--story-rows", nargs="*", default=[])
    ap.add_argument("--title", default="", help="(user 2026-12-03: not wanted on Mr. Brightside - kept as an option)")
    ap.add_argument("--title-colour", default="#FFC020")
    ap.add_argument("--bars", type=int, default=4)
    ap.add_argument("--sparkle", action="store_true", help="sparkle on the story rows from T to the end (no title)")
    a = ap.parse_args()
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preoutro"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, ee = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000)) // FRAME * FRAME
    timing = {el.get("name"): el for el in ee if el.get("type") == "timing"}
    bars = timing["Bars"].find("EffectLayer").findall("Effect")
    T = int(timing["Beats"].find("EffectLayer").findall("Effect")[-1].get("endTime"))
    P = T - int(bars[-a.bars].get("startTime"))
    bar = P // a.bars
    print(f"T {T / 1000:.3f} s, repeat period {a.bars} bars = {P / 1000:.3f} s, song end {end / 1000:.3f} s")
    for name in ("Beats", "Bars"):
        print(f"  {name}: +{extend_timing(timing[name], end)} marks")

    lyr = timing.get("Lyrics")
    sung = sorted(int(e.get("startTime")) for e in lyr.findall("EffectLayer")[1].findall("Effect"))         if lyr is not None and len(lyr.findall("EffectLayer")) > 1 else []

    still_singing = any(w > T + 1500 for w in sung)      # Opalite sings on over the outro; Brightside does not

    def accent(e):          # a short effect starting on a sung word: a lyric hit, not part of the pattern
        s = int(e.get("startTime"))
        return not still_singing and int(e.get("endTime")) - s < 1200 and any(abs(w - s) <= 100 for w in sung)

    layers = copies = stretched = 0
    for el in ee:
        if el.get("type") != "model" or el.get("name") in a.story_rows:
            continue
        # a busy prop (3+ effects in the window over its layers - randomized spinner / flake / pole moves) carries on
        busy = sum(T - P <= int(x.get("startTime")) < T for x in el.iter("Effect")) >= 3
        for lay in el.iter():
            fx = lay.findall("Effect")
            # still going at T: an effect ends at T, or (sparse spinner / flake / pole moves) in the last bar
            if not any(abs(int(e.get("endTime")) - T) <= 50 for e in fx) and                     not (busy and any(T - bar <= int(e.get("endTime")) <= T + 50 for e in fx)):
                continue
            layers += 1
            for e in fx:
                s, t = int(e.get("startTime")), int(e.get("endTime"))
                if s < T - P and abs(t - T) <= 50:
                    e.set("endTime", str(end))
                    stretched += 1
                elif T - P <= s < T and not accent(e) and (busy or any(x.get("name") == e.get("name") and
                                                     abs(int(x.get("startTime")) - (s - P)) <= 50 for x in fx)):
                    # only a regular pattern repeats (the same effect P earlier): a one-off accent on a lyric word
                    # (Brightside's white flash on the last 'never') is not copied into the outro
                    k = 1
                    while s + k * P < end - 200:
                        c = copy.deepcopy(e)
                        c.attrib.pop("id", None)
                        c.set("startTime", str(s + k * P))
                        c.set("endTime", str(min(end, t + k * P)))
                        lay.append(c)
                        copies += 1
                        k += 1
            kids = sorted(lay.findall("Effect"), key=lambda e: int(e.get("startTime")))
            for e in lay.findall("Effect"):
                lay.remove(e)
            lay.extend(kids)
    print(f"house: {layers} layers carried on - {copies} effects repeated, {stretched} stretched to the end")

    if a.title or a.sparkle:
        if a.title:
            ET.SubElement(db, "Effect").text = TEXT.format(title=a.title)
            tref = str(len(db) - 1)
        ET.SubElement(db, "Effect").text = SPARKLE
        sref = str(len(db) - 1)
        gold = tuple(int(a.title_colour[i:i + 2], 16) for i in (1, 3, 5))
        ET.SubElement(pals, "ColorPalette").text = palette(gold)
        tpal = str(len(pals) - 1)
        ET.SubElement(pals, "ColorPalette").text = palette(gold, (255, 255, 255))
        spal = str(len(pals) - 1)
        for name in a.story_rows:
            el = next((x for x in ee if x.get("type") == "model" and x.get("name") == name), None)
            if el is None:
                print(f"  {name}: no row - skipped")
                continue
            for ref, pal, nm in ((sref, spal, "Twinkle"),) + (((tref, tpal, "Text"),) if a.title else ()):
                lay = ET.Element("EffectLayer")
                ET.SubElement(lay, "Effect", {"ref": ref, "name": nm, "startTime": str(T), "endTime": str(end),
                                              "palette": pal})
                el.insert(0, lay)
        print(f"story: {repr(a.title) + ' + ' if a.title else ''}sparkle on {len(a.story_rows)} rows")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
