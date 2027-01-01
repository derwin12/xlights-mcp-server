"""Print the moving head pops for 'Ordinary' (six short white moments, each a different move; white only: user 2026-12-23), snapped to the Beats track."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ord_common as C  # noqa: E402
from matrix_scenes import Cues  # noqa: E402

c = Cues.from_xsq(Path(sys.argv[1]))


class S:
    cues = c


sh = [t for t in C.times(S, "shatter") if t < 130]
pops = [(C.P["ch1a"][0], "rise", 2.6, "white"), (sh[0] if sh else 59.3, "blast", 1.2, "white"), (C.P["ch2a"][0], "waveL", 2.4, "white"),
        (C.P["bridge"][0], "fan", 4.0, "white"), (C.P["final"][0], "burst", 2.4, "white"), (C.P["outro"][0] - .5, "fall", 2.6, "white")]
print(",".join(f"{min(c.beats, key=lambda b: abs(b - t)):.2f}:{m}:{d}:{col}" for t, m, d, col in pops))
