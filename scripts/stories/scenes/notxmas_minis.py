"""Not Christmas Till Somebody Cries - minis story (see notxmas_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notxmas_props import minis as build  # noqa: E402,F401

PREFIX = "nx_minis"
