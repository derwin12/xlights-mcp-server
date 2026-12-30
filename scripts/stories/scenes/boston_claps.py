"""Stella Lefty 'Boston' - the yard claps with the dancers on the garage door (--overlay, by --model): a short white flash on
every clap. The times come from boston_common.claps, the same ones the dancers use."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boston_common as C  # noqa: E402
import boston_props as B  # noqa: E402
from rob_fx import ON  # noqa: E402

PREFIX = "bos_claps"


def build(s):
    for t in C.claps(s.cues):
        B.add(s, "On", t, t + .3, ON.format(a=100, b=0), (C.WHITE,), 40, B.PM, (0, 0))
    s.windows = [(0.0, 0.0)]
