"""Write a led_paint story (one with s.frame, FPS and PAINTED) to a sequence, painting its frames on every core.

    python paint_story.py stories/scenes/eotw_minis_v2.py SEQ.xsq --model "A,B" --out NEW.xsq
"""
import argparse
import os
import time
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import matrix_scenes as ms  # noqa: E402


def make(story, seq, models, size=None, painted=None):
    mod = ms.load_story(Path(story))
    fps = mod.FPS
    if painted is None:
        mod.FPS = 1e-6                                                   # set the story up without painting it
    mod.PAINTED = painted
    cues = ms.Cues.from_xsq(Path(seq))
    if size:                                                             # one matrix, e.g. a Custom model
        s = ms.Story(*(int(v) for v in size.lower().split("x")), cues, mod.PREFIX)
    else:
        s = ms.Stage.from_layout(Path(seq).parent / "xlights_rgbeffects.xml", models, cues, mod.PREFIX)
    mod.build(s)
    return s, fps


def _init(*a):
    global S, FPS
    S, FPS = make(*a)


def _one(i):
    return S.frame(i / FPS)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("story")
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", required=True)
    ap.add_argument("--size", help="WxH: one matrix on its own (needed for Custom models)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.out.exists():
        raise SystemExit(f"{a.out} exists; choose a new name")
    args, t = (a.story, str(a.xsq), [m.strip() for m in a.model.split(",")], a.size), time.time()
    s, fps = make(*args)
    n = int((s.cues.duration - 0.2) * fps)
    with Pool(os.cpu_count(), _init, args) as p:
        painted = p.map(_one, range(n), chunksize=12)
    s, _ = make(*args, painted)
    stories = {args[2][0]: s} if a.size else s.stories()
    print(ms.write_xsq(stories, a.xsq, a.out), f"{time.time() - t:.0f} s")
