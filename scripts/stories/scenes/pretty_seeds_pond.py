"""Pretty Baby - Matrix Seeds story (see pretty_props.py for what it shows).

    python matrix_scenes.py stories/scenes/pretty_seeds_pond.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq         --model "Matrix Seeds" --size 28x27 --out ...
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_props import seeds_pond as build  # noqa: E402,F401

PREFIX = "pb_seeds_pond"
