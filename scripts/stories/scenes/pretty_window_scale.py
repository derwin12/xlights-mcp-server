"""Pretty Baby - Window Frame-Upper-3 Matrix story (see pretty_props.py for what it shows).

    python matrix_scenes.py stories/scenes/pretty_window_scale.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_props import window_scale as build  # noqa: E402,F401

PREFIX = "pb_window_scale"
