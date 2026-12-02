"""Pretty Baby - story scenes on Matrix - 1L while the singing face is on the other matrix (see pretty_sides.py).

    python matrix_scenes.py stories/scenes/pretty_1l.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Matrix - 1L" --size 48x32 --overlay --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_sides import build_1l as build  # noqa: E402,F401

PREFIX = "pb_1l"
