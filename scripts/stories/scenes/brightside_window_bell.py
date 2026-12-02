"""Mr. Brightside - Window Frame-Upper-3 Matrix story (see brightside_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_props import window_bell as build  # noqa: E402,F401

PREFIX = "mb_window_bell"
