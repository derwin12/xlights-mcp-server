"""All I Want for Christmas Is You - window_soldier story (see aiwfc_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_props import window_soldier as build  # noqa: E402,F401

PREFIX = "aw_window_soldier"
