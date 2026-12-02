"""All I Want for Christmas Is You - seeds_toyland story (see aiwfc_props.py for what it shows)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiwfc_props import seeds_toyland as build  # noqa: E402,F401

PREFIX = "aw_seeds_toyland"
