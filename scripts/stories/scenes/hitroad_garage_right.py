"""Hit The Road Jack - Matrix Garage Right (48x27): one half of the garage story (see hitroad_garage.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_garage import build_side  # noqa: E402

PREFIX = "hr_garage_right"


def build(s):
    build_side(s, "right")
