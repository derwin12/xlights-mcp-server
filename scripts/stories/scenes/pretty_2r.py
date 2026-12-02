"""Pretty Baby - story scenes on Matrix - 2R while the singing face is on the other matrix (see pretty_sides.py).

    python matrix_scenes.py stories/scenes/pretty_2r.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Matrix - 2R" --size 48x32 --overlay --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_sides import build_2r as build  # noqa: E402,F401

PREFIX = "pb_2r"
