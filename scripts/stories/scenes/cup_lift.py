"""'Cupid Shuffle' V2 - coloured beds under the chases in the hooks and refrains (ord_lift.py with this song's parts): cup_lift.py SEQ"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
import ord_lift as L  # noqa: E402

L.C = C
L.DARK = round((C.END - C.FADE) * 1000)
L.JEWEL = (C.GREEN, C.BLUE, C.RED, C.MUSTARD, C.VIOLET)
L.main()
