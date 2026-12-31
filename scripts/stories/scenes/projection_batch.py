"""Masters and Pi files for a list of songs, one after another; a song whose Pi file exists is skipped.

The Pi file is the UNMASKED picture (user 2026-12-30: the mask is laid over live in FPP). --masked cuts the windows out here instead.

    python projection_batch.py KEY [KEY ..]      or  christmas / others (projection_plans2.py) / more (projection_plans3.py, playlist order)

Each song is drawn once without the window cut-outs (SongWork/Projection-Playlist/masters), then copied into Projection/For FPP, or with
--masked cut with masters/mask.png. That runs while the next song is drawn. The FPP folder only ever receives finished files.
"""
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import projection_mask
from projection_plans import SONGS
from projection_plans2 import CHRISTMAS, OTHERS
from projection_plans3 import MORE

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402

MASTERS, FPP = local_paths.WORK / "Projection-Playlist/masters", local_paths.FPP


def frames(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(p)],
                              capture_output=True, text=True, check=True).stdout)


def deliver(key, master, out):
    """The unmasked master as the Pi file; the name only appears once the copy is complete."""
    part = out.with_suffix(".part")
    shutil.copyfile(master, part)
    os.replace(part, out)
    print(f"{time.strftime('%H:%M')} DONE {out.name} ({frames(out) / 30:.0f} s, unmasked)", flush=True)


def cut(key, master, out):
    t, tmp = time.time(), MASTERS / f"{key}.cut.mp4"
    projection_mask.apply(str(master), str(MASTERS / "mask.png"), str(tmp))
    a, b = frames(master), frames(tmp)
    if a != b:
        raise RuntimeError(f"{key}: master {a} frames, cut {b}")
    part = out.with_suffix(".part")
    shutil.copyfile(tmp, part)
    os.replace(part, out)
    tmp.unlink()
    print(f"{time.strftime('%H:%M')} DONE {out.name} ({b / 30:.0f} s, cut {time.time() - t:.0f} s)", flush=True)


def main():
    masked = "--masked" in sys.argv
    keys = [k for a in sys.argv[1:] if a != "--masked" for k in ({"christmas": CHRISTMAS, "others": OTHERS, "more": list(MORE)}.get(a) or [a])]
    MASTERS.mkdir(parents=True, exist_ok=True)
    if masked:
        projection_mask.mask(str(MASTERS / "mask.png"))
    jobs, bad = [], []
    with ThreadPoolExecutor(1) as ex:
        for k in keys:
            stem = SONGS[k]["media"].rsplit(".", 1)[0]
            master, out, t = MASTERS / f"{stem}.mp4", FPP / f"{stem}.mp4", time.time()
            if out.exists():
                print("skip", out.name, flush=True)
                continue
            r = subprocess.run([sys.executable, "projection_show.py", k, "video", str(master), "--master"], capture_output=True, text=True)
            if r.returncode:
                bad.append(k)
                print("FAILED", k, r.stderr[-600:], flush=True)
                continue
            print(f"{time.strftime('%H:%M')} drawn {k} {time.time() - t:.0f} s", flush=True)
            jobs.append((k, ex.submit(cut if masked else deliver, k, master, out)))
        for k, j in jobs:
            try:
                j.result()
            except Exception as e:                                   # noqa: BLE001
                bad.append(k)
                print("FAILED delivery", k, e, flush=True)
    print("ALL DONE" if not bad else f"FINISHED WITH FAILURES: {bad}", flush=True)
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
