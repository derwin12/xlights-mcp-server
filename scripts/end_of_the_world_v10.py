"""The End Of The World v10: v9 with the nine short mega tree scenes repainted (stories/scenes/eotw_tree_v2.py).

    python end_of_the_world_v10.py V9.xsq V10.xsq

Paints on every core, swaps only the old scenes (story layers inside each scene's window), keeps everything else.
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
STORY = "stories/scenes/eotw_tree_v2.py"
SIZES = {"AA Mega Tree": (28, 50), "AAA Mega Super Tree": (32, 75)}
import tempfile  # noqa: E402
import xml.etree.ElementTree as ET  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import matrix_scenes as ms  # noqa: E402


def story(seq, model, painted=None):
    mod = ms.load_story(Path(STORY))
    s = ms.Story(*SIZES[model], ms.Cues.from_xsq(Path(seq)), mod.PREFIX)
    if painted is not None:
        s.painted = painted
    mod.build(s)
    return s, mod


def _init(seq):
    global S
    S = {m: story(seq, m)[0] for m in SIZES}


def _one(job):
    return S[job[0]].frame(job[1])


def main():
    src, out = sys.argv[1:3]
    if Path(out).exists():
        raise SystemExit(f"{out} exists; choose a new name")
    mod = ms.load_story(Path(STORY))
    jobs = [(m, i / mod.FPS) for m in SIZES for a, b in mod.WINS for i in range(round(a * mod.FPS), round(b * mod.FPS))]
    with Pool(os.cpu_count(), _init, (src,)) as p:
        frames = p.map(_one, jobs, chunksize=8)
    stories = {m: story(src, m, [(t, im) for (q, t), im in zip(jobs, frames) if q == m and im is not None])[0] for m in SIZES}

    tree = ET.parse(src)
    r = tree.getroot()
    for model in SIZES:
        el = next(e for e in r.find("ElementEffects") if e.get("name") == model and e.get("type") == "model")
        gone, kept = 0, []
        for le in el.findall("EffectLayer")[1:22]:                            # v9: 0 = Earth, hourglass, rose; 1-21 = old scenes; then spirals
            for e in list(le):
                a, b = int(e.get("startTime")) / 1000, int(e.get("endTime")) / 1000
                if any(min(b, y) - max(a, x) > .5 * (b - a) for x, y in mod.WINS):
                    le.remove(e)
                    gone += 1
                else:
                    kept.append((e.get("name"), a, b))
            if not len(le):
                el.remove(le)
        print(model, "old scene effects removed:", gone, "kept:", kept)
    with tempfile.TemporaryDirectory() as td:
        mid = Path(td) / "mid.xsq"
        mid.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(r, encoding="unicode"), encoding="utf8")
        print(ms.write_xsq(stories, mid, Path(out), True))


if __name__ == "__main__":
    main()
