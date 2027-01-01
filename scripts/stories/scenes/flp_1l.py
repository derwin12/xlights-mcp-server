"""'Friends In Low Places' - Matrix - 1L (48x32): the singing face (Faces, GarthDrawn) owns the matrix while he
sings; these scenes fill the gaps (--overlay).

    python matrix_scenes.py stories/scenes/flp_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

  intro    the Oasis at night: OASIS buzzes on in neon over a foaming beer mug
  break    the electric solo: the red guitar between two amp stacks
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import BREAK, NEON, WHITE, amp, art, sky  # noqa: E402
from thunder_common import guitar_scene  # noqa: E402

PREFIX = "flp_1l"
G_INTRO = (0.4, 6.7)
G_BREAK = (BREAK[0] + 0.4, BREAK[1] - 0.4)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    a, b = G_INTRO
    s.pic(sky(s, "flp_1lnight", (4, 2, 14), (24, 12, 30)), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.4, z=1)
    oasis = s.word("OASIS", NEON, font=6, shade=WHITE)
    s.pic(oasis, a + 1.0, a + 2.2, W / 2, 7, fade_in=0.1, z=10)
    s.pic(oasis, a + 2.35, b, W / 2, 7, fade_out=0.4, z=10)
    s.show(art(s, "mug", 1), a + 2.0, b, W / 2, H - 9, enter="bottom", exit="fade", z=10)

    a, b = G_BREAK
    s.pic(sky(s, "flp_1lstage", (6, 2, 18), (30, 12, 60)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)

    for x in (6, W - 6):                                     # amp stacks either side (electric, not piano)
        amp(s, a, b, x, beats=c.beats_in(a + 0.5, b - 0.3)[::2])
    guitar_scene(s, a + 0.5, b, W / 2, H / 2 - 3, f=0.8, tilt=28, key="flp_gtr1l", electric=True)
    s.windows = [G_INTRO, G_BREAK]
