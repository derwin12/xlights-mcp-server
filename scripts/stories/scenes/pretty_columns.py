"""Pretty Baby - Matrix - ColL,Matrix - ColR story (see pretty_props.py for what it shows).

    python matrix_scenes.py stories/scenes/pretty_columns.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Matrix - ColL,Matrix - ColR" --layout F:/ShowFolderQA/xlights_rgbeffects.xml --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_props import columns as build  # noqa: E402,F401

PREFIX = "pb_columns"
