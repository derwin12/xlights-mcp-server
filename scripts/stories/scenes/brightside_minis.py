"""Mr. Brightside - Matrix-mini-left,Matrix-mini-right story (see brightside_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_props import minis as build  # noqa: E402,F401

PREFIX = "mb_minis"
