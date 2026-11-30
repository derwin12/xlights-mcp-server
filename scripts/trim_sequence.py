"""Shorten a sequence and its audio to where the song really ends (a music video's audio often runs on into credits /
room tone; Patient Zero's music stopped at 4:52 but the file ran to 5:12).

    python scripts/trim_sequence.py SEQ.xsq --end 295 [--fade 1.5]

Prints the audio level per second near the end first (find the real end there), then: audio cut to END with a FADE-s
fade-out (original kept as <audio>.untrimmed.mp3), sequenceDuration = END, effects and timing marks starting after END
removed and longer ones shortened (SEQ backed up as .pretrim). Afterwards re-run the matrix_scenes stories: their
endings are timed back from the duration and would otherwise be cut off. Then check_xsq_refs.py and re-render.
"""
import argparse
import io
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import soundfile as sf


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--end", type=float, required=True, help="new length in seconds")
    ap.add_argument("--fade", type=float, default=1.5)
    a = ap.parse_args()
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    audio = Path(r.findtext("head/mediaFile"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ss", str(max(0, a.end - 10)), "-f", "wav", "-ac", "1",
                          "-"], capture_output=True, check=True).stdout
    x, sr = sf.read(io.BytesIO(raw))
    for k in range(int(len(x) / sr)):
        seg = x[k * sr:(k + 1) * sr]
        print(f"  {max(0, a.end - 10) + k:7.0f}s {20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9):6.1f} dB")
    orig = audio.with_name(audio.stem + ".untrimmed" + audio.suffix)
    if not orig.exists():
        shutil.copyfile(audio, orig)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(orig), "-t", str(a.end), "-af",
                    f"afade=t=out:st={a.end - a.fade}:d={a.fade}", "-c:a", "libmp3lame", "-q:a", "2", str(audio)], check=True)
    shutil.copyfile(a.xsq, str(a.xsq) + ".pretrim")
    end = int(round(a.end * 1000))
    r.find("head").find("sequenceDuration").text = f"{a.end:.3f}"
    removed = clipped = 0
    for el in r.find("ElementEffects"):
        for lay in list(el.iter("EffectLayer")) + list(el.iter("SubModelEffectLayer")):
            for e in list(lay):
                if e.tag != "Effect":
                    continue
                if int(e.get("startTime")) >= end - 25:
                    lay.remove(e)
                    removed += 1
                elif int(e.get("endTime")) > end:
                    e.set("endTime", str(end))
                    clipped += 1
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(f"audio {audio.name} -> {a.end}s (fade {a.fade}s, original {orig.name}); removed {removed}, shortened {clipped}")


if __name__ == "__main__":
    main()
