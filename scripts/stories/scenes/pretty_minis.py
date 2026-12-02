"""Pretty Baby - Matrix-mini-left,Matrix-mini-right story (see pretty_props.py for what it shows).

    python matrix_scenes.py stories/scenes/pretty_minis.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Matrix-mini-left,Matrix-mini-right"  --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_props import minis as build  # noqa: E402,F401

PREFIX = "pb_minis"
