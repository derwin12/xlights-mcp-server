"""KISS 'Rock And Roll All Nite' - the dancing couple (DancingGirlnBoy.gif from the show's Images) on the mega trees
in rock and roll outfits (kiss_common.rock_outfits; user 2026-12-14). kiss_tree_extras keeps the wash and twinkle
under them. --overlay, cuts nothing:

    python matrix_scenes.py stories/scenes/kiss_tree_dance.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_dance.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from PIL import Image, ImageSequence  # noqa: E402
from kiss_tree_extras import IMAGES, punch, shrink  # noqa: E402

PREFIX = "kiss_tree_dance"


def build(s):
    W, H = s.W, s.H
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    s.windows = [(0.0, 0.0)]
    im = Image.open(IMAGES / "DancingGirlnBoy.gif")
    dt = (im.info.get("duration") or 100) / 1000.0
    fr = [C.rock_outfits(f, i) for i, f in enumerate(ImageSequence.Iterator(im))]     # restyle before cropping
    box = fr[0].getchannel("A").getbbox()
    for f in fr[1:]:
        b = f.getchannel("A").getbbox()
        box = (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    keys = [s.image(f"rockcouple_{FW}x{H}_{i}", punch(shrink(f.crop(box), FW, FY), 1.15, 1.1)) for i, f in enumerate(fr)]
    C.spinner(s, lambda k: keys[k % len(keys)], 24.0, 30.2, W / 2, H * 0.6, step=max(0.08, dt), steps=len(keys),
              fade_out=0.3, z=20)
