"""All I Want for Christmas Is You - columns story (see aiwfc_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_props import columns as build  # noqa: E402,F401

PREFIX = "aw_columns"
