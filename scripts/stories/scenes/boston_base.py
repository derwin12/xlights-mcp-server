"""Stella Lefty 'Boston' (2026): inputs for the base build, made from the October build's word timing (left untouched).

    python boston_base.py          -> SongWork/Stella-Lefty-Boston/{fixed,cues,beats}.json, AI/Stella-Lefty-Boston.{mp3,story.json,sections.json}
Audio: the Opus track of the downloaded video, cut at 159.2 (the music stops at 158.5; silence and talking follow).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import librosa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
from local_paths import AI, WORK  # noqa: E402

OLD, NEW = WORK / "Stella Lefty - Boston", WORK / "Stella-Lefty-Boston"
A = AI / "Stella-Lefty-Boston"
CUT = 159.2


def main():
    NEW.mkdir(parents=True, exist_ok=True)
    ph = [p for p in json.loads((OLD / "fixed.json").read_text(encoding="utf8")) if p["start"] < CUT]
    for p in ph:                                                    # one misheard word (Genius has it as one word)
        w = [x["w"].lower() for x in p["words"]]
        for i in range(len(w) - 1):
            if w[i:i + 2] == ["inner", "visions"]:
                p["words"][i: i + 2] = [dict(p["words"][i], w="inhibitions", e=p["words"][i + 1]["e"])]
                p["text"] = " ".join(x["w"] for x in p["words"])
                break
    (NEW / "fixed.json").write_text(json.dumps(ph), encoding="utf8")
    (NEW / "cues.json").write_text(json.dumps([[0.0, "female"]]))
    shutil.copy(OLD / "song16k.wav", NEW / "song16k.wav")
    mp3 = Path(f"{A}.mp3")
    if not mp3.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(AI / "Videos/Stella Lefty - Boston.mp4"), "-vn", "-t", str(CUT), "-af",
                        f"afade=t=out:st={CUT - .5}:d=0.5", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "320k", "-map_metadata", "-1", str(mp3)], check=True)
    y, sr = librosa.load(str(mp3), sr=22050)
    bt = [float(t) for t in librosa.beat.beat_track(y=y, sr=sr, units="time")[1]]
    while bt[-1] + .488 < CUT:                                      # the detector stops with the band
        bt.append(bt[-1] + .488)
    (NEW / "beats.json").write_text(json.dumps([[round(t, 3), i % 4 + 1] for i, t in enumerate(bt)]))
    kinds = {"intro": ("intro", .3), "v1": ("verse", .4), "ch1": ("chorus", .7), "post1": ("chorus", .9), "v2": ("verse", .5), "ch2": ("chorus", .9),
             "post2": ("chorus", .95), "bridge": ("peak", 1.0), "final": ("outro", .35)}
    Path(f"{A}.sections.json").write_text(json.dumps([[a, b, *kinds[n]] for n, (a, b) in C.PARTS]))

    def role(*v):
        return dict(zip(("outline", "trees", "arches", "stars", "topper", "icicles", "flood", "megatree"), ([f"#{x}" for x in g.split()] for g in v)))
    story = {
        "verse": role("5ABEFF FFFFFF", "1846D2 5ABEFF", "FFFFFF 5ABEFF", "FFBE28 FFFFFF", "FFBE28 5ABEFF", "D6E8FF FFFFFF", "1846D2 FFBE28", "1846D2 5ABEFF FFFFFF"),
        "pre": role("FFFFFF FFBE28", "0A6E3C FFFFFF", "5ABEFF 1846D2", "FFFFFF 5ABEFF", "FFFFFF FFBE28", "5ABEFF FFFFFF", "0A6E3C 1846D2", "0A6E3C FFFFFF 5ABEFF"),
        "chorusA": role("E81824 FFFFFF", "10A83C FFBE28", "FFBE28 E81824", "FFFFFF FFBE28", "FFBE28 E81824", "10A83C FFFFFF", "E81824 10A83C", "E81824 10A83C FFBE28"),
        "chorusB": role("10A83C FFBE28", "E81824 FFFFFF", "FFFFFF 10A83C", "FFBE28 E81824", "E81824 FFFFFF", "FFBE28 FFFFFF", "10A83C FFBE28", "10A83C FFFFFF E81824"),
        "peak": role("FFBE28 E81824", "10A83C FFFFFF", "E81824 FFBE28", "FFFFFF E81824", "FFFFFF FFBE28", "E81824 FFFFFF", "FFBE28 E81824", "FFBE28 E81824 10A83C"),
        "outro": role("5ABEFF FFBE28", "1846D2 FFFFFF", "FFBE28 5ABEFF", "FFFFFF 5ABEFF", "FFFFFF FFBE28", "5ABEFF FFFFFF", "1846D2 5ABEFF", "1846D2 FFBE28 5ABEFF"),
        "sparkle": {"verse": "#FFFFFF", "pre": "#FFFFFF", "chorusA": "#FFFFFF", "chorusB": "#FFBE28", "peak": "#FFFFFF", "outro": "#FFFFFF"}}
    Path(f"{A}.story.json").write_text(json.dumps(story, indent=1))
    print(len(ph), "phrases,", len(bt), "beats to", round(bt[-1], 2))


main()
