"""Painted projector videos: lit, shaded scenes over the wall and the lower roof (a trial beside projection_show.py, user 2026-12-26).

    python projection_painted.py KEY stills OUT.png [t1,t2,..]     one still per scene, or at the times given
    python projection_painted.py KEY part OUT.mp4 FROM TO          a short piece, to judge the movement
    python projection_painted.py KEY make                          the whole song -> Projection/Painted test/<media name>.mp4

It never writes to Projection/For FPP: copy the finished file there yourself once it has passed the test on the house.
Wall, windows, shutters and encoder are dream_projection.py's; scenes: painted_cast.py; songs: painted_plans.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import projection_kit as K  # noqa: E402
import painted_cast as C  # noqa: E402
from painted_plans import SONGS  # noqa: E402

D, KEY, FADE = K.D, sys.argv[1], 0.9
P = SONGS[KEY]
K.setup(P["seq"], float(P["secs"]), f"Projection-Painted/{KEY}")
if not D.XSQ.exists():
    raise SystemExit(f"no sequence {D.XSQ}: check scripts/local_paths.py and seq in painted_plans.py")
D.audio = lambda: None                                               # the beat comes from the sequence
BEATS, STARTS = K.SONG["beats"], [s for s, _, _ in P["plan"]] + [float(P["secs"])]
WALL = C.Wall()


def scene(t, n):
    s, name, extra = P["plan"][n]
    WALL.start()
    getattr(C, "s_" + name)(WALL, t, t - s, K.env(t, BEATS, 0.28), P["colours"], **extra)
    return np.clip(WALL.buf, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im = scene(t, n)
    if n and t - STARTS[n] < FADE:                                   # scenes melt into each other
        f = K.ease((t - STARTS[n]) / FADE)
        im = scene(t, n - 1) * (1 - f) + im * f
    K.shutters(im, t, 0.6, P["shutters"])
    return im * K.ease(t / 1.2) * (1 - K.ease((t - P["end"] + 2.5) / 2.3))


K.use(frame)


def main():
    cmd, rest = sys.argv[2], sys.argv[3:]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        ts = [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [a + 0.6 * (b - a) for a, b in zip(STARTS, STARTS[1:])]
        D.stills(rest[0], ts)
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "make":
        out = K.local_paths.FPP.parent / "Painted test" / (Path(P["media"]).stem + ".mp4")
        if out.exists():
            raise SystemExit(f"{out} exists: move it away first")
        out.parent.mkdir(parents=True, exist_ok=True)
        D.video(str(out))
        print(out)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
