"""Re-time existing lyric timing tracks in a sequence with NUSAutoLyrixAlign (the karaokeer container), keeping the
track's own words - for tracks the user typed or corrected in xLights.

    python scripts/realign_tracks.py SEQ.xsq "Lyrics - Singing Tree Male" "Lyrics - Singing Tree Female" [--audio A.mp3]

Each track is read as phrases (layer 1) and their words (layer 2); the words of every phrase go to the aligner (in
chunks, as lyrics_align.py does) with the sequence's audio. A phrase takes the aligned word times only when they land
within lyrics_align.DRIFT_S of its window; otherwise it keeps its words' current times. The phoneme layer is rebuilt
from the words (song_to_singing_props.word_phonemes). --end-slack S also takes a phrase whose start matches but whose
held last word runs up to S s past the window (Mr. Brightside's choruses). Prints counts only. The sequence is backed up as .prerealign.
xLights must not have the sequence open with unsaved changes (close it first, force=false).
"""
import argparse
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lyrics_align import align_chunked, rebuild  # noqa: E402
from song_to_singing_props import word_phonemes  # noqa: E402

FRAME_MS = 25


def ms(t: float) -> int:
    return int(round(t * 1000 / FRAME_MS)) * FRAME_MS


def read_track(elem):
    layers = elem.findall("EffectLayer")
    phrases_l, words_l = layers[0], layers[1]
    words = [(e.get("label", ""), int(e.get("startTime")) / 1000, int(e.get("endTime")) / 1000)
             for e in words_l.findall("Effect")]
    out = []
    for e in phrases_l.findall("Effect"):
        a, b = int(e.get("startTime")) / 1000, int(e.get("endTime")) / 1000
        ws = [{"w": w, "s": s, "e": t} for w, s, t in words if s >= a - 0.01 and t <= b + 0.01 and w.strip()]
        if ws:
            out.append({"label": e.get("label", ""), "start": a, "end": b, "words": ws})
    return layers, out


def write_track(layers, phrases):
    while len(layers) < 3:
        layers.append(ET.Element("EffectLayer"))
    for lay in layers[:3]:
        for e in list(lay):
            lay.remove(e)
    for p in phrases:
        a, b = ms(p["start"]), max(ms(p["end"]), ms(p["start"]) + FRAME_MS)
        ET.SubElement(layers[0], "Effect", label=p["label"], startTime=str(a), endTime=str(b))
        prev = None
        for w in p["words"]:
            ws, we = max(ms(w["s"]), prev or 0), ms(w["e"])
            we = max(we, ws + FRAME_MS)
            prev = we
            ET.SubElement(layers[1], "Effect", label=w["w"], startTime=str(ws), endTime=str(we))
            ph = word_phonemes(w["w"]) or [("etc", 1)]
            tot = sum(k for _, k in ph) or 1
            t, cum = ws, 0
            for i, (name, k) in enumerate(ph):          # split the word's time by the phonemes' weights
                cum += k
                t1 = we if i == len(ph) - 1 else min(we, max(t + FRAME_MS, ws + ms((we - ws) / 1000 * cum / tot)))
                if t1 > t:
                    ET.SubElement(layers[2], "Effect", label=name, startTime=str(t), endTime=str(t1))
                t = t1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("tracks", nargs="+")
    ap.add_argument("--audio", type=Path, help="default: the sequence's media file")
    ap.add_argument("--container", default="karaokeer")
    ap.add_argument("--end-slack", type=float, default=0.0,
                    help="accept a phrase whose last word is held up to this many s past its window (start must match)")
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    root = tree.getroot()
    audio = a.audio or Path(root.findtext("head/mediaFile"))
    eff = root.find("ElementEffects")
    shutil.copy2(a.xsq, a.xsq.with_name(a.xsq.name + ".prerealign"))
    for name in a.tracks:
        elem = next((e for e in eff if e.get("type") == "timing" and e.get("name") == name), None)
        if elem is None:
            print(f"{name}: not found")
            continue
        layers, phrases = read_track(elem)
        fixed = [[w["w"].upper() for w in p["words"]] for p in phrases]
        aligned = align_chunked(audio, phrases, fixed, a.container)
        new, kept = rebuild(phrases, fixed, aligned, a.end_slack)
        for p, n in zip(phrases, new):
            n["label"] = p["label"]
            n["words"] = [{**w, "w": o["w"]} for w, o in zip(n["words"], p["words"])]   # keep the user's spelling
        write_track(layers, new)
        print(f"{name}: {len(new)} phrases, {sum(len(p['words']) for p in new)} words; "
              f"{len(new) - kept} re-timed by the aligner, {kept} kept their times")
    tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    main()
