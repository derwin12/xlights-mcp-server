"""Move word-keyed effects after a song's lyric track was re-timed (user 2026-12-03, Mr. Brightside: the gold
'brightside' flash came 3.7 s before the word - the stories had been laid out on lyric times that were wrong).

    python scripts/shift_word_cues.py SEQ.xsq --old SEQ.xsq.prelyricfix [--track Lyrics]
           [--story-rows auto | "Matrix - 2R" ...] [--cue-words cage jealousy destiny eyes brightside never]

Old -> new times come from the words of --track in the --old copy and in SEQ (matched in order, so added / removed
words are fine). Two kinds of rows:
  story rows (default: every row carrying a story video, see story_to_video_layer.py) - every effect on the row, its
      submodels and strands is time-warped: each time moves by the word offset around it, interpolated between
      words and back to 0 at the song's ends, so scenes keep their order and nothing opens a gap. Re-export the
      models and re-run story_to_video_layer.py afterwards.
  every other model row - only effects that START on a --cue-words word (within 75 ms of its old time) move, by
      that word's offset; one that then runs into the next effect on its layer is cut at that effect's start.
      Beat-timed effects stay where they are.
Times snap to the 25 ms frame grid. Backs up as .precues.
"""
import argparse
import bisect
import difflib
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

FRAME = 25
MARK = "X_Effect_Description=Story video"


def norm(label):
    return re.sub(r"[^a-z]", "", (label or "").lower().replace("apos", ""))


def words(root, track):
    tr = next(e for e in root.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == track)
    return [(int(e.get("startTime")), norm(e.get("label"))) for e in tr.findall("EffectLayer")[1]]


def snap(t):
    return int(round(t / FRAME)) * FRAME


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--old", type=Path, required=True)
    ap.add_argument("--track", default="Lyrics")
    ap.add_argument("--story-rows", nargs="*", default=["auto"])
    ap.add_argument("--cue-words", nargs="*", default=["cage", "jealousy", "destiny", "eyes", "brightside", "never"])
    a = ap.parse_args()
    old = words(ET.parse(a.old).getroot(), a.track)
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".precues"))
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, ee = r.find("EffectDB"), r.find("ElementEffects")
    new = words(r, a.track)
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    sm = difflib.SequenceMatcher(a=[w for _, w in old], b=[w for _, w in new], autojunk=False)
    pairs = [(old[b.a + k][0], new[b.b + k][0]) for b in sm.get_matching_blocks() for k in range(b.size)]
    anchors = [(0, 0)] + sorted({p for p in pairs if 0 < p[0] < end}) + [(end, 0)]
    xs, ds = [x for x, _ in anchors], [n - o for o, n in anchors]

    def warp(t):
        i = bisect.bisect_right(xs, t) - 1
        if i >= len(xs) - 1:
            return t
        x0, x1 = xs[i], xs[i + 1]
        d = ds[i] + (ds[i + 1] - ds[i]) * (t - x0) / max(1, x1 - x0)
        return snap(max(0, min(end, t + d)))

    cues = [(old[b.a + k][0], new[b.b + k][0] - old[b.a + k][0])
            for b in sm.get_matching_blocks() for k in range(b.size) if old[b.a + k][1] in a.cue_words]

    def text(e):
        return db[int(e.get("ref"))].text or "" if e.get("ref") else ""
    story = a.story_rows
    if story == ["auto"]:
        story = [el.get("name") for el in ee if el.get("type") == "model" and
                 any(MARK in text(x) for lay in el.findall("EffectLayer")[:1] for x in lay)]
    warped = moved = cut = 0
    for el in ee:
        if el.get("type") != "model":
            continue
        if el.get("name") in story:
            for e in el.iter("Effect"):
                if MARK in text(e) or "Hides the render-disabled" in text(e):
                    continue                     # the video / Off layers span the whole song
                s, t = int(e.get("startTime")), int(e.get("endTime"))
                s2, t2 = warp(s), warp(t)
                if (s2, t2) != (s, t):
                    e.set("startTime", str(s2))
                    e.set("endTime", str(max(t2, s2 + FRAME)))
                    warped += 1
            continue
        for lay in el.iter("EffectLayer"):
            fx = list(lay.findall("Effect"))
            for e in fx:
                s = int(e.get("startTime"))
                hit = next((d for o, d in cues if abs(o - s) <= 75 and abs(d) >= 100), None)
                if hit is None or "RenderDisabled" in text(e):
                    continue
                t = int(e.get("endTime"))
                e.set("startTime", str(snap(s + hit)))
                e.set("endTime", str(snap(t + hit)))
                moved += 1
            fx.sort(key=lambda e: int(e.get("startTime")))
            for x, y in zip(fx, fx[1:]):         # a moved effect must not run into the next one
                if int(x.get("endTime")) > int(y.get("startTime")):
                    x.set("endTime", str(max(int(x.get("startTime")) + FRAME, int(y.get("startTime")))))
                    cut += 1
            lay[:] = sorted(lay, key=lambda e: int(e.get("startTime")))
    print(f"story rows ({len(story)}): {warped} effects time-warped; other rows: {moved} cue effects moved, "
          f"{cut} cut short at the next effect")
    print("cue shifts:", ", ".join(f"{o / 1000:.2f}{d / 1000:+.2f}" for o, d in cues if abs(d) >= 100))
    print("story rows:", "; ".join(story))
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()
