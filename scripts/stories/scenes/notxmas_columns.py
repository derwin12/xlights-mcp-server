"""Not Christmas Till Somebody Cries - columns story (see notxmas_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notxmas_props import columns as build  # noqa: E402,F401

PREFIX = "nx_columns"
