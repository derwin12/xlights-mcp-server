"""Not Christmas Till Somebody Cries - window_stocking story (see notxmas_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notxmas_props import window_stocking as build  # noqa: E402,F401

PREFIX = "nx_window_stocking"
