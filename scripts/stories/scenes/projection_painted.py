"""Painted projector videos: lit, shaded scenes over the wall and the lower roof (a trial beside projection_show.py, user 2026-12-26).

    python projection_painted.py KEY stills OUT.png [t1,t2,..]     one still per scene, or at the times given
    python projection_painted.py KEY part OUT.mp4 FROM TO          a short piece, to judge the movement
    python projection_painted.py KEY make                          the whole song: master, then the file for the Pi cut from it
    python projection_painted.py KEY master                        only the master -> Projection/Masters/<media name> - no mask.mp4
    python projection_painted.py KEY cut [MASK.png] [OUT.mp4]      only the cut -> Projection/Painted test/<media name>.mp4

The master is the whole picture: no windows cut out and no shutters lit. The cut lights the shutters, then lays the mask over it (the layout's, or
a 1920x1080 picture: white is lit), so new window or shutter sizes need no new drawing. "master" after stills or part shows the uncut picture.

It never writes to Projection/For FPP: copy the finished file there yourself once it has passed the test on the house.
Wall, windows, shutters and encoder are dream_projection.py's; scenes: painted_cast.py; songs: painted_plans.py.
"""
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

if "master" in sys.argv[2:] and "--master" not in sys.argv:          # dream_projection reads these when it loads, here and in the render workers
    sys.argv += ["--master", "--no-shutters"]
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
    return im * fade(t)


def fade(t):
    return K.ease(t / 1.2) * (1 - K.ease((t - P["end"] + 2.5) / 2.3))


NAME = Path(P["media"]).stem
MASTER = K.local_paths.FPP.parent / "Masters" / f"{NAME} - no mask.mp4"
ARGS = [v for v in sys.argv[3:] if v not in ("master", "--master", "--no-shutters")]
READ = {"next": -1, "pipe": None}


def cut_frame(t):
    """The same frame out of the master, with the shutters lit; the mask follows in K.use."""
    n, size = round(t * D.FPS), D.W * D.H * 3
    if n != READ["next"]:                                            # a new piece: start reading there
        if READ["pipe"]:
            READ["pipe"].kill()
        READ["pipe"] = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-ss", f"{max(0, n - 0.3) / D.FPS:.6f}", "-i", str(MASTER), "-vf",
                                         f"scale=in_color_matrix=bt709:in_range=tv,format=rgb24,crop={D.W}:{D.H}:0:{D.TOP}", "-f", "rawvideo", "-"],
                                        stdout=subprocess.PIPE)
    raw = READ["pipe"].stdout.read(size)
    if len(raw) != size:
        raise RuntimeError(f"{MASTER} ends before frame {n}")
    READ["next"] = n + 1
    im = np.frombuffer(raw, np.uint8).reshape(D.H, D.W, 3).astype(np.float32) / 255
    K.shutters(im, t, 0.6 * fade(t), P["shutters"])                  # the master has faded already, so only the shutters' own light fades
    return im


if sys.argv[2] == "cut":
    for png in (v for v in ARGS if v.lower().endswith(".png")):
        m = cv2.imread(png, cv2.IMREAD_GRAYSCALE)
        if m is None or m.shape != (D.OUT_H, D.OUT_W):
            raise SystemExit(f"{png}: need a {D.OUT_W}x{D.OUT_H} picture")
        D.MASK = (m[D.TOP:D.TOP + D.H].astype(np.float32) / 255)[..., None]
    K.use(cut_frame)
else:
    K.use(frame)


def new(out):
    if out.exists():
        raise SystemExit(f"{out} exists: move it away first")
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def main():
    cmd, rest = sys.argv[2], ARGS
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        ts = [float(v) for v in rest[1].split(",")] if len(rest) > 1 else [a + 0.6 * (b - a) for a, b in zip(STARTS, STARTS[1:])]
        D.stills(rest[0], ts)
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd in ("master", "cut"):
        given = [Path(v) for v in rest if v.lower().endswith(".mp4")]
        out = new(MASTER if cmd == "master" else given[0] if given else K.local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
        if cmd == "cut" and not MASTER.exists():
            raise SystemExit(f"no master {MASTER}: make it first")
        D.video(str(out))
        print(out)
    elif cmd == "make":
        new(K.local_paths.FPP.parent / "Painted test" / f"{NAME}.mp4")
        for step in ([] if MASTER.exists() else ["master"]) + ["cut"]:
            subprocess.run([sys.executable, __file__, KEY, step], check=True)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
