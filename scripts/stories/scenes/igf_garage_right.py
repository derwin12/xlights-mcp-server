"""I Gotta Feeling (2026) - Matrix Garage Right: one half of the two-door night-out story (see igf_garage.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_garage import build_side  # noqa: E402

PREFIX = "igf_garage_right"


def build(s):
    build_side(s, "right")
